---
card_id: agent-substrate-ax-on-gke
name: Agent Substrate & AX on GKE
category: infrastructure
enterprise_pillars:
- models-and-tco
- agentic-workflows
tags:
- agent
- ai-agents
- cost-optimization
- gke
- infrastructure
- kubernetes
pm_score: 4.55
maturity: production-ready
deployment_mode: cloud-api
license: unknown
github_repo: ''
github_stars: 0
primary_url: https://developers.googleblog.com/agents-are-sessions-not-requests-size-gke-node-pools-for-ai-agent-sessions/
first_seen: '2026-12-06'
last_updated: '2026-12-06'
---

# Agent Substrate & AX on GKE

> **TL;DR**：針對 AI 代理（AI Agents）長時間閒置特性的運作架構，透過 Agent Substrate 與 AX 在 GKE 上將閒置 Session 暫存至物件儲存。

- **主連結**：[https://developers.googleblog.com/agents-are-sessions-not-requests-size-gke-node-pools-for-ai-agent-sessions/](https://developers.googleblog.com/agents-are-sessions-not-requests-size-gke-node-pools-for-ai-agent-sessions/)
- **PM 評分**：`4.55 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`cloud-api` | **授權**：`未註明`

## 解決的企業痛點
解決了將 AI 代理從個人筆電移至共用 Kubernetes 叢集時，傳統「一個 Pod 對應一個 Session」導致浪費高達 78% 閒置等待時間運算成本的痛點。

## 企業 AI PM 視角（So What?）
改變了 AI 代理架構的 TCO 計算邏輯：AI 代理本質上是長期的 Session 而非短暫的 Web 請求。透過「保持工作階段但釋放運算資源（Parking）」的機制，能降低高達 40% 的 GKE 節點成本，有助於企業規模化部署多代理工作流（Agentic Workflows）。

## 建議應用場景
- 企業內部共用工程師 Coding Agent 平台
- 長時間運行的客服或自動化運維 AI Agent 叢集
- 具備多輪對話與狀態保留需求的大規模 AI 代理服務

## 導入風險與治理提醒
需要團隊熟悉 Kubernetes、GKE 節點池管理與物件儲存整合；需評估從物件儲存喚醒（Unparking）Agent Session 時的延遲是否在業務可接受範圍內。

## 版本與追蹤歷史
- 2026-12-06: Agent Substrate 1.0 在 GKE 上正式普遍可用（GA），配合 CNCF 相關開源專案提供企業級容器沙盒與控制平面。

## 參考來源
- https://developers.googleblog.com/agents-are-sessions-not-requests-size-gke-node-pools-for-ai-agent-sessions/
