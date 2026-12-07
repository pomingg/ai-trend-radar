from __future__ import annotations

import base64
import json
import logging
import re
from datetime import datetime, timezone

import httpx
from bs4 import BeautifulSoup

from ai_trend_radar.config import AppConfig
from ai_trend_radar.llm.router import LLMRouter
from ai_trend_radar.models import KnowledgeCard, MergedEvent, TriageResult

logger = logging.getLogger(__name__)

ENRICH_SYSTEM_PROMPT = """你是一位專精於「企業導入 AI（跨產業）」的資深 AI PM 與架構顧問。
請根據提供的專案/發布原始資料（含 README 或正文摘錄），產出一張結構化、可供未來數月「依企業應用需求反查」的知識卡片（繁體中文）。

請嚴格輸出 JSON 物件，欄位如下：
{
  "name": "乾淨精準的產品/模型/工具名稱（不含冗長副標）",
  "maturity": "production-ready | poc-ready | research-only",
  "deployment_mode": "cloud-api | open-weights | self-hostable | hybrid | unknown",
  "tldr_zh": "2 句內精準定義這是什麼、核心版本/功能突破點（繁體中文）",
  "pain_point_zh": "它解決了企業導入 AI 時的什麼具體痛點？（繁體中文）",
  "pros_and_cons_zh": "技術優劣勢與實測對比（繁體中文）：條列『優勢（含關鍵 Benchmark 數據、速度/成本或架構亮點）』與『劣勢/限制（例如硬體門檻、不擅長任務、與同級主流方案如 GPT/Claude/Gemini/既有開源框架的取捨）』",
  "scenario_shift_zh": "應用場景的變化（Before → After，繁體中文）：具體說明過去企業在這個領域卡在什麼瓶頸（太貴/太慢/不準/難整合），這項技術讓什麼新的產品流程或企業應用變得可行？",
  "enterprise_takeaway_zh": "對 AI PM 的啟發（So What?）：對產品選型、TCO 成本、架構或團隊工作流的實質決策建議（繁體中文）",
  "adoption_use_cases_zh": ["具體企業應用場景 1", "具體企業應用場景 2", "具體企業應用場景 3"],
  "risks_and_governance_zh": "導入風險、資安/隱私/授權條款或技術門檻提醒（繁體中文）",
  "version_note_zh": "本次更新/發布的一句話紀錄（用於卡片版本歷史）",
  "tags": ["補充或精煉 4-6 個英文小寫檢索關鍵字"]
}
"""


def make_stable_card_id(event: MergedEvent, suggested_name: str = "") -> str:
    """Generate a stable slug so future releases of the same tool update the same card."""
    if event.github_repo:
        slug = re.sub(r"[^a-z0-9]+", "-", event.github_repo.lower()).strip("-")
        return f"gh-{slug}"[:80]
    base = suggested_name or event.title
    slug = re.sub(r"[^a-z0-9]+", "-", base.lower()).strip("-")
    if not slug or len(slug) < 3:
        slug = f"item-{event.event_id}"
    return slug[:80]


def _fetch_github_readme(repo: str, github_token: str, timeout: int = 15) -> str:
    headers = {
        "Accept": "application/vnd.github+json",
        "User-Agent": "AITrendRadar/0.1",
    }
    if github_token:
        headers["Authorization"] = f"Bearer {github_token}"
    try:
        with httpx.Client(timeout=timeout, headers=headers) as client:
            resp = client.get(f"https://api.github.com/repos/{repo}/readme")
            if resp.status_code != 200:
                return ""
            data = resp.json()
            content = data.get("content", "")
            if content and data.get("encoding") == "base64":
                decoded = base64.b64decode(content).decode("utf-8", errors="ignore")
                return decoded[:5000]
    except Exception as exc:
        logger.debug("README fetch skipped for %s: %s", repo, exc)
    return ""


def _fetch_webpage_text(url: str, timeout: int = 15) -> str:
    try:
        with httpx.Client(
            timeout=timeout,
            follow_redirects=True,
            headers={"User-Agent": "AITrendRadar/0.1"},
        ) as client:
            resp = client.get(url)
            if resp.status_code != 200 or "text/html" not in resp.headers.get("content-type", ""):
                return ""
            soup = BeautifulSoup(resp.text, "html.parser")
            for tag in soup(["script", "style", "nav", "footer", "header"]):
                tag.decompose()
            text = re.sub(r"\s+", " ", soup.get_text(" ", strip=True))
            return text[:4000]
    except Exception as exc:
        logger.debug("Webpage fetch skipped for %s: %s", url, exc)
    return ""


