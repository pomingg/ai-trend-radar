from __future__ import annotations

import logging
from datetime import datetime, timedelta, timezone

from ai_trend_radar.config import AppConfig
from ai_trend_radar.models import RawItem

from .github_collector import collect_github_releases, collect_github_searches
from .hf_collector import collect_huggingface
from .hn_collector import collect_hacker_news
from .rss_collector import collect_reddit_feeds, collect_rss_feeds

logger = logging.getLogger(__name__)


def collect_all(config: AppConfig, lookback_hours: int | None = None) -> list[RawItem]:
    """Run all configured L1/L2/L3 collectors and return combined raw items."""
    hours = lookback_hours or int(config.settings.get("pipeline", {}).get("daily_lookback_hours", 36))
    since = datetime.now(timezone.utc) - timedelta(hours=hours)
    timeout = int(config.settings.get("pipeline", {}).get("fetch_timeout_seconds", 20))

    items: list[RawItem] = []

    collectors = [
        ("RSS Feeds", lambda: collect_rss_feeds(config.sources.get("rss_feeds", []), since, timeout)),
        (
            "GitHub Releases",
            lambda: collect_github_releases(
                config.sources.get("github_releases", []), since, config.github_token, timeout
            ),
        ),
        (
            "GitHub Searches",
            lambda: collect_github_searches(
                config.sources.get("github_searches", []), since, config.github_token, timeout
            ),
        ),
        (
            "Hugging Face",
            lambda: collect_huggingface(config.sources.get("huggingface", {}), since, timeout),
        ),
        (
            "Hacker News",
            lambda: collect_hacker_news(config.sources.get("hacker_news", {}), since, timeout),
        ),
        (
            "Reddit",
            lambda: collect_reddit_feeds(config.sources.get("reddit_subreddits", []), since, timeout),
        ),
    ]

    for name, fn in collectors:
        try:
            batch = fn()
            logger.info("Collector [%s] fetched %d items", name, len(batch))
            items.extend(batch)
        except Exception as exc:
            logger.warning("Collector [%s] failed: %s", name, exc)

    return items
