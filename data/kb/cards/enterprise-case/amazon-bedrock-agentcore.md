---
card_id: amazon-bedrock-agentcore
name: Amazon Bedrock AgentCore
category: enterprise-case
enterprise_pillars:
- governance-security-eval
- agentic-workflows
tags:
- agentcore
- agentic-workflows
- amazon-bedrock
- bedrock
- governance
- oauth
- oauth2
- security
pm_score: 4.55
maturity: production-ready
deployment_mode: cloud-api
license: unknown
github_repo: ''
github_stars: 0
primary_url: https://aws.amazon.com/blogs/machine-learning/no-human-no-browser-no-problem-governed-model-access-with-amazon-bedrock-agentcore/
first_seen: '2026-12-30'
last_updated: '2026-12-30'
---

# Amazon Bedrock AgentCore

> **TL;DR**：透過 Amazon Bedrock AgentCore 閘道器與 OAuth 2.0 M2M 機制，解決無人化 AI 代理程式（Coding Agents）在背景運作時的身分驗證與模型安全存取問題。

- **主連結**：[https://aws.amazon.com/blogs/machine-learning/no-human-no-browser-no-problem-governed-model-access-with-amazon-bedrock-agentcore/](https://aws.amazon.com/blogs/machine-learning/no-human-no-browser-no-problem-governed-model-access-with-amazon-bedrock-agentcore/)
- **PM 評分**：`4.55 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`cloud-api` | **授權**：`未註明`

## 解決的企業痛點
企業導入自主化 AI 代理程式（如 CI/CD 管線中的自動修復或背景資料處理）時，常因缺乏人類操作員而無法完成互動式瀏覽器登入，導致模型存取缺乏統一稽核、成本控制與身分隔離的安全隱患。

## 技術優劣勢與評測對比
技術優勢：1. 實現無人化機器對機器（M2M）安全驗證，完全不需瀏覽器介入。2. 集中化身分管理，與現有 IdP（如 Okta、Cognito）整合，具備短期 JWT 令牌與隨時撤銷能力。3. 代理程式本身無須擁有 AWS IAM 憑證，降低權限外洩風險。劣勢/限制：需要企業具備標準的 OAuth 2.0 基礎設施，且高度依賴閘道器架構支援特定 API 格式（如 Anthropic Messages API）。

## 應用場景的變化（Before → After）
Before: 代理程式在背景執行時往往需共用人類開發者的憑證或透過不安全的長期金鑰存取 LLM，難以稽核且風險高。After: 每個 AI 代理程式擁獨立的短期機器身分（Machine Identity），所有模型請求皆透過受管理的中央閘道器進行精細管控、計費與稽核，使自動化軟體工廠落地更具安全性。

## 企業 AI PM 視角（So What?）
對 AI PM 而言，這確立了「AI 治理先於自主化」的架構原則。在規劃 Agentic Workflows 時，應將身分驗證與閘道器控制（Gateway Inference Targets）列為基礎建設的標配，以確保 TCO 可控並符合企業資安規範。

## 建議應用場景
- CI/CD 管線中自動修復資安漏洞的程式碼代理程式
- 企業內部自主化軟體工廠（Software Factory）的無人背景運算
- 自動化處理大規模非結構化數據的大型語言模型工作流

## 導入風險與治理提醒
需防範 OAuth 用戶端密鑰（Client Secret）外洩風險，並落實短效期 JWT 權杖原則；企業 IdP 的高可用性將直接影響所有背景 AI 代理程式的運作。授權與存取範圍（Scopes）必須嚴格最小化。

## 版本與追蹤歷史
- 2026-12-30: 引入基於 OAuth 2.0 client credentials grant 與 Amazon Bedrock AgentCore gateway inference targets 的無人化代理模型安全存取方案。

## 參考來源
- https://aws.amazon.com/blogs/machine-learning/no-human-no-browser-no-problem-governed-model-access-with-amazon-bedrock-agentcore/
