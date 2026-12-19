---
card_id: harbor-on-gemini-platform
name: Harbor on Gemini Platform
category: governance-eval
enterprise_pillars:
- governance-security-eval
- ai-engineering
tags:
- agent-evaluation
- atif
- evaluation
- gemini
- governance
- gvisors
- harbor
- sandbox
pm_score: 4.8
maturity: poc-ready
deployment_mode: cloud-api
license: unknown
github_repo: ''
github_stars: 0
primary_url: https://developers.googleblog.com/evaluating-sandbox-agents-with-harbor-on-gemini-platform/
first_seen: '2026-12-19'
last_updated: '2026-12-19'
---

# Harbor on Gemini Platform

> **TL;DR**：結合 Managed Harbor 沙盒與 Gemini 平台的企業級 Agent 評估服務，透過 gVisor 隔離環境與確定性測試腳本，解決 AI Agent 修改環境狀態後的真實性驗證難題。

- **主連結**：[https://developers.googleblog.com/evaluating-sandbox-agents-with-harbor-on-gemini-platform/](https://developers.googleblog.com/evaluating-sandbox-agents-with-harbor-on-gemini-platform/)
- **PM 評分**：`4.8 / 5.0` | **成熟度**：`poc-ready` | **部署模式**：`cloud-api` | **授權**：`未註明`

## 解決的企業痛點
企業導入 AI Agent 進行檔案修改、資料庫操作或程式碼部署時，傳統僅檢查最終回覆或軌跡（Trajectory）無法確保結果正確。該工具解決了環境狀態無法驗證、缺乏可重現的起始環境、以及軌跡評估與結果檢驗脫節的痛點。

## 技術優劣勢與評測對比
優勢：1. 結合 gVisor 沙盒提供隔離、無副作用的執行環境；2. 支援開源 Harbor 任務格式與 ATIF（Agent Trajectory Interchange Format），具備高度可攜性（一次編寫，到處執行）；3. 同時支援「結果檢查（Outcome Check）」與「軌跡評判（Trajectory Judge）」。劣勢/限制：1. 需編寫額外的 Dockerfile、測試腳本與任務描述檔，初始任務製作成本較高；2. 目前處於 Public Preview 階段，企業全面導入生產環境前需評估 GCP 相關基礎設施成本與相容性。

## 應用場景的變化（Before → After）
Before: 企業測試 AI Agent 時，多半只能憑對話紀錄或指令日誌猜測成效，對於實際改動的檔案或資料庫是否正確無從驗證，且難以標準化評測流程。After: 透過 Harbor 在安全沙盒中自動化執行任務，結合確定性測試腳本與版本化資料集，讓企業能夠量化評估 Agent 的執行能力，並將每次 rollout 轉化為模型訓練或改善的依據。

## 企業 AI PM 視角（So What?）
對 AI PM 而言，這項工具確立了高風險 Agent 產品上線前的評測標竿。建議在導入高自主性 Agent（如程式碼助理、自動化財報審計）時，應建立基於 Harbor/ATIF 規格的內部評測管線（Evaluation Pipeline），以確保合規性與產出品質，同時降低非預期動作帶來的企業風險。

## 建議應用場景
- 自動化財報與多幣別發票審計 Agent 的精準度驗證
- 企業內部軟體工程 Agent（如自動修復 Bug 或發布程式碼）的安全沙盒測試
- 利用 Agent 執行記錄（rollout）作為強化學習（RL）或模型微調的訓練數據集

## 導入風險與治理提醒
沙盒環境雖有 gVisor 隔離，但在企業雲端專案中執行外部開源任務時仍需注意資安防護與資源配額管理；需留意公開預覽階段（Public Preview）的 API 變動與資料隱私條款。

## 版本與追蹤歷史
- 2026-12-19: Google 宣布於 Gemini 平台評估服務中推出 Managed Harbor 沙盒評估的 Public Preview 版本。

## 參考來源
- https://developers.googleblog.com/evaluating-sandbox-agents-with-harbor-on-gemini-platform/
