---
card_id: gh-vstorm-co-agenticos
name: AgenticOS
category: enterprise-tool
enterprise_pillars:
- agentic-workflows
- governance-security-eval
- enterprise-integration
tags:
- ai-agents
- ai-governance
- enterprise-rag
- mcp
- pydantic-ai
- self-hosted
pm_score: 4.35
maturity: poc-ready
deployment_mode: self-hostable
license: Apache-2.0
github_repo: vstorm-co/agenticos
github_stars: 986
primary_url: https://github.com/vstorm-co/agenticos
first_seen: '2026-12-07'
last_updated: '2026-12-07'
---

# AgenticOS

> **TL;DR**：AgenticOS 是一個開源且可自架的企業 AI 團隊平台，旨在讓企業在自有伺服器與模型上建立、執行並治理 AI 代理。核心突破點在於整合 Pydantic AI、共用聊天、RAG、真實瀏覽器、超過 4,700 個 MCP 伺服器以及完整的預算、審批與審計追蹤機制。

- **主連結**：[https://github.com/vstorm-co/agenticos](https://github.com/vstorm-co/agenticos)
- **PM 評分**：`4.35 / 5.0` | **成熟度**：`poc-ready` | **部署模式**：`self-hostable` | **授權**：`Apache-2.0`

## 解決的企業痛點
解決了企業在導入 ChatGPT Enterprise 等封閉式雲端方案時，面臨的資料隱私風險、缺乏細粒度權限控管、無法自訂企業內部工具與知識庫，以及難以追蹤 AI 成本與操作紀錄（缺乏審計軌跡）的痛點。

## 技術優劣勢與評測對比
優勢：1. 採用 Apache-2.0 開源授權並支援完全自架（Self-hosted），資料不出企業內網；2. 內建超過 4,700 個 MCP（Model Context Protocol）伺服器與真實瀏覽器操作，生態系豐富；3. 提供清晰的預算控管、審批流程與審計追蹤（Audit Trail）。劣勢/限制：1. 專案目前星數與成熟度屬於 PoC 階段，企業自行維運需具備一定的底層基礎設施與 Python 團隊能力；2. 依賴 Pydantic AI 架構，若企業內部既有系統採用其他框架（如 LangChain/LlamaIndex）可能需要重構對接。

## 應用場景的變化（Before → After）
Before: 企業內部員工各自使用外部雲端 AI 工具（如 ChatGPT），資料有機密外洩風險，且 AI 無法調用內部系統工具、缺乏預算與審計控管。After: 企業可在內部伺服器部署 AgenticOS，讓 AI 成為具有特定技能、能安全存取內部 RAG 知識庫與超過 4,700 種工具的「AI 同事」，並在統一介面中進行成本監控與權限審批。

## 企業 AI PM 視角（So What?）
對 AI PM 而言，AgenticOS 提供了一個高性價比且兼顧資安的替代方案，適合作為內部部門級 AI 協作與自動化流程的測試平台。透過自架與 MCP 整合，能大幅降低開發客製化 AI 代理的 TCO，並滿足企業法遵對審計與預算控制的要求。

## 建議應用場景
- 企業內部共用聊天與知識庫 RAG 查詢
- 自動化網頁瀏覽與競品/市場資訊蒐集
- 企業內部系統與工作流程的自動化代理人（透過 MCP 串接）

## 導入風險與治理提醒
需注意自架環境的資安防護與基礎設施維運成本；代理人若具備高權限工具操作能力，需嚴格設定預算上限與審批（Approval）機制，以防範 Prompt Injection 或非預期的自動化資源消耗。

## 版本與追蹤歷史
- 2026-12-07: 初次建立 AgenticOS 企業 AI PM 評估知識卡片，基於 v0.1/開源發表版本。

## 參考來源
- https://github.com/vstorm-co/agenticos
