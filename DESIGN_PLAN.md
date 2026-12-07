# AI Trend Radar — 企業 AI 導入市場趨勢追蹤與知識庫系統（定案規格）

> **專案目標**：打造一套專為 **企業 AI 導入（跨產業）AI PM** 設計的自動化市場情報與知識庫 Agent。  
> 每週三、每週六透過 GitHub Actions 自動排程廣蒐全球 AI 生態動態（大廠模型版更、獨立評測、開源框架、GitHub Agent Skills / MCP 工具、企業落地案例），採 **Gemini Fast / Pro 分流與自動備援** 進行高訊噪比過濾與 PM 解讀，輸出 **HTML Email 電子報** 並同步至 **Notion 知識庫**，同時在本地／Git 維護 **Markdown 實體卡片 + SQLite 混合檢索庫（FTS5 + 向量語意）**，讓未來有任何企業應用需求都能直接反查。

---

## 1. 定案決策摘要

| 維度 | 定案方案 | 設計考量 |
|---|---|---|
| **目標受眾與領域** | **企業導入 AI（不分企業型態）** | 評分權重聚焦於：Agentic Workflows & Skills/MCP、模型定價與私有化部署（Open-weights/On-prem）、企業知識庫與文件解析（RAG/OCR）、AI 治理與資安評測（Guardrails/Eval）、系統整合與落地 ROI |
| **LLM 策略** | **Gemini Fast / Pro 分流 + 自動 Failover** | 依任務分工（高量濾噪/向量用 Gemini Fast + Embedding；深度報告/顧問問答用 Gemini Pro），遇 429 限流自動指數退避重試並切換另一階 Gemini 模型 |
| **推播與閱讀** | **HTML Email（Gmail SMTP / Resend）+ Notion 雙資料庫同步** | 週三／週六自動推播精美 HTML 摘要至信箱；所有高分知識卡片與報告自動 Upsert 至 Notion（避免重複建立） |
| **知識庫與反查** | **Markdown 卡片 + SQLite（FTS5 全文 + float32 向量）** | 零額外向量資料庫運維成本、單檔可隨 Git 備份、支援 Hybrid Search（BM25 + 語意 + Metadata 過濾）與自然語言顧問查詢 CLI |
| **排程部署** | **GitHub Actions 自動排程優先**（亦支援本機手動執行） | 每週三、每週六台灣時間 09:00 自動執行趨勢雷達並將知識庫 Commit 回 Repo（週報保留手動觸發），電腦關機也持續運作 |

---

## 2. 系統架構與資料流

```mermaid
flowchart TD
    subgraph COLLECT["1. 多層採集層 (Collectors)"]
        L1["L1 官方一手源<br/>OpenAI / Anthropic / Google / DeepSeek / HuggingFace / LangChain / MCP Releases"]
        L2["L2 開源與技能生態<br/>GitHub Search (Skills/MCP/Agents) / HuggingFace Trending & Papers"]
        L3["L3 社群與企業實務<br/>Hacker News / Reddit (LocalLLaMA, ClaudeAI, MachineLearning) / Simon Willison"]
    end

    subgraph PROCESS["2. 去重與 Gemini 分析大腦 (Gemini Fast/Pro Router)"]
        DEDUP["URL 正規化 + 標題語意去重 + 跨平台共振加權"]
        TRIAGE["Enterprise PM 評分與分類 (Primary: Gemini Fast / Fallback: Gemini Pro)"]
        ENRICH["高分項目抓 README/正文 + 深度 PM 卡片解析（含優劣勢與場景變化）"]
        SYNTH["報告合成<br/>Wed/Sat 快報 & Weekly 跨天趨勢聚類 (Primary: Gemini Pro / Fallback: Gemini Fast)"]
    end

    subgraph STORE["3. 雙層知識庫 (Local + Cloud)"]
        MD["data/kb/cards/*.md<br/>(版本累積更新的實體知識卡)"]
        SQL["data/radar.db<br/>(SQLite + FTS5 + Embedding 向量)"]
        NOTION["Notion 雙資料庫<br/>(Knowledge Cards DB + Reports DB)"]
    end

    subgraph DELIVER["4. 推送與查詢"]
        EMAIL["HTML Email 日報 / 週報"]
        QUERY["CLI 需求反查顧問<br/>(Hybrid Search + LLM 推薦比較)"]
    end

    L1 & L2 & L3 --> DEDUP --> TRIAGE --> ENRICH
    ENRICH --> MD & SQL & NOTION
    ENRICH --> SYNTH --> EMAIL & NOTION
    SQL --> QUERY
```

