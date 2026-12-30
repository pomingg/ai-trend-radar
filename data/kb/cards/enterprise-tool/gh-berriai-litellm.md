---
card_id: gh-berriai-litellm
name: LiteLLM AI Gateway
category: enterprise-tool
enterprise_pillars:
- ai-engineering
- enterprise-integration
- governance-security-eval
- models-and-tco
tags:
- ai gateway
- ai-gateway
- api
- cost tracking
- cost-control
- cost-management
- cost-tracking
- deployment
- enterprise
- enterprise ai
pm_score: 4.8
maturity: production-ready
deployment_mode: self-hostable
license: NOASSERTION
github_repo: BerriAI/litellm
github_stars: 65567
primary_url: https://github.com/BerriAI/litellm/releases/tag/v1.117.0-rc.1
first_seen: '2026-12-07'
last_updated: '2026-12-30'
---

# LiteLLM AI Gateway

> **TL;DR**：LiteLLM 是一套開源的企業級 AI 閘道器（AI Gateway），讓企業能以統一的 OpenAI 格式調用 100 多種大型語言模型。本次 v1.117.0-rc.1 釋出包含 Agent 變更審查、LDAP 排程更新及依賴項調整等重大升級。

- **主連結**：[https://github.com/BerriAI/litellm/releases/tag/v1.117.0-rc.1](https://github.com/BerriAI/litellm/releases/tag/v1.117.0-rc.1)
- **PM 評分**：`4.8 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`self-hostable` | **授權**：`NOASSERTION`

## 解決的企業痛點
解決企業在串接多家 LLM 供應商（如 OpenAI、Anthropic、Google 等）時，面臨的 API 格式不統一、金鑰與存取權限管理混亂、審查追蹤困難以及無法有效控制成本與稽核的痛點。

## 技術優劣勢與評測對比
技術優劣勢與實測對比（繁體中文）：
- 優勢：
  1. 統一介面：支援 100+ 種 LLM，對外完全相容 OpenAI API 格式，降低系統重構成本。
  2. 企業級控管：提供完整的金鑰管理、團隊權限配置、速率限制（Rate Limiting）與 OpenTelemetry 觀測能力。
  3. 新增 Agent 變更審查與版本歷史恢復功能（enable_change_requests），提升多人協作安全性。
- 劣勢/限制：
  1. 升級破壞性變更（Breaking Changes）：如 LDAP 同步需改用 Cron 排程、私有 PyPI 需額外安裝 `litellm-runtime` 套件，升級時需審慎測試。
  2. 依賴自架維護成本：作為基礎設施閘道器，若發生故障會直接影響所有對外 LLM 請求，對維運穩定性要求高。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After，繁體中文）：
- 過去：企業內部不同部門各自串接不同 AI 廠商 API，寫死多套 SDK，金鑰散落各處且缺乏統一的用量監控與資安稽核機制。
- 現在：透過部署 LiteLLM 閘道器，所有 AI 請求集中路由、統一進行身分驗證、成本分攤與稽核紀錄，並能隨時切換底層模型而不需修改業務程式碼。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發（So What?）：若企業正評估導入多模型策略（Multi-LLM Strategy），自架 LiteLLM 是標準化 AI 架構、管控 TCO（總擁有成本）與落實資安稽核的必備基礎設施，建議列為標準元件。

## 建議應用場景
- 多模型集中路由與負載平衡（如同時調用 GPT-4 與 Claude 3.5）
- 企業內部各部門之 API 金鑰與用量配額管理（Rate Limiting & Cost Tracking）
- AI Agent 協作開發與版本控制審查
- 企業內部多模型（OpenAI/Anthropic/Bedrock）統一接入與負載平衡閘道
- 依部門或專案進行細粒度的 AI API 預算控管與 Token 花費追蹤

## 導入風險與治理提醒
新版本包含多項需手動調整的配置（如 LDAP 排程與 PyPI 依賴項變更），直接升級可能導致代理服務無法啟動；需確保 CI/CD 流程中包含充分的相容性測試與金鑰安全驗證。

## 版本與追蹤歷史
- 2026-12-07: v1.114.0-dev.1 引入每金鑰與每團隊的 ITPM/OTPM 速率限制、Lens 追蹤資訊擴充及 FIPS 映像檔原生二進位掃描。
- 2026-12-09: LiteLLM v1.113.0 發布，修復 Python 3.10 與 Prisma 啟動崩潰問題，並針對 Messages API、授權路由與自訂 Guardrails 路徑進行重要調整。
- 2026-12-12: 發布 v1.113.3 版本，包含 23 個 PR，修復了 AWS Bedrock 的 web_search 呼叫與串流計費問題，並調整了計費 ledger 邏輯。
- 2026-12-16: 發布 v1.113.5，修正 Azure Redis 快取機制，並強化 SpendLogs ledger 成本追蹤與跨格式訊息路由支援。
- 2026-12-19: LiteLLM 發布 v1.114.2，調整成本追蹤、Vertex AI/Gemini 請求處理及優化 Entra SCIM 整合。
- 2026-12-23: 發布 v1.116.0-rc.1，強化成本跟蹤、自訂定價覆蓋、Terraform 團隊限制清理並新增 Google Cloud Claude 支援。
- 2026-12-26: 釋出 v1.115.1 版本，修復 Anthropic Claude 思考區塊與工具呼叫異常，並同步更新花費日誌側車與 PgBouncer 密碼合規要求。
- 2026-12-30: 釋出 v1.117.0-rc.1，新增 Agent 變更審查機制，並更新 LDAP 排程與 SDK 依賴項。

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
- https://github.com/BerriAI/litellm/releases/tag/v1.117.0-rc.1
- https://github.com/BerriAI/litellm/releases/tag/v1.116.0
- https://github.com/BerriAI/litellm/releases/tag/v1.108.36
