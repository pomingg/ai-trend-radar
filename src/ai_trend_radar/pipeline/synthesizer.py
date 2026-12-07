from __future__ import annotations

import json
import logging

from ai_trend_radar.llm.router import LLMRouter
from ai_trend_radar.models import KnowledgeCard, MergedEvent, ReportDocument, TriageResult

logger = logging.getLogger(__name__)

DAILY_SYSTEM_PROMPT = """你是一位服務於企業 AI 轉型團隊的首席 AI PM 情報分析師。
請將今日精選的 AI 市場動態，寫成一份 **3～5 分鐘可讀完、高訊噪比、繁體中文** 的《企業 AI 市場每日雷達》Markdown 報告。

報告結構要求：
1. **今日核心訊號（Executive Summary）**：用 3 點精煉歸納今日對「企業導入 AI」最關鍵的變化。
2. **重點必讀（Top Must-Know）**：挑出最高分的 3~5 個項目，逐項呈現：
   - 標題（附超連結 `[名稱](URL)`）+ 評分與標籤
   - **發生什麼事（TL;DR）**
   - **技術優劣勢與實測對比**：明確點出「強項／亮點（含關鍵 Benchmark 或成本優勢）」與「短板／限制（跟既有主流方案相比的取捨）」
   - **應用場景的變化（Before → After）**：這項技術解鎖了什麼過去太貴、太慢或做不到的企業應用場景？
   - **建議動作**：例如「列入 POC 候選 / 持續觀察 / 檢視現有 API 成本」
3. **今日新收錄工具、Agent Skills 與開源動態**：條列 GitHub / MCP / Skills / 開源模型工具，註明用途、授權條款與部署模式。
4. **一句話快訊（Quick Signals）**：其餘值得知道但不必深讀的動態（每條 1 行附連結）。

撰寫風格：專業、俐落、具體、不浮誇、不講空話，直接切入企業 AI 落地與產品決策重點。"""

WEEKLY_SYSTEM_PROMPT = """你是一位服務於企業 AI 轉型團隊的首席 AI PM 策略顧問。
請根據本週累積的企業 AI 知識卡片，以及過去 30 天的歷史脈絡，撰寫一份 **15 分鐘深度消化、繁體中文** 的《企業 AI 導入每週趨勢簡報（Weekly PM Brief）》Markdown 報告。

核心原則：**絕對不要寫成日報流水帳！** 必須進行「跨天主題聚類（Trend Clustering）」與「策略歸納」。

報告結構要求：
1. **本週 3 大核心趨勢主題（Trend Clusters）**：
   - 把本週多個看似分散的發布/專案串連起來，指出背後共同的產業方向（例如「企業 Agent 進入 Skills 標準化」或「開源推理模型壓低私有化 TCO」），每個主題附上對應證據與連結。
2. **大廠模型、評測對比與開源格局變動**：
   - 整理本週值得企業重新評估選型的模型版更或新技術，明確對照其「技術優劣勢、關鍵實測表現、TCO 成本」以及「對企業應用場景帶來的實質變化（Before → After）」。
3. **本週 PM 動手清單（Actionable Picks — Top 2~3）**：
   - 挑出最值得 PM 或工程師花 30 分鐘試玩的 2~3 個 Skill / MCP / 開源工具，說明「為何值得試、適用什麼企業場景、需要注意什麼資安或授權風險」。
4. **與過去 30 天知識庫的脈絡對照**：
   - 指出哪些趨勢正在持續升溫、哪些主題出現重要進展。
5. **本週入庫卡片總覽表（Markdown Table）**：名稱（含連結）、分類、部署模式、PM 分數、一句話定位。"""


