---
card_id: zuora-agent-optimization-loop-with-amazon-bedrock-agentcore-sagemaker-ai
name: Zuora Agent Optimization Loop with Amazon Bedrock AgentCore & SageMaker AI
category: enterprise-case
enterprise_pillars:
- agentic-workflows
- models-and-tco
- governance-security-eval
tags:
- agentic-rl
- amazon-bedrock
- bedrock
- incident-triage
- open-weights
- production-traces
- qwen
- reinforcement-learning
pm_score: 4.8
maturity: production-ready
deployment_mode: hybrid
license: unknown
github_repo: ''
github_stars: 0
primary_url: https://aws.amazon.com/blogs/machine-learning/zuora-closes-the-agent-optimization-loop-turning-production-traces-for-agentic-rl-with-amazon-bedrock-agentcore-and-amazon-sagemaker-ai/
first_seen: '2026-12-23'
last_updated: '2026-12-23'
---

# Zuora Agent Optimization Loop with Amazon Bedrock AgentCore & SageMaker AI

> **TL;DR**：Zuora 將值班事故分流代理（CRE Agent）從 Claude Sonnet 4.5 轉移至開源的 Qwen3.6-27B 模型。透過 Amazon Bedrock AgentCore 與 SageMaker AI 的多輪強化學習，在不依賴人工標註資料的情況下，將 P2 事故召回率從 45.3% 大幅提升至 93.3%。

- **主連結**：[https://aws.amazon.com/blogs/machine-learning/zuora-closes-the-agent-optimization-loop-turning-production-traces-for-agentic-rl-with-amazon-bedrock-agentcore-and-amazon-sagemaker-ai/](https://aws.amazon.com/blogs/machine-learning/zuora-closes-the-agent-optimization-loop-turning-production-traces-for-agentic-rl-with-amazon-bedrock-agentcore-and-amazon-sagemaker-ai/)
- **PM 評分**：`4.8 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`hybrid` | **授權**：`未註明`

## 解決的企業痛點
解決企業在將複雜的多輪工具調用代理（Multi-turn Tool-using Agent）從商用閉源模型轉移至開源模型時，面臨缺乏大規模人工標註資料、動態即時資料庫無法進行離線回放測試，以及手動調整系統提示詞與代理框架曠日廢時的痛點。

## 技術優劣勢與評測對比
優勢：
1. 透過生產追蹤（Production Traces）與陰影流量（Shadow Traffic）評估，不需人工標註即可實現代理強化學習（Agentic RL）。
2. 成功將開源模型（Qwen3.6-27B）的 P2 事故線上召回率從 45.3% 提升至 93.3%，拉近甚至超越部分閉源模型的表現。
3. 所有資料均保留在 AWS 企業資料邊界內，確保高度的資料隱私與安全性。

劣勢/限制：
1. 依賴 AWS 生態系（Bedrock AgentCore 與 SageMaker AI），雲端基礎設施綁定程度高。
2. 需建立可回放的模擬環境來處理動態變化的遙測資料庫，架構建置門檻較高。
3. 針對 6-9 輪互動與 20-30 次工具調用的複雜代理工作流，訓練與優化週期較長。

## 應用場景的變化（Before → After）
Before：企業在複雜的維運或客服場景中，若想客製化開源模型來替代高昂的閉源模型（如 Claude/GPT），往往受限於缺乏人工標註資料與動態環境無法離線訓練，導致效能大幅下滑而難以落地。
After：透過生產追蹤回放、AgentCore 提示詞優化與 SageMaker 多輪強化學習閉環，企業能安全且高效地將高效能開源模型導入關鍵的生產代理工作流中，兼顧模型客製化與資料主權。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發：
1. 代理優化應走向「資料飛輪（Data Flywheel）」閉環，直接利用生產環境的 Trace 進行 RL 訓練，無須額外耗費大量成本進行人工標註。
2. 採用「陰影代理（Shadow Agent）」模式是確保開源模型平順替換閉源模型的最安全實踐。
3. 混合架構（利用託管平台如 Bedrock 進行調校與觀測，結合開源模型）能有效平衡客製化需求、運營成本（TCO）與資料安全。

## 建議應用場景
- IT 雲端與客戶可靠性工程（CRE）的自動化事故分流與異常調查
- 企業內部 Slack/Teams 多代理（Multi-agent）平台之複雜工具調用優化
- 基於即時動態資料庫的自動化 SQL 查詢與結構化風險評估代理

## 導入風險與治理提醒
資料隱私與邊界風險極低（資料保留於 AWS 內），但需留意高額的雲端運算資源成本（SageMaker 訓練與 Bedrock 運行）以及多代理系統在生產環境自主調用工具時的錯誤控制與審查機制。

## 版本與追蹤歷史
- 2026-12-23: Zuora 實踐利用生產追蹤與 Amazon Bedrock AgentCore/SageMaker AI 實現開源代理強化學習的生產級案例發布。

## 參考來源
- https://aws.amazon.com/blogs/machine-learning/zuora-closes-the-agent-optimization-loop-turning-production-traces-for-agentic-rl-with-amazon-bedrock-agentcore-and-amazon-sagemaker-ai/
