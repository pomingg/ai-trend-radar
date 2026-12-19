---
card_id: agent-driven-mlops-pipeline-at-gs-caltex
name: Agent-Driven MLOps Pipeline at GS Caltex
category: enterprise-case
enterprise_pillars:
- agentic-workflows
- enterprise-integration
tags:
- agent
- agentic-workflows
- bedrock
- claude
- claude-code
- enterprise-integration
- mlops
- sagemaker
pm_score: 4.55
maturity: production-ready
deployment_mode: cloud-api
license: unknown
github_repo: ''
github_stars: 0
primary_url: https://aws.amazon.com/blogs/machine-learning/agent-driven-mlops-at-gs-caltex-with-amazon-sagemaker-ai-part-2/
first_seen: '2026-12-19'
last_updated: '2026-12-19'
---

# Agent-Driven MLOps Pipeline at GS Caltex

> **TL;DR**：GS Caltex 透過 Amazon SageMaker AI、Claude Code 與 Amazon Bedrock 建立 Agent 驅動的 MLOps 架構，實現多專案模型自動化部署。新模型上線時間從一週縮短至中位數 4.3 小時。

- **主連結**：[https://aws.amazon.com/blogs/machine-learning/agent-driven-mlops-at-gs-caltex-with-amazon-sagemaker-ai-part-2/](https://aws.amazon.com/blogs/machine-learning/agent-driven-mlops-at-gs-caltex-with-amazon-sagemaker-ai-part-2/)
- **PM 評分**：`4.55 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`cloud-api` | **授權**：`未註明`

## 解決的企業痛點
解決了傳統 MLOps 隨模型數量增長而導致的手動同步（多 Repo 管理）、筆記本程式碼手動重構，以及分散且依賴人工記憶的專案疑難排解等營運瓶頸。

## 技術優劣勢與評測對比
優勢：1. 效率大幅提升：新模型上線時間從 1 週降至 4.3 小時（跨 11 個專案驗證）。2. 責任邊界明確：採用工具設定與權限控制（僅提供 MCP 唯讀工具），生產環境部署仍需人工簽核，不完全依賴 Prompt 限制。3. 整合標準化：統一標準模板與單一 Jenkins 管道。劣勢/限制：高度依賴 AWS 雲端生態系（SageMaker、Bedrock 等），且架構設計需要初期較高的整合成本，不適用於非雲端原生或規模過小的團隊。

## 應用場景的變化（Before → After）
Before：模型建立方式分歧（Canvas 與手寫程式碼），程式碼散落多個 Repo，手動同步、手動重構與個別故障排除耗費大量 MLOps 工程師心力。After：標準化模板與單一 Jenkins 管道處理重複流程，結合 Agent 自動處理 Issue 評估與協作，讓 MLOps 團隊能同時管理大量機器學習專案。

## 企業 AI PM 視角（So What?）
對 AI PM 與架構師而言，導入 Agent 進行維運不應盲目追求全自動，應如 GS Caltex 般透過「權限與工具隔離（如唯讀 MCP）」劃定安全紅線，並以「標準化模板」搭配 LLM Agent 處理重複性高的邊界決策，方能有效壓低 TCO 並規模化 AI 專案。

## 建議應用場景
- 石化與製造業產品品質與產率預測模型的自動化 MLOps 部署
- 企業內部多機器學習專案的統一 Jenkins CI/CD 管道管理
- 基於 Claude 與 MCP 的 GitLab Issue 自動化診斷與協同處理

## 導入風險與治理提醒
需嚴格控管 Agent 的工具存取權限（建議如案例採用唯讀工具並強制生產環境人工審核），避免因 LLM 幻覺或誤操作導致雲端資源或正式環境受損；需評估 AWS 相關服務與 Bedrock/Claude 的維運成本。

## 版本與追蹤歷史
- 2026-12-19: GS Caltex 與 GS Neotek 實作 Agent 驅動 MLOps 的架構解析與效益數據發布

## 參考來源
- https://aws.amazon.com/blogs/machine-learning/agent-driven-mlops-at-gs-caltex-with-amazon-sagemaker-ai-part-2/
