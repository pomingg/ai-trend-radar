---
card_id: gh-berriai-litellm
name: LiteLLM
category: enterprise-tool
enterprise_pillars:
- governance-security-eval
- models-and-tco
tags:
- ai-gateway
- cost-control
- cost-management
- cost-tracking
- deployment
- enterprise
- enterprise-ai
- enterprise-governance
- gateway
- litellm
pm_score: 4.65
maturity: production-ready
deployment_mode: self-hostable
license: unknown
github_repo: BerriAI/litellm
github_stars: 0
primary_url: https://github.com/BerriAI/litellm/releases/tag/v1.114.2
first_seen: '2026-12-07'
last_updated: '2026-12-19'
---

# LiteLLM

> **TL;DR**：LiteLLM 是一個開源的 AI Gateway，提供統一的 OpenAI 格式介面來調用超過 100 種 LLM 供應商模型。本次 v1.114.2 版本更新了成本追蹤、提示詞快取警示預設開關及 Vertex AI/Gemini 請求處理機制。

- **主連結**：[https://github.com/BerriAI/litellm/releases/tag/v1.114.2](https://github.com/BerriAI/litellm/releases/tag/v1.114.2)
- **PM 評分**：`4.65 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`self-hostable` | **授權**：`未註明`

## 解決的企業痛點
解決企業在導入多模型（OpenAI、Anthropic、Gemini、Bedrock 等）時，必須維護多套不同 SDK、驗證機制與請求格式的混亂狀態，並填補企業對於 API 成本監控、虛擬金鑰管理與身分識別整合（如 SCIM）的治理缺口。

## 技術優劣勢與評測對比
優勢：
1. 統一 API 與標準 OpenAI 格式，切換模型零程式碼重構。
2. 具備企業級功能如虛擬金鑰、預算控制、負載平衡與管理儀表板。
3. P95 延遲僅 8ms。
劣勢/限制：
1. 實驗性功能（如部分 spend reconciliation 與 prompt cache alerts）預設關閉，需手動啟用環境變數。
2. 自架 Gateway 需自行負擔高可用性架構與維運成本。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After）：
Before：企業內部多個團隊各自串接不同 LLM 供應商，API Key 散落各處，無法統一控管預算、追蹤各部門消耗成本，且更換模型需要改寫程式碼。
After：透過 LiteLLM 集中網關，所有團隊統一透過標準 OpenAI 格式呼叫，自動進行身份驗證、SCIM 同步、花費追蹤與負載平衡，大幅降低維運與資安風險。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發（So What?）：在多模型策略（Multi-LLM Strategy）已成標配的時代，自架 AI Gateway 是確保資安控管與成本透明的關鍵架構元件。升級至 v1.114.2 需注意部分實驗性成本追蹤功能的參數調整，建議在非生產環境驗證後再行套用。

## 建議應用場景
- 企業內部統一 AI 閘道器與多模型路由分流
- 跨部門 LLM 預算控制與 Token 花費追蹤稽核
- 結合企業身份識別（如 Microsoft Entra SCIM）進行自動化 AI 金鑰與使用者生命週期管理
- 企業內部多部門共用 AI API 的統一計費與虛擬金鑰派發
- 跨雲與跨供應商 LLM（如 OpenAI 結合 Anthropic）的負載平衡與自動降級路由

## 導入風險與治理提醒
需注意自架 Proxy 服務的資安防護與高可用性維運；升級版本時應檢查實驗性旗標（如 LITELLM_ENABLE_EXPERIMENTAL_SPEND_RECONCILIATION），避免舊版成本監控邏輯失效。

## 版本與追蹤歷史
- 2026-12-07: v1.114.0-dev.1 引入每金鑰與每團隊的 ITPM/OTPM 速率限制、Lens 追蹤資訊擴充及 FIPS 映像檔原生二進位掃描。
- 2026-12-09: LiteLLM v1.113.0 發布，修復 Python 3.10 與 Prisma 啟動崩潰問題，並針對 Messages API、授權路由與自訂 Guardrails 路徑進行重要調整。
- 2026-12-12: 發布 v1.113.3 版本，包含 23 個 PR，修復了 AWS Bedrock 的 web_search 呼叫與串流計費問題，並調整了計費 ledger 邏輯。
- 2026-12-16: 發布 v1.113.5，修正 Azure Redis 快取機制，並強化 SpendLogs ledger 成本追蹤與跨格式訊息路由支援。
- 2026-12-19: LiteLLM 發布 v1.114.2，調整成本追蹤、Vertex AI/Gemini 請求處理及優化 Entra SCIM 整合。

## 參考來源
- https://github.com/BerriAI/litellm/releases/tag/v1.114.0-dev.1
- https://github.com/BerriAI/litellm/releases/tag/v1.113.0
- https://github.com/BerriAI/litellm/releases/tag/v1.108.28
- https://github.com/BerriAI/litellm/releases/tag/v1.112.3
- https://github.com/BerriAI/litellm/releases/tag/v1.113.3
- https://github.com/BerriAI/litellm/releases/tag/v1.112.5
- https://github.com/BerriAI/litellm/releases/tag/v1.114.0-rc.3
- https://github.com/BerriAI/litellm/releases/tag/v1.113.5
- https://github.com/BerriAI/litellm/releases/tag/v1.112.7
- https://github.com/BerriAI/litellm/releases/tag/v1.113.4
- https://github.com/BerriAI/litellm/releases/tag/v1.114.2
- https://github.com/BerriAI/litellm/releases/tag/v1.116.0-dev.1
- https://github.com/BerriAI/litellm/releases/tag/v1.115.0-rc.2
