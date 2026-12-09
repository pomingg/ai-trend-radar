---
card_id: gh-pipeshub-ai-pipeshub-ai
name: pipeshub-ai
category: mcp-tool
enterprise_pillars:
- enterprise-rag
- enterprise-integration
- agentic-workflows
tags:
- ai-agents
- context-layer
- enterprise-rag
- enterprise-search
- mcp
- permission-aware
pm_score: 4.6
maturity: production-ready
deployment_mode: hybrid
license: NOASSERTION
github_repo: pipeshub-ai/pipeshub-ai
github_stars: 4196
primary_url: https://github.com/pipeshub-ai/pipeshub-ai
first_seen: '2026-12-09'
last_updated: '2026-12-09'
---

# pipeshub-ai

> **TL;DR**：PipesHub 是一個開源的企業級 Context Layer 與 AI 搜尋平台，支援跨 30 至 50 種以上企業系統（如 Slack、Google Drive、Jira、GitHub、Microsoft 365）的權限感知（Permission-aware）搜尋與帶引用的精準解答。

- **主連結**：[https://github.com/pipeshub-ai/pipeshub-ai](https://github.com/pipeshub-ai/pipeshub-ai)
- **PM 評分**：`4.6 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`hybrid` | **授權**：`NOASSERTION`

## 解決的企業痛點
解決了企業在導入 AI 時面臨的知識碎片化、資料存取權限控管困難（避免 AI 洩漏敏感資料），以及傳統 RAG 系統無法與現有企業應用（如 Slack、Jira、Drive）深度整合並提供帶引用的真實上下文痛點。

## 技術優劣勢與評測對比
優勢：在 Hugging Face 的 EnterpriseRAG-Bench 排行榜中奪下 #1（超越 OpenAI File Search、Amazon Q、Azure AI Search 與 Vertex AI Search）；原生支援 MCP（Model Context Protocol）、多語言 SDK（Node.js, Python, Go）；支援自我主機（Self-hosted）與雲端部署，具備權限感知能力。
劣勢/限制：企業內部有過多自建老舊系統時，需自行開發 Connector；授權條款標示為 NOASSERTION（需注意商用授權細節）。

## 應用場景的變化（Before → After）
Before：企業員工或 AI Agent 搜尋公司內部知識時，常因權限管理複雜而無法全網搜索，或因缺乏跨平台 Connector（如 Slack、Jira、Drive 散落各處）導致 AI 回答不準確、缺乏引用來源，甚至有洩密風險。
After：透過 PipesHub 的 Context Layer 與 MCP，AI 代理與員工能安全地跨 50+ 來源進行權限感知的即時檢索，並獲得具備引用出處的精準答案，大幅提升 Agentic Workflow 的可用性與企業資安合規性。

## 企業 AI PM 視角（So What?）
對於尋求打造 Enterprise RAG 或 Agentic 系統的 AI PM 而言，PipesHub 提供了一個開源且效能頂尖（EnterpriseRAG-Bench #1）的現成框架，可大幅省去自建 Connector 與權限過濾機制的開發成本。建議優先評估其 Self-hosted 方案以符合企業資安合規需求。

## 建議應用場景
- 企業內部智慧客服與 AI 搜尋平台（串接 Slack、Confluence、Google Drive）
- AI Agent 的統一 Context Layer 與記憶/知識檢索中樞（透過 MCP 協議）
- 研發與專案團隊的跨系統帶引用知識庫問答（整合 GitHub、Jira、M365）

## 導入風險與治理提醒
需注意授權條款（NOASSERTION）在企業商用時的合規審查；自我主機部署時需妥善管理企業內部各系統的 API Token 與存取權限同步機制，避免資安漏洞。

## 版本與追蹤歷史
- 2026-12-09: 主打開源 Context Layer 與企業 AI 搜尋，在 EnterpriseRAG-Bench 排行榜位居第一，原生支援 MCP 與 50+ 企業來源。

## 參考來源
- https://github.com/pipeshub-ai/pipeshub-ai
