from __future__ import annotations

import hashlib
import re
from difflib import SequenceMatcher
from urllib.parse import parse_qsl, urlencode, urlparse, urlunparse

from ai_trend_radar.models import MergedEvent, RawItem

TRACKING_PARAMS = {
    "utm_source",
    "utm_medium",
    "utm_campaign",
    "utm_term",
    "utm_content",
    "ref",
    "source",
    "fbclid",
    "gclid",
}

TIER_RANK = {"L1": 1, "L2": 2, "L3": 3}


def canonicalize_url(url: str) -> str:
    """Normalize URL by removing tracking params, trailing slashes, and fragments."""
    if not url:
        return ""
    parsed = urlparse(url.strip())
    scheme = parsed.scheme.lower() or "https"
    netloc = parsed.netloc.lower()
    if netloc.startswith("www."):
        netloc = netloc[4:]
    path = re.sub(r"/+$", "", parsed.path or "")
    query_pairs = [
        (k, v)
        for k, v in parse_qsl(parsed.query, keep_blank_values=False)
        if k.lower() not in TRACKING_PARAMS
    ]
    query = urlencode(sorted(query_pairs))
    return urlunparse((scheme, netloc, path, "", query, ""))


def _normalize_title(title: str) -> str:
    cleaned = re.sub(r"^(show hn:|ask hn:|hf model:)\s*", "", title.lower().strip())
    cleaned = re.sub(r"[^a-z0-9\u4e00-\u9fff]+", " ", cleaned)
    return re.sub(r"\s+", " ", cleaned).strip()


def _is_similar_title(t1: str, t2: str) -> bool:
    if not t1 or not t2:
        return False
    if t1 == t2:
        return True
    ratio = SequenceMatcher(None, t1, t2).ratio()
    return ratio >= 0.82


def _make_event_id(canonical_url: str, title: str) -> str:
    base = canonical_url or title
    return hashlib.sha1(base.encode("utf-8")).hexdigest()[:12]


def deduplicate_and_merge(
    raw_items: list[RawItem],
    seen_urls: set[str] | None = None,
) -> list[MergedEvent]:
    """Merge duplicate items by canonical URL, GitHub repo, or high title similarity."""
    seen = seen_urls or set()
    clusters: list[dict] = []

    for item in raw_items:
        canon = canonicalize_url(item.url)
        if not canon or canon in seen:
            continue
        item.canonical_url = canon
        norm_title = _normalize_title(item.title)

        matched_cluster = None
        for c in clusters:
            if canon in c["canon_urls"]:
                matched_cluster = c
                break
            if item.github_repo and c["github_repo"] and item.github_repo.lower() == c["github_repo"].lower():
                # Distinguish different release tags on the same repo if both are releases
                if not ("/releases/" in canon and "/releases/" in c["primary_url"] and canon != c["primary_url"]):
                    matched_cluster = c
                    break
            if _is_similar_title(norm_title, c["norm_title"]):
                matched_cluster = c
                break

        if matched_cluster is None:
            clusters.append(
                {
                    "primary_item": item,
                    "primary_url": canon,
                    "canon_urls": {canon},
                    "all_urls": [item.url],
                    "sources": [item.source_name],
                    "highest_tier": item.source_tier,
                    "norm_title": norm_title,
                    "summaries": [item.summary] if item.summary else [],
                    "github_repo": item.github_repo,
                    "github_stars": item.github_stars,
                    "license_name": item.license_name,
                    "points": item.points or 0,
                    "published_at": item.published_at,
                }
            )
        else:
            matched_cluster["canon_urls"].add(canon)
            if item.url not in matched_cluster["all_urls"]:
                matched_cluster["all_urls"].append(item.url)
            if item.source_name not in matched_cluster["sources"]:
                matched_cluster["sources"].append(item.source_name)
            if TIER_RANK.get(item.source_tier, 9) < TIER_RANK.get(matched_cluster["highest_tier"], 9):
                matched_cluster["highest_tier"] = item.source_tier
                matched_cluster["primary_item"] = item
                matched_cluster["primary_url"] = canon
            if item.summary and item.summary not in matched_cluster["summaries"]:
                matched_cluster["summaries"].append(item.summary)
            if item.github_repo and not matched_cluster["github_repo"]:
                matched_cluster["github_repo"] = item.github_repo
            if item.github_stars is not None:
                matched_cluster["github_stars"] = max(matched_cluster["github_stars"] or 0, item.github_stars)
            if item.license_name and not matched_cluster["license_name"]:
                matched_cluster["license_name"] = item.license_name
            matched_cluster["points"] += item.points or 0
            if item.published_at > matched_cluster["published_at"]:
                matched_cluster["published_at"] = item.published_at

    merged: list[MergedEvent] = []
    for c in clusters:
        primary: RawItem = c["primary_item"]
        merged.append(
            MergedEvent(
                event_id=_make_event_id(c["primary_url"], primary.title),
                title=primary.title,
                primary_url=primary.url,
                all_urls=c["all_urls"],
                sources=c["sources"],
                highest_tier=c["highest_tier"],
                published_at=c["published_at"],
                combined_summary=" || ".join(c["summaries"])[:1500],
                category_hint=primary.category_hint,
                github_repo=c["github_repo"],
                github_stars=c["github_stars"],
                license_name=c["license_name"],
                community_points=c["points"],
                cross_source_count=len(c["sources"]),
            )
        )

    # Sort: L1 first, then cross-source count, then community points/stars
    merged.sort(
        key=lambda e: (
            TIER_RANK.get(e.highest_tier, 9),
            -e.cross_source_count,
            -(e.community_points + (e.github_stars or 0) // 10),
        )
    )
    return merged
