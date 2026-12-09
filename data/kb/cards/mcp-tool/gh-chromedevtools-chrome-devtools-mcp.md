---
card_id: gh-chromedevtools-chrome-devtools-mcp
name: Chrome DevTools MCP
category: mcp-tool
enterprise_pillars:
- agentic-workflows
- ai-engineering
tags:
- browser-automation
- chrome-devtools
- coding-agent
- debugging
- mcp
- puppeteer
pm_score: 4.25
maturity: production-ready
deployment_mode: self-hostable
license: Apache-2.0
github_repo: ChromeDevTools/chrome-devtools-mcp
github_stars: 62711
primary_url: https://github.com/ChromeDevTools/chrome-devtools-mcp
first_seen: '2026-12-09'
last_updated: '2026-12-09'
---

# Chrome DevTools MCP

> **TL;DR**：這是一個透過 Model Context Protocol（MCP）將 Chrome DevTools 能力賦予 AI 程式碼 Agent 的官方伺服器工具。核心突破在於讓 AI 能夠直接控制、檢測、除錯並分析即時瀏覽器中的網頁效能與網路請求。

- **主連結**：[https://github.com/ChromeDevTools/chrome-devtools-mcp](https://github.com/ChromeDevTools/chrome-devtools-mcp)
- **PM 評分**：`4.25 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`self-hostable` | **授權**：`Apache-2.0`

## 解決的企業痛點
解決了 AI 程式碼 Agent 在進行前端開發、網頁自動化或端對端（E2E）測試時，無法「看見」網頁實際渲染畫面、無法取得即時瀏覽器 Console 錯誤、無法檢視網路請求以及無法分析效能瓶頸的盲點。

## 技術優劣勢與評測對比
優勢：1. 官方維護且基於成熟的 Puppeteer 與 Chrome DevTools 核心，穩定度高；2. 支援源對應（Source-mapped）的堆疊追蹤，便於精準除錯；3. 整合 CrUX API 提供真實使用者效能數據。劣勢/限制：1. 僅官方支援 Google Chrome 與 Chrome for Testing，其他 Chromium 瀏覽器可能行為異常；2. 會將瀏覽器實體內容暴露給 MCP 客戶端，有潛在的敏感資料外洩風險；3. 預設會收集工具調用等使用統計資料。

## 應用場景的變化（Before → After）
Before：AI 寫完前端程式碼後無法驗證渲染結果，工程師必須手動開啟瀏覽器、打開 DevTools 查看 Console 錯誤或網路封包，反覆除錯耗時費力。After：AI 程式碼 Agent 可以自主啟動瀏覽器、執行操作、即時攔截並分析錯誤、提取效能追蹤（Traces），實現全自動的前端開發與端對端除錯循環。

## 企業 AI PM 視角（So What?）
對 AI PM 而言，這大幅提升了內部 AI 協作工具（如 Cursor、Claude Code、GitHub Copilot）在前端與 Web 應用開發專案上的實戰價值。建議在導入時必須規範瀏覽器端點的資安防護與隱私遮罩，避免 AI 代理在測試環境中無意間讀取並傳輸敏感企業資料。

## 建議應用場景
- 前端 AI 程式碼 Agent 的網頁端對端（E2E）自動化測試與除錯
- 網頁應用程式的效能瓶頸自動分析與優化建議
- AI 驅動的網頁爬蟲與複雜互動流程自動化

## 導入風險與治理提醒
需注意瀏覽器實體內的內容會被曝露給 MCP 客戶端，若在內部測試含有商業機密的網頁時，應嚴格評估資料隱私；同時建議在企業環境中透過環境變數主動關閉使用統計收集（--no-usage-statistics）與效能 CrUX 數據傳輸。

## 版本與追蹤歷史
- 2026-12-09: 官方釋出基於 MCP 架構的 Chrome DevTools 整合伺服器，賦予主流 AI Coding Agent 原生瀏覽器操控與除錯能力。

## 參考來源
- https://github.com/ChromeDevTools/chrome-devtools-mcp
