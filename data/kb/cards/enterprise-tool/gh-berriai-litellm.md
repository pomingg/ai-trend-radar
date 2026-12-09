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
- enterprise-ai
- enterprise-governance
- gateway
- litellm
- llm-proxy
- multimodel
pm_score: 4.65
maturity: production-ready
deployment_mode: self-hostable
license: unknown
github_repo: BerriAI/litellm
github_stars: 0
primary_url: https://github.com/BerriAI/litellm/releases/tag/v1.113.0
first_seen: '2026-12-07'
last_updated: '2026-12-09'
---

# LiteLLM

> **TL;DR**：LiteLLM 是一個開源的企業級 AI 閘道器與統一 API 呼叫工具，支援超過 100 種大型語言模型。本次 v1.113.0 版本帶來了大量的企業級網关修復與安全性改進。

- **主連結**：[https://github.com/BerriAI/litellm/releases/tag/v1.113.0](https://github.com/BerriAI/litellm/releases/tag/v1.113.0)
- **PM 評分**：`4.65 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`self-hostable` | **授權**：`未註明`

## 解決的企業痛點
解決企業在導入多模型（OpenAI、Anthropic、Gemini、Bedrock等）時，必須維護多種不同的 SDK、身分驗證模式與請求格式的混亂；同時解決企業端對 API 金鑰管理、成本追蹤、負載平衡與自訂防護欄（Guardrails）的治理痛點。

## 技術優劣勢與評測對比
優勢：1. 提供統一的 OpenAI 格式 API，切換模型不需重寫程式碼；2. 高效能架構支援 1k RPS 下僅 8ms P95 延遲；3. 內建虛擬金鑰（Virtual Keys）、支出追蹤與管理儀表板。劣勢/限制：1. 頻繁的大版本更新可能伴隨 Breaking Changes（如本次需手動調整 Messages API 參數與授權路由）；2. 自建維運需負擔資料庫（如 Prisma）與代理伺服器的穩定性監控成本。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After）：過去企業若要切換 LLM 供應商或實作多模型備援（Fallback），工程團隊必須重構大量程式碼並適應各家相異的 SDK。透過 LiteLLM 閘道器，企業能以統一的 OpenAI 格式呼叫百種模型，並集中管理速率限制、預算控制與資安審核。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發：LiteLLM 是實踐 FinOps（成本控管）與 Multi-LLM 策略的核心基礎設施。導入時需注意版本升級帶來的相容性調整（如 API 參數調整與路由白名單），建議在非生產環境完整測試後再進行版號更新。

## 建議應用場景
- 多模型集中式閘道與負載平衡（支援 OpenAI、Anthropic、Google Gemini、AWS Bedrock 等無縫切換）
- 企業內部各部門的 AI 專案虛擬金鑰配發與即時成本/預算控管
- 結合自訂防護欄（Guardrails）進行 LLM 輸入輸出內容的安全審查與合規過濾
- 企業內部多部門共用 LLM 的統一帳號與 Token 額度控管
- 多模型架構下的負載平衡與故障備援（Fallback）

## 導入風險與治理提醒
需注意自架代理伺服器與關聯資料庫（如 PostgreSQL/Prisma）的高可用性與資安防護；定期關注版號升級公告，以避免 Breaking Changes 導致生產環境服務中斷。

## 版本與追蹤歷史
- 2026-12-07: v1.114.0-dev.1 引入每金鑰與每團隊的 ITPM/OTPM 速率限制、Lens 追蹤資訊擴充及 FIPS 映像檔原生二進位掃描。
- 2026-12-09: LiteLLM v1.113.0 發布，修復 Python 3.10 與 Prisma 啟動崩潰問題，並針對 Messages API、授權路由與自訂 Guardrails 路徑進行重要調整。

## 參考來源
- https://github.com/BerriAI/litellm/releases/tag/v1.114.0-dev.1
- https://github.com/BerriAI/litellm/releases/tag/v1.113.0
- https://github.com/BerriAI/litellm/releases/tag/v1.108.28
- https://github.com/BerriAI/litellm/releases/tag/v1.112.3
