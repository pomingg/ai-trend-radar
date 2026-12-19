---
card_id: aws-trust-in-depth-greenlight
name: AWS Trust in Depth & Greenlight
category: enterprise-case
enterprise_pillars:
- governance-security-eval
- agentic-workflows
tags:
- agent-security
- ai agents
- aws
- aws greenlight
- enterprise governance
- iam
- iam for agents
- trust in depth
pm_score: 4.8
maturity: poc-ready
deployment_mode: cloud-api
license: unknown
github_repo: ''
github_stars: 0
primary_url: https://aws.amazon.com/blogs/machine-learning/trust-in-depth-at-work-let-agents-do-more-on-your-terms/
first_seen: '2026-12-19'
last_updated: '2026-12-19'
---

# AWS Trust in Depth & Greenlight

> **TL;DR**：AWS 提出的 AI Agent 深度信任架構，結合 AWS Greenlight 自動化推理服務與 IAM for agents，解決多步驟自主代理在企業環境中的授權與安全控管難題。

- **主連結**：[https://aws.amazon.com/blogs/machine-learning/trust-in-depth-at-work-let-agents-do-more-on-your-terms/](https://aws.amazon.com/blogs/machine-learning/trust-in-depth-at-work-let-agents-do-more-on-your-terms/)
- **PM 評分**：`4.8 / 5.0` | **成熟度**：`poc-ready` | **部署模式**：`cloud-api` | **授權**：`未註明`

## 解決的企業痛點
解決了企業在導入 AI Agent 時，因代理具備多步驟、非線性且高自主性（如動用資金、取消不可逆預訂）而產生的失控風險，避免僅依賴 Prompt 提示詞或單一沙盒導致的權限漏洞與人為審核瓶頸。

## 技術優劣勢與評測對比
優勢：1. 提出四個生命週期控制點（Scope、Know、Bound、Observe），提供系統化的企業級治理框架；2. AWS Greenlight 利用自動化推理技術協助草擬並驗證代理規則，降低人工作業失誤；3. 將規則強制執行於代理外部（Bound），防止代理自行繞過限制。劣勢/限制：1. 處於預覽階段（Preview），企業實際導入與與既有 IAM 系統整合需要額外的架構調整；2. 高度依賴 AWS 雲端生態系。

## 應用場景的變化（Before → After）
Before：企業因擔心 AI Agent 在多步驟執行中出錯（如機票改簽時先取消原班機卻導致新預訂失敗）且無法復原，被迫採用人工逐一審核或將 Agent 限制在孤立環境，導致效率低落且無法規模化。After：透過 AWS 的深度信任機制與自動化推理規則，企業能精準定義代理權限範圍並於外部強制執行，放手讓 Agent 自主處理複雜且具高風險的企業流程（如大規模客戶改簽）。

## 企業 AI PM 視角（So What?）
對 AI PM 而言，評估 Agent 價值不應僅看單步準確率（如 99.9% 在千步任務中會降至 37% 成功率），而必須將「任務不可逆性」與「多代理協同規模化」納入架構設計。建議優先導入外部強制約束（Bound）與自動化驗證工具，而非單純依賴 Prompt 工程。

## 建議應用場景
- 航空公司與旅遊業的複雜自動化改簽與退票處理
- 企業內部跨系統自動化財務撥款與採購審批流程
- 客服 AI Agent 自動執行涉及使用者帳號與資料異動的高權限操作

## 導入風險與治理提醒
需注意多個 AI Agent 彼此串接時的蝴蝶效應（前一個 Agent 的錯誤成為下一個 Agent 的輸入）；規則定義不夠精確可能導致合法請求被阻擋或非法操作漏洞；高度繫於 AWS 雲端平台之合規與存取控制條款。

## 版本與追蹤歷史
- 2026-12-19: AWS 推出 Trust in Depth 架構與 AWS Greenlight 自動化推理服務預覽版，聚焦 AI Agent 企業級安全授權。

## 參考來源
- https://aws.amazon.com/blogs/machine-learning/trust-in-depth-at-work-let-agents-do-more-on-your-terms/
