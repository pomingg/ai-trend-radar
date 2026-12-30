---
card_id: gh-nodemaven-serpmaven
name: SERP Maven
category: mcp-tool
enterprise_pillars:
- enterprise-integration
- agentic-workflows
tags:
- ai-agents
- browser-automation
- google-search
- mcp
- mcp-server
- scraper
- serp-api
pm_score: 4.1
maturity: poc-ready
deployment_mode: self-hostable
license: MIT
github_repo: nodemaven/serpmaven
github_stars: 172
primary_url: https://github.com/nodemaven/serpmaven
first_seen: '2026-12-30'
last_updated: '2026-12-30'
---

# SERP Maven

> **TL;DR**：這是一套基於真實 Chrome 瀏覽器與住宅代理（Residential Proxy）的自架版 Google 搜尋爬蟲與 SERP API 替代方案。核心突破在於原生支援 MCP（Model Context Protocol）伺服器，讓 AI 代理（AI Agents）能直接存取即時的 Google 搜尋結果並輸出乾淨的 JSON。

- **主連結**：[https://github.com/nodemaven/serpmaven](https://github.com/nodemaven/serpmaven)
- **PM 評分**：`4.1 / 5.0` | **成熟度**：`poc-ready` | **部署模式**：`self-hostable` | **授權**：`MIT`

## 解決的企業痛點
企業在開發 AI 代理或自動化工作流時，若依賴傳統商業 SERP API 往往面臨高昂的訂閱成本，而直接以純 HTTP 進行網頁爬蟲則極易遭到 Google 封鎖、遭遇驗證碼（Captcha）或回傳錯誤的空結果。SERP Maven 解決了高成本、易被封鎖與 AI 代理無法輕易取得即時網路資訊的痛點。

## 技術優劣勢與評測對比
優勢：
1. 成本優勢：自架方案大幅降低對第三方昂貴 SERP API 的依賴。
2. 高成功率與效能：採用真實 Chrome 瀏覽器（透過 Patchright）與預熱機制（Warm Proxy IP），單次搜尋耗時僅約 1.4 秒。
3. AI 原生整合：內建 MCP 伺服器與 HTTP API，無縫對接主流 AI 代理工具。
4. 防護機制：具備「中毒結果保護」（Poisoned results protection），能自動偵測並替換受污染的代理 IP。

劣勢/限制：
1. 硬體與維運門檻：需自行維護代理伺服器（Residential Proxy）資源與 Headless Chrome 運行環境。
2. 維護成本：Google 經常更新前端與反爬蟲機制，自架爬蟲需持續關注上游維護與更新。

## 應用場景的變化（Before → After）
過去（Before）：企業 AI 應用若需即時網路資訊，必須綁定計費昂貴的商業 SERP API，或是自行開發極易失效且常被 Google 阻擋的傳統爬蟲，導致 AI 代理在處理聯網任務時成本高昂且不穩定。
現在（After）：透過 SERP Maven 的自架架構與 MCP 支援，企業能以極低成本讓 AI 代理直接呼叫即時 Google 搜尋，取得結構化 JSON（包含廣告、AI Overview、在地結果等），使自主研究、即時資訊檢索與競品監控等 agentic 應用變得高度可行。

## 企業 AI PM 視角（So What?）
對 AI PM 而言，此工具提供了一個高成本效益的架構選項，適合需要大量、頻繁進行 Google 搜尋的內部 AI 代理系統。在技術選型上，若企業重視資料隱私、希望擺脫第三方 API 訂閱黑洞，且具備基本的容器化維運能力，引入此工具可顯著壓低 TCO。然而團隊必須評估維護代理 IP 連線品質與反爬蟲對策的人力成本。

## 建議應用場景
- AI 代理即時聯網檢索與事實查核
- 企業競品動態與市場輿情自動化監控
- 自動化行銷研究與 SERP 排名資料庫建立

## 導入風險與治理提醒
1. 法規與合規風險：大規模抓取 Google 搜尋結果可能違反其服務條款（ToS），需評估法律與業務風險。
2. 代理品質與成本：高度依賴住宅代理（Residential Proxy）的穩定性與連線品質，若代理 IP 遭到標記可能導致爬取失敗。
3. 開源授權：採用 MIT 授權，商用相對友善，但底層執行的瀏覽器自動化與代理服務仍需合規管理。

## 版本與追蹤歷史
- 2026-12-30: 發布 v0.1 版本，整合真實 Chrome 瀏覽器自動化、混合模式請求、中毒結果保護及原生 MCP 伺服器支援。

## 參考來源
- https://github.com/nodemaven/serpmaven
