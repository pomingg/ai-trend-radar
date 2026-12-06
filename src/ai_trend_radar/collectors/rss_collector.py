from __future__ import annotations

import logging
import re
from calendar import timegm
from datetime import datetime, timezone
from typing import Any

import feedparser
import httpx
from bs4 import BeautifulSoup

from ai_trend_radar.models import RawItem

logger = logging.getLogger(__name__)

USER_AGENT = "AITrendRadar/0.1 (+https://github.com/ai-trend-radar)"


def _strip_html(text: str, max_len: int = 800) -> str:
    if not text:
        return ""
    soup = BeautifulSoup(text, "html.parser")
    cleaned = re.sub(r"\s+", " ", soup.get_text(" ", strip=True))
    return cleaned[:max_len]


def _parse_entry_time(entry: Any) -> datetime:
    for attr in ("published_parsed", "updated_parsed"):
        parsed = getattr(entry, attr, None)
        if parsed:
            try:
                return datetime.fromtimestamp(timegm(parsed), tz=timezone.utc)
            except Exception:
                pass
    return datetime.now(timezone.utc)


def _matches_keywords(title: str, summary: str, keywords: list[str] | None) -> bool:
    if not keywords:
        return True
    haystack = f"{title} {summary}".lower()
    return any(kw.lower() in haystack for kw in keywords)


def collect_rss_feeds(feeds: list[dict[str, Any]], since: datetime, timeout: int = 20) -> list[RawItem]:
    items: list[RawItem] = []
    if not feeds:
        return items

    with httpx.Client(timeout=timeout, follow_redirects=True, headers={"User-Agent": USER_AGENT}) as client:
        for cfg in feeds:
            name = cfg.get("name", "RSS")
            url = cfg.get("url", "")
            tier = cfg.get("tier", "L1")
            cat_hint = cfg.get("category_hint", "tool")
            keywords = cfg.get("keywords_filter")
            if not url:
                continue

            try:
                resp = client.get(url)
                resp.raise_for_status()
                parsed = feedparser.parse(resp.text)
                for entry in parsed.entries[:30]:
                    pub_dt = _parse_entry_time(entry)
                    if pub_dt < since:
                        continue
                    title = (getattr(entry, "title", "") or "").strip()
                    link = (getattr(entry, "link", "") or "").strip()
                    raw_summary = getattr(entry, "summary", "") or getattr(entry, "description", "") or ""
                    summary = _strip_html(raw_summary)
                    if not title or not link:
                        continue
                    if not _matches_keywords(title, summary, keywords):
                        continue
                    items.append(
                        RawItem(
                            source_name=name,
                            source_tier=tier,
                            title=title,
                            url=link,
                            summary=summary,
                            published_at=pub_dt,
                            category_hint=cat_hint,
                            author=getattr(entry, "author", "") or "",
                        )
                    )
            except Exception as exc:
                logger.warning("RSS feed '%s' (%s) failed: %s", name, url, exc)

    return items


def collect_reddit_feeds(subreddits: list[dict[str, Any]], since: datetime, timeout: int = 20) -> list[RawItem]:
    items: list[RawItem] = []
    if not subreddits:
        return items

    headers = {"User-Agent": "python:ai-trend-radar:v0.1 (by /u/ai_trend_radar_bot)"}
    with httpx.Client(timeout=timeout, follow_redirects=True, headers=headers) as client:
        for cfg in subreddits:
            name = cfg.get("name", "Reddit")
            url = cfg.get("url", "")
            tier = cfg.get("tier", "L3")
            limit = int(cfg.get("limit", 8))
            if not url:
                continue

            try:
                resp = client.get(url)
                resp.raise_for_status()
                parsed = feedparser.parse(resp.text)
                for entry in parsed.entries[:limit]:
                    pub_dt = _parse_entry_time(entry)
                    if pub_dt < since:
                        continue
                    title = (getattr(entry, "title", "") or "").strip()
                    link = (getattr(entry, "link", "") or "").strip()
                    summary = _strip_html(getattr(entry, "summary", "") or "", max_len=600)
                    if not title or not link:
                        continue
                    items.append(
                        RawItem(
                            source_name=f"Reddit r/{name}",
                            source_tier=tier,
                            title=title,
                            url=link,
                            summary=summary,
                            published_at=pub_dt,
                            category_hint="tool",
                            author=getattr(entry, "author", "") or "",
                        )
                    )
            except Exception as exc:
                logger.warning("Reddit r/%s failed: %s", name, exc)

    return items
