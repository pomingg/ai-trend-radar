---
card_id: semantic-governance-policies-for-ai-agents
name: Semantic Governance Policies for AI Agents
category: governance-eval
enterprise_pillars:
- governance-security-eval
- agentic-workflows
tags:
- agent
- ai agents
- gemini
- guardrails
- intent hijacking
- intent-hijacking
- prompt injection
- security
pm_score: 4.8
maturity: poc-ready
deployment_mode: cloud-api
license: unknown
github_repo: ''
github_stars: 0
primary_url: https://developers.googleblog.com/did-the-user-ask-for-this-securing-ai-agents-against-intent-hijacking-with-semantic-governance-policies/
first_seen: '2026-12-06'
last_updated: '2026-12-06'
---

# Semantic Governance Policies for AI Agents

> **TL;DR**：這是一項透過語義治理政策（Semantic Governance）防範 AI 代理遭受間接提示詞注入與意圖劫持的防禦機制。透過在 Agent Gateway 中驗證每個工具呼叫是否符合使用者原始意圖，將 AgentDojo 基準測試的攻擊成功率從 48.7% 降至 0.9%。

- **主連結**：[https://developers.googleblog.com/did-the-user-ask-for-this-securing-ai-agents-against-intent-hijacking-with-semantic-governance-policies/](https://developers.googleblog.com/did-the-user-ask-for-this-securing-ai-agents-against-intent-hijacking-with-semantic-governance-policies/)
- **PM 評分**：`4.8 / 5.0` | **成熟度**：`poc-ready` | **部署模式**：`cloud-api` | **授權**：`未註明`

## 解決的企業痛點
解決企業在導入 AI 代理（AI Agents）執行自動化任務時，因讀取非受信任內容（如網頁、郵件、檔案）遭受隱含指令攻擊、導致代理遭惡意劫持（如擅自轉帳或洩漏資料）的安全漏洞。

## 企業 AI PM 視角（So What?）
對 AI PM 而言，這確立了「動作前檢查（Pre-execution Tool Guardrail）」為代理架構的標準安全實踐。它能有效隔離受信任指令與非受信任資料，大幅降低企業部署自主代理的資安風險，且對正常任務的可用性影響極低（僅約 2.6% 效能損耗）。

## 建議應用場景
- 自動化財務與帳單處理系統中的防詐騙與異常交易攔截
- 企業內部 AI 助手處理外部郵件與網頁內容時的權限與意圖校驗
- 自動化客服代理調用敏感 API（如刪除帳號、修改個資）前的安全防護

## 導入風險與治理提醒
依賴 LLM Judge 進行語義審查可能帶來額外的延遲（Latency）與運算成本；同時，語義審查的誤判（False Positive）可能會阻斷部分合法的複雜代理工作流。

## 版本與追蹤歷史
- 2026-12-06: 介紹透過 Gemini 平台與 Agent Gateway 實作語義治理政策，並在 Agent Dojo 基準測試中驗證其防禦成效。

## 參考來源
- https://developers.googleblog.com/did-the-user-ask-for-this-securing-ai-agents-against-intent-hijacking-with-semantic-governance-policies/
