---
card_id: nubank-mcp-server
name: Nubank MCP Server
category: mcp-tool
enterprise_pillars:
- agentic-workflows
- enterprise-integration
tags:
- agent
- agentic-workflows
- api-integration
- banking
- fintech
- mcp
- security
pm_score: 4.6
maturity: poc-ready
deployment_mode: cloud-api
license: unknown
github_repo: ''
github_stars: 0
primary_url: https://nu-mcp.nubank.com.br/?lang=en
first_seen: '2026-12-16'
last_updated: '2026-12-16'
---

# Nubank MCP Server

> **TL;DR**：巴西純網銀巨頭 Nubank 推出的 Model Context Protocol (MCP) 伺服器，讓 ChatGPT、Claude 等 AI 代理能安全存取銀行帳戶、查詢餘息與發起 Pix 電子支付。透過標準化協議與嚴格的授權控管，開啟金融 Agentic Workflows 的新浪潮。

- **主連結**：[https://nu-mcp.nubank.com.br/?lang=en](https://nu-mcp.nubank.com.br/?lang=en)
- **PM 評分**：`4.6 / 5.0` | **成熟度**：`poc-ready` | **部署模式**：`cloud-api` | **授權**：`未註明`

## 解決的企業痛點
解決了 AI 代理無法安全與具體金融核心系統互動、無法在符合資安合規下執行真實交易（如結帳、付款）的痛點，並兼顧使用者對資產自主權與防詐騙的疑慮。

## 技術優劣勢與評測對比
技術優劣勢與實測對比（繁體中文）：
- 優勢：採用開放標準 (MCP)，相容多主流 AI 工具（ChatGPT, Claude 等）；具備端到端雙重防護機制（AI 僅能發起、用戶須在銀行 App 輸入密碼/手動點擊同意）；支援自訂每日及單筆金額上限。
- 劣勢/限制：目前僅限巴西境內 Nubank 個人用戶；應用範圍受限，僅支援線上商店 Pix 購物付款，無法轉帳給個人或辦理貸款；高度依賴用戶手動介入審核，尚未實現全自動（Full-Auto）代理工作流。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After）：
- Before：用戶在 AI 助手詢問消費建議或比價後，必須手動切換至銀行 App、複製金額、貼上帳號完成付款，體驗斷層。
- After：用戶直接對 AI 說「幫我買這個」，AI 透過 MCP 協議向 Nubank 請求付款授權，用戶手機跳出推播審核，點擊後即可無縫結帳，實現真正的「對話即商務（Chat-to-Commerce）」。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發（So What?）：此案示範了傳統金融機構如何安全擁抱 Agentic AI。未來企業不需為每家 LLM 開發專屬外掛，透過推出標準的 MCP 伺服器即可讓任何 AI 代理接入業務。在架構上必須堅持「Human-in-the-loop（人在迴路中）」授權與零信任原則，才能在自動化與資安之間取得平衡。

## 建議應用場景
- 對話式購物與智慧結帳（Chat-to-Commerce）
- 個人化財務管理與消費分析（例如：AI 自動分析本月餐飲花費並協助支付帳單）
- 企業或金融機構的 Agentic 服務標準化接入（透過 MCP 建立安全通路）

## 導入風險與治理提醒
涉及敏感個人金融數據與金流操作，必須嚴格遵守各地金融監管法規（如 Open Banking 規範）。風險包含提示詞隱碼攻擊（Prompt Injection）誘發未授權交易，因此「每次交易皆須用戶手動 App 審核」及「嚴格限縮 API 權限範圍」是不可或缺的治理機制。

## 版本與追蹤歷史
- 2026-12-16: Nubank 推出官方 MCP 伺服器支援計畫，開放用戶登記試用。

## 參考來源
- https://nu-mcp.nubank.com.br/?lang=en