def synthesize_daily_report(
    report_date: str,
    cards: list[KnowledgeCard],
    quick_signals: list[tuple[MergedEvent, TriageResult]],
    router: LLMRouter,
) -> ReportDocument:
    """Generate the Daily Radar Markdown report."""
    title = f"企業 AI 市場每日雷達 — {report_date}"
    if not cards and not quick_signals:
        body = f"# {title}\n\n今日沒有達到企業 AI PM 門檻的新動態（系統正常運作中）。\n"
        return ReportDocument(
            report_type="daily",
            report_date=report_date,
            title=title,
            markdown_body=body,
            top_themes=[],
            item_count=0,
            card_ids=[],
        )

    cards_payload = [
        {
            "name": c.name,
            "url": c.primary_url,
            "category": c.category,
            "pillars": c.enterprise_pillars,
            "tags": c.tags,
            "pm_score": c.pm_score,
            "maturity": c.maturity,
            "deployment_mode": c.deployment_mode,
            "license": c.license_name,
            "github_stars": c.github_stars,
            "tldr": c.tldr_zh,
            "pain_point": c.pain_point_zh,
            "pros_and_cons": c.pros_and_cons_zh,
            "scenario_shift": c.scenario_shift_zh,
            "enterprise_takeaway": c.enterprise_takeaway_zh,
            "use_cases": c.adoption_use_cases_zh,
            "risks": c.risks_and_governance_zh,
        }
        for c in cards
    ]
    quick_payload = [
        {
            "title": e.title,
            "url": e.primary_url,
            "pm_score": t.pm_score,
            "category": t.category,
            "one_liner": t.one_liner_zh,
        }
        for e, t in quick_signals[:12]
    ]

    prompt = (
        f"日期：{report_date}\n\n"
        f"### 今日高分深度知識卡片（共 {len(cards_payload)} 筆）\n"
        + json.dumps(cards_payload, ensure_ascii=False, indent=2)
        + f"\n\n### 其餘值得留意的快訊（共 {len(quick_payload)} 筆）\n"
        + json.dumps(quick_payload, ensure_ascii=False, indent=2)
        + "\n\n請直接輸出完整的 Markdown 報告內容（第一行請以 `# 企業 AI 市場每日雷達 — "
        + report_date
        + "` 開頭）。"
    )

    md_body = router.generate_text(
        task="daily_synthesis",
        prompt=prompt,
        system_prompt=DAILY_SYSTEM_PROMPT,
        temperature=0.3,
        max_tokens=16384,
    )

    themes = sorted({p for c in cards for p in c.enterprise_pillars})[:5]
    return ReportDocument(
        report_type="daily",
        report_date=report_date,
        title=title,
        markdown_body=md_body.strip(),
        top_themes=themes,
        item_count=len(cards) + len(quick_signals),
        card_ids=[c.card_id for c in cards],
    )


def synthesize_weekly_report(
    week_label: str,
    weekly_cards: list[KnowledgeCard],
    prior_cards: list[KnowledgeCard],
    router: LLMRouter,
) -> ReportDocument:
    """Generate the Weekly Enterprise AI PM Trend Brief."""
    title = f"企業 AI 導入每週趨勢簡報 — {week_label}"
    if not weekly_cards:
        body = f"# {title}\n\n本週知識庫尚未累積足夠的高分卡片，待日報持續運行後自動生成趨勢分析。\n"
        return ReportDocument(
            report_type="weekly",
            report_date=week_label,
            title=title,
            markdown_body=body,
            top_themes=[],
            item_count=0,
            card_ids=[],
        )

    this_week_payload = [
        {
            "name": c.name,
            "url": c.primary_url,
            "category": c.category,
            "pillars": c.enterprise_pillars,
            "tags": c.tags,
            "pm_score": c.pm_score,
            "maturity": c.maturity,
            "deployment_mode": c.deployment_mode,
            "license": c.license_name,
            "tldr": c.tldr_zh,
            "pros_and_cons": c.pros_and_cons_zh,
            "scenario_shift": c.scenario_shift_zh,
            "enterprise_takeaway": c.enterprise_takeaway_zh,
            "use_cases": c.adoption_use_cases_zh,
            "risks": c.risks_and_governance_zh,
            "last_updated": c.last_updated,
        }
        for c in weekly_cards
    ]
    prior_payload = [
        {
            "name": c.name,
            "category": c.category,
            "pillars": c.enterprise_pillars,
            "tags": c.tags,
            "pm_score": c.pm_score,
            "tldr": c.tldr_zh,
            "last_updated": c.last_updated,
        }
        for c in prior_cards[:30]
    ]

    prompt = (
        f"週期：{week_label}\n\n"
        f"### 本週累積的高分企業 AI 知識卡片（共 {len(this_week_payload)} 張）\n"
        + json.dumps(this_week_payload, ensure_ascii=False, indent=2)
        + f"\n\n### 過去 30 天歷史背景脈絡（供對照趨勢演變，共 {len(prior_payload)} 張）\n"
        + json.dumps(prior_payload, ensure_ascii=False, indent=2)
        + f"\n\n請直接輸出完整的 Markdown 週報（第一行請以 `# {title}` 開頭）。"
    )

    md_body = router.generate_text(
        task="weekly_synthesis",
        prompt=prompt,
        system_prompt=WEEKLY_SYSTEM_PROMPT,
        temperature=0.35,
        max_tokens=16384,
    )

    themes = sorted({p for c in weekly_cards for p in c.enterprise_pillars})[:6]
    return ReportDocument(
        report_type="weekly",
        report_date=week_label,
        title=title,
        markdown_body=md_body.strip(),
        top_themes=themes,
        item_count=len(weekly_cards),
        card_ids=[c.card_id for c in weekly_cards],
    )
