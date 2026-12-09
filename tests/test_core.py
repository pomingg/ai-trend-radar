from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path
from unittest.mock import MagicMock

from ai_trend_radar.config import AppConfig, load_config
from ai_trend_radar.delivery.email_sender import render_report_html
from ai_trend_radar.kb.database import RadarDB
from ai_trend_radar.kb.markdown_store import save_card_markdown, save_report_markdown
from ai_trend_radar.kb.search import hybrid_search
from ai_trend_radar.llm.router import LLMRouter, extract_json
from ai_trend_radar.models import KnowledgeCard, RawItem, ReportDocument
from ai_trend_radar.pipeline.dedup import canonicalize_url, deduplicate_and_merge
from ai_trend_radar.pipeline.triage import compute_weighted_score
from ai_trend_radar.models import MergedEvent, TriageResult


def test_canonicalize_url_strips_utm_and_trailing_slash() -> None:
    url = "https://www.Example.com/blog/ai-agent/?utm_source=hn&ref=front&id=42#top"
    assert canonicalize_url(url) == "https://example.com/blog/ai-agent?id=42"


def test_deduplicate_merges_cross_source_and_boosts_tier() -> None:
    now = datetime.now(timezone.utc)
    items = [
        RawItem(
            source_name="Hacker News",
            source_tier="L3",
            title="RAGFlow v0.20 released for enterprise PDF RAG",
            url="https://github.com/infiniflow/ragflow?utm_source=hn",
            summary="Great discussion on HN",
            published_at=now,
            github_repo="infiniflow/ragflow",
            points=180,
        ),
        RawItem(
            source_name="GitHub Search",
            source_tier="L1",
            title="infiniflow/ragflow: Enterprise RAG engine",
            url="https://github.com/infiniflow/ragflow/",
            summary="Open-source RAG engine",
            published_at=now,
            github_repo="infiniflow/ragflow",
            github_stars=45000,
            license_name="Apache-2.0",
        ),
    ]
    merged = deduplicate_and_merge(items)
    assert len(merged) == 1
    ev = merged[0]
    assert ev.highest_tier == "L1"
    assert ev.cross_source_count == 2
    assert ev.github_stars == 45000
    assert ev.community_points == 180
    assert ev.license_name == "Apache-2.0"


def test_weighted_scoring_with_tier_and_cross_source_bonus() -> None:
    ev = MergedEvent(
        event_id="abc",
        title="Anthropic MCP Release",
        primary_url="https://github.com/modelcontextprotocol/servers",
        highest_tier="L1",
        cross_source_count=3,
    )
    tr = TriageResult(
        event_id="abc",
        enterprise_relevance=5,
        actionability=4,
        impact=4,
        novelty=4,
    )
    score = compute_weighted_score(
        tr,
        ev,
        {"enterprise_relevance": 0.35, "actionability": 0.25, "impact": 0.25, "novelty": 0.15},
    )
    # base = 5*0.35 + 4*0.65 = 4.35; bonus = 0.20 + 0.30 = 0.50 -> 4.85
    assert score == 4.85


def test_extract_json_handles_fences_and_prose() -> None:
    raw = 'Here is the result:\n```json\n[{"event_id": "123", "pm_score": 4.5}]\n```\nDone.'
    parsed = extract_json(raw)
    assert isinstance(parsed, list)
    assert parsed[0]["event_id"] == "123"


def test_llm_router_automatic_failover() -> None:
    cfg = load_config(Path(__file__).resolve().parents[1])
    router = LLMRouter(cfg, sleep_fn=lambda _: None)
    router._gemini_client = MagicMock()
    fast_model = cfg.get_model_name("gemini", "fast")

    def fake_gemini(**kwargs):
        if kwargs["model_name"] == fast_model:
            raise RuntimeError("429 RESOURCE_EXHAUSTED")
        return '{"ok": true}'

    router._call_gemini = MagicMock(side_effect=fake_gemini)

    res = router.generate_json(task="triage", prompt="test")
    assert res == {"ok": True}
    assert router.usage.retries == 3
    assert router.usage.failovers == 1
    assert fast_model in router._exhausted_models


