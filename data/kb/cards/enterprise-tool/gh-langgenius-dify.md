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
- claude-code
- dify
- enterprise-ai
- enterprise-integration
- governance
- guardrails
pm_score: 5.0
maturity: production-ready
deployment_mode: self-hostable
license: NOASSERTION
github_repo: langgenius/dify
github_stars: 162511
primary_url: https://github.com/langgenius/dify/releases/tag/1.21.1
first_seen: '2026-12-06'
last_updated: '2026-12-26'
---

# Dify

> **TL;DR**：Dify 1.21.1 推出全新更新，支援透過 Claude Code 與 Codex 建置及測試應用，並可精細控管 MCP 代理的存取權限。同步優化 Studio 載入效能並修復 Redis 記憶體洩漏問題。

- **主連結**：[https://github.com/langgenius/dify/releases/tag/1.21.1](https://github.com/langgenius/dify/releases/tag/1.21.1)
- **PM 評分**：`5.0 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`self-hostable` | **授權**：`NOASSERTION`

## 解決的企業痛點
解決企業在導入 AI 代理與工作流時，缺乏視覺化編輯器與開發工具（如 Claude Code）的整合管道、難以精細化管控 MCP 工具存取權限，以及長期運行背景任務常導致 Redis 記憶體洩漏的營運痛點。

## 技術優劣勢與評測對比
優勢：1. 整合 Claude Code 與 Codex 開發體驗，提升工程師建置效率。2. 引入 Point and Talk 語音/文字驅動畫布編輯。3. 強化 MCP (Model Context Protocol) 代理權限細粒度控管。4. 優化 Studio 載入速度並修復 Redis 記憶體洩漏。劣勢/限制：滾動升級（Rolling Deployment）時須嚴格遵循工作流程回復的升級順序，否則舊版消費者可能無法讀取新的檢查點格式。

## 應用場景的變化（Before → After）
Before：企業工程師需花費大量心力手動串接 LLM API、處理複雜的工作流狀態儲存，且在管理多個外部工具與代理存取時缺乏統一且安全的管控介面。After：透過 Dify 1.21.1，開發團隊可直接利用 Claude Code 進行視覺化與代理應用的無縫建置，精準控制 MCP 代理權限，並享有更穩定的長期背景任務運行環境。

## 企業 AI PM 視角（So What?）
對 AI PM 而言，此版本強化了開發者生態與工具鏈的整合（如 Claude Code 與 MCP），降低了企業內部部署複雜 Agent 應用的技術門檻。在進行正式環境升級（Production Upgrade）時，必須特別留意工作執行緒（Workers）的升級順序，以避免中斷運作中的狀態檢查點。

## 建議應用場景
- 透過 Claude Code 與 Codex 快速建置與測試企業內部 AI 應用
- 利用精細化的 MCP 代理權限控管來安全串接企業內部工具與資料
- 建置具備長時間執行與狀態暫停恢復機制的企業級複雜工作流
- 企業內部工作區串接個人與外部 A2A 代理進行流程自動化
- 利用 MCP 終端統一對外開放 OpenAPI 端點供外部系統調用

## 導入風險與治理提醒
在進行版號升級時需注意相容性規範（特別是 Graphon 0.10.0 的 v4 檢查點格式），滾動部署時務必先升級工作流程恢復（Workflow Resume）工作執行緒並最後回滾，以防資料解析錯誤。

## 版本與追蹤歷史
- 2026-12-06: 提供一站式 Agent 工作流與 RAG 管道建構，支援完整地端與雲端部署。
- 2026-12-12: 發布 v1.21.0 版本，引入 MCP 支援、外部 A2A 代理與強化 Agent 控制平麵安全。
- 2026-12-26: Dify 1.21.1 釋出，支援 Claude Code 應用建置、MCP 代理權限控管、Point and Talk 畫布編輯與 Redis 記憶體洩漏修復。

## 參考來源
- https://github.com/langgenius/dify
- https://github.com/langgenius/dify/releases/tag/1.21.0
- https://github.com/langgenius/dify/releases/tag/1.21.1
