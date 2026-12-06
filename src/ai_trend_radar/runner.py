from __future__ import annotations

import logging
from datetime import datetime, timezone
from typing import Optional

from ai_trend_radar.collectors import collect_all
from ai_trend_radar.config import AppConfig
from ai_trend_radar.delivery import NotionSyncClient, send_report_email
from ai_trend_radar.kb import RadarDB, save_card_markdown, save_report_markdown
from ai_trend_radar.kb.database import card_to_embedding_text
from ai_trend_radar.llm import LLMRouter
from ai_trend_radar.models import ReportDocument
from ai_trend_radar.pipeline import (
    canonicalize_url,
    deduplicate_and_merge,
    enrich_events_to_cards,
    synthesize_daily_report,
    synthesize_weekly_report,
    triage_events,
)

logger = logging.getLogger(__name__)


def run_daily(
    config: AppConfig,
    lookback_hours: Optional[int] = None,
    dry_run: bool = False,
    skip_email: bool = False,
    skip_notion: bool = False,
) -> ReportDocument:
    """Execute the full Daily Enterprise AI Radar pipeline."""
    db = RadarDB(config.db_path)
    router = LLMRouter(config)
    today_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    try:
        logger.info("=== Starting Daily Radar (%s) | Providers: %s ===", today_str, router.available_providers)

        # 1. Collect raw signals from L1/L2/L3 sources
        raw_items = collect_all(config, lookback_hours=lookback_hours)
        logger.info("Total raw items collected: %d", len(raw_items))

        # 2. Deduplicate against historical seen URLs & merge cross-platform events
        seen_urls = db.get_seen_urls()
        events = deduplicate_and_merge(raw_items, seen_urls=seen_urls)
        logger.info("Unique new events after dedup: %d", len(events))

        if dry_run:
            logger.info("[DRY RUN] Skipping LLM triage/enrichment/delivery. Top 10 collected events:")
            for idx, ev in enumerate(events[:10], start=1):
                logger.info("  %d. [%s x%d] %s (%s)", idx, ev.highest_tier, ev.cross_source_count, ev.title, ev.primary_url)
            return ReportDocument(
                report_type="daily",
                report_date=today_str,
                title=f"[DRY RUN] 企業 AI 市場每日雷達 — {today_str}",
                markdown_body=f"Collected {len(raw_items)} raw items -> {len(events)} unique events.",
                item_count=len(events),
            )

        # 3. Enterprise AI PM triage & scoring
        scored = triage_events(events, router, config)
        total_llm_calls = router.usage.calls["gemini"] + router.usage.calls["claude"]
        if events and not scored and total_llm_calls == 0:
            raise RuntimeError(
                "All LLM triage calls failed (0 successful LLM calls). "
                "Aborting without marking URLs as seen or sending an empty report."
            )
        min_score = float(config.settings.get("pipeline", {}).get("min_pm_score_for_card", 3.5))
        logger.info("Relevant events after triage: %d", len(scored))

        # 4. Deep enrichment for high-value signals -> Knowledge Cards
        cards = enrich_events_to_cards(scored, router, config)
        enriched_ids = {c.primary_url for c in cards}
        quick_signals = [(e, t) for e, t in scored if e.primary_url not in enriched_ids and t.pm_score >= 2.8]

        # 5. Persist Knowledge Cards (SQLite + Embeddings + Obsidian-ready Markdown)
        persisted_cards = []
        for card in cards:
            saved_card = db.upsert_card(card)
            emb = router.embed_text(card_to_embedding_text(saved_card))
            if emb:
                db.upsert_embedding(saved_card.card_id, emb)
            save_card_markdown(config.kb_dir, saved_card)
            persisted_cards.append(saved_card)

        # Mark all processed URLs as seen so tomorrow's run stays fresh
        urls_to_mark = [(canonicalize_url(u), ev.title) for ev in events for u in ev.all_urls]
        db.mark_urls_seen(urls_to_mark)

        # 6. Synthesize Daily Report & persist Markdown + SQLite
        report = synthesize_daily_report(today_str, persisted_cards, quick_signals, router)
        report_path = save_report_markdown(config.kb_dir, report)
        report.file_path = str(report_path)

        # 7. Sync to Notion (Cards + Report)
        if not skip_notion:
            notion = NotionSyncClient(config)
            if notion.is_enabled:
                min_notion_score = float(config.settings.get("notion", {}).get("min_score_to_sync", min_score))
                for card in persisted_cards:
                    if card.pm_score >= min_notion_score:
                        try:
                            pid = notion.upsert_card(card)
                            if pid:
                                db.set_card_notion_id(card.card_id, pid)
                        except Exception as exc:
                            logger.warning("Notion card sync failed for '%s': %s", card.name, exc)
                try:
                    report.notion_page_id = notion.create_report_page(report)
                except Exception as exc:
                    logger.warning("Notion report sync failed: %s", exc)

        db.save_report(report)

        # 8. Send HTML Email
        if not skip_email:
            try:
                send_report_email(config, report)
            except Exception as exc:
                logger.warning("Email delivery failed: %s", exc)

        logger.info("=== Daily Radar complete | Cards: %d | Usage: %s ===", len(persisted_cards), router.usage.summary_str())
        return report
    finally:
        db.close()


def run_weekly(
    config: AppConfig,
    lookback_days: Optional[int] = None,
    skip_email: bool = False,
    skip_notion: bool = False,
) -> ReportDocument:
    """Generate the Weekly Enterprise AI PM Trend Brief from accumulated Knowledge Cards."""
    db = RadarDB(config.db_path)
    router = LLMRouter(config)
    now = datetime.now(timezone.utc)
    iso_year, iso_week, _ = now.isocalendar()
    week_label = f"{iso_year}-W{iso_week:02d}"
    days = lookback_days or int(config.settings.get("pipeline", {}).get("weekly_lookback_days", 7))

    try:
        logger.info("=== Starting Weekly PM Brief (%s) | Providers: %s ===", week_label, router.available_providers)

        weekly_cards = db.list_cards(since_days=days, min_score=3.3, limit=50)
        prior_cards = db.list_cards(since_days=37, before_days=days, min_score=3.5, limit=30)
        logger.info("Loaded %d weekly cards and %d historical context cards", len(weekly_cards), len(prior_cards))

        report = synthesize_weekly_report(week_label, weekly_cards, prior_cards, router)
        report_path = save_report_markdown(config.kb_dir, report)
        report.file_path = str(report_path)

        if not skip_notion:
            notion = NotionSyncClient(config)
            if notion.is_enabled:
                try:
                    report.notion_page_id = notion.create_report_page(report)
                except Exception as exc:
                    logger.warning("Notion weekly report sync failed: %s", exc)

        db.save_report(report)

        if not skip_email:
            try:
                send_report_email(config, report)
            except Exception as exc:
                logger.warning("Weekly email delivery failed: %s", exc)

        logger.info("=== Weekly Brief complete | Usage: %s ===", router.usage.summary_str())
        return report
    finally:
        db.close()
