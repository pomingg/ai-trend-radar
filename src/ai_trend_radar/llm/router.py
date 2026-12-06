from __future__ import annotations

import json
import logging
import re
import time
from dataclasses import dataclass, field
from typing import Any, Callable, Optional

from ai_trend_radar.config import AppConfig

logger = logging.getLogger(__name__)


@dataclass
class UsageStats:
    calls: dict[str, int] = field(default_factory=lambda: {"gemini": 0, "claude": 0})
    input_tokens: dict[str, int] = field(default_factory=lambda: {"gemini": 0, "claude": 0})
    output_tokens: dict[str, int] = field(default_factory=lambda: {"gemini": 0, "claude": 0})
    failovers: int = 0
    retries: int = 0
    embedding_calls: int = 0

    def summary_str(self) -> str:
        return (
            f"Gemini(calls={self.calls['gemini']}, in={self.input_tokens['gemini']}, out={self.output_tokens['gemini']}), "
            f"Claude(calls={self.calls['claude']}, in={self.input_tokens['claude']}, out={self.output_tokens['claude']}), "
            f"Embeddings={self.embedding_calls}, Retries={self.retries}, Failovers={self.failovers}"
        )


def _is_retryable_error(exc: Exception) -> bool:
    err = str(exc).lower()
    return any(
        k in err
        for k in (
            "429",
            "too many requests",
            "rate limit",
            "resource_exhausted",
            "503",
            "service unavailable",
            "overloaded",
            "temporarily unavailable",
        )
    )


def _extract_retry_delay(exc: Exception, fallback_delay: float) -> float:
    """Respect server-suggested retry delay (e.g. 'retry in 18.5s') if present."""
    match = re.search(r"retry(?:\s+after|\s+in)?\s+(\d+(?:\.\d+)?)\s*s", str(exc), re.IGNORECASE)
    if match:
        suggested = float(match.group(1))
        return min(max(suggested + 1.0, fallback_delay), 65.0)
    return fallback_delay


