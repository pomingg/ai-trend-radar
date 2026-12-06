---
card_id: gh-ratel-ai-ratel
name: Ratel
category: agent-skill
enterprise_pillars:
- governance-security-eval
- ai-engineering
tags:
- agent-trace
- agent-traces
- ai-agents
- evals
- harness
- observability
- self-hosted
- self-improvement
pm_score: 4.6
maturity: poc-ready
deployment_mode: self-hostable
license: MIT
github_repo: ratel-ai/ratel
github_stars: 585
primary_url: https://github.com/ratel-ai/ratel
first_seen: '2026-12-06'
last_updated: '2026-12-06'
---

# Ratel

> **TL;DR**：Ratel 是一個專為 AI Agent 設計的自我優化層與診斷平台。透過分析執行軌跡與工具互動，自動診斷錯誤並在上線前執行評估。

- **主連結**：[https://github.com/ratel-ai/ratel](https://github.com/ratel-ai/ratel)
- **PM 評分**：`4.6 / 5.0` | **成熟度**：`poc-ready` | **部署模式**：`self-hostable` | **授權**：`MIT`

## 解決的企業痛點
解決了企業在導入 AI Agent 時，黑盒子運行導致難以追蹤失敗原因、缺乏系統化評測工具，以及將敏感對話數據上傳第三方平台的資安隱憂。

## 企業 AI PM 視角（So What?）
大幅降低 AI Agent 開發團隊的除錯成本與運維門檻。採用單一應用與 Postgres 的輕量架構，資料完全留在地端，兼顧開發效率與企業資安合規需求。

## 建議應用場景
- 企業內部客服與自動化助手上線前的迴歸測試與評估
- 生產環境中 AI Agent 執行失敗與工具呼叫錯誤的自動診斷
- Agent 意圖圖譜與對話主題分析以優化提示詞工程

## 導入風險與治理提醒
需要 Docker 與 Postgres 基礎設施維護；若啟用模型分析功能需妥善管理 API 金鑰或配置地端模型，避免資料外洩。

## 版本與追蹤歷史
- 2026-12-06: 推出基於 Docker 快速安裝與自我主機部署的 AI Agent 診斷與自我優化平台。

## 參考來源
- https://github.com/ratel-ai/ratel
