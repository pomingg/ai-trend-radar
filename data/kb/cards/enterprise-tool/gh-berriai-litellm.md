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
- enterprise-ai
- enterprise-governance
- gateway
- litellm
- llm-proxy
pm_score: 4.65
maturity: production-ready
deployment_mode: self-hostable
license: unknown
github_repo: BerriAI/litellm
github_stars: 0
primary_url: https://github.com/BerriAI/litellm/releases/tag/v1.113.5
first_seen: '2026-12-07'
last_updated: '2026-12-16'
---

# LiteLLM

> **TL;DR**：LiteLLM 是一個開源的 AI 閘道器（AI Gateway），提供單一標準化介面，讓企業能以 OpenAI 格式調用超過 100 種大語言模型。本次 v1.113.5 版本強化了成本追蹤 ledger 與 Azure Redis 快取穩定性。

- **主連結**：[https://github.com/BerriAI/litellm/releases/tag/v1.113.5](https://github.com/BerriAI/litellm/releases/tag/v1.113.5)
- **PM 評分**：`4.65 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`self-hostable` | **授權**：`未註明`

## 解決的企業痛點
解決企業導入多重 LLM 供應商時，面臨 SDK 各異、驗證機制複雜、難以集中管控成本、缺乏多模型負載平衡與路由備援等痛點。

## 技術優劣勢與評測對比
優勢：
1. 統一 API 介面（OpenAI format），支援 100+ LLM（OpenAI、Anthropic、Gemini、Bedrock、Azure 等）。
2. 具備企業級功能：虛擬金鑰（Virtual Keys）、即時花費追蹤（SpendLogs ledger）、Guardrails 及負載平衡。
3. 低延遲架構（P95 延遲僅 8ms）。

劣勢/限制：
1. 作為集中式 Gateway，若未妥善做好高可用性（HA）叢集部署，可能成為單點故障（SPOF）。
2. 需要額外維護底層資料庫與 Redis 狀態管理。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After）：
Before：企業內部多個專案各自維護不同 LLM 供應商的 API 串接、重覆開發認證與花費計算邏輯，成本失控且難以切換模型。
After：透過集中式 LiteLLM Gateway，團隊可以一行程式碼切換模型、強制執行預算上限、統一快取與路由備援，大幅降低維運與整合成本。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發（So What?）：在多模型（Multi-LLM）策略已成標準的時代，企業不應自行開發 API 轉接層。應直接導入成熟的開源 AI Gateway（如 LiteLLM）來確保成本管控、資安稽核與模型平滑切換能力。

## 建議應用場景
- 企業內部多部門共用 AI API 的統一計費與虛擬金鑰派發
- 跨雲與跨供應商 LLM（如 OpenAI 結合 Anthropic）的負載平衡與自動降級路由
- 高併發場景下的 LLM 回應快取與成本最佳化
- 企業內部多部門共用 LLM API 的統一金鑰與預算配額管理
- 自動化負載平衡與模型降級（Fallbacks），當 OpenAI 故障時無縫切換至 Anthropic 或開源模型

## 導入風險與治理提醒
必須妥善保護 Gateway 本身的存取權限與資料庫連線，並配置 `use_spend_logs_ledger` 等審計日誌，以確保企業資安與精準的費用分攤合規。

## 版本與追蹤歷史
- 2026-12-07: v1.114.0-dev.1 引入每金鑰與每團隊的 ITPM/OTPM 速率限制、Lens 追蹤資訊擴充及 FIPS 映像檔原生二進位掃描。
- 2026-12-09: LiteLLM v1.113.0 發布，修復 Python 3.10 與 Prisma 啟動崩潰問題，並針對 Messages API、授權路由與自訂 Guardrails 路徑進行重要調整。
- 2026-12-12: 發布 v1.113.3 版本，包含 23 個 PR，修復了 AWS Bedrock 的 web_search 呼叫與串流計費問題，並調整了計費 ledger 邏輯。
- 2026-12-16: 發布 v1.113.5，修正 Azure Redis 快取機制，並強化 SpendLogs ledger 成本追蹤與跨格式訊息路由支援。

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