def enrich_events_to_cards(
    scored_events: list[tuple[MergedEvent, TriageResult]],
    router: LLMRouter,
    config: AppConfig,
) -> list[KnowledgeCard]:
    """Deeply analyze top high-scoring events and turn them into Knowledge Cards."""
    pipe_cfg = config.settings.get("pipeline", {})
    min_score = float(pipe_cfg.get("min_pm_score_for_card", 3.5))
    max_enrich = int(pipe_cfg.get("max_enrich_per_daily_run", 12))
    timeout = int(pipe_cfg.get("fetch_timeout_seconds", 20))
    today_str = datetime.now(timezone.utc).strftime("%Y-%m-%d")

    candidates = [(e, t) for e, t in scored_events if t.pm_score >= min_score][:max_enrich]
    cards: list[KnowledgeCard] = []

    for event, triage in candidates:
        extra_context = ""
        if event.github_repo:
            extra_context = _fetch_github_readme(event.github_repo, config.github_token, timeout)
        if not extra_context:
            extra_context = _fetch_webpage_text(event.primary_url, timeout)

        prompt_data = {
            "title": event.title,
            "primary_url": event.primary_url,
            "sources": event.sources,
            "category": triage.category,
            "enterprise_pillars": triage.enterprise_pillars,
            "pm_score": triage.pm_score,
            "github_repo": event.github_repo,
            "github_stars": event.github_stars,
            "license": event.license_name,
            "summary": event.combined_summary,
            "initial_one_liner": triage.one_liner_zh,
            "fetched_context": extra_context[:4500],
        }
        prompt = "請依據以下資料產出結構化的企業 AI PM 知識卡片 JSON：\n\n" + json.dumps(
            prompt_data, ensure_ascii=False, indent=2
        )

        try:
            enriched = router.generate_json(
                task="enrichment",
                prompt=prompt,
                system_prompt=ENRICH_SYSTEM_PROMPT,
                temperature=0.15,
                max_tokens=4096,
            )
            name = str(enriched.get("name") or event.title).strip()
            card_id = make_stable_card_id(event, name)
            merged_tags = sorted(
                set(triage.tags + [str(t).lower().strip() for t in (enriched.get("tags") or [])])
            )[:8]
            version_note = str(enriched.get("version_note_zh") or triage.one_liner_zh).strip()

            card = KnowledgeCard(
                card_id=card_id,
                name=name,
                category=triage.category,
                enterprise_pillars=triage.enterprise_pillars,
                tags=merged_tags,
                pm_score=triage.pm_score,
                maturity=str(enriched.get("maturity") or "poc-ready"),
                deployment_mode=str(enriched.get("deployment_mode") or "unknown"),
                primary_url=event.primary_url,
                source_urls=event.all_urls,
                github_repo=event.github_repo,
                github_stars=event.github_stars,
                license_name=event.license_name,
                tldr_zh=str(enriched.get("tldr_zh") or triage.one_liner_zh),
                pain_point_zh=str(enriched.get("pain_point_zh") or ""),
                pros_and_cons_zh=str(enriched.get("pros_and_cons_zh") or ""),
                scenario_shift_zh=str(enriched.get("scenario_shift_zh") or ""),
                enterprise_takeaway_zh=str(enriched.get("enterprise_takeaway_zh") or triage.reason_zh),
                adoption_use_cases_zh=[str(x) for x in (enriched.get("adoption_use_cases_zh") or [])][:4],
                risks_and_governance_zh=str(enriched.get("risks_and_governance_zh") or ""),
                first_seen=today_str,
                last_updated=today_str,
                version_notes=[f"{today_str}: {version_note}"],
            )
            cards.append(card)
        except Exception as exc:
            logger.warning("Enrichment failed for '%s': %s", event.title, exc)
            # Graceful fallback card using triage data so high-value signals aren't lost
            card_id = make_stable_card_id(event, event.title)
            cards.append(
                KnowledgeCard(
                    card_id=card_id,
                    name=event.title[:100],
                    category=triage.category,
                    enterprise_pillars=triage.enterprise_pillars,
                    tags=triage.tags,
                    pm_score=triage.pm_score,
                    primary_url=event.primary_url,
                    source_urls=event.all_urls,
                    github_repo=event.github_repo,
                    github_stars=event.github_stars,
                    license_name=event.license_name,
                    tldr_zh=triage.one_liner_zh,
                    enterprise_takeaway_zh=triage.reason_zh,
                    first_seen=today_str,
                    last_updated=today_str,
                    version_notes=[f"{today_str}: {triage.one_liner_zh}"],
                )
            )

    return cards
