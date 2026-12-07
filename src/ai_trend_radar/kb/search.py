from __future__ import annotations

import json
from typing import Optional

import numpy as np

from ai_trend_radar.kb.database import RadarDB
from ai_trend_radar.llm.router import LLMRouter
from ai_trend_radar.models import KnowledgeCard

ADVISOR_SYSTEM_PROMPT = """你是使用者的專屬「企業 AI 導入知識庫顧問」。
使用者會描述一個企業應用需求，系統已從他過去累積的 AI 趨勢知識庫中撈出最相關的候選卡片（模型、開源工具、Agent Skills、MCP Servers、框架）。

請根據提供的候選卡片（繁體中文）回答：
1. **推薦候選方案（Top 3~5）**：依匹配度排序，逐一列出名稱（附連結）、分類、部署模式/授權、為何適合這個需求。
2. **橫向比較建議**：針對「私有化/資安、導入難度、TCO 成本、生態成熟度」簡短比較這些候選方案。
3. **建議下一步 POC 路線**：給 AI PM 具體可執行的驗證步驟。

若知識庫中現有卡片無法完全滿足需求，請誠實指出缺口，切勿捏造知識庫裡沒有的工具。"""


def hybrid_search(
    db: RadarDB,
    query: str,
    router: Optional[LLMRouter] = None,
    category: Optional[str] = None,
    pillar: Optional[str] = None,
    deployment_mode: Optional[str] = None,
    min_score: float = 0.0,
    top_k: int = 8,
) -> list[tuple[KnowledgeCard, float]]:
    """Combine Vector Cosine Similarity + SQLite FTS5/LIKE via Reciprocal Rank Fusion (RRF)."""
    # 1. Metadata filter pool
    filtered_cards = db.list_cards(
        category=category,
        pillar=pillar,
        deployment_mode=deployment_mode,
        min_score=min_score,
        limit=500,
    )
    allowed_map = {c.card_id: c for c in filtered_cards}
    if not allowed_map:
        return []

    rrf_scores: dict[str, float] = {}
    k_const = 60.0

    # 2. Lexical search (FTS5 + CJK substring LIKE)
    lexical_hits = db.fts_search(query, limit=30)
    lex_rank = 0
    for cid, _ in lexical_hits:
        if cid in allowed_map:
            lex_rank += 1
            rrf_scores[cid] = rrf_scores.get(cid, 0.0) + 1.0 / (k_const + lex_rank)

    # 3. Vector semantic search (if embeddings available)
    if router is not None:
        all_embs = db.get_all_embeddings()
        if all_embs:
            q_vec = router.embed_text(query)
            if q_vec:
                q_arr = np.asarray(q_vec, dtype=np.float32)
                q_norm = np.linalg.norm(q_arr)
                if q_norm > 0:
                    q_arr = q_arr / q_norm
                    sims: list[tuple[str, float]] = []
                    for cid, c_vec in all_embs:
                        if cid in allowed_map and c_vec.shape == q_arr.shape:
                            sims.append((cid, float(np.dot(q_arr, c_vec))))
                    sims.sort(key=lambda x: x[1], reverse=True)
                    for vec_rank, (cid, _) in enumerate(sims[:30], start=1):
                        rrf_scores[cid] = rrf_scores.get(cid, 0.0) + 1.2 / (k_const + vec_rank)

    # Fallback: if query matched nothing lexically and no embeddings exist, return top PM-scored cards
    if not rrf_scores:
        return [(c, round(c.pm_score / 100.0, 4)) for c in filtered_cards[:top_k]]

    ranked_ids = sorted(rrf_scores.items(), key=lambda x: x[1], reverse=True)[:top_k]
    return [(allowed_map[cid], round(score, 5)) for cid, score in ranked_ids]


def answer_requirement_query(
    db: RadarDB,
    router: LLMRouter,
    requirement: str,
    category: Optional[str] = None,
    pillar: Optional[str] = None,
    deployment_mode: Optional[str] = None,
    top_k: int = 8,
) -> tuple[str, list[KnowledgeCard]]:
    """Retrieve matching cards and synthesize an Enterprise AI PM recommendation."""
    hits = hybrid_search(
        db=db,
        query=requirement,
        router=router,
        category=category,
        pillar=pillar,
        deployment_mode=deployment_mode,
        top_k=top_k,
    )
    cards = [c for c, _ in hits]
    if not cards:
        return "目前知識庫中沒有符合條件的卡片，請先執行 `run-daily` 累積情報或放寬篩選條件。", []

    payload = [
        {
            "card_id": c.card_id,
            "name": c.name,
            "category": c.category,
            "pillars": c.enterprise_pillars,
            "tags": c.tags,
            "pm_score": c.pm_score,
            "maturity": c.maturity,
            "deployment_mode": c.deployment_mode,
            "license": c.license_name,
            "url": c.primary_url,
            "tldr": c.tldr_zh,
            "pain_point": c.pain_point_zh,
            "pros_and_cons": c.pros_and_cons_zh,
            "scenario_shift": c.scenario_shift_zh,
            "takeaway": c.enterprise_takeaway_zh,
            "use_cases": c.adoption_use_cases_zh,
            "risks": c.risks_and_governance_zh,
        }
        for c in cards
    ]
    prompt = (
        f"### 使用者的企業 AI 應用需求\n{requirement}\n\n"
        f"### 從個人知識庫檢索出的候選卡片（共 {len(payload)} 張）\n"
        + json.dumps(payload, ensure_ascii=False, indent=2)
    )
    answer = router.generate_text(
        task="query_rag",
        prompt=prompt,
        system_prompt=ADVISOR_SYSTEM_PROMPT,
        temperature=0.25,
        max_tokens=8192,
    )
    return answer, cards
