---
card_id: gh-microtronx-mxlore
name: mxLore
category: mcp-tool
enterprise_pillars:
- enterprise-integration
- agentic-workflows
- enterprise-rag
tags:
- claude-code
- developer-tools
- knowledge-management
- mariadb
- mcp
- mcp-server
- self-hosted
pm_score: 4.35
maturity: poc-ready
deployment_mode: self-hostable
license: NOASSERTION
github_repo: MicrotronX/mxLore
github_stars: 31
primary_url: https://github.com/MicrotronX/mxLore
first_seen: '2026-12-30'
last_updated: '2026-12-30'
---

# mxLore

> **TL;DR**：mxLore 是一個專為 AI 程式碼助理設計的自架 MCP（Model Context Protocol）伺服器，透過內建持久化知識庫與多達 46 種工具，讓 AI 代理具備跨專案的長期記憶與架構決策追蹤能力。

- **主連結**：[https://github.com/MicrotronX/mxLore](https://github.com/MicrotronX/mxLore)
- **PM 評分**：`4.35 / 5.0` | **成熟度**：`poc-ready` | **部署模式**：`self-hostable` | **授權**：`NOASSERTION`

## 解決的企業痛點
解決了 AI 程式碼助理（如 Claude Code、Cursor）無法跨對話保留專案脈絡、架構決策與除錯教訓的痛點，避免重複輸入背景資訊或因 AI 遺忘歷史規範而導致程式碼不一致。

## 技術優劣勢與評測對比
優勢：
1. 支援高達 46 種 MCP 工具與 12 種技能，並具備混合向量與全文檢索能力（MariaDB 11.6+）。
2. 隱私性極佳，透過本機代理運行（localhost/LAN），無須第三方雲端傳輸通道。
3. 支援多代理訊息交換與喚醒機制，降低閒置時的 Token 成本。
劣勢/限制：
1. 依賴特定外部基礎設施（如 MariaDB 10.6+/11.6+ 與 Node.js），安裝與環境配置門檻較高。
2. 目前授權狀態不明（NOASSERTION），且專案 Stars 較少（31顆），社群規模與長期維護成熟度仍需觀察。

## 應用場景的變化（Before → After）
Before：開發團隊每次與 AI 助理對話時，都必須重新貼上專案規範、架構圖與先前踩過的坑，且不同開發者的 AI 助理各自為政，無共享的機構記憶。
After：透過自架 mxLore 伺服器，AI 助理在啟動時即自動帶入專案歷史、架構規範與學習成果，工程師與技術主管（CTO/PM）甚至能在網頁介面或 chat 視窗中直接統一檢索與管理知識圖譜。

## 企業 AI PM 視角（So What?）
對於希望在內部落地 AI 輔助開發的團隊，mxLore 提供了一個高隱私、低成本的本地知識持久化架構方案。AI PM 可評估將其作為團隊程式碼助理的「共同大腦」，但需考量內部維護 MariaDB 與 Node.js 執行環境的維運成本。

## 建議應用場景
- 軟體開發團隊的共用專案架構與規範知識庫
- 多代理協同開發時的非同步訊息傳遞與任務追蹤
- 技術主管與 PM 透過聊天介面查詢與審核 AI 專案進展

## 導入風險與治理提醒
需注意資料庫（MariaDB）的帳密安全與本地端網路存取權限控管；授權條款標示不清（NOASSERTION），在企業正式合規審查前建議僅在內部非核心系統進行 PoC 測試。

## 版本與追蹤歷史
- 2026-12-30: 提供具備 46 種 MCP 工具、私有化部署、知識圖譜與多代理喚醒機制的初始開源版本。

## 參考來源
- https://github.com/MicrotronX/mxLore