def test_llm_router_429_retry_backoff_recovers() -> None:
    cfg = load_config(Path(__file__).resolve().parents[1])
    slept: list[float] = []
    router = LLMRouter(cfg, sleep_fn=slept.append)
    router._gemini_client = MagicMock()
    router._call_gemini = MagicMock(
        side_effect=[
            RuntimeError("429 RESOURCE_EXHAUSTED. Please retry in 12s"),
            '{"recovered": true}',
        ]
    )

    res = router.generate_json(task="triage", prompt="test")
    assert res == {"recovered": True}
    assert router.usage.retries == 1
    assert router.usage.failovers == 0
    assert not router._exhausted_models
    assert any(d >= 12.0 for d in slept)


def test_kb_upsert_markdown_and_hybrid_search(tmp_path: Path) -> None:
    db = RadarDB(tmp_path / "test.db")
    kb_dir = tmp_path / "kb"
    try:
        card1 = KnowledgeCard(
            card_id="gh-infiniflow-ragflow",
            name="RAGFlow",
            category="enterprise-tool",
            enterprise_pillars=["enterprise-rag"],
            tags=["rag", "pdf", "ocr", "enterprise"],
            pm_score=4.6,
            maturity="production-ready",
            deployment_mode="self-hostable",
            primary_url="https://github.com/infiniflow/ragflow",
            source_urls=["https://github.com/infiniflow/ragflow"],
            github_repo="infiniflow/ragflow",
            github_stars=45000,
            license_name="Apache-2.0",
            tldr_zh="開源企業級深度文件解析與 RAG 引擎，支援複雜中文 PDF 表格。",
            pain_point_zh="傳統 RAG 難以正確解析企業財報與合約中的跨頁表格。",
            enterprise_takeaway_zh="適合需要私有化部署與資料合規的企業知識庫導入。",
            adoption_use_cases_zh=["企業法務合約審查", "財務報表知識庫"],
            risks_and_governance_zh="需規劃 GPU/向量索引資源與權限隔離。",
            first_seen="2026-12-01",
            last_updated="2026-12-01",
            version_notes=["2026-12-01: 收錄 v0.20"],
        )
        db.upsert_card(card1)
        db.upsert_embedding(card1.card_id, [1.0, 0.0, 0.0, 0.0])

        # Upsert second version -> should preserve first_seen and append version_notes
        card1_v2 = card1.model_copy(
            update={
                "first_seen": "2026-12-06",
                "last_updated": "2026-12-06",
                "version_notes": ["2026-12-06: 新增 MCP Server 整合"],
                "tags": ["mcp"],
            }
        )
        merged = db.upsert_card(card1_v2)
        assert merged.first_seen == "2026-12-01"
        assert len(merged.version_notes) == 2
        assert "mcp" in merged.tags and "rag" in merged.tags

        # Save Markdown card
        md_path = save_card_markdown(kb_dir, merged)
        assert md_path.exists()
        assert "RAGFlow" in md_path.read_text(encoding="utf-8")

        # Hybrid search with Chinese query + deployment filter
        fake_router = MagicMock()
        fake_router.embed_text.return_value = [0.98, 0.1, 0.0, 0.0]
        hits = hybrid_search(
            db=db,
            query="企業合約 PDF 表格",
            router=fake_router,
            deployment_mode="self-hostable",
            top_k=5,
        )
        assert len(hits) == 1
        assert hits[0][0].card_id == "gh-infiniflow-ragflow"

        # Render HTML email & save report markdown
        report = ReportDocument(
            report_type="daily",
            report_date="2026-12-06",
            title="企業 AI 市場每日雷達 — 2026-12-06",
            markdown_body="# 企業 AI 市場每日雷達 — 2026-12-06\n\n## 今日亮點\n- **RAGFlow** 更新",
            top_themes=["enterprise-rag"],
            item_count=1,
            card_ids=[merged.card_id],
        )
        rpt_path = save_report_markdown(kb_dir, report)
        assert rpt_path.exists()
        html = render_report_html(report)
        assert "DAILY RADAR" in html and "RAGFlow" in html
    finally:
        db.close()


def test_load_config_handles_empty_github_action_secrets(monkeypatch) -> None:
    monkeypatch.setenv("EMAIL_PROVIDER", "")
    monkeypatch.setenv("SMTP_HOST", "")
    monkeypatch.setenv("SMTP_PORT", "")
    cfg = load_config(Path(__file__).resolve().parents[1])
    assert cfg.email_provider == "smtp"
    assert cfg.smtp_host == "smtp.gmail.com"
    assert cfg.smtp_port == 587
