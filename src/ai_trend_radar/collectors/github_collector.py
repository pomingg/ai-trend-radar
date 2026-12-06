from __future__ import annotations

import logging
from datetime import datetime, timezone
from typing import Any

import httpx

from ai_trend_radar.models import RawItem

logger = logging.getLogger(__name__)

GITHUB_API = "https://api.github.com"


def _gh_headers(token: str) -> dict[str, str]:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "AITrendRadar/0.1",
        "X-GitHub-Api-Version": "2022-11-28",
    }
    if token:
        headers["Authorization"] = f"Bearer {token}"
    return headers


def _parse_iso(ts: str | None) -> datetime:
    if not ts:
        return datetime.now(timezone.utc)
    try:
        return datetime.fromisoformat(ts.replace("Z", "+00:00"))
    except ValueError:
        return datetime.now(timezone.utc)


def collect_github_releases(
    repos: list[dict[str, Any]],
    since: datetime,
    github_token: str = "",
    timeout: int = 20,
) -> list[RawItem]:
    items: list[RawItem] = []
    if not repos:
        return items

    with httpx.Client(timeout=timeout, headers=_gh_headers(github_token)) as client:
        for cfg in repos:
            repo = cfg.get("repo", "").strip()
            tier = cfg.get("tier", "L1")
            cat_hint = cfg.get("category_hint", "framework")
            if not repo:
                continue
            try:
                resp = client.get(f"{GITHUB_API}/repos/{repo}/releases", params={"per_page": 3})
                if resp.status_code == 404:
                    continue
                resp.raise_for_status()
                releases = resp.json()
                for rel in releases:
                    if rel.get("draft"):
                        continue
                    pub_dt = _parse_iso(rel.get("published_at") or rel.get("created_at"))
                    if pub_dt < since:
                        continue
                    tag = rel.get("tag_name") or ""
                    rel_name = rel.get("name") or tag
                    title = f"{repo} Release {rel_name}" if repo.split("/")[-1].lower() not in rel_name.lower() else f"{repo}: {rel_name}"
                    body = (rel.get("body") or "").strip()[:1200]
                    items.append(
                        RawItem(
                            source_name=f"GitHub Release ({repo})",
                            source_tier=tier,
                            title=title,
                            url=rel.get("html_url") or f"https://github.com/{repo}/releases",
                            summary=body,
                            published_at=pub_dt,
                            category_hint=cat_hint,
                            github_repo=repo,
                            extra={"tag_name": tag, "prerelease": bool(rel.get("prerelease"))},
                        )
                    )
            except Exception as exc:
                logger.warning("GitHub release fetch failed for %s: %s", repo, exc)

    return items


def collect_github_searches(
    searches: list[dict[str, Any]],
    since: datetime,
    github_token: str = "",
    timeout: int = 20,
) -> list[RawItem]:
    items: list[RawItem] = []
    if not searches:
        return items

    pushed_cutoff = since.strftime("%Y-%m-%d")

    with httpx.Client(timeout=timeout, headers=_gh_headers(github_token)) as client:
        for cfg in searches:
            name = cfg.get("name", "GitHub Search")
            base_query = cfg.get("query", "").strip()
            tier = cfg.get("tier", "L2")
            cat_hint = cfg.get("category_hint", "tool")
            per_page = int(cfg.get("per_page", 10))
            sort = cfg.get("sort", "updated")
            if not base_query:
                continue

            full_query = f"{base_query} pushed:>={pushed_cutoff}"
            try:
                resp = client.get(
                    f"{GITHUB_API}/search/repositories",
                    params={"q": full_query, "sort": sort, "order": "desc", "per_page": per_page},
                )
                resp.raise_for_status()
                data = resp.json()
                for repo_obj in data.get("items", []):
                    full_name = repo_obj.get("full_name", "")
                    html_url = repo_obj.get("html_url", "")
                    desc = (repo_obj.get("description") or "").strip()
                    topics = repo_obj.get("topics") or []
                    stars = repo_obj.get("stargazers_count")
                    lic = (repo_obj.get("license") or {}).get("spdx_id")
                    pushed_at = _parse_iso(repo_obj.get("pushed_at") or repo_obj.get("updated_at"))
                    if not full_name or not html_url:
                        continue
                    summary_parts = [desc] if desc else []
                    if topics:
                        summary_parts.append(f"Topics: {', '.join(topics[:8])}")
                    if stars is not None:
                        summary_parts.append(f"Stars: {stars}")
                    if lic:
                        summary_parts.append(f"License: {lic}")

                    items.append(
                        RawItem(
                            source_name=f"GitHub Search ({name})",
                            source_tier=tier,
                            title=f"{full_name}: {desc[:110]}" if desc else full_name,
                            url=html_url,
                            summary=" | ".join(summary_parts),
                            published_at=pushed_at,
                            category_hint=cat_hint,
                            github_repo=full_name,
                            github_stars=stars,
                            license_name=lic,
                            extra={"topics": topics, "language": repo_obj.get("language")},
                        )
                    )
            except Exception as exc:
                logger.warning("GitHub search '%s' failed: %s", name, exc)

    return items
