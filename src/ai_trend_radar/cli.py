from __future__ import annotations

import argparse
import json
import logging
import sys

from ai_trend_radar.config import load_config
from ai_trend_radar.delivery import NotionSyncClient
from ai_trend_radar.kb import RadarDB, answer_requirement_query, hybrid_search
from ai_trend_radar.llm import LLMRouter
from ai_trend_radar.runner import run_daily, run_weekly


def _configure_logging(verbose: bool) -> None:
    level = logging.DEBUG if verbose else logging.INFO
    logging.basicConfig(
        level=level,
        format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        datefmt="%H:%M:%S",
    )


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="ai-trend-radar",
        description="Enterprise AI PM Trend Radar & Searchable Knowledge Base",
    )
    parser.add_argument("-v", "--verbose", action="store_true", help="Enable debug logging")
    sub = parser.add_subparsers(dest="command", required=True)

    # run-daily
    p_daily = sub.add_parser("run-daily", help="Collect AI news, update KB cards, and deliver Daily Radar")
    p_daily.add_argument("--hours", type=int, default=None, help="Lookback window in hours (default from settings.yaml)")
    p_daily.add_argument("--dry-run", action="store_true", help="Only run collectors + dedup without LLM/Email/Notion")
    p_daily.add_argument("--no-email", action="store_true", help="Skip sending email")
    p_daily.add_argument("--no-notion", action="store_true", help="Skip Notion sync")

    # run-weekly
    p_weekly = sub.add_parser("run-weekly", help="Synthesize Weekly Enterprise AI PM Trend Brief from KB")
    p_weekly.add_argument("--days", type=int, default=None, help="Lookback window in days (default: 7)")
    p_weekly.add_argument("--no-email", action="store_true", help="Skip sending email")
    p_weekly.add_argument("--no-notion", action="store_true", help="Skip Notion sync")

    # query (AI advisor over KB)
    p_query = sub.add_parser("query", help="Ask the Knowledge Base advisor using a natural-language enterprise requirement")
    p_query.add_argument("requirement", help="Describe your enterprise AI use-case or need")
    p_query.add_argument("--category", default=None, help="Filter by category (e.g., agent-skill, mcp-tool, model-release)")
    p_query.add_argument("--pillar", default=None, help="Filter by enterprise pillar (e.g., enterprise-rag)")
    p_query.add_argument("--deployment", default=None, help="Filter by deployment mode (e.g., self-hostable, open-weights)")
    p_query.add_argument("--top-k", type=int, default=8, help="Max candidate cards to retrieve")

    # search (fast offline/hybrid lookup without LLM synthesis)
    p_search = sub.add_parser("search", help="Fast hybrid search across Knowledge Base cards (no LLM synthesis)")
    p_search.add_argument("keywords", help="Keywords or requirement phrase")
    p_search.add_argument("--category", default=None)
    p_search.add_argument("--pillar", default=None)
    p_search.add_argument("--deployment", default=None)
    p_search.add_argument("--top-k", type=int, default=8)

    # status
    sub.add_parser("status", help="Show KB statistics and configured LLM/Notion/Email status")

    # notion-check
    sub.add_parser("notion-check", help="Verify Notion API token and target database schemas")

    args = parser.parse_args(argv)
    _configure_logging(args.verbose)
    config = load_config()

    if args.command == "run-daily":
        report = run_daily(
            config,
            lookback_hours=args.hours,
            dry_run=args.dry_run,
            skip_email=args.no_email,
            skip_notion=args.no_notion,
        )
        print(f"\nReport saved: {report.file_path or '(dry-run)'} | Items: {report.item_count}")
        return 0

    if args.command == "run-weekly":
        report = run_weekly(
            config,
            lookback_days=args.days,
            skip_email=args.no_email,
            skip_notion=args.no_notion,
        )
        print(f"\nWeekly report saved: {report.file_path} | Cards analyzed: {report.item_count}")
        return 0

    if args.command == "query":
        db = RadarDB(config.db_path)
        router = LLMRouter(config)
        try:
            answer, cards = answer_requirement_query(
                db=db,
                router=router,
                requirement=args.requirement,
                category=args.category,
                pillar=args.pillar,
                deployment_mode=args.deployment,
                top_k=args.top_k,
            )
            print(answer)
            print(f"\n--- Matched {len(cards)} KB cards | Usage: {router.usage.summary_str()} ---")
            return 0
        finally:
            db.close()

    if args.command == "search":
        db = RadarDB(config.db_path)
        router = LLMRouter(config) if config.gemini_api_key else None
        try:
            hits = hybrid_search(
                db=db,
                query=args.keywords,
                router=router,
                category=args.category,
                pillar=args.pillar,
                deployment_mode=args.deployment,
                top_k=args.top_k,
            )
            if not hits:
                print("No matching cards found.")
                return 0
            for idx, (card, score) in enumerate(hits, start=1):
                print(
                    f"{idx}. [{card.pm_score:.1f} | {card.category} | {card.deployment_mode}] "
                    f"{card.name} ({card.primary_url})\n"
                    f"   TL;DR: {card.tldr_zh}\n"
                    f"   Tags: {', '.join(card.tags)} | Match: {score}"
                )
            return 0
        finally:
            db.close()

    if args.command == "status":
        db = RadarDB(config.db_path)
        try:
            stats = db.get_stats()
            status_obj = {
                "project_root": str(config.root_dir),
                "llm_providers_ready": {
                    "gemini": bool(config.gemini_api_key),
                    "claude": bool(config.anthropic_api_key),
                },
                "email_ready": bool(config.email_to and (config.smtp_password or config.resend_api_key)),
                "notion_ready": bool(config.notion_api_key and (config.notion_cards_db_id or config.notion_reports_db_id)),
                "github_token_set": bool(config.github_token),
                "knowledge_base": stats,
            }
            print(json.dumps(status_obj, ensure_ascii=False, indent=2))
            return 0
        finally:
            db.close()

    if args.command == "notion-check":
        client = NotionSyncClient(config)
        print(json.dumps(client.check_connection(), ensure_ascii=False, indent=2))
        return 0

    return 1


if __name__ == "__main__":
    sys.exit(main())
