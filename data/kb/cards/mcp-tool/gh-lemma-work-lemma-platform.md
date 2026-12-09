---
card_id: gh-lemma-work-lemma-platform
name: Lemma Platform
category: mcp-tool
enterprise_pillars:
- agentic-workflows
- enterprise-integration
tags:
- agent-harness
- agentic-ai
- claude-code
- collaboration
- internal-tools
- mcp
- slack
pm_score: 3.85
maturity: poc-ready
deployment_mode: hybrid
license: AGPL-3.0
github_repo: lemma-work/lemma-platform
github_stars: 668
primary_url: https://github.com/lemma-work/lemma-platform
first_seen: '2026-12-09'
last_updated: '2026-12-09'
---

# Lemma Platform

> **TL;DR**：Lemma 是一個支援多人協作的 AI Agent 與工作流平台，讓團隊能夠直接透過 Slack、Telegram、Teams 等日常通訊軟體或自建介面共享 AI 幫手與自動化應用。核心突破在於提供具備隔離邊界（Pod）與人類審批機制的 Agent 運行環境。

- **主連結**：[https://github.com/lemma-work/lemma-platform](https://github.com/lemma-work/lemma-platform)
- **PM 評分**：`3.85 / 5.0` | **成熟度**：`poc-ready` | **部署模式**：`hybrid` | **授權**：`AGPL-3.0`

## 解決的企業痛點
解決了企業內部 AI 應用往往僅限於個人聊天視窗、難以在團隊間共享、缺乏結構化資料狀態（Table）、且缺乏安全控管與「關鍵操作需人工審批（Human-in-the-loop）」的痛點。

## 技術優劣勢與評測對比
技術優勢：1. 支援多種主流通訊軟體與現有 AI 訂閱（如 Claude Code、OpenAI/Anthropic Key、自架模型）。2. 採用 Pod 架構隔離資料與權限，支援版本控管與檔案匯出。3. 具備排程、資料表變更觸發與 Webhook 等豐富的非同步觸發機制。劣勢/限制：1. 採用 AGPL-3.0 授權條款，對企業商業修改與源碼閉源有較嚴格的合規限制。2. 專案尚處於早期階段（GitHub Stars 668），生態系成熟度與企業級高可用性仍需驗證。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After）：過去企業若要打造一個跨部門的協作 AI 代理，需要工程師從頭撰寫 Bot、串接 API、設計資料庫並處理權限與前端介面，成本高昂且難以維護；現在透過 Lemma，團隊可以直接透過指令或現有 AI 工具（如 Claude Code/Cursor）自動生成包含資料表、前端 App 與工作流的團隊專屬 AI 幫手，並無縫融入現有聊天軟體中。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發：這類「Multiplayer Agent Harness」大幅降低了團隊內部客製化 AI 工具的門檻。建議企業可評估將其作為部門級 AI 工作流的快速原型驗證（PoC）工具，但在正式導入核心業務前，需審慎評估 AGPL-3.0 授權條款對公司智慧財產權的影響，並確保資料隱私與存取權限符合企業資安規範。

## 建議應用場景
- 團隊共用 AI 客服與工單分派助理（整合 Slack/Teams）
- 自動化專案進度追蹤與排程提醒代理（結合資料表狀態變更觸發）
- 需要人工審批機制（如發票審核、退款申請）的自動化審批工作流

## 導入風險與治理提醒
需注意 AGPL-3.0 開源授權在企業內部商用或修改後對外服務時的開源義務。此外，允許 Agent 透過 Webhook 或連接器存取企業內部系統時，必須嚴格設定 Pod 權限與人類介入（Human-in-the-loop）審批閘道，以防範資安風險。

## 版本與追蹤歷史
- 2026-12-09: 初始企業知識卡片建立，對應 GitHub 專案 lemma-work/lemma-platform。

## 參考來源
- https://github.com/lemma-work/lemma-platform
