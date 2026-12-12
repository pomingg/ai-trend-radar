---
card_id: gh-langgenius-dify
name: Dify
category: enterprise-tool
enterprise_pillars:
- agentic-workflows
- enterprise-integration
- enterprise-rag
- governance-security-eval
tags:
- agent
- agentic-workflows
- automation
- byoa
- dify
- enterprise-integration
- governance
- guardrails
- llm
- mcp
pm_score: 5.0
maturity: production-ready
deployment_mode: self-hostable
license: NOASSERTION
github_repo: langgenius/dify
github_stars: 162511
primary_url: https://github.com/langgenius/dify/releases/tag/1.21.0
first_seen: '2026-12-06'
last_updated: '2026-12-12'
---

# Dify

> **TL;DR**：Dify v1.21.0 正式支援 MCP 終端連接、外部 A2A 代理整合以及更嚴格的 Agent 護欄控制。此版本強化了企業工作區的安全與外部系統協作能力。

- **主連結**：[https://github.com/langgenius/dify/releases/tag/1.21.0](https://github.com/langgenius/dify/releases/tag/1.21.0)
- **PM 評分**：`5.0 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`self-hostable` | **授權**：`NOASSERTION`

## 解決的企業痛點
解決了企業在導入多代理（Multi-Agent）架構時，缺乏統一的控制平麵安全機制、無法靈活串接外部 A2A 代理，以及日誌管理與工具調用次數限制不足的痛點。

## 技術優劣勢與評測對比
優勢：原生支援 Model Context Protocol (MCP) 終端與外部代理（BYOA），提供 fail-closed 的安全認證機制（`DIFY_AGENT_API_TOKEN`），並支援應用與 Agent 日誌匯出為 CSV。劣勢/限制：升級時需注意控制平麵認證的 Breaking Changes，未正確配置環境變數會導致路由直接回傳 503 錯誤。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After）：過去企業在串接不同代理與工具時，常面臨缺乏統一標準介面與安全護欄的困境，導致整合混亂且難以稽核；現在透過 v1.21.0 的 MCP 終端與外部 A2A 代理支援，企業能安全、標準化地在工作流程中指揮與調用多元的外部 AI 代理。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發：在規劃企業級 Agent 應用時，應優先考慮具備標準協定（如 MCP）與嚴格資安控管（如 Fail-closed 認證）的開源框架，降低客製開發成本並確保生產環境的安全性。

## 建議應用場景
- 企業內部工作區串接個人與外部 A2A 代理進行流程自動化
- 利用 MCP 終端統一對外開放 OpenAPI 端點供外部系統調用
- 透過 CSV 日誌匯出與工具調用限制進行 AI 應用稽核與成本管控
- 企業內部知識庫問答與智慧客服（Enterprise RAG）
- 自動化業務流程與多代理協作工作流（Agentic Workflows）

## 導入風險與治理提醒
升級至 v1.21.0 時必須審查 `DIFY_AGENT_API_TOKEN` 的配置，否則受保護的 Agent 路由將因 fail-closed 機制回傳 503，影響既有服務運行。

## 版本與追蹤歷史
- 2026-12-06: 提供一站式 Agent 工作流與 RAG 管道建構，支援完整地端與雲端部署。
- 2026-12-12: 發布 v1.21.0 版本，引入 MCP 支援、外部 A2A 代理與強化 Agent 控制平麵安全。

## 參考來源
- https://github.com/langgenius/dify
- https://github.com/langgenius/dify/releases/tag/1.21.0
