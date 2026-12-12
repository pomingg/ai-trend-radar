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
primary_url: https://github.com/BerriAI/litellm/releases/tag/v1.113.3
first_seen: '2026-12-07'
last_updated: '2026-12-12'
---

# LiteLLM

> **TL;DR**：LiteLLM 是一個開源的 AI Gateway（代理伺服器），提供統一的 API 介面讓企業能以 OpenAI 格式調用超過 100 種 LLM。本次 v1.113.3 更新強化了 AWS Bedrock 整合、Web Search 工具支援與計費準確性。

- **主連結**：[https://github.com/BerriAI/litellm/releases/tag/v1.113.3](https://github.com/BerriAI/litellm/releases/tag/v1.113.3)
- **PM 評分**：`4.65 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`self-hostable` | **授權**：`未註明`

## 解決的企業痛點
解決企業同時導入多種 LLM（如 OpenAI、Anthropic、Bedrock）時，面臨不同供應商 SDK 混亂、API 格式不相容、缺乏集中式金鑰與成本控管（Spend Tracking）、負載平衡以及資安稽核的痛點。

## 技術優劣勢與評測對比
技術優劣勢與實測對比（繁體中文）：
- 優勢：
  1. 具備高效能，官方宣稱在 1k RPS 下 P95 延遲僅 8ms。
  2. 完美相容 OpenAI API 格式，支援虛擬金鑰（Virtual Keys）、預算限額與內建管理儀表板。
  3. 支援 100+ 種 LLM 供應商，降低 Vendor Lock-in。
- 劣勢/限制：
  1. 升級時需注意版控與相依性（如本次更新必須安裝 `meteorjson` 否則 Proxy 無法啟動）。
  2. 依賴外部雲端服務（如 AWS Bedrock IAM 權限設定）若沒對齊容易導致 403 錯誤，維運團隊需熟悉各家雲端底座權限。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After）：過去企業若要在系統中切換模型或整合多家 LLM，工程團隊必須維護多套 SDK、各自處理錯誤處理與計費追蹤，耗時且易出錯。導入 LiteLLM 後，企業可將其作為統一的 AI 閘道器，開發者只需對接單一 OpenAI 格式端點，維運團隊則能在後台集中控管流量、成本與資安政策。

## 企業 AI PM 視角（So What?）
對 AI PM 的實質建議：若企業正在建構多模型（Multi-model）架構，LiteLLM 是標準的基礎設施選型，能大幅降低團隊的整合成本與 TCO。但在升級與維運時，需建立嚴格的 Staging 驗證流程，以避免因版本更新（如依賴套件或雲端 IAM 權限變動）導致線上服務中斷。

## 建議應用場景
- 企業內部多部門共用 LLM API 的統一金鑰與預算配額管理
- 自動化負載平衡與模型降級（Fallbacks），當 OpenAI 故障時無縫切換至 Anthropic 或開源模型
- 集中化記錄所有 LLM 請求的成本、Token 用量與資安稽核日誌
- 多模型集中式閘道與負載平衡（支援 OpenAI、Anthropic、Google Gemini、AWS Bedrock 等無縫切換）
- 企業內部各部門的 AI 專案虛擬金鑰配發與即時成本/預算控管

## 導入風險與治理提醒
需注意開源版本的更新頻率與升級相依性（例如本次更新要求手動補齊特定 pip 安裝與 IAM 權限）。此外，作為企業所有 AI 流量的總入口，其高可用性（HA）部署與資安防護（防止 Gateway 本身成為漏洞）至關重要。

## 版本與追蹤歷史
- 2026-12-07: v1.114.0-dev.1 引入每金鑰與每團隊的 ITPM/OTPM 速率限制、Lens 追蹤資訊擴充及 FIPS 映像檔原生二進位掃描。
- 2026-12-09: LiteLLM v1.113.0 發布，修復 Python 3.10 與 Prisma 啟動崩潰問題，並針對 Messages API、授權路由與自訂 Guardrails 路徑進行重要調整。
- 2026-12-12: 發布 v1.113.3 版本，包含 23 個 PR，修復了 AWS Bedrock 的 web_search 呼叫與串流計費問題，並調整了計費 ledger 邏輯。

## 參考來源
- https://github.com/BerriAI/litellm/releases/tag/v1.114.0-dev.1
- https://github.com/BerriAI/litellm/releases/tag/v1.113.0
- https://github.com/BerriAI/litellm/releases/tag/v1.108.28
- https://github.com/BerriAI/litellm/releases/tag/v1.112.3
- https://github.com/BerriAI/litellm/releases/tag/v1.113.3
- https://github.com/BerriAI/litellm/releases/tag/v1.112.5
- https://github.com/BerriAI/litellm/releases/tag/v1.114.0-rc.3
