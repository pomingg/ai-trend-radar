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
deployment_mode: unknown
license: NOASSERTION
github_repo: BerriAI/litellm
github_stars: 65567
primary_url: https://github.com/BerriAI/litellm/releases/tag/v1.116.0-rc.1
first_seen: '2026-12-07'
last_updated: '2026-12-23'
---

# LiteLLM

> **TL;DR**：LiteLLM 是一個開源的企業級 AI Gateway 與統一 API 框架，讓企業能以標準 OpenAI 格式呼叫超過 100 種 LLM 供應商。本次 v1.116.0-rc.1 版本帶來了更精細的成本追蹤、自訂定價覆蓋、路由邏輯修正及 Google Cloud Anthropic 整合支援。

- **主連結**：[https://github.com/BerriAI/litellm/releases/tag/v1.116.0-rc.1](https://github.com/BerriAI/litellm/releases/tag/v1.116.0-rc.1)
- **PM 評分**：`4.8 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`unknown` | **授權**：`NOASSERTION`

## 解決的企業痛點
企業在導入多模型策略時，常面臨各家 LLM 供應商（如 OpenAI、Anthropic、Bedrock）API 規格不一、憑證與身份驗證雜亂、成本難以精準歸戶與追蹤、缺乏統一的速率限制（Rate Limiting）與負載平衡機制等痛點。

## 技術優劣勢與評測對比
優勢：支援 100+ 種 LLM 提供商、具備開箱即用的虛擬金鑰（Virtual Keys）與預算控制、支援負載平衡與故障轉移（Fallbacks）、提供極低延遲（P95 約 8ms）。劣勢/限制：作為集中式網關可能成為系統單點故障（SPOF）風險，且需要團隊維運額外的基礎設施容器。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After）：過去企業若要切換或並行多個 LLM，工程團隊必須維護多套 SDK、自行刻寫重試與計費邏輯；現在透過 LiteLLM 統一閘道，團隊只需修改設定檔即可無痛切換模型供應商，並即時掌控各部門的 API 消耗與成本。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發：LiteLLM 是標準化企業 LLM 基礎設施的核心工具。建議在專案初期即導入此類 AI Gateway，以避免應用程式與特定 LLM 供應商過度耦合，並能有效落實 TCO 成本控管與資安稽核。

## 建議應用場景
- 企業內部多模型（Multi-LLM）統一存取與路由網關
- 各部門/專案的 LLM API 預算控制與成本歸戶追蹤
- 高可用性（High Availability）LLM 故障自動轉移與負載平衡
- 企業內部統一 AI 閘道器與多模型路由分流
- 跨部門 LLM 預算控制與 Token 花費追蹤稽核

## 導入風險與治理提醒
需注意授權條款變動、集中式網關的資安防護與憑證管理（如使用 Cosign 驗證映像檔），並妥善規劃高可用叢集部署以防範網關中斷影響全公司 AI 業務。

## 版本與追蹤歷史
- 2026-12-07: v1.114.0-dev.1 引入每金鑰與每團隊的 ITPM/OTPM 速率限制、Lens 追蹤資訊擴充及 FIPS 映像檔原生二進位掃描。
- 2026-12-09: LiteLLM v1.113.0 發布，修復 Python 3.10 與 Prisma 啟動崩潰問題，並針對 Messages API、授權路由與自訂 Guardrails 路徑進行重要調整。
- 2026-12-12: 發布 v1.113.3 版本，包含 23 個 PR，修復了 AWS Bedrock 的 web_search 呼叫與串流計費問題，並調整了計費 ledger 邏輯。
- 2026-12-16: 發布 v1.113.5，修正 Azure Redis 快取機制，並強化 SpendLogs ledger 成本追蹤與跨格式訊息路由支援。
- 2026-12-19: LiteLLM 發布 v1.114.2，調整成本追蹤、Vertex AI/Gemini 請求處理及優化 Entra SCIM 整合。
- 2026-12-23: 發布 v1.116.0-rc.1，強化成本跟蹤、自訂定價覆蓋、Terraform 團隊限制清理並新增 Google Cloud Claude 支援。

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
