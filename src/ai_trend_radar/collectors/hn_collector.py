from __future__ import annotations

import logging
from datetime import datetime, timezone
from typing import Any

import httpx

from ai_trend_radar.models import RawItem

logger = logging.getLogger(__name__)

HN_ALGOLIA_API = "https://hn.algolia.com/api/v1/search_by_date"


DEFAULT_AI_KEYWORDS = [
    "ai", "llm", "gpt", "claude", "gemini", "openai", "anthropic", "deepseek",
    "qwen", "llama", "mistral", "agent", "mcp", "model context protocol", "rag",
    "embedding", "vllm", "ollama", "hugging face", "huggingface", "transformer",
    "inference", "fine-tun", "prompt", "guardrail", "copilot", "coding agent",
    "skill", "eval", "benchmark", "multimodal", "ocr", "pdf", "neural",
]


def _is_ai_story(title: str, url: str, keywords: list[str]) -> bool:
    haystack = f" {title.lower()} {url.lower()} "
    for kw in keywords:
        k = kw.lower().strip()
        if len(k) <= 3:
            # Avoid false positives like "ai" inside "railway"
            if f" {k} " in haystack or f" {k}:" in haystack or f"({k})" in haystack or f"-{k}-" in haystack:
                return True
        elif k in haystack:
            return True
    return False


def collect_hacker_news(cfg: dict[str, Any], since: datetime, timeout: int = 20) -> list[RawItem]:
    items: list[RawItem] = []
    if not cfg.get("enabled", True):
        return items

    min_points = int(cfg.get("min_points", 60))
    limit = int(cfg.get("limit", 25))
    keywords = cfg.get("keywords") or DEFAULT_AI_KEYWORDS
    since_ts = int(since.timestamp())

    seen_ids: set[str] = set()

    with httpx.Client(timeout=timeout, headers={"User-Agent": "AITrendRadar/0.1"}) as client:
        for tag_filter, pts_floor in [("story", min_points), ("show_hn", max(25, min_points // 2))]:
            try:
                resp = client.get(
                    HN_ALGOLIA_API,
                    params={
                        "tags": tag_filter,
                        "numericFilters": f"created_at_i>{since_ts},points>{pts_floor}",
                        "hitsPerPage": 100,
                    },
                )
                resp.raise_for_status()
                for hit in resp.json().get("hits", []):
                    obj_id = str(hit.get("objectID") or "")
                    if not obj_id or obj_id in seen_ids:
                        continue
                    title = (hit.get("title") or "").strip()
                    url = (hit.get("url") or "").strip() or f"https://news.ycombinator.com/item?id={obj_id}"
                    if not _is_ai_story(title, url, keywords):
                        continue
                    seen_ids.add(obj_id)

                    points = int(hit.get("points") or 0)
                    comments = int(hit.get("num_comments") or 0)
                    created_i = hit.get("created_at_i")
                    pub_dt = (
                        datetime.fromtimestamp(created_i, tz=timezone.utc)
                        if created_i
                        else datetime.now(timezone.utc)
                    )
                    github_repo = None
                    if "github.com/" in url:
                        parts = url.split("github.com/", 1)[1].strip("/").split("/")
                        if len(parts) >= 2:
                            github_repo = f"{parts[0]}/{parts[1]}"

                    cat_hint = "tool" if title.lower().startswith("show hn") else "enterprise-case"
                    summary = (
                        f"Hacker News discussion ({points} points, {comments} comments). "
                        f"HN thread: https://news.ycombinator.com/item?id={obj_id}"
                    )
                    items.append(
                        RawItem(
                            source_name="Hacker News",
                            source_tier="L3",
                            title=title,
                            url=url,
                            summary=summary,
                            published_at=pub_dt,
                            category_hint=cat_hint,
                            author=hit.get("author") or "",
                            github_repo=github_repo,
                            points=points,
                            extra={"hn_id": obj_id, "num_comments": comments},
                        )
                    )
            except Exception as exc:
                logger.warning("Hacker News fetch (%s) failed: %s", tag_filter, exc)

    items.sort(key=lambda x: x.points or 0, reverse=True)
    return items[:limit]
