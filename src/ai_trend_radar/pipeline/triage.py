from __future__ import annotations

import json
import logging

from ai_trend_radar.config import AppConfig
from ai_trend_radar.llm.router import LLMRouter
from ai_trend_radar.models import MergedEvent, TriageResult

logger = logging.getLogger(__name__)

TRIAGE_SYSTEM_PROMPT = """你是一位專精於「企業導入 AI（跨產業）」的資深 AI Product Manager 與技術架構師。
你的任務是從大量 AI 市場資訊中進行高訊噪比過濾與打分，協助 AI PM 掌握真正會影響企業 AI 導入決策的變化。

請針對每一筆輸入事件評估以下四項指標（1 到 5 的整數）：
1. enterprise_relevance (1-5)：對「企業導入 AI」的價值有多高？（例如模型版更與成本/TCO、私有化部署、Agent Skills/MCP 工具、企業 RAG/文件解析、資安合規/Guardrails/Eval、系統整合、真實落地案例給高分；純消費娛樂/迷因/無落地價值的炒作給 1-2 分）
2. actionability (1-5)：企業團隊或 PM 現在就能試用、裝 Skill、導入框架或用於技術選型的可行性。
3. impact (1-5)：是否實質推動模型能力邊界、降本增效、架構標準或產品互動範式。
4. novelty (1-5)：實質技術/功能突破程度（重複舊聞或微幅修 bug 給 1-2 分）。

分類與標籤規範：
- category 必須是以下之一：
  "model-release", "agent-skill", "mcp-tool", "framework", "enterprise-tool", "inference", "governance-eval", "enterprise-case", "paper", "tool"
- enterprise_pillars（可複選 1~2 個）：
  "agentic-workflows", "models-and-tco", "enterprise-rag", "governance-security-eval", "enterprise-integration", "ai-engineering"
- tags：3~5 個簡短英文小寫關鍵字（如 "mcp", "pdf-parsing", "claude-skill", "vllm", "eval", "rag"）
- one_liner_zh：繁體中文一句話精華摘要（40 字內）
- reason_zh：繁體中文簡短說明為何對企業 AI PM 重要（50 字內）

請嚴格輸出 JSON 陣列，格式如下：
[
  {
    "event_id": "...",
    "is_relevant": true,
    "enterprise_relevance": 4,
    "actionability": 5,
    "impact": 4,
    "novelty": 4,
    "category": "mcp-tool",
    "enterprise_pillars": ["agentic-workflows", "enterprise-integration"],
    "tags": ["mcp", "database", "agent"],
    "one_liner_zh": "...",
    "reason_zh": "..."
  }
]
"""


def compute_weighted_score(
    res: TriageResult,
    event: MergedEvent,
    weights: dict[str, float],
) -> float:
    base = (
        res.enterprise_relevance * weights.get("enterprise_relevance", 0.35)
        + res.actionability * weights.get("actionability", 0.25)
        + res.impact * weights.get("impact", 0.25)
        + res.novelty * weights.get("novelty", 0.15)
    )
    # Mild signal boosts for L1 official sources and multi-source corroboration
    bonus = 0.0
    if event.highest_tier == "L1":
        bonus += 0.20
    if event.cross_source_count >= 2:
        bonus += min(0.30, 0.15 * (event.cross_source_count - 1))
    return round(min(5.0, base + bonus), 2)


def triage_events(
    events: list[MergedEvent],
    router: LLMRouter,
    config: AppConfig,
) -> list[tuple[MergedEvent, TriageResult]]:
    """Score and classify merged events in token-efficient batches."""
    if not events:
        return []

    batch_size = int(config.settings.get("pipeline", {}).get("triage_batch_size", 12))
    weights = config.settings.get("scoring_weights", {})
    event_map = {e.event_id: e for e in events}
    scored: list[tuple[MergedEvent, TriageResult]] = []

    for i in range(0, len(events), batch_size):
        batch = events[i : i + batch_size]
        payload = [
            {
                "event_id": e.event_id,
                "title": e.title,
                "tier": e.highest_tier,
                "sources": e.sources,
                "cross_source_count": e.cross_source_count,
                "category_hint": e.category_hint,
                "github_repo": e.github_repo,
                "github_stars": e.github_stars,
                "license": e.license_name,
                "points": e.community_points,
                "summary": e.combined_summary[:500],
            }
            for e in batch
        ]
        prompt = (
            "請評估以下這批 AI 市場事件，針對每一筆輸出對應的 JSON 評分物件（保持 event_id 完全一致）：\n\n"
            + json.dumps(payload, ensure_ascii=False, indent=2)
        )
        try:
            raw_list = router.generate_json(
                task="triage",
                prompt=prompt,
                system_prompt=TRIAGE_SYSTEM_PROMPT,
                temperature=0.1,
                max_tokens=8192,
            )
            if isinstance(raw_list, dict):
                raw_list = raw_list.get("items") or raw_list.get("results") or []

            seen_in_batch: set[str] = set()
            for obj in raw_list:
                eid = str(obj.get("event_id", ""))
                if eid not in event_map or eid in seen_in_batch:
                    continue
                seen_in_batch.add(eid)
                ev = event_map[eid]
                tr = TriageResult(
                    event_id=eid,
                    is_relevant=bool(obj.get("is_relevant", True)),
                    enterprise_relevance=max(1, min(5, int(obj.get("enterprise_relevance", 3)))),
                    actionability=max(1, min(5, int(obj.get("actionability", 3)))),
                    impact=max(1, min(5, int(obj.get("impact", 3)))),
                    novelty=max(1, min(5, int(obj.get("novelty", 3)))),
                    category=str(obj.get("category") or ev.category_hint),
                    enterprise_pillars=list(obj.get("enterprise_pillars") or []),
                    tags=[str(t).lower().strip() for t in (obj.get("tags") or [])][:6],
                    one_liner_zh=str(obj.get("one_liner_zh") or ev.title),
                    reason_zh=str(obj.get("reason_zh") or ""),
                )
                tr.pm_score = compute_weighted_score(tr, ev, weights)
                if tr.is_relevant:
                    scored.append((ev, tr))
        except Exception as exc:
            logger.warning("Triage batch %d failed: %s", i // batch_size + 1, exc)

    scored.sort(key=lambda pair: pair[1].pm_score, reverse=True)
    return scored
