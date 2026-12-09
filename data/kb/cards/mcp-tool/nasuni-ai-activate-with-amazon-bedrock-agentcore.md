---
card_id: nasuni-ai-activate-with-amazon-bedrock-agentcore
name: Nasuni AI Activate with Amazon Bedrock AgentCore
category: mcp-tool
enterprise_pillars:
- agentic-workflows
- governance-security-eval
- enterprise-rag
tags:
- agentic-workflows
- amazon-bedrock
- bedrock
- data-governance
- enterprise-rag
- mcp
- nasuni
- permissions
pm_score: 4.55
maturity: production-ready
deployment_mode: cloud-api
license: unknown
github_repo: ''
github_stars: 0
primary_url: https://aws.amazon.com/blogs/machine-learning/governed-ai-access-to-file-data-with-nasuni-and-amazon-bedrock-agentcore/
first_seen: '2026-12-09'
last_updated: '2026-12-09'
---

# Nasuni AI Activate with Amazon Bedrock AgentCore

> **TL;DR**：Nasuni 推出 AI Activate，透過 Amazon Bedrock AgentCore 託管 Model Context Protocol (MCP) 伺服器，讓 AI 代理安全存取 PB 級企業檔案資料。核心突破在於實現了「不複製資料、不重建治理模型」的原生檔案權限管控。

- **主連結**：[https://aws.amazon.com/blogs/machine-learning/governed-ai-access-to-file-data-with-nasuni-and-amazon-bedrock-agentcore/](https://aws.amazon.com/blogs/machine-learning/governed-ai-access-to-file-data-with-nasuni-and-amazon-bedrock-agentcore/)
- **PM 評分**：`4.55 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`cloud-api` | **授權**：`未註明`

## 解決的企業痛點
企業導入生成式 AI 時常面臨兩難：將檔案複製到 AI 管線中會繞過既有的檔案級權限控制，導致資安與合規漏洞；若自行開發具備權限檢查的客製化整合，則需耗費數十萬美元與數季的工程時間。

## 技術優劣勢與評測對比
優勢：1. 預先進行權限檢查（Pre-query permission check），確保使用者只能存取獲授權的檔案。2. 採用開源 Model Context Protocol (MCP)，具備廠商中立性，可對接多種 MCP 相容 AI 應用。3. 免除資料複製（Zero data duplication），節省儲存成本並維持既有治理。4. 透過 Amazon Bedrock AgentCore 託管，無需額外部署基礎設施，縮短上線時間至數週。劣勢/限制：綁定 Nasuni 檔案資料平台與 AWS 生態系，對於非 Nasuni 儲存架構的企業需額外評估整合成本。

## 應用場景的變化（Before → After）
Before：企業為了讓 AI 讀取檔案（工程規格書、合約、財務紀錄），必須複製資料建立獨立的 AI 資料庫，不僅導致資料同步延遲與額外成本，更嚴重破壞企業原有的檔案級存取權限控制，引發資安風險。After：AI 代理透過 MCP 協議直接安全存取雲端檔案系統，每次查詢都會即時套用使用者的既有檔案權限，讓高度受管制的產業（如製造、能源、生醫）能夠合規地將 AI 導入大規模非結構化資料中。

## 企業 AI PM 視角（So What?）
對 AI PM 的實質建議：在規劃企業內部 RAG 或 Agent 專案時，資料治理與權限同步往往是最高昂的隱藏成本。採用標準化協議（如 MCP）結合託管式代理運行環境（如 Bedrock AgentCore），能大幅降低客製化安全層的 TCO，並加速 AI 專案從 PoC 走向生產環境。

## 建議應用場景
- 製造業與生醫產業的工程規格書與研發專利智慧檢索
- 金融服務業合規審查與受管制的歷史財務紀錄查詢
- 企業內部多部門共用檔案庫的權限感知 AI 知識助手

## 導入風險與治理提醒
需確保來源檔案系統的權限設定（ACLs）完全正確，因為 AI 將完全繼承既有權限；同時需評估遠端 MCP 伺服器在多租戶環境下的網路延與資安合規性。

## 版本與追蹤歷史
- 2026-12-09: Nasuni 推出 AI Activate 搭配 Amazon Bedrock AgentCore 託管 MCP 伺服器，實現具備原生權限控制的企業檔案 AI 存取。

## 參考來源
- https://aws.amazon.com/blogs/machine-learning/governed-ai-access-to-file-data-with-nasuni-and-amazon-bedrock-agentcore/
