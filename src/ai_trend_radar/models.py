from __future__ import annotations

from datetime import datetime, timezone
from enum import Enum
from typing import Any, Optional

from pydantic import BaseModel, Field


class Category(str, Enum):
    MODEL_RELEASE = "model-release"
    AGENT_SKILL = "agent-skill"
    MCP_TOOL = "mcp-tool"
    FRAMEWORK = "framework"
    ENTERPRISE_TOOL = "enterprise-tool"
    INFERENCE = "inference"
    GOVERNANCE_EVAL = "governance-eval"
    ENTERPRISE_CASE = "enterprise-case"
    PAPER = "paper"
    TOOL = "tool"


class EnterprisePillar(str, Enum):
    AGENTIC_WORKFLOWS = "agentic-workflows"
    MODELS_AND_TCO = "models-and-tco"
    ENTERPRISE_RAG = "enterprise-rag"
    GOVERNANCE_SECURITY_EVAL = "governance-security-eval"
    ENTERPRISE_INTEGRATION = "enterprise-integration"
    AI_ENGINEERING = "ai-engineering"


class Maturity(str, Enum):
    PRODUCTION_READY = "production-ready"
    POC_READY = "poc-ready"
    RESEARCH_ONLY = "research-only"


class DeploymentMode(str, Enum):
    CLOUD_API = "cloud-api"
    OPEN_WEIGHTS = "open-weights"
    SELF_HOSTABLE = "self-hostable"
    HYBRID = "hybrid"
    UNKNOWN = "unknown"


class RawItem(BaseModel):
    """A single raw item collected from an L1/L2/L3 source."""

    source_name: str
    source_tier: str = "L2"  # L1, L2, L3
    title: str
    url: str
    canonical_url: str = ""
    summary: str = ""
    published_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    category_hint: str = "tool"
    author: str = ""
    github_repo: Optional[str] = None
    github_stars: Optional[int] = None
    license_name: Optional[str] = None
    points: Optional[int] = None  # e.g., HN score, HF upvotes
    extra: dict[str, Any] = Field(default_factory=dict)


class MergedEvent(BaseModel):
    """Deduplicated event possibly corroborated across multiple sources."""

    event_id: str
    title: str
    primary_url: str
    all_urls: list[str] = Field(default_factory=list)
    sources: list[str] = Field(default_factory=list)
    highest_tier: str = "L2"
    published_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    combined_summary: str = ""
    category_hint: str = "tool"
    github_repo: Optional[str] = None
    github_stars: Optional[int] = None
    license_name: Optional[str] = None
    community_points: int = 0
    cross_source_count: int = 1


class TriageResult(BaseModel):
    """PM scoring & taxonomy classification for a single event."""

    event_id: str
    is_relevant: bool = True
    enterprise_relevance: int = Field(ge=1, le=5, default=3)
    actionability: int = Field(ge=1, le=5, default=3)
    impact: int = Field(ge=1, le=5, default=3)
    novelty: int = Field(ge=1, le=5, default=3)
    pm_score: float = 3.0
    category: str = Category.TOOL.value
    enterprise_pillars: list[str] = Field(default_factory=list)
    tags: list[str] = Field(default_factory=list)
    one_liner_zh: str = ""
    reason_zh: str = ""


class KnowledgeCard(BaseModel):
    """Structured reusable Enterprise AI PM knowledge card."""

    card_id: str  # Stable slug (e.g., "github-infiniflow-ragflow" or "openai-gpt-5-2")
    name: str
    category: str = Category.TOOL.value
    enterprise_pillars: list[str] = Field(default_factory=list)
    tags: list[str] = Field(default_factory=list)
    pm_score: float = 3.5
    maturity: str = Maturity.POC_READY.value
    deployment_mode: str = DeploymentMode.UNKNOWN.value
    primary_url: str
    source_urls: list[str] = Field(default_factory=list)
    github_repo: Optional[str] = None
    github_stars: Optional[int] = None
    license_name: Optional[str] = None
    tldr_zh: str = ""
    pain_point_zh: str = ""
    pros_and_cons_zh: str = ""
    scenario_shift_zh: str = ""
    enterprise_takeaway_zh: str = ""
    adoption_use_cases_zh: list[str] = Field(default_factory=list)
    risks_and_governance_zh: str = ""
    first_seen: str = ""  # YYYY-MM-DD
    last_updated: str = ""  # YYYY-MM-DD
    version_notes: list[str] = Field(default_factory=list)
    notion_page_id: Optional[str] = None


class ReportDocument(BaseModel):
    """Generated Daily or Weekly PM report."""

    report_type: str  # "daily" or "weekly"
    report_date: str  # YYYY-MM-DD or YYYY-Www
    title: str
    markdown_body: str
    top_themes: list[str] = Field(default_factory=list)
    item_count: int = 0
    card_ids: list[str] = Field(default_factory=list)
    file_path: Optional[str] = None
    notion_page_id: Optional[str] = None
