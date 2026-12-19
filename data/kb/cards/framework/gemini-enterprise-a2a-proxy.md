---
card_id: gemini-enterprise-a2a-proxy
name: Gemini Enterprise A2A Proxy
category: framework
enterprise_pillars:
- enterprise-integration
- agentic-workflows
tags:
- a2a
- agent2agent
- agentic workflows
- enterprise
- enterprise integration
- gcp
- gemini
- gemini enterprise
pm_score: 4.8
maturity: production-ready
deployment_mode: cloud-api
license: unknown
github_repo: ''
github_stars: 0
primary_url: https://developers.googleblog.com/beyond-the-chat-window-calling-gemini-enterprise-agents-with-a2a/
first_seen: '2026-12-19'
last_updated: '2026-12-19'
---

# Gemini Enterprise A2A Proxy

> **TL;DR**：透過 Gemini Enterprise 內建的託管式 A2A（Agent2Agent）代理架構，企業外部應用、自定義入口網站與多 Agent 協調器可以直接調用已註冊的聊天 Agent。免去自行架設獨立 A2A 伺服器的負擔，同時保有集中式權限管控與治理能力。

- **主連結**：[https://developers.googleblog.com/beyond-the-chat-window-calling-gemini-enterprise-agents-with-a2a/](https://developers.googleblog.com/beyond-the-chat-window-calling-gemini-enterprise-agents-with-a2a/)
- **PM 評分**：`4.8 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`cloud-api` | **授權**：`未註明`

## 解決的企業痛點
解決了企業在部署 AI Agent 後，內部其他應用（如 ServiceNow、Slack 機器人、自定義內部 Portal）若想呼叫該 Agent，往往被迫重複部署與維護副本，或者直接繞過企業集中化治理與存取控制（IAM）的安全隱患。

## 技術優劣勢與評測對比
優勢：
1. 無需額外架設與維護獨立的 A2A 伺服器，降低維運成本。
2. 原生支援 A2A 0.3.0 協議（HTTP+JSON），提供同步發送（message:send）、串流（message:stream）與自動生成 AgentCard（/v1/card）端點。
3. 自動繼承 Gemini Enterprise 的集中式共用控制、可觀測性與最小特權 IAM 治理。
劣勢/限制：
1. 高度繫結於 Google Cloud Gemini Enterprise 生態系。
2. 若使用舊有的 v1 streamAssist API 針對自定義 ADK/A2A/Dialogflow 代理，會觸發互動式規劃器的確認中斷，開發團隊必須正確切換至專屬的 A2A 代理端點以確保自動化順暢。

## 應用場景的變化（Before → After）
Before：企業內部各部門（如客服、IT 服務台、工程團隊）各自為政，想要在 Slack、內部系統或工作流中串接已註覺的 AI Agent，必須寫程式重構或架設獨立的 A2A 伺服器，且常因繞過總控台而失去企業級資安與存取控制。
After：透過託管式 A2A 代理，外部系統與多 Agent 協調器可直接安全地透過標準 HTTPS 呼叫 Gemini Enterprise 內的 Agent，實現跨系統的自動化工作流（如 P1 事故自動觸發 SLA 稽核 Agent）。

## 企業 AI PM 視角（So What?）
對 AI PM 而言，這大幅降低了「AI Agent 跨系統整合」的架構複雜度與 TCO。在產品選型上，若企業已採用 Gemini Enterprise，不需再浪費資源自建中介 A2A 網關。團隊應直接利用此託管架構，統一落實最小特權原則（Least-Privilege IAM），加速 Agentic Workflows 的落地。

## 建議應用場景
- 自動化 IT 服務台與事件回應（如在 ServiceNow 開啟 P1 事故時自動觸發 SLA 稽核 Agent）
- 透過 Slack 或 Microsoft Teams 機器人直接調用企業知識庫與自定義 ADK Agent
- 在企業自定義的內部入口網站（Portal）中嵌入具備即時串流回應的智慧代理 UI
- 多 Agent 協調器（Multi-Agent Orchestrator）將 Gemini Enterprise 註冊的 Agent 作為遠端子代理（Sub-agent）進行調用

## 導入風險與治理提醒
需嚴格落實 Google Cloud IAM 最小特權原則，確保外部應用調用時僅具備對應 Agent 的存取權限；同時需注意 A2A 協議版本的相容性（如 0.3.0 標準與 v1 streamAssist 的行為差異），避免權限繞過或非預期的互動確認中斷。

## 版本與追蹤歷史
- 2026-12-19: 介紹 Gemini Enterprise 內建 A2A 0.3.0 代理架構，支援透過標準 HTTP+JSON 端點直接從外部應用調用已註冊 Agent。

## 參考來源
- https://developers.googleblog.com/beyond-the-chat-window-calling-gemini-enterprise-agents-with-a2a/