def extract_json(text: str) -> Any:
    """Robustly parse JSON from an LLM response (handling markdown code fences)."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("Empty LLM response when expecting JSON")

    # Strip ```json ... ``` wrappers if present
    fence_match = re.search(r"```(?:json)?\s*([\s\S]*?)```", cleaned)
    if fence_match:
        cleaned = fence_match.group(1).strip()

    try:
        return json.loads(cleaned)
    except json.JSONDecodeError:
        # Try locating outermost JSON object or array
        for open_ch, close_ch in [("{", "}"), ("[", "]")]:
            start = cleaned.find(open_ch)
            end = cleaned.rfind(close_ch)
            if start != -1 and end > start:
                try:
                    return json.loads(cleaned[start : end + 1])
                except json.JSONDecodeError:
                    continue
        raise


class LLMRouter:
    """Dual-provider LLM router (Gemini + Claude) with 429 retry/backoff and automatic failover."""

    def __init__(self, config: AppConfig, sleep_fn: Callable[[float], None] = time.sleep) -> None:
        self.config = config
        self.usage = UsageStats()
        self._sleep = sleep_fn
        self._gemini_client: Any = None
        self._claude_client: Any = None
        self._exhausted_providers: set[str] = set()
        self._last_call_ts: dict[str, float] = {}

        retry_cfg = config.settings.get("llm", {}).get("retry", {})
        self._max_retries = int(retry_cfg.get("max_retries", 3))
        self._backoff_seconds = [float(x) for x in retry_cfg.get("backoff_seconds", [5, 15, 35])]
        self._min_interval = float(retry_cfg.get("min_interval_seconds", 1.5))

        if config.gemini_api_key:
            try:
                from google import genai

                self._gemini_client = genai.Client(api_key=config.gemini_api_key)
            except Exception as exc:  # pragma: no cover
                logger.warning("Failed to initialize Gemini client: %s", exc)

        if config.anthropic_api_key:
            try:
                import anthropic

                self._claude_client = anthropic.Anthropic(api_key=config.anthropic_api_key)
            except Exception as exc:  # pragma: no cover
                logger.warning("Failed to initialize Claude client: %s", exc)

    def _pace_provider(self, provider: str) -> None:
        """Apply gentle spacing between consecutive calls to reduce 429 spikes."""
        if self._min_interval <= 0:
            return
        last = self._last_call_ts.get(provider)
        if last is not None:
            elapsed = time.monotonic() - last
            if elapsed < self._min_interval:
                self._sleep(self._min_interval - elapsed)
        self._last_call_ts[provider] = time.monotonic()

    @property
    def available_providers(self) -> list[str]:
        provs: list[str] = []
        if self._gemini_client is not None:
            provs.append("gemini")
        if self._claude_client is not None:
            provs.append("claude")
        return provs

    def _resolve_candidates(self, task: str) -> list[tuple[str, str]]:
        """Return ordered (provider, model_name) pairs to try for a given task."""
        routing = self.config.settings.get("llm", {}).get("routing", {})
        task_cfg = routing.get(
            task,
            {
                "primary": {"provider": "gemini", "tier": "fast"},
                "fallback": {"provider": "claude", "tier": "pro"},
            },
        )
        raw_order: list[tuple[str, str]] = []
        for slot in ("primary", "fallback"):
            spec = task_cfg.get(slot)
            if spec:
                p = spec["provider"]
                m = self.config.get_model_name(p, spec["tier"])
                raw_order.append((p, m))

        # Ensure any available provider is included even if omitted in config
        for p in self.available_providers:
            if not any(existing_p == p for existing_p, _ in raw_order):
                raw_order.append((p, self.config.get_model_name(p, "pro")))

        # Filter to initialized providers; push rate-limited/exhausted providers to the back
        available = [item for item in raw_order if item[0] in self.available_providers]
        healthy = [item for item in available if item[0] not in self._exhausted_providers]
        exhausted = [item for item in available if item[0] in self._exhausted_providers]
        return healthy + exhausted

    def generate_text(
        self,
        task: str,
        prompt: str,
        system_prompt: str = "",
        json_mode: bool = False,
        temperature: float = 0.2,
        max_tokens: int = 4096,
    ) -> str:
        candidates = self._resolve_candidates(task)
        if not candidates:
            raise RuntimeError(
                "No LLM provider configured. Please set GEMINI_API_KEY and/or ANTHROPIC_API_KEY in .env"
            )

        last_err: Optional[Exception] = None
        for idx, (provider, model_name) in enumerate(candidates):
            if idx > 0:
                self.usage.failovers += 1
                logger.warning("Failover for task '%s' -> %s (%s)", task, provider, model_name)

            for attempt in range(self._max_retries + 1):
                try:
                    self._pace_provider(provider)
                    if provider == "gemini":
                        return self._call_gemini(
                            model_name=model_name,
                            prompt=prompt,
                            system_prompt=system_prompt,
                            json_mode=json_mode,
                            temperature=temperature,
                            max_tokens=max_tokens,
                        )
                    if provider == "claude":
                        return self._call_claude(
                            model_name=model_name,
                            prompt=prompt,
                            system_prompt=system_prompt,
                            json_mode=json_mode,
                            temperature=temperature,
                            max_tokens=max_tokens,
                        )
                except Exception as exc:
                    last_err = exc
                    if _is_retryable_error(exc) and attempt < self._max_retries:
                        base_delay = self._backoff_seconds[min(attempt, len(self._backoff_seconds) - 1)]
                        delay = _extract_retry_delay(exc, base_delay)
                        self.usage.retries += 1
                        logger.warning(
                            "Provider %s (%s) hit rate limit/transient error (attempt %d/%d); sleeping %.1fs before retry: %s",
                            provider,
                            model_name,
                            attempt + 1,
                            self._max_retries,
                            delay,
                            str(exc)[:160],
                        )
                        self._sleep(delay)
                        continue

                    err_str = str(exc).lower()
                    if any(k in err_str for k in ("429", "quota", "rate limit", "resource_exhausted", "credit")):
                        logger.warning("Provider %s exhausted after retries; deprioritizing for rest of run.", provider)
                        self._exhausted_providers.add(provider)
                    else:
                        logger.warning("Provider %s (%s) failed: %s", provider, model_name, exc)
                    break

        raise RuntimeError(f"All LLM providers failed for task '{task}': {last_err}")

    def generate_json(
        self,
        task: str,
        prompt: str,
        system_prompt: str = "",
        temperature: float = 0.1,
        max_tokens: int = 4096,
    ) -> Any:
        raw = self.generate_text(
            task=task,
            prompt=prompt,
            system_prompt=system_prompt,
            json_mode=True,
            temperature=temperature,
            max_tokens=max_tokens,
        )
        return extract_json(raw)

    def embed_text(self, text: str) -> Optional[list[float]]:
        """Generate dense embedding via Gemini Embedding API with 429 retry protection."""
        if self._gemini_client is None or "gemini" in self._exhausted_providers:
            return None
        model_name = self.config.get_model_name("gemini", "embedding") or "gemini-embedding-001"
        for attempt in range(min(self._max_retries, 2) + 1):
            try:
                self._pace_provider("gemini")
                resp = self._gemini_client.models.embed_content(
                    model=model_name,
                    contents=text[:6000],
                )
                self.usage.embedding_calls += 1
                if resp.embeddings and len(resp.embeddings) > 0:
                    return list(resp.embeddings[0].values)
                return None
            except Exception as exc:
                if _is_retryable_error(exc) and attempt < min(self._max_retries, 2):
                    base_delay = self._backoff_seconds[min(attempt, len(self._backoff_seconds) - 1)]
                    delay = _extract_retry_delay(exc, base_delay)
                    self.usage.retries += 1
                    logger.warning("Embedding hit rate limit; retrying in %.1fs...", delay)
                    self._sleep(delay)
                    continue
                logger.warning("Embedding call failed (falling back to FTS5 BM25): %s", exc)
                return None
        return None

    def _call_gemini(
        self,
        model_name: str,
        prompt: str,
        system_prompt: str,
        json_mode: bool,
        temperature: float,
        max_tokens: int,
    ) -> str:
        from google.genai import types

        cfg_kwargs: dict[str, Any] = {
            "temperature": temperature,
            "max_output_tokens": max_tokens,
        }
        if system_prompt:
            cfg_kwargs["system_instruction"] = system_prompt
        if json_mode:
            cfg_kwargs["response_mime_type"] = "application/json"

        response = self._gemini_client.models.generate_content(
            model=model_name,
            contents=prompt,
            config=types.GenerateContentConfig(**cfg_kwargs),
        )
        self.usage.calls["gemini"] += 1
        meta = getattr(response, "usage_metadata", None)
        if meta:
            self.usage.input_tokens["gemini"] += getattr(meta, "prompt_token_count", 0) or 0
            self.usage.output_tokens["gemini"] += getattr(meta, "candidates_token_count", 0) or 0

        return response.text or ""

    def _call_claude(
        self,
        model_name: str,
        prompt: str,
        system_prompt: str,
        json_mode: bool,
        temperature: float,
        max_tokens: int,
    ) -> str:
        effective_system = system_prompt
        if json_mode:
            effective_system = (
                (effective_system + "\n\n" if effective_system else "")
                + "Return ONLY valid JSON without markdown explanation or trailing commentary."
            )

        kwargs: dict[str, Any] = {
            "model": model_name,
            "max_tokens": max_tokens,
            "temperature": temperature,
            "messages": [{"role": "user", "content": prompt}],
        }
        if effective_system:
            kwargs["system"] = effective_system

        message = self._claude_client.messages.create(**kwargs)
        self.usage.calls["claude"] += 1
        usage = getattr(message, "usage", None)
        if usage:
            self.usage.input_tokens["claude"] += getattr(usage, "input_tokens", 0) or 0
            self.usage.output_tokens["claude"] += getattr(usage, "output_tokens", 0) or 0

        parts = [block.text for block in message.content if getattr(block, "type", "") == "text"]
        return "\n".join(parts)
