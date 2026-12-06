from __future__ import annotations

import logging
from typing import Any, Optional

import httpx

from ai_trend_radar.config import AppConfig
from ai_trend_radar.models import KnowledgeCard, ReportDocument

logger = logging.getLogger(__name__)

NOTION_API_BASE = "https://api.notion.com/v1"
NOTION_VERSION = "2022-06-28"


def _rt(text: str) -> list[dict[str, Any]]:
    """Build Notion rich_text array safely chunked under 1900 chars."""
    if not text:
        return []
    chunks = [text[i : i + 1900] for i in range(0, min(len(text), 9500), 1900)]
    return [{"type": "text", "text": {"content": c}} for c in chunks]


def _heading(level: int, text: str) -> dict[str, Any]:
    key = f"heading_{level}"
    return {"object": "block", "type": key, key: {"rich_text": _rt(text)}}


def _paragraph(text: str) -> dict[str, Any]:
    return {"object": "block", "type": "paragraph", "paragraph": {"rich_text": _rt(text)}}


def _bullet(text: str) -> dict[str, Any]:
    return {
        "object": "block",
        "type": "bulleted_list_item",
        "bulleted_list_item": {"rich_text": _rt(text)},
    }


def _callout(text: str, emoji: str = "💡") -> dict[str, Any]:
    return {
        "object": "block",
        "type": "callout",
        "callout": {"rich_text": _rt(text), "icon": {"type": "emoji", "emoji": emoji}},
    }


def _markdown_to_blocks(md_text: str, max_blocks: int = 95) -> list[dict[str, Any]]:
    """Lightweight Markdown-to-Notion blocks converter (stays under Notion 100-block limit)."""
    blocks: list[dict[str, Any]] = []
    for raw_line in md_text.splitlines():
        if len(blocks) >= max_blocks:
            break
        line = raw_line.strip()
        if not line or line == "---":
            continue
        if line.startswith("### "):
            blocks.append(_heading(3, line[4:]))
        elif line.startswith("## "):
            blocks.append(_heading(2, line[3:]))
        elif line.startswith("# "):
            blocks.append(_heading(1, line[2:]))
        elif line.startswith("> "):
            blocks.append(_callout(line[2:]))
        elif line.startswith("- ") or line.startswith("* "):
            blocks.append(_bullet(line[2:]))
        else:
            blocks.append(_paragraph(line))
    return blocks


