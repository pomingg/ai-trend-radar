from __future__ import annotations

import json
import sqlite3
from datetime import datetime, timedelta, timezone
from pathlib import Path
from typing import Optional

import numpy as np

from ai_trend_radar.models import KnowledgeCard, ReportDocument


def card_to_embedding_text(card: KnowledgeCard) -> str:
    """Build dense semantic representation emphasizing pain points and enterprise use-cases."""
    parts = [
        f"Name: {card.name}",
        f"Category: {card.category}",
        f"Pillars: {', '.join(card.enterprise_pillars)}",
        f"Tags: {', '.join(card.tags)}",
        f"Deployment: {card.deployment_mode} | Maturity: {card.maturity} | License: {card.license_name or 'unknown'}",
        f"TLDR: {card.tldr_zh}",
        f"Pain Point: {card.pain_point_zh}",
        f"Pros & Cons / Benchmarks: {card.pros_and_cons_zh}",
        f"Scenario Shift (Before -> After): {card.scenario_shift_zh}",
        f"Enterprise Takeaway: {card.enterprise_takeaway_zh}",
        f"Use Cases: {'; '.join(card.adoption_use_cases_zh)}",
        f"Risks: {card.risks_and_governance_zh}",
    ]
    return "\n".join(parts)


class RadarDB:
    """SQLite-backed storage with FTS5 full-text search and float32 vector embeddings."""

    def __init__(self, db_path: Path) -> None:
        self.db_path = db_path
        self.db_path.parent.mkdir(parents=True, exist_ok=True)
        self.conn = sqlite3.connect(str(self.db_path))
        self.conn.row_factory = sqlite3.Row
        self._init_schema()

    def close(self) -> None:
        self.conn.close()

    def _init_schema(self) -> None:
        cur = self.conn.cursor()
        cur.executescript(
            """
            CREATE TABLE IF NOT EXISTS seen_urls (
                canonical_url TEXT PRIMARY KEY,
                first_seen_at TEXT NOT NULL,
                title TEXT DEFAULT ''
            );

            CREATE TABLE IF NOT EXISTS cards (
                card_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                category TEXT NOT NULL,
                enterprise_pillars TEXT NOT NULL,
                tags TEXT NOT NULL,
                pm_score REAL NOT NULL,
                maturity TEXT NOT NULL,
                deployment_mode TEXT NOT NULL,
                primary_url TEXT NOT NULL,
                source_urls TEXT NOT NULL,
                github_repo TEXT,
                github_stars INTEGER,
                license_name TEXT,
                tldr_zh TEXT NOT NULL,
                pain_point_zh TEXT NOT NULL,
                pros_and_cons_zh TEXT NOT NULL DEFAULT '',
                scenario_shift_zh TEXT NOT NULL DEFAULT '',
                enterprise_takeaway_zh TEXT NOT NULL,
                adoption_use_cases_zh TEXT NOT NULL,
                risks_and_governance_zh TEXT NOT NULL,
                first_seen TEXT NOT NULL,
                last_updated TEXT NOT NULL,
                version_notes TEXT NOT NULL,
                notion_page_id TEXT
            );

            CREATE VIRTUAL TABLE IF NOT EXISTS cards_fts USING fts5(
                card_id UNINDEXED,
                name,
                tags,
                pillars,
                tldr_zh,
                pain_point_zh,
                enterprise_takeaway_zh,
                use_cases,
                risks
            );

            CREATE TABLE IF NOT EXISTS card_embeddings (
                card_id TEXT PRIMARY KEY,
                dim INTEGER NOT NULL,
                vector BLOB NOT NULL,
                updated_at TEXT NOT NULL,
                FOREIGN KEY (card_id) REFERENCES cards(card_id) ON DELETE CASCADE
            );

            CREATE TABLE IF NOT EXISTS reports (
                report_key TEXT PRIMARY KEY,
                report_type TEXT NOT NULL,
                report_date TEXT NOT NULL,
                title TEXT NOT NULL,
                markdown_body TEXT NOT NULL,
                top_themes TEXT NOT NULL,
                item_count INTEGER NOT NULL,
                card_ids TEXT NOT NULL,
                file_path TEXT,
                notion_page_id TEXT,
                created_at TEXT NOT NULL
            );
            """
        )
        # Safe additive migration for existing SQLite databases
        existing_cols = {r["name"] for r in cur.execute("PRAGMA table_info(cards)").fetchall()}
        for col_name in ("pros_and_cons_zh", "scenario_shift_zh"):
            if col_name not in existing_cols:
                cur.execute(f"ALTER TABLE cards ADD COLUMN {col_name} TEXT NOT NULL DEFAULT ''")
        self.conn.commit()

    # --- Seen URLs ---
    def get_seen_urls(self) -> set[str]:
        rows = self.conn.execute("SELECT canonical_url FROM seen_urls").fetchall()
        return {r["canonical_url"] for r in rows}

    def mark_urls_seen(self, urls_with_titles: list[tuple[str, str]]) -> None:
        now = datetime.now(timezone.utc).isoformat()
        self.conn.executemany(
            "INSERT OR IGNORE INTO seen_urls (canonical_url, first_seen_at, title) VALUES (?, ?, ?)",
            [(u, now, t[:200]) for u, t in urls_with_titles if u],
        )
        self.conn.commit()

    # --- Knowledge Cards ---
    def get_card(self, card_id: str) -> Optional[KnowledgeCard]:
        row = self.conn.execute("SELECT * FROM cards WHERE card_id = ?", (card_id,)).fetchone()
        return self._row_to_card(row) if row else None

    def upsert_card(self, card: KnowledgeCard) -> KnowledgeCard:
        """Insert new card or merge update into existing card (preserving history & Notion ID)."""
        existing = self.get_card(card.card_id)
        if existing:
            merged_sources = list(dict.fromkeys(existing.source_urls + card.source_urls))
            merged_tags = sorted(set(existing.tags + card.tags))[:10]
            merged_pillars = sorted(set(existing.enterprise_pillars + card.enterprise_pillars))
            merged_notes = list(dict.fromkeys(existing.version_notes + card.version_notes))
            merged_cases = list(dict.fromkeys(card.adoption_use_cases_zh + existing.adoption_use_cases_zh))[:5]
            card = card.model_copy(
                update={
                    "first_seen": existing.first_seen or card.first_seen,
                    "source_urls": merged_sources,
                    "tags": merged_tags,
                    "enterprise_pillars": merged_pillars,
                    "version_notes": merged_notes,
                    "adoption_use_cases_zh": merged_cases,
                    "pm_score": max(existing.pm_score, card.pm_score),
                    "github_stars": max(existing.github_stars or 0, card.github_stars or 0) or None,
                    "license_name": card.license_name or existing.license_name,
                    "notion_page_id": card.notion_page_id or existing.notion_page_id,
                }
            )

        self.conn.execute(
            """
            INSERT INTO cards (
                card_id, name, category, enterprise_pillars, tags, pm_score, maturity,
                deployment_mode, primary_url, source_urls, github_repo, github_stars,
                license_name, tldr_zh, pain_point_zh, pros_and_cons_zh, scenario_shift_zh,
                enterprise_takeaway_zh, adoption_use_cases_zh, risks_and_governance_zh,
                first_seen, last_updated, version_notes, notion_page_id
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(card_id) DO UPDATE SET
                name=excluded.name,
                category=excluded.category,
                enterprise_pillars=excluded.enterprise_pillars,
                tags=excluded.tags,
                pm_score=excluded.pm_score,
                maturity=excluded.maturity,
                deployment_mode=excluded.deployment_mode,
                primary_url=excluded.primary_url,
                source_urls=excluded.source_urls,
                github_repo=excluded.github_repo,
                github_stars=excluded.github_stars,
                license_name=excluded.license_name,
                tldr_zh=excluded.tldr_zh,
                pain_point_zh=excluded.pain_point_zh,
                pros_and_cons_zh=CASE WHEN excluded.pros_and_cons_zh != '' THEN excluded.pros_and_cons_zh ELSE cards.pros_and_cons_zh END,
                scenario_shift_zh=CASE WHEN excluded.scenario_shift_zh != '' THEN excluded.scenario_shift_zh ELSE cards.scenario_shift_zh END,
                enterprise_takeaway_zh=excluded.enterprise_takeaway_zh,
                adoption_use_cases_zh=excluded.adoption_use_cases_zh,
                risks_and_governance_zh=excluded.risks_and_governance_zh,
                last_updated=excluded.last_updated,
                version_notes=excluded.version_notes,
                notion_page_id=COALESCE(excluded.notion_page_id, cards.notion_page_id)
            """,
            (
                card.card_id,
                card.name,
                card.category,
                json.dumps(card.enterprise_pillars, ensure_ascii=False),
                json.dumps(card.tags, ensure_ascii=False),
                card.pm_score,
                card.maturity,
                card.deployment_mode,
                card.primary_url,
                json.dumps(card.source_urls, ensure_ascii=False),
                card.github_repo,
                card.github_stars,
                card.license_name,
                card.tldr_zh,
                card.pain_point_zh,
                card.pros_and_cons_zh,
                card.scenario_shift_zh,
                card.enterprise_takeaway_zh,
                json.dumps(card.adoption_use_cases_zh, ensure_ascii=False),
                card.risks_and_governance_zh,
                card.first_seen,
                card.last_updated,
                json.dumps(card.version_notes, ensure_ascii=False),
                card.notion_page_id,
            ),
        )

        # Refresh FTS index row (pack pros/cons & scenario shift into searchable fields)
        self.conn.execute("DELETE FROM cards_fts WHERE card_id = ?", (card.card_id,))
        self.conn.execute(
            """
            INSERT INTO cards_fts (
                card_id, name, tags, pillars, tldr_zh, pain_point_zh,
                enterprise_takeaway_zh, use_cases, risks
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                card.card_id,
                card.name,
                " ".join(card.tags),
                " ".join(card.enterprise_pillars),
                card.tldr_zh,
                f"{card.pain_point_zh} {card.pros_and_cons_zh}".strip(),
                f"{card.enterprise_takeaway_zh} {card.scenario_shift_zh}".strip(),
                " ".join(card.adoption_use_cases_zh),
                card.risks_and_governance_zh,
            ),
        )
        self.conn.commit()
        return card

    def set_card_notion_id(self, card_id: str, notion_page_id: str) -> None:
        self.conn.execute(
            "UPDATE cards SET notion_page_id = ? WHERE card_id = ?",
            (notion_page_id, card_id),
        )
        self.conn.commit()

    def upsert_embedding(self, card_id: str, vector: list[float]) -> None:
        arr = np.asarray(vector, dtype=np.float32)
        norm = np.linalg.norm(arr)
        if norm > 0:
            arr = arr / norm
        now = datetime.now(timezone.utc).isoformat()
        self.conn.execute(
            """
            INSERT INTO card_embeddings (card_id, dim, vector, updated_at)
            VALUES (?, ?, ?, ?)
            ON CONFLICT(card_id) DO UPDATE SET
                dim=excluded.dim, vector=excluded.vector, updated_at=excluded.updated_at
            """,
            (card_id, int(arr.shape[0]), arr.tobytes(), now),
        )
        self.conn.commit()

    def get_all_embeddings(self) -> list[tuple[str, np.ndarray]]:
        rows = self.conn.execute("SELECT card_id, dim, vector FROM card_embeddings").fetchall()
        result: list[tuple[str, np.ndarray]] = []
        for r in rows:
            arr = np.frombuffer(r["vector"], dtype=np.float32)
            if arr.shape[0] == r["dim"]:
                result.append((r["card_id"], arr))
        return result

    def list_cards(
        self,
        since_days: Optional[int] = None,
        before_days: Optional[int] = None,
        category: Optional[str] = None,
        pillar: Optional[str] = None,
        deployment_mode: Optional[str] = None,
        min_score: float = 0.0,
        limit: int = 100,
    ) -> list[KnowledgeCard]:
        clauses = ["pm_score >= ?"]
        params: list = [min_score]

        if since_days is not None:
            cutoff = (datetime.now(timezone.utc) - timedelta(days=since_days)).strftime("%Y-%m-%d")
            clauses.append("last_updated >= ?")
            params.append(cutoff)
        if before_days is not None:
            cutoff = (datetime.now(timezone.utc) - timedelta(days=before_days)).strftime("%Y-%m-%d")
            clauses.append("last_updated < ?")
            params.append(cutoff)
        if category:
            clauses.append("category = ?")
            params.append(category)
        if deployment_mode:
            clauses.append("deployment_mode = ?")
            params.append(deployment_mode)
        if pillar:
            clauses.append("enterprise_pillars LIKE ?")
            params.append(f'%"{pillar}"%')

        sql = f"SELECT * FROM cards WHERE {' AND '.join(clauses)} ORDER BY pm_score DESC, last_updated DESC LIMIT ?"
        params.append(limit)
        rows = self.conn.execute(sql, params).fetchall()
        return [self._row_to_card(r) for r in rows]

    def fts_search(self, query: str, limit: int = 20) -> list[tuple[str, float]]:
        """Return (card_id, rank_score) from SQLite FTS5 + CJK substring fallback."""
        tokens = [t.strip() for t in query.replace('"', " ").split() if len(t.strip()) >= 2]
        if not tokens:
            return []

        ranked: dict[str, float] = {}

        # 1. FTS5 MATCH (great for English / tokenized terms)
        fts_query = " OR ".join(f'"{t}"' for t in tokens[:8])
        try:
            rows = self.conn.execute(
                "SELECT card_id, bm25(cards_fts) AS score FROM cards_fts WHERE cards_fts MATCH ? ORDER BY score LIMIT ?",
                (fts_query, limit),
            ).fetchall()
            for rank_idx, r in enumerate(rows):
                ranked[r["card_id"]] = ranked.get(r["card_id"], 0.0) + 1.0 / (rank_idx + 1)
        except sqlite3.OperationalError:
            pass

        # 2. Substring LIKE match (ensures Chinese phrases without spaces always match!)
        like_clauses = []
        like_params: list[str] = []
        for t in tokens[:6]:
            like_clauses.append(
                "(name LIKE ? OR tags LIKE ? OR tldr_zh LIKE ? OR pain_point_zh LIKE ? OR pros_and_cons_zh LIKE ? OR scenario_shift_zh LIKE ? OR enterprise_takeaway_zh LIKE ? OR adoption_use_cases_zh LIKE ?)"
            )
            pat = f"%{t}%"
            like_params.extend([pat] * 8)

        if like_clauses:
            sql = f"SELECT card_id, pm_score FROM cards WHERE {' OR '.join(like_clauses)} ORDER BY pm_score DESC LIMIT ?"
            like_params.append(str(limit))
            rows = self.conn.execute(sql, like_params).fetchall()
            for rank_idx, r in enumerate(rows):
                ranked[r["card_id"]] = ranked.get(r["card_id"], 0.0) + 0.8 / (rank_idx + 1)

        return sorted(ranked.items(), key=lambda x: x[1], reverse=True)[:limit]

    # --- Reports ---
    def save_report(self, report: ReportDocument) -> None:
        key = f"{report.report_type}:{report.report_date}"
        now = datetime.now(timezone.utc).isoformat()
        self.conn.execute(
            """
            INSERT INTO reports (
                report_key, report_type, report_date, title, markdown_body,
                top_themes, item_count, card_ids, file_path, notion_page_id, created_at
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(report_key) DO UPDATE SET
                title=excluded.title,
                markdown_body=excluded.markdown_body,
                top_themes=excluded.top_themes,
                item_count=excluded.item_count,
                card_ids=excluded.card_ids,
                file_path=excluded.file_path,
                notion_page_id=COALESCE(excluded.notion_page_id, reports.notion_page_id)
            """,
            (
                key,
                report.report_type,
                report.report_date,
                report.title,
                report.markdown_body,
                json.dumps(report.top_themes, ensure_ascii=False),
                report.item_count,
                json.dumps(report.card_ids, ensure_ascii=False),
                report.file_path,
                report.notion_page_id,
                now,
            ),
        )
        self.conn.commit()

    def get_stats(self) -> dict[str, int]:
        return {
            "seen_urls": self.conn.execute("SELECT COUNT(*) FROM seen_urls").fetchone()[0],
            "cards": self.conn.execute("SELECT COUNT(*) FROM cards").fetchone()[0],
            "embeddings": self.conn.execute("SELECT COUNT(*) FROM card_embeddings").fetchone()[0],
            "reports": self.conn.execute("SELECT COUNT(*) FROM reports").fetchone()[0],
        }

    @staticmethod
    def _row_to_card(row: sqlite3.Row) -> KnowledgeCard:
        return KnowledgeCard(
            card_id=row["card_id"],
            name=row["name"],
            category=row["category"],
            enterprise_pillars=json.loads(row["enterprise_pillars"]),
            tags=json.loads(row["tags"]),
            pm_score=float(row["pm_score"]),
            maturity=row["maturity"],
            deployment_mode=row["deployment_mode"],
            primary_url=row["primary_url"],
            source_urls=json.loads(row["source_urls"]),
            github_repo=row["github_repo"],
            github_stars=row["github_stars"],
            license_name=row["license_name"],
            tldr_zh=row["tldr_zh"],
            pain_point_zh=row["pain_point_zh"],
            pros_and_cons_zh=row["pros_and_cons_zh"] if "pros_and_cons_zh" in row.keys() else "",
            scenario_shift_zh=row["scenario_shift_zh"] if "scenario_shift_zh" in row.keys() else "",
            enterprise_takeaway_zh=row["enterprise_takeaway_zh"],
            adoption_use_cases_zh=json.loads(row["adoption_use_cases_zh"]),
            risks_and_governance_zh=row["risks_and_governance_zh"],
            first_seen=row["first_seen"],
            last_updated=row["last_updated"],
            version_notes=json.loads(row["version_notes"]),
            notion_page_id=row["notion_page_id"],
        )
