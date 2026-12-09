---
card_id: gh-reshaprio-reshapr
name: reShapr
category: mcp-tool
enterprise_pillars:
- enterprise-integration
- agentic-workflows
tags:
- ai-agents
- ai-infrastructure
- ai-native
- api
- api-gateway
- context-optimization
- mcp
- runtime
pm_score: 3.85
maturity: poc-ready
deployment_mode: self-hostable
license: Apache-2.0
github_repo: reshaprio/reshapr
github_stars: 182
primary_url: https://github.com/reshaprio/reshapr
first_seen: '2026-12-09'
last_updated: '2026-12-09'
---

# reShapr

> **TL;DR**：reShapr 是一個開源的 Runtime 工具，能在不重構現有 API 的前提下，將傳統 REST、GraphQL 與 gRPC 服務無縫轉化為具備治理能力、易於被 LLM 發現的 AI-Native 協議工具。核心亮點在於提供上下文控制（Context Control），有效避免大型 JSON 回應造成 LLM 內容過載與浪費 Token。

- **主連結**：[https://github.com/reshaprio/reshapr](https://github.com/reshaprio/reshapr)
- **PM 評分**：`3.85 / 5.0` | **成熟度**：`poc-ready` | **部署模式**：`self-hostable` | **授權**：`Apache-2.0`

## 解決的企業痛點
企業在導入 AI Agents 時，常面臨「上下文超載（Context Overload）」與「整合成本高」的痛點。傳統 API 的回應通常帶有大量冗長資料，直接丟給 LLM 會消耗大量 Token 並導致效能下降；若要替每個 API 手動開發專屬的 MCP（Model Context Protocol）伺服器，則需要耗費龐大的重構與維護成本。

## 技術優劣勢與評測對比
優勢：
1. 零重構成本：直接導入現有的 API 合約，數分鐘內即可產出可用的 MCP 工具。
2. 上下文優化：內建 Context Control 過濾與精簡 Payload，節省 Token 並提升 LLM 反應速度。
3. 支援多協議：全面覆蓋 REST、GraphQL 與 gRPC。
4. 開源友善：採用 Apache-2.0 授權，支援 Docker 本地一鍵部署與 CLI 管理。

劣勢/限制：
1. 社群與生態規模尚小（GitHub Stars 約 182 左右），屬於較新穎的開源專案。
2. 企業級的進階資安治理、細粒度存取控制（RBAC）與稽核日誌功能可能需要依賴後續版本或自行二次開發。
3. 依賴外部 API 的穩定性，若底層 API 頻繁變動仍需手動更新合約映射。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After）：
Before：企業若想讓 AI Agent 呼叫現有後端系統，必須花費數週甚至數月替每個 API 撰寫客製化的中間層與 MCP 伺服器，且常因 API 回傳龐大的 JSON 導致 LLM 發生 Token 爆量、費用高昂與幻覺率上升的問題。
After：透過 reShapr Runtime，團隊只需輸入現有 API 合約即可自動轉化為輕量、經清洗的 LLM 工具，大幅降低 AI 應用的開發門檻，並實現高效的上下文控制。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發：
1. 產品選型：若企業內部擁有大量成熟的傳統 API 且正準備導入 Agentic Workflows，此工具可作為低成本的中介層評估選項。
2. TCO 成本：顯著省去為 LLM 重構後端或開發專屬轉接層的人力成本，並透過減少 Token 消耗降低運行成本。
3. 架構考量：建議先在非核心業務或內部工具場景進行 PoC 驗證，確認其在資安與負載方面的穩定性後，再逐步推向正式環境。

## 建議應用場景
- 將企業內部既有的 REST/GraphQL 微服務轉化為 AI Agent 可直接調用的工具
- 自動化清洗與過濾大型 API 回應內容以優化 LLM Context Window
- 快速建立 AI 輔助內部營運系統（如客服查詢、IT 服務台自動化）的對話式介面

## 導入風險與治理提醒
專案目前 Stars 數較少（182），社群生態仍在早期發展階段，直接應用於生產環境需評估長期維護風險。此外，API 轉換過程中若涉及敏感的企業內網資料或個資，需確保 reShapr 的部署環境符合資安合規規範，避免資料外洩。

## 版本與追蹤歷史
- 2026-12-09: 發布 1.3.0 版本，支援完整的 Docker All-in-One 部署與 CLI 快速初始化。

## 參考來源
- https://github.com/reshaprio/reshapr
