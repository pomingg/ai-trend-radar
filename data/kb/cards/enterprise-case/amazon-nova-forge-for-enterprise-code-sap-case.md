---
card_id: amazon-nova-forge-for-enterprise-code-sap-case
name: Amazon Nova Forge for Enterprise Code (SAP Case)
category: enterprise-case
enterprise_pillars:
- models-and-tco
- enterprise-integration
tags:
- abap
- amazon-nova
- code-llm
- continued-pre-training
- domain-adaptation
- model-fine-tuning
- sap
pm_score: 4.8
maturity: poc-ready
deployment_mode: cloud-api
license: unknown
github_repo: ''
github_stars: 0
primary_url: https://aws.amazon.com/blogs/machine-learning/how-sap-post-trained-amazon-nova-for-abap-and-proprietary-enterprise-code-with-amazon-nova-forge/
first_seen: '2026-12-23'
last_updated: '2026-12-23'
---

# Amazon Nova Forge for Enterprise Code (SAP Case)

> **TL;DR**：SAP 與 AWS 合作透過 Amazon Nova Forge 針對封閉的 ABAP 語言與內部專有 Ariba 程式碼進行持續預訓練與微調。顯著提升了通用大模型在缺乏公開訓練語料的企業獨佔領域中的程式碼生成與編譯能力。

- **主連結**：[https://aws.amazon.com/blogs/machine-learning/how-sap-post-trained-amazon-nova-for-abap-and-proprietary-enterprise-code-with-amazon-nova-forge/](https://aws.amazon.com/blogs/machine-learning/how-sap-post-trained-amazon-nova-for-abap-and-proprietary-enterprise-code-with-amazon-nova-forge/)
- **PM 評分**：`4.8 / 5.0` | **成熟度**：`poc-ready` | **部署模式**：`cloud-api` | **授權**：`未註明`

## 解決的企業痛點
通用程式碼 LLM 在 Python 等公開語料豐富的語言表現極佳，但在企業內部專有語言（如 ABAP）或高度客製化的企業私有框架（如 SAP Ariba）上嚴重失效。導致企業內部開發者無法有效運用 AI 助理進行程式碼導覽、實作或新進人員培訓。

## 技術優劣勢與評測對比
優勢：1. 透過兩階段持續預訓練（CPT）與監督式微調（SFT），在 SAP Ariba 評估集上，CodeBLEU 從 0.362 提升至 0.643，LLM-judge 通過率從 10% 升至 35%。2. 在 HumanEval-ABAP 單次編譯通過率提升約十倍（0.6% 至 6.0%），結合編譯器反饋更提升至 16.5%。3. 驗證了企業運用客製化資料蒸餾專有領域模型的有效路徑。
劣勢/限制：1. 目前多數成果仍屬實驗性質（Experimental evaluation），尚未全面轉為生產環境直接部署。2. ABAP 的絕對通過率（16.5%）仍有成長空間，顯示極度低資源的專有語言門檻極高。3. 需要龐大且高品質的內部文件、架構筆記與原始碼清洗成本。

## 應用場景的變化（Before → After）
Before：企業內部開發人員使用通用 AI 助理時，AI 完全不懂企業私有 API、框架慣例或 40 年歷史的 ABAP 語法，生成程式碼無法編譯，淪為只能查閱公開知識的玩具。After：企業能透過領域微調（Domain-adapted LLM），讓 AI 助理真正精通公司內部 codebase 與私有框架，實現自動化生成符合內部規範的程式碼、加速新進工程師 onboarding。

## 企業 AI PM 視角（So What?）
對 AI PM 的實質建議：1. 不要對通用大模型在企業內部私有領域（Legacy 系統、內部框架）的開箱即用抱持過度期待。2. 針對高價值、具產業壁壘的專有程式碼或特有業務邏輯，應採用「CPT + SFT」兩階段微調策略。3. 評估模型不能只看公開 Benchmark，必須建立結合編譯器反饋（Execution-based evaluation）的領域專屬驗證機制。

## 建議應用場景
- 企業內部大型 Legacy 系統（如 SAP ABAP）的 AI 程式碼生成與重構助理
- 基於私有 API 與內部框架的企業專屬軟體開發導航與程式碼解釋
- 加速企業內部資深/新進工程師對不熟悉之專有 codebase 的 onboarding 流程

## 導入風險與治理提醒
企業需注意內部原始碼、架構筆記與專有文檔在資料清洗階段的去識別化與資安控管；此外，實驗性質的微調模型仍可能產出無法編譯或帶有潛在漏洞的程式碼，實際落地於 Production 前必須搭配嚴格的自動化編譯檢查與人類審查（Human-in-the-loop）。

## 版本與追蹤歷史
- 2026-12-23: 記錄 SAP 與 AWS 透過 Amazon Nova Forge 針對 ABAP 與 Ariba 程式碼進行 CPT 與 SFT 實驗的階段性成果發布。

## 參考來源
- https://aws.amazon.com/blogs/machine-learning/how-sap-post-trained-amazon-nova-for-abap-and-proprietary-enterprise-code-with-amazon-nova-forge/