class NotionSyncClient:
    """Idempotent Notion REST API client for Knowledge Cards DB and Reports DB."""

    def __init__(self, config: AppConfig) -> None:
        self.config = config
        self.api_key = config.notion_api_key
        self.cards_db_id = config.notion_cards_db_id
        self.reports_db_id = config.notion_reports_db_id

    @property
    def is_enabled(self) -> bool:
        return bool(
            self.config.settings.get("notion", {}).get("enabled", True)
            and self.api_key
            and (self.cards_db_id or self.reports_db_id)
        )

    def _headers(self) -> dict[str, str]:
        return {
            "Authorization": f"Bearer {self.api_key}",
            "Notion-Version": NOTION_VERSION,
            "Content-Type": "application/json",
        }

    def check_connection(self) -> dict[str, Any]:
        """Verify API key and inspect accessible databases."""
        result: dict[str, Any] = {"ok": False, "cards_db": None, "reports_db": None}
        if not self.api_key:
            result["error"] = "NOTION_API_KEY is not set"
            return result

        with httpx.Client(timeout=20, headers=self._headers()) as client:
            for key, db_id in [("cards_db", self.cards_db_id), ("reports_db", self.reports_db_id)]:
                if not db_id:
                    result[key] = "not configured"
                    continue
                resp = client.get(f"{NOTION_API_BASE}/databases/{db_id}")
                if resp.status_code == 200:
                    data = resp.json()
                    title_parts = data.get("title") or []
                    db_title = "".join(p.get("plain_text", "") for p in title_parts)
                    props = list((data.get("properties") or {}).keys())
                    result[key] = {"title": db_title, "properties": props}
                else:
                    result[key] = f"error {resp.status_code}: {resp.text[:200]}"
        result["ok"] = any(isinstance(result[k], dict) for k in ("cards_db", "reports_db"))
        return result

    def _find_card_page_id(self, client: httpx.Client, card_id: str) -> Optional[str]:
        if not self.cards_db_id:
            return None
        try:
            resp = client.post(
                f"{NOTION_API_BASE}/databases/{self.cards_db_id}/query",
                json={
                    "filter": {"property": "Card ID", "rich_text": {"equals": card_id}},
                    "page_size": 1,
                },
            )
            if resp.status_code == 200:
                results = resp.json().get("results") or []
                if results:
                    return results[0]["id"]
        except Exception as exc:
            logger.debug("Notion card query lookup failed: %s", exc)
        return None

    def upsert_card(self, card: KnowledgeCard) -> Optional[str]:
        """Create or update a KnowledgeCard page in Notion Cards DB."""
        if not self.api_key or not self.cards_db_id:
            return None

        properties: dict[str, Any] = {
            "Name": {"title": _rt(card.name[:180])},
            "Card ID": {"rich_text": _rt(card.card_id)},
            "Category": {"select": {"name": card.category}},
            "Enterprise Pillars": {"multi_select": [{"name": p[:80]} for p in card.enterprise_pillars[:5]]},
            "Tags": {"multi_select": [{"name": t.replace(",", "")[:80]} for t in card.tags[:8]]},
            "PM Score": {"number": card.pm_score},
            "Maturity": {"select": {"name": card.maturity}},
            "Deployment": {"select": {"name": card.deployment_mode}},
            "URL": {"url": card.primary_url},
            "License": {"rich_text": _rt(card.license_name or "unknown")},
            "First Seen": {"date": {"start": card.first_seen}} if card.first_seen else None,
            "Last Updated": {"date": {"start": card.last_updated}} if card.last_updated else None,
        }
        # Strip None values
        properties = {k: v for k, v in properties.items() if v is not None}

        children: list[dict[str, Any]] = [
            _callout(f"TL;DR：{card.tldr_zh}", "🎯"),
            _heading(2, "解決的企業痛點"),
            _paragraph(card.pain_point_zh or "（無）"),
            _heading(2, "技術優劣勢與評測對比"),
            _paragraph(card.pros_and_cons_zh or "（無）"),
            _heading(2, "應用場景的變化（Before → After）"),
            _paragraph(card.scenario_shift_zh or "（無）"),
            _heading(2, "企業 AI PM 視角（So What?）"),
            _paragraph(card.enterprise_takeaway_zh or "（無）"),
            _heading(2, "建議應用場景"),
            *[_bullet(u) for u in (card.adoption_use_cases_zh or ["（待補充）"])],
            _heading(2, "導入風險與治理提醒"),
            _paragraph(card.risks_and_governance_zh or "（無特別風險註記）"),
            _heading(2, "版本與追蹤歷史"),
            *[_bullet(n) for n in card.version_notes[-10:]],
        ]

        with httpx.Client(timeout=25, headers=self._headers()) as client:
            page_id = card.notion_page_id or self._find_card_page_id(client, card.card_id)
            if page_id:
                resp = client.patch(
                    f"{NOTION_API_BASE}/pages/{page_id}",
                    json={"properties": properties},
                )
                resp.raise_for_status()
                # Append latest version note to existing page
                if card.version_notes:
                    client.patch(
                        f"{NOTION_API_BASE}/blocks/{page_id}/children",
                        json={"children": [_bullet(f"[更新] {card.version_notes[-1]}")]},
                    )
                logger.info("Updated Notion card page: %s (%s)", card.name, page_id)
                return page_id

            create_properties = dict(properties)
            create_properties["Status"] = {"select": {"name": "New"}}
            resp = client.post(
                f"{NOTION_API_BASE}/pages",
                json={
                    "parent": {"database_id": self.cards_db_id},
                    "properties": create_properties,
                    "children": children,
                },
            )
            resp.raise_for_status()
            new_id = resp.json()["id"]
            logger.info("Created Notion card page: %s (%s)", card.name, new_id)
            return new_id

    def create_report_page(self, report: ReportDocument) -> Optional[str]:
        """Publish a Daily or Weekly report into Notion Reports DB."""
        if not self.api_key or not self.reports_db_id:
            return None

        date_val = report.report_date if len(report.report_date) == 10 else None
        properties: dict[str, Any] = {
            "Title": {"title": _rt(report.title)},
            "Report Type": {"select": {"name": "Daily" if report.report_type == "daily" else "Weekly"}},
            "Item Count": {"number": report.item_count},
            "Top Themes": {"multi_select": [{"name": t[:80]} for t in report.top_themes[:6]]},
        }
        if date_val:
            properties["Date"] = {"date": {"start": date_val}}

        blocks = _markdown_to_blocks(report.markdown_body)
        with httpx.Client(timeout=30, headers=self._headers()) as client:
            resp = client.post(
                f"{NOTION_API_BASE}/pages",
                json={
                    "parent": {"database_id": self.reports_db_id},
                    "properties": properties,
                    "children": blocks,
                },
            )
            resp.raise_for_status()
            page_id = resp.json()["id"]
            logger.info("Published Notion report page: %s (%s)", report.title, page_id)
            return page_id
