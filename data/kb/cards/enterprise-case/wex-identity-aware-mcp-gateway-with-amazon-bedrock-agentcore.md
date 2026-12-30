---
card_id: wex-identity-aware-mcp-gateway-with-amazon-bedrock-agentcore
name: WEX Identity-Aware MCP Gateway with Amazon Bedrock AgentCore
category: enterprise-case
enterprise_pillars:
- enterprise-integration
- agentic-workflows
tags:
- agentcore
- bedrock
- enterprise-governance
- gateway
- identity-management
- mcp
- okta
pm_score: 5.0
maturity: production-ready
deployment_mode: cloud-api
license: unknown
github_repo: ''
github_stars: 0
primary_url: https://aws.amazon.com/blogs/machine-learning/how-wex-built-a-shared-identity-aware-mcp-gateway-for-people-and-agents-with-amazon-bedrock-agentcore/
first_seen: '2026-12-30'
last_updated: '2026-12-30'
---

# WEX Identity-Aware MCP Gateway with Amazon Bedrock AgentCore

> **TL;DR**：WEX 與 AWS Professional Services 合作，利用 Amazon Bedrock AgentCore 打造具備 Okta 身份感知與授權的共享 MCP（Model Context Protocol）閘道器。解決了金融科技企業在 AI 代理與真人存取企業系統（如 Jira、GitHub、Splunk）時的身份歸屬與稽核難題。

- **主連結**：[https://aws.amazon.com/blogs/machine-learning/how-wex-built-a-shared-identity-aware-mcp-gateway-for-people-and-agents-with-amazon-bedrock-agentcore/](https://aws.amazon.com/blogs/machine-learning/how-wex-built-a-shared-identity-aware-mcp-gateway-for-people-and-agents-with-amazon-bedrock-agentcore/)
- **PM 評分**：`5.0 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`cloud-api` | **授權**：`未註明`

## 解決的企業痛點
解決了企業導入 AI 代理與助理時的三大痛點：1. 各團隊重複開發整合 Jira、GitHub 等工具的連線與驗證，導致安全漏洞。2. 呼叫者身份複雜（真人、IDE 開發者、助理、非集中控制的自主 AI 代理），無法使用共用帳號。3. 監管環境要求所有行動必須具備明確的具名身份（Named Identity）與操作權限控管。

## 技術優劣勢與評測對比
技術優勢：1. 結合企業級 IdP（Okta）實現身份與權限的自動傳遞（Identity Propagation）。2. 統一的共用控制點（Control Point），集中管理驗證、授權與稽核日誌。3. 支援確定性（Deterministic）與非確定性（Non-deterministic）多代理工作流程，滿足金融監管需求。劣勢/限制：1. 高度依賴 AWS 雲端生態系與 Amazon Bedrock 專有服務。2. 架構複雜度高，需深度整合企業現有身份管理系統與各類外部 SaaS 工具。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After）：過去企業內部 AI 助理或代理程式常透過開發者筆電上的個人存取權限（Personal Access Tokens）或不安全的共用帳號操作系統，缺乏合規稽核；現在透過統一的 MCP 閘道器，每個 AI 代理或真人的操作皆由 Okta 驗證並以其自身的最小權限執行，讓自動化警報修復與跨系統協作在金融級合規下成為可行方案。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發：在推動 Agentic Workflows 時，身份驗證（Authentication）與授權（Authorization）必須從第一天起作為核心架構考量。不應讓各團隊各自實作工具連線，而應建立集中式的共享閘道器（Gateway），才能兼顧開發效率與企業資安合規。

## 建議應用場景
- 自動化 IT 警報修復與工單記錄（如 EC2 異常修復並寫入 Jira）
- 企業內部 AI 助理（如 IT 維運 ChatGTS 與員工生產力 Finn）安全查詢內部知識與程式碼庫
- 多代理協作架構中的跨系統工具調用與審計追蹤

## 導入風險與治理提醒
導入風險包含對 AWS Bedrock 雲端服務的依賴、身份識別傳遞錯誤可能導致的越權存取，以及非集中控制之自主代理的行為監控與合規稽核挑戰。

## 版本與追蹤歷史
- 2026-12-30: WEX 實踐基於 Amazon Bedrock AgentCore 與 Okta 的企業級 MCP 閘道器架構發布

## 參考來源
- https://aws.amazon.com/blogs/machine-learning/how-wex-built-a-shared-identity-aware-mcp-gateway-for-people-and-agents-with-amazon-bedrock-agentcore/
