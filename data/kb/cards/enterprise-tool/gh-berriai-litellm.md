---
card_id: gh-berriai-litellm
name: LiteLLM
category: enterprise-tool
enterprise_pillars:
- enterprise-integration
- governance-security-eval
- models-and-tco
tags:
- ai gateway
- ai-gateway
- cost tracking
- cost-control
- cost-management
- cost-tracking
- deployment
- enterprise
- enterprise ai
- enterprise-ai
pm_score: 4.8
maturity: production-ready
deployment_mode: self-hostable
license: NOASSERTION
github_repo: BerriAI/litellm
github_stars: 65567
primary_url: https://github.com/BerriAI/litellm/releases/tag/v1.115.1
first_seen: '2026-12-07'
last_updated: '2026-12-26'
---

# LiteLLM

> **TL;DR**：LiteLLM 是一個開源的 AI Gateway 與 Python SDK，提供統一的 OpenAI 格式介面來調用超過 100 種大型語言模型。本次 v1.115.1 版本重點修正了 Anthropic Claude 思考區塊與工具呼叫的相容性，並更新了內建 PgBouncer 與計費日誌側車的資料庫連線安全性要求。

- **主連結**：[https://github.com/BerriAI/litellm/releases/tag/v1.115.1](https://github.com/BerriAI/litellm/releases/tag/v1.115.1)
- **PM 評分**：`4.8 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`self-hostable` | **授權**：`NOASSERTION`

## 解決的企業痛點
解決企業在導入多模型策略（如同時使用 OpenAI、Anthropic、Gemini）時，面臨各家 SDK API 格式不一、憑證與身分驗證複雜、難以追蹤各部門 API 消耗成本、缺乏負載平衡與資安防護閘道等痛點。

## 技術優劣勢與評測對比
優勢：提供開箱即用的統一 OpenAI 格式介面、支援虛擬金鑰（Virtual Keys）與細粒度花費追蹤、具備 P95 僅 8ms 的低延遲效能、支援主流雲端快速部署（Render/Railway/AWS/GCP）。劣勢/限制：自行架管（Self-host）需維護底層資料庫與連線池（如本次升級需注意 PgBouncer 密碼強制要求），且高度依賴 Gateway 本身的穩定性，若架構出錯恐成企業全系統 AI 呼叫的單點故障（Single Point of Failure）。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After）：過去企業若要切換 LLM 模型或多模型備援，需重新撰寫大量不同的 API 整合程式碼，且難以監控不同團隊的 Token 消耗；透過 LiteLLM，企業能以一致的 OpenAI API 格式無縫切換百種模型，並集中管理速率限制、預算控制與資安審核，讓企業級 AI 架構標準化變得高度可行。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發：建議在企業內部標準化 AI 架構時優先評估此類 AI Gateway，能大幅降低多模型供應商鎖定（Vendor Lock-in）風險，並透過集中式花費控管與虛擬金鑰加速內部各團隊的安全迭代與 TCO 優化。

## 建議應用場景
- 企業內部多模型（OpenAI/Anthropic/Bedrock）統一接入與負載平衡閘道
- 依部門或專案進行細粒度的 AI API 預算控管與 Token 花費追蹤
- 需符合企業資安規範的自架 AI Proxy 與存取金鑰（Virtual Keys）管理
- 企業內部多模型（Multi-LLM）統一存取與路由網關
- 各部門/專案的 LLM API 預算控制與成本歸戶追蹤

## 導入風險與治理提醒
自架維護需注意資料庫連線安全與密碼配置（如 PgBouncer 升級後拒絕空密碼）；作為中央路由節點，需規劃高可用性（HA）架構以防單點故障，並妥善管理日誌中的企業敏感資料合規性。

## 版本與追蹤歷史
- 2026-12-07: v1.114.0-dev.1 引入每金鑰與每團隊的 ITPM/OTPM 速率限制、Lens 追蹤資訊擴充及 FIPS 映像檔原生二進位掃描。
- 2026-12-09: LiteLLM v1.113.0 發布，修復 Python 3.10 與 Prisma 啟動崩潰問題，並針對 Messages API、授權路由與自訂 Guardrails 路徑進行重要調整。
- 2026-12-12: 發布 v1.113.3 版本，包含 23 個 PR，修復了 AWS Bedrock 的 web_search 呼叫與串流計費問題，並調整了計費 ledger 邏輯。
- 2026-12-16: 發布 v1.113.5，修正 Azure Redis 快取機制，並強化 SpendLogs ledger 成本追蹤與跨格式訊息路由支援。
- 2026-12-19: LiteLLM 發布 v1.114.2，調整成本追蹤、Vertex AI/Gemini 請求處理及優化 Entra SCIM 整合。
- 2026-12-23: 發布 v1.116.0-rc.1，強化成本跟蹤、自訂定價覆蓋、Terraform 團隊限制清理並新增 Google Cloud Claude 支援。
- 2026-12-26: 釋出 v1.115.1 版本，修復 Anthropic Claude 思考區塊與工具呼叫異常，並同步更新花費日誌側車與 PgBouncer 密碼合規要求。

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
- https://github.com/BerriAI/litellm/releases/tag/v1.116.0-rc.1
- https://github.com/BerriAI/litellm/releases/tag/v1.108.34
- https://github.com/BerriAI/litellm/releases/tag/v1.115.0
- https://github.com/BerriAI/litellm
- https://github.com/BerriAI/litellm/releases/tag/v1.115.1
- https://github.com/BerriAI/litellm/releases/tag/v1.114.3
