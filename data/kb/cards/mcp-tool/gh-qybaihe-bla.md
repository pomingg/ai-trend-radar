---
card_id: gh-qybaihe-bla
name: BLA (Blind LLM Agents)
category: mcp-tool
enterprise_pillars:
- governance-security-eval
- agentic-workflows
tags:
- adversarial-ai
- ai-security
- binary-protection
- mcp
- reverse-engineering
pm_score: 4.75
maturity: production-ready
deployment_mode: self-hostable
license: MIT
github_repo: qybaihe/bla
github_stars: 8999
primary_url: https://github.com/qybaihe/bla
first_seen: '2026-12-19'
last_updated: '2026-12-19'
---

# BLA (Blind LLM Agents)

> **TL;DR**：BLA 是一款開源的藍隊防禦 MCP 伺服器與 CLI 工具，專門用於保護企業軟體資產（如 JS/TS、Electron、WASM、Python、SQLite、GGUF 模型與 Android DEX）免受逆向工程 AI Agent 的自動化攻擊。透過引入有毒資料、耗盡資源與幻覺機制，大幅增加 AI 逆向工程的成本。

- **主連結**：[https://github.com/qybaihe/bla](https://github.com/qybaihe/bla)
- **PM 評分**：`4.75 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`self-hostable` | **授權**：`MIT`

## 解決的企業痛點
隨著 Claude Code、Cursor 等具備強大程式碼理解與自動化逆向工程能力的 AI Agent 興起，企業的智財權、演算法模型（Safetensors/GGUF）及專有軟體發布物面臨被極低成本大規模破解、反編譯與窺探的嚴重威脅。

## 技術優劣勢與評測對比
優勢：支援高達 26 種格式（含 Electron ASAR、WASM、SQLite、Android DEX 等），提供 31 種防禦工具與 MCP 整合，透過模擬影子狀態機與資源耗盡策略，可對 AI 逆向代理產生顯著的 Token 放大與混淆效果。劣勢/限制：防禦效果取決於配置的資源閾值與目標格式，且若攻擊者手動提高預算或進行針對性繞過仍可能突破，需搭配常態性資安防護使用。

## 應用場景的變化（Before → After）
Before：企業釋出的 Electron 應用、WASM 模組或本地 AI 模型（GGUF），容易被攻擊者的 AI 逆向工程代理（REA）在短時間內自動解包、逆向並還原原始邏輯，防守方成本極高。After：部署 BLA 後，AI 逆向工具在解析專有資產時會遭遇大量無效路徑、記憶體耗盡與幻覺干擾，使得自動化逆向的成本和 Token 消耗呈倍數暴增，達到經濟上的不合算（Make Reverse Engineering Bankrupt Again）。

## 企業 AI PM 視角（So What?）
對於發布桌面端、邊緣運算二進位檔或本地 AI 模型的企業，將 BLA 納入 CI/CD 發布流水線（透過 `bla harden .`）已成為對抗 AI 時代逆向工程的重要防線，能有效提升資產被自動化竊取的門檻。

## 建議應用場景
- 保護 Electron 桌面應用程式的 ASAR 封包與原始碼不被 AI 輕易還原
- 保護部署於邊緣或本地的 GGUF / Safetensors 模型與專有權重檔案
- 防範自動化程式碼審查與逆向 AI Agent 對企業專有 WASM 或 Native 二進位檔的分析

## 導入風險與治理提醒
屬於防禦性工具，僅限用於企業合法擁有或有權修改與分發的軟體資產；需注意過度強化的防禦設定亦可能對合法應用的效能或正常載入造成影響，建議在發布前進行完整測試。

## 版本與追蹤歷史
- 2026-12-19: v3.10.15 發布，強化 16 個基準測試目標的跨平台藍隊防禦能力與 MCP 整合。

## 參考來源
- https://github.com/qybaihe/bla
