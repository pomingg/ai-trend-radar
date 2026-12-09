---
card_id: amazon-bedrock-agentcore-policy-guardrails
name: Amazon Bedrock AgentCore Policy Guardrails
category: governance-eval
enterprise_pillars:
- governance-security-eval
- agentic-workflows
tags:
- agentcore
- bedrock
- gateway
- governance
- guardrails
- safety
- security
pm_score: 4.8
maturity: production-ready
deployment_mode: cloud-api
license: unknown
github_repo: ''
github_stars: 0
primary_url: https://aws.amazon.com/blogs/machine-learning/enforce-content-safety-with-guardrails-with-policy-in-amazon-bedrock-agentcore/
first_seen: '2026-12-09'
last_updated: '2026-12-09'
---

# Amazon Bedrock AgentCore Policy Guardrails

> **TL;DR**：透過 Amazon Bedrock AgentCore 網關在不改動代理程式碼的情況下，原生結合 Guardrails 強制執行內容安全防護。核心突破在於將內容安全與存取控制整合至閘道層。

- **主連結**：[https://aws.amazon.com/blogs/machine-learning/enforce-content-safety-with-guardrails-with-policy-in-amazon-bedrock-agentcore/](https://aws.amazon.com/blogs/machine-learning/enforce-content-safety-with-guardrails-with-policy-in-amazon-bedrock-agentcore/)
- **PM 評分**：`4.8 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`cloud-api` | **授權**：`未註明`

## 解決的企業痛點
解決了企業在部署 AI 代理與工具時，內容安全與提示詞防護（如惡意注入、個資外洩、暴力內容）散落在各個代理程式碼中難以統一管理、修改成本高的痛點。

## 技術優劣勢與評測對比
優勢：1. 無需修改代理程式碼（Zero-code change for agents），降低開發與維護負擔；2. 於閘道邊界（Gateway boundary）攔截，在請求到達模型或工具前即時阻斷；3. 深度整合 Amazon Bedrock Guardrails，支援內容過濾、提示詞安全與敏感資訊偵測。劣勢：高度綁定 AWS 雲端生態系與 Amazon Bedrock 服務，無法輕易遷移至地端或多雲架構。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After）：過去企業需在每個 AI 代理（Agent）與工具（Tool）程式碼中各自實作安全檢查邏輯，導致程式碼臃腫且漏洞百出；現在透過 AgentCore Gateway 的 Policy 引擎，可在基礎設施邊界統一攔截不安全輸入與敏感輸出。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發：在規劃企業級 Agent 架構時，資安與內容審查應交由中介層（Gateway/Policy Engine）統一處理，而非下放至應用程式端，以確保企業資安政策的一致性並大幅降低 TCO。

## 建議應用場景
- 企業內部多代理（Multi-Agent）系統的統一資安閘道防護
- 防止對話代理遭惡意提示詞注入（Prompt Injection）與機密外洩
- 自動過濾工具（Tool/MCP）呼叫前後的暴力、仇恨言論與 US SSN 等敏感個資

## 導入風險與治理提醒
依賴 AWS Bedrock 服務可用性與策略引擎配置；若閾值設定過嚴可能導致合法請求遭誤攔（False Positive），需搭配日誌記錄（Log deliveries）持續調校與稽核。

## 版本與追蹤歷史
- 2026-12-09: 介紹如何在 Amazon Bedrock AgentCore 中透過 Policy 與原生 Guardrails 強化代理與工具的內容安全。

## 參考來源
- https://aws.amazon.com/blogs/machine-learning/enforce-content-safety-with-guardrails-with-policy-in-amazon-bedrock-agentcore/
