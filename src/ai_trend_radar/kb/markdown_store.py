from __future__ import annotations

from pathlib import Path

import yaml

from ai_trend_radar.models import KnowledgeCard, ReportDocument


def save_card_markdown(kb_dir: Path, card: KnowledgeCard) -> Path:
    """Persist a KnowledgeCard as a human-readable, Obsidian-ready Markdown file."""
    target_dir = kb_dir / "cards" / card.category
    target_dir.mkdir(parents=True, exist_ok=True)
    file_path = target_dir / f"{card.card_id}.md"

    frontmatter = {
        "card_id": card.card_id,
        "name": card.name,
        "category": card.category,
        "enterprise_pillars": card.enterprise_pillars,
        "tags": card.tags,
        "pm_score": card.pm_score,
        "maturity": card.maturity,
        "deployment_mode": card.deployment_mode,
        "license": card.license_name or "unknown",
        "github_repo": card.github_repo or "",
        "github_stars": card.github_stars or 0,
        "primary_url": card.primary_url,
        "first_seen": card.first_seen,
        "last_updated": card.last_updated,
    }
    yaml_block = yaml.safe_dump(frontmatter, allow_unicode=True, sort_keys=False).strip()

    use_cases_md = (
        "\n".join(f"- {uc}" for uc in card.adoption_use_cases_zh)
        if card.adoption_use_cases_zh
        else "- （待補充）"
    )
    history_md = (
        "\n".join(f"- {note}" for note in card.version_notes)
        if card.version_notes
        else f"- {card.last_updated}: 初次收錄"
    )
    sources_md = "\n".join(f"- {u}" for u in card.source_urls)

    content = f"""---
{yaml_block}
---

# {card.name}

> **TL;DR**：{card.tldr_zh}

- **主連結**：[{card.primary_url}]({card.primary_url})
- **PM 評分**：`{card.pm_score} / 5.0` | **成熟度**：`{card.maturity}` | **部署模式**：`{card.deployment_mode}` | **授權**：`{card.license_name or "未註明"}`

## 解決的企業痛點
{card.pain_point_zh or "（無）"}

## 技術優劣勢與評測對比
{card.pros_and_cons_zh or "（無）"}

## 應用場景的變化（Before → After）
{card.scenario_shift_zh or "（無）"}

## 企業 AI PM 視角（So What?）
{card.enterprise_takeaway_zh or "（無）"}

## 建議應用場景
{use_cases_md}

## 導入風險與治理提醒
{card.risks_and_governance_zh or "（無特別風險註記）"}

## 版本與追蹤歷史
{history_md}

## 參考來源
{sources_md}
"""
    file_path.write_text(content, encoding="utf-8")
    return file_path


def save_report_markdown(kb_dir: Path, report: ReportDocument) -> Path:
    """Save a Daily or Weekly report under data/kb/{daily|weekly}/."""
    subdir = "daily" if report.report_type == "daily" else "weekly"
    target_dir = kb_dir / subdir
    target_dir.mkdir(parents=True, exist_ok=True)
    file_path = target_dir / f"{report.report_date}.md"
    file_path.write_text(report.markdown_body + "\n", encoding="utf-8")
    return file_path
