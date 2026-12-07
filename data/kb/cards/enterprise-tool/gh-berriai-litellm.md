---
card_id: gh-berriai-litellm
name: LiteLLM Gateway
category: enterprise-tool
enterprise_pillars:
- models-and-tco
- governance-security-eval
tags:
- ai-gateway
- cost-management
- enterprise-governance
- gateway
- litellm
- llm-proxy
- rate-limit
- rate-limiting
pm_score: 4.4
maturity: production-ready
deployment_mode: self-hostable
license: unknown
github_repo: BerriAI/litellm
github_stars: 0
primary_url: https://github.com/BerriAI/litellm/releases/tag/v1.114.0-dev.1
first_seen: '2026-12-07'
last_updated: '2026-12-07'
---

# LiteLLM Gateway

> **TL;DR**：LiteLLM 是一個開源的 AI 閘道器（AI Gateway），提供統一的 OpenAI 格式介面以調用超過 100 種大型語言模型。本次版本更新重點在於支援每金鑰與每團隊的每分鐘輸入/輸出 Token 限制（ITPM/OTPM）及安全合規增強。

- **主連結**：[https://github.com/BerriAI/litellm/releases/tag/v1.114.0-dev.1](https://github.com/BerriAI/litellm/releases/tag/v1.114.0-dev.1)
- **PM 評分**：`4.4 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`self-hostable` | **授權**：`未註明`

## 解決的企業痛點
解決企業在多模型調用時面臨的 API 格式分歧、成本控制困難、無法精細化管理不同團隊或應用的 Token 用量限制，以及缺乏統一資安與審計追蹤的痛點。

## 技術優劣勢與評測對比
優勢：支援 100+ LLM 提供商、提供統一的 OpenAI Drop-in 相容介面、具備高效能（P95 延遲 8ms @ 1k RPS）、新增細粒度的 ITPM/OTPM 速率限制與虛擬金鑰別名追蹤。劣勢/限制：作為中央閘道器若發生單點故障（SPOF）將影響全企業的 LLM 呼叫，需自行部署高可用架構（如結合 Redis 與負載平衡）。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After）：過去企業各部門串接不同 LLM 需要維護多套 SDK、各自談判額度且難以防範突發的超量帳單；現在透過 LiteLLM 閘道器，企業能集中管理虛擬金鑰、設定嚴格的每分鐘 Token 上限（ITPM/OTPM），並自動進行成本分攤與追蹤。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發（So What?）：對於採用多模型策略（Multi-LLM Strategy）的企業，部署 LiteLLM Gateway 可以大幅降低工程整合成本，並透過精細的速率限制（Rate Limiting）與審計日誌有效掌控 TCO 與合規風險。

## 建議應用場景
- 企業內部多部門共用 LLM 的統一帳號與 Token 額度控管
- 多模型架構下的負載平衡與故障備援（Fallback）
- 開發者虛擬金鑰（Virtual Keys）發放與成本追蹤審計

## 導入風險與治理提醒
需注意自架閘道器的穩定性與資安防護（如 Docker 映像檔簽章驗證與 FIPS 合規掃描），並妥善管理後端資料庫與 Redis 快取以避免憑證洩漏或服務中斷。

## 版本與追蹤歷史
- 2026-12-07: v1.114.0-dev.1 引入每金鑰與每團隊的 ITPM/OTPM 速率限制、Lens 追蹤資訊擴充及 FIPS 映像檔原生二進位掃描。

## 參考來源
- https://github.com/BerriAI/litellm/releases/tag/v1.114.0-dev.1
