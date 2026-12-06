from __future__ import annotations

import logging
from datetime import datetime, timezone
from typing import Any

import httpx

from ai_trend_radar.models import RawItem

logger = logging.getLogger(__name__)


def _parse_iso(ts: str | None) -> datetime:
    if not ts:
        return datetime.now(timezone.utc)
    try:
        return datetime.fromisoformat(ts.replace("Z", "+00:00"))
    except ValueError:
        return datetime.now(timezone.utc)


def collect_huggingface(cfg: dict[str, Any], since: datetime, timeout: int = 20) -> list[RawItem]:
    items: list[RawItem] = []
    if not cfg.get("enabled", True):
        return items

    papers_limit = int(cfg.get("daily_papers_limit", 12))
    models_limit = int(cfg.get("trending_models_limit", 12))

    with httpx.Client(timeout=timeout, headers={"User-Agent": "AITrendRadar/0.1"}) as client:
        # 1. Hugging Face Daily Papers
        try:
            resp = client.get("https://huggingface.co/api/daily_papers")
            resp.raise_for_status()
            for entry in resp.json()[:papers_limit]:
                paper = entry.get("paper") or {}
                paper_id = paper.get("id") or ""
                title = (entry.get("title") or paper.get("title") or "").strip()
                summary = (entry.get("summary") or paper.get("summary") or "").strip()[:900]
                pub_dt = _parse_iso(entry.get("publishedAt") or paper.get("publishedAt"))
                upvotes = paper.get("upvotes") or entry.get("numComments") or 0
                if not title or not paper_id:
                    continue
                items.append(
                    RawItem(
                        source_name="Hugging Face Daily Papers",
                        source_tier="L2",
                        title=title,
                        url=f"https://huggingface.co/papers/{paper_id}",
                        summary=summary,
                        published_at=pub_dt,
                        category_hint="paper",
                        points=int(upvotes),
                    )
                )
        except Exception as exc:
            logger.warning("Hugging Face Daily Papers failed: %s", exc)

        # 2. Hugging Face Trending Models
        try:
            resp = client.get(
                "https://huggingface.co/api/models",
                params={"sort": "trendingScore", "direction": -1, "limit": models_limit},
            )
            resp.raise_for_status()
            for m in resp.json():
                model_id = m.get("id") or m.get("modelId") or ""
                if not model_id:
                    continue
                last_mod = _parse_iso(m.get("lastModified") or m.get("createdAt"))
                tags = m.get("tags") or []
                pipeline_tag = m.get("pipeline_tag") or "model"
                likes = m.get("likes") or 0
                downloads = m.get("downloads") or 0
                lic = next((t.replace("license:", "") for t in tags if t.startswith("license:")), None)
                summary = (
                    f"Hugging Face Trending {pipeline_tag} model: {model_id}. "
                    f"Likes: {likes}, Downloads: {downloads}. "
                    f"Tags: {', '.join(tags[:10])}"
                )
                items.append(
                    RawItem(
                        source_name="Hugging Face Trending Models",
                        source_tier="L2",
                        title=f"HF Model: {model_id} ({pipeline_tag})",
                        url=f"https://huggingface.co/{model_id}",
                        summary=summary,
                        published_at=last_mod,
                        category_hint="model-release",
                        license_name=lic,
                        points=int(likes),
                    )
                )
        except Exception as exc:
            logger.warning("Hugging Face Trending Models failed: %s", exc)

    return items
