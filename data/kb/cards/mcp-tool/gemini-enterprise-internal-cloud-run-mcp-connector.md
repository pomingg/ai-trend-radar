---
card_id: gemini-enterprise-internal-cloud-run-mcp-connector
name: Gemini Enterprise Internal Cloud Run MCP Connector
category: mcp-tool
enterprise_pillars:
- enterprise-integration
- governance-security-eval
tags:
- cloud-run
- enterprise-integration
- enterprise-security
- gemini-enterprise
- mcp
- oauth
- private-service-connect
pm_score: 4.8
maturity: production-ready
deployment_mode: cloud-api
license: unknown
github_repo: ''
github_stars: 0
primary_url: https://developers.googleblog.com/how-to-securely-connect-internal-cloud-run-mcp-servers-to-gemini-enterprise/
first_seen: '2026-12-06'
last_updated: '2026-12-06'
---

# Gemini Enterprise Internal Cloud Run MCP Connector

> **TL;DR**：介紹如何透過 Egress Agent Gateway 與私有網路安全連接內部 Cloud Run MCP 伺服器，解決企業內部 AI 代理程式與內部 API 串接時的網路與身分驗證難題。

- **主連結**：[https://developers.googleblog.com/how-to-securely-connect-internal-cloud-run-mcp-servers-to-gemini-enterprise/](https://developers.googleblog.com/how-to-securely-connect-internal-cloud-run-mcp-servers-to-gemini-enterprise/)
- **PM 評分**：`4.8 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`cloud-api` | **授權**：`未註明`

## 解決的企業痛點
企業導入 AI 時，若將 Model Context Protocol (MCP) 伺服器部署於內部 Cloud Run，會面臨無法對外公開（內部網路存取限制）、雙重身分驗證（Cloud Run IAM + OAuth 2.0），以及大規模共用 VPC 時的 DNS 衝突等安全性與架構痛點。

## 企業 AI PM 視角（So What?）
提供標準化的企業級網路與驗證架構藍圖，讓 AI PM 與架構師能在不暴露公網的情況下，安全地將 Gemini Enterprise 與內部資料庫、API 進行深度整合，降低資安合規的導入阻礙與架構試錯成本。

## 建議應用場景
- 將 Gemini Enterprise 安全串接至內部核心資料庫與 API 伺服器
- 透過私有網路（VPC）執行企業內部的 AI Agent 工作流程與工具呼叫
- 實現符合企業資安規範的雙重身分驗證（IAM 與使用者層級 OAuth 2.0）

## 導入風險與治理提醒
需妥善規劃多層次網路架構（包含 Egress Agent Gateway、PSC Network Attachment 與 FQDN 範圍的 Private Cloud DNS），設定錯誤可能導致 DNS 衝突或內網路由中斷，且需維護雙重身分驗證的權限生命週期管理。

## 版本與追蹤歷史
- 2026-12-06: 發布透過 Egress Agent Gateway 與 PSC 連接內部 Cloud Run MCP 伺服器的安全架構與參考實作。

## 參考來源
- https://developers.googleblog.com/how-to-securely-connect-internal-cloud-run-mcp-servers-to-gemini-enterprise/
