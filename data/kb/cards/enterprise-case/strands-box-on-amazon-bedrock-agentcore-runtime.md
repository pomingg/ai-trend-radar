---
card_id: strands-box-on-amazon-bedrock-agentcore-runtime
name: Strands Box on Amazon Bedrock AgentCore runtime
category: enterprise-case
enterprise_pillars:
- agentic-workflows
- governance-security-eval
tags:
- agentcore
- agentic-workflows
- aws
- bedrock
- governance
- microvm
- sandbox
- security
pm_score: 4.55
maturity: production-ready
deployment_mode: cloud-api
license: unknown
github_repo: ''
github_stars: 0
primary_url: https://aws.amazon.com/blogs/machine-learning/deploy-ai-agents-with-layered-policy-governed-isolation-using-strands-box-on-amazon-bedrock-agentcore-runtime/
first_seen: '2026-12-09'
last_updated: '2026-12-09'
---

# Strands Box on Amazon Bedrock AgentCore runtime

> **TL;DR**：Strands Box 整合至 Amazon Bedrock AgentCore 執行環境，提供結合作業系統核心層級與微虛擬機（microVM）的雙重政策隔離方案。讓 AI 代理在本地與雲端都能在安全沙箱中運行，且不需直接持有工具憑證。

- **主連結**：[https://aws.amazon.com/blogs/machine-learning/deploy-ai-agents-with-layered-policy-governed-isolation-using-strands-box-on-amazon-bedrock-agentcore-runtime/](https://aws.amazon.com/blogs/machine-learning/deploy-ai-agents-with-layered-policy-governed-isolation-using-strands-box-on-amazon-bedrock-agentcore-runtime/)
- **PM 評分**：`4.55 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`cloud-api` | **授權**：`未註明`

## 解決的企業痛點
解決了企業在讓 AI 代理執行高權限操作（如下達 Shell 指令、寫入程式碼、呼叫 API）時缺乏信任機制的痛點。過去代理容易因遭到攻擊或誤判而外洩機密、存取未授權檔案，且雲端部署手動綁定繁瑣。

## 技術優劣勢與評測對比
優勢：1. 採用多層防禦（Defense in depth），結合 Firecracker microVM 硬體隔離與 Dogwood 政策引擎的細粒度控制。2. 閘道端動態注入憑證（Credential Injection），代理本身不持有 Token，杜絕憑證被竊風險。3. 支援本地測試與雲端生產環境維持完全一致的 Dogwood 政策。4. 透過 AgentCore CLI 簡化部署流程。劣勢/限制：1. 政策撰寫與維護（Dogwood 語言）具備額外學習曲線。2. 邊界劃分過嚴可能導致代理無法順利完成複雜任務，需精細調校。

## 應用場景的變化（Before → After）
Before：企業擔心 AI 代理擁有過大權限而無法放手讓其自動執行 Shell 或修改系統，或因手動包裝安全沙箱與 AWS 資源耗費大量心力。After：透過 Strands Box 與 AgentCore 執行環境，企業能以一致的政策（Dogwood）在本地測試後一鍵部署至雲端，並藉由零憑證持有的閘道架構，安全地解鎖具備自主行動能力的進階 AI 代理應用。

## 企業 AI PM 視角（So What?）
對於導入 Agentic Workflows 的企業而言，安全性與隔離性是落地關鍵。此方案證明了「零信任架構（Zero Trust）」可有效延伸至 AI 代理層級。AI PM 應將「憑證隔離」與「作業系統級沙箱」納入企業級代理產品選型的核心評估指標，以降低資安合規風險。

## 建議應用場景
- 具備自主執行 Shell 與寫入程式碼能力的企業 DevOps 自動化助手
- 需要存取外部 API 與內部系統但受限於嚴格資安規範的客服或營運代理
- 多租戶環境下隔離不同客戶資料與工具存取權限的 AI 平台服務

## 導入風險與治理提醒
須注意 Dogwood 政策定義是否完備，若政策過於寬鬆仍有越權風險；需確保團隊熟悉 AgentCore CLI 與 AWS 雲端資源的 IAM 權限配置。憑證雖由 Gateway 注入，但 Gateway 本身的設定與傳輸通道安全仍需嚴格監管。

## 版本與追蹤歷史
- 2026-12-09: 於 AWS re:Invent 2026 宣布透過 AgentCore CLI 支援在 AgentCore 執行環境上部署 Strands Box。

## 參考來源
- https://aws.amazon.com/blogs/machine-learning/deploy-ai-agents-with-layered-policy-governed-isolation-using-strands-box-on-amazon-bedrock-agentcore-runtime/