---

## 3. 企業 AI 導入評分模型（Enterprise AI PM Rubric）

每條訊號會自動計算加權分數（`1.0 – 5.0`）：
- **Enterprise Relevance（35%）**：對企業導入 AI 的實用性（成本、架構、合規、部署、整合、團隊提效）。
- **Actionability（25%）**：PM 或工程團隊現在就能拿來 POC、裝 Skill、接 MCP、或評估導入的程度。
- **Impact（25%）**：是否改變能力邊界、定價/TCO、資安治理或產品互動範式。
- **Novelty（15%）**：實質技術或產品突破（而非重複炒作或純公關新聞）。

### 六大企業 AI 支柱標籤（Enterprise Pillars）
1. `agentic-workflows` — Agent 框架、Agent Skills、MCP Servers、自動化工作流、Browser/Computer Use
2. `models-and-tco` — 閉源/開源模型發布、定價與推論成本、私有化／地端部署（vLLM/Ollama）
3. `enterprise-rag` — 企業知識庫、複雜文件/PDF/表格解析、GraphRAG、長期記憶
4. `governance-security-eval` — AI 治理、資安防禦、權限控制、幻覺評測（Eval）、可觀測性與合規
5. `enterprise-integration` — ERP/CRM/Office/Notion/Slack/資料庫串接、人機協作 UX
6. `ai-engineering` — Coding Agents、SDK、開發工具鏈與 AI MLOps

---

## 4. 專案目錄結構

```text
ai-trend-radar/
├── .github/workflows/
│   ├── daily-radar.yml          # 每週三、週六自動排程（UTC 01:00 = 台灣 09:00）
│   └── weekly-brief.yml         # 每週深度簡報（手動觸發，可隨時啟用排程）
├── config/
│   ├── settings.yaml            # 模型分流策略、評分門檻、報告設定
│   └── sources.yaml             # L1/L2/L3 資訊源清單（隨時可增減）
├── src/ai_trend_radar/
│   ├── config.py                # 設定載入（YAML + .env）
│   ├── models.py                # Pydantic 結構化資料模型
│   ├── llm/
│   │   └── router.py            # Gemini Fast/Pro 路由、429 退避重試與自動 Failover
│   ├── collectors/
│   │   ├── rss_collector.py     # L1/L3 RSS & Atom 採集器
│   │   ├── github_collector.py  # L1/L2 GitHub Releases + Search（Skills/MCP/Agents）
│   │   ├── hf_collector.py      # L2 Hugging Face Daily Papers & Trending Models
│   │   └── hn_collector.py      # L3 Hacker News 高分 AI 討論與 Show HN
│   ├── pipeline/
│   │   ├── dedup.py             # URL 正規化 + 語意去重 + 跨平台共振計算
│   │   ├── triage.py            # Enterprise PM 評分與分類
│   │   ├── enricher.py          # README / 網頁正文抓取與 PM 知識卡片生成
│   │   └── synthesizer.py       # Daily 快報 & Weekly 趨勢聚類合成
│   ├── kb/
│   │   ├── database.py          # SQLite + FTS5 + float32 向量儲存
│   │   ├── markdown_store.py    # 實體 Markdown 知識卡（自動 Upsert 與版本歷史）
│   │   └── search.py            # Hybrid Search (BM25 + Vector + Metadata) + 顧問問答
│   ├── delivery/
│   │   ├── email_sender.py      # 精美響應式 HTML Email（SMTP / Resend）
│   │   └── notion_sync.py       # Notion Cards DB & Reports DB 自動 Upsert
│   ├── runner.py                # Daily / Weekly 主編排流程
│   └── cli.py                   # 命令列入口（run-daily / run-weekly / query / status）
├── data/                        # 執行後自動產生（含 kb/ 與 radar.db）
├── tests/                       # 單元測試與離線整合測試
├── .env.example                 # 環境變數範本
├── pyproject.toml
└── README.md                    # 完整部署與 Notion / Email / GitHub Actions 設定指南
```
