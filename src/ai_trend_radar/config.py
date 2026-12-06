from __future__ import annotations

import os
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import yaml
from dotenv import load_dotenv


@dataclass
class AppConfig:
    root_dir: Path
    settings: dict[str, Any]
    sources: dict[str, Any]
    gemini_api_key: str = ""
    anthropic_api_key: str = ""
    github_token: str = ""
    email_provider: str = "smtp"
    email_from: str = ""
    email_to: str = ""
    smtp_host: str = "smtp.gmail.com"
    smtp_port: int = 587
    smtp_user: str = ""
    smtp_password: str = ""
    resend_api_key: str = ""
    notion_api_key: str = ""
    notion_cards_db_id: str = ""
    notion_reports_db_id: str = ""
    model_overrides: dict[str, str] = field(default_factory=dict)

    @property
    def db_path(self) -> Path:
        rel = self.settings.get("storage", {}).get("db_path", "data/radar.db")
        return self.root_dir / rel

    @property
    def kb_dir(self) -> Path:
        rel = self.settings.get("storage", {}).get("kb_dir", "data/kb")
        return self.root_dir / rel

    def get_model_name(self, provider: str, tier: str) -> str:
        """Resolve provider+tier to concrete model ID with .env override support."""
        env_key = f"{provider.upper()}_{tier.upper()}_MODEL"
        if env_key in self.model_overrides and self.model_overrides[env_key]:
            return self.model_overrides[env_key]
        providers_cfg = self.settings.get("llm", {}).get("providers", {})
        prov = providers_cfg.get(provider, {})
        key = f"{tier}_model" if tier != "embedding" else "embedding_model"
        return prov.get(key, "")


def find_project_root(start_dir: Path | None = None) -> Path:
    """Locate project root containing config/settings.yaml."""
    candidates = [
        start_dir or Path.cwd(),
        Path(__file__).resolve().parents[2],
    ]
    for base in candidates:
        cur = base
        for _ in range(5):
            if (cur / "config" / "settings.yaml").exists():
                return cur
            if cur.parent == cur:
                break
            cur = cur.parent
    return Path.cwd()


def load_config(root_dir: Path | None = None) -> AppConfig:
    root = find_project_root(root_dir)
    load_dotenv(root / ".env", override=False)

    settings_path = root / "config" / "settings.yaml"
    sources_path = root / "config" / "sources.yaml"

    with settings_path.open("r", encoding="utf-8") as f:
        settings = yaml.safe_load(f) or {}

    with sources_path.open("r", encoding="utf-8") as f:
        sources = yaml.safe_load(f) or {}

    overrides = {
        k: os.getenv(k, "").strip()
        for k in [
            "GEMINI_FAST_MODEL",
            "GEMINI_PRO_MODEL",
            "GEMINI_EMBEDDING_MODEL",
            "CLAUDE_FAST_MODEL",
            "CLAUDE_PRO_MODEL",
        ]
    }

    return AppConfig(
        root_dir=root,
        settings=settings,
        sources=sources,
        gemini_api_key=os.getenv("GEMINI_API_KEY", "").strip(),
        anthropic_api_key=os.getenv("ANTHROPIC_API_KEY", "").strip(),
        github_token=os.getenv("GITHUB_TOKEN", "").strip(),
        email_provider=os.getenv("EMAIL_PROVIDER", "smtp").strip().lower(),
        email_from=os.getenv("EMAIL_FROM", "").strip(),
        email_to=os.getenv("EMAIL_TO", "").strip(),
        smtp_host=os.getenv("SMTP_HOST", "smtp.gmail.com").strip(),
        smtp_port=int(os.getenv("SMTP_PORT", "587")),
        smtp_user=os.getenv("SMTP_USER", "").strip(),
        smtp_password=os.getenv("SMTP_PASSWORD", "").strip(),
        resend_api_key=os.getenv("RESEND_API_KEY", "").strip(),
        notion_api_key=os.getenv("NOTION_API_KEY", "").strip(),
        notion_cards_db_id=os.getenv("NOTION_CARDS_DB_ID", "").strip(),
        notion_reports_db_id=os.getenv("NOTION_REPORTS_DB_ID", "").strip(),
        model_overrides=overrides,
    )
