---
card_id: commdataiq
name: CommDataIQ
category: enterprise-case
enterprise_pillars:
- agentic-workflows
- enterprise-rag
tags:
- agentic-workflows
- amazon-bedrock
- aws
- bedrock
- data-lineage
- enterprise-rag
- finance
- knowledge-graph
pm_score: 4.55
maturity: production-ready
deployment_mode: cloud-api
license: unknown
github_repo: ''
github_stars: 0
primary_url: https://aws.amazon.com/blogs/machine-learning/how-commonwealth-bank-of-australia-built-agentic-data-lineage/
first_seen: '2026-12-09'
last_updated: '2026-12-09'
---

# CommDataIQ

> **TL;DR**：澳洲聯邦銀行（CBA）與 AWS 合作打造的代理式資料譜系應用（CommDataIQ），結合 Amazon Bedrock 與 Neptune Analytics 圖資料庫。能用自然語言查詢企業資料資產並在數秒內模擬下游影響，使影響分析時間大幅縮短超過 50%。

- **主連結**：[https://aws.amazon.com/blogs/machine-learning/how-commonwealth-bank-of-australia-built-agentic-data-lineage/](https://aws.amazon.com/blogs/machine-learning/how-commonwealth-bank-of-australia-built-agentic-data-lineage/)
- **PM 評分**：`4.55 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`cloud-api` | **授權**：`未註明`

## 解決的企業痛點
解決大型企業資料譜系（Data Lineage）散落於 ETL 程式碼、排程設定與查詢日誌中，靜態圖表易過期、關鍵字搜尋無法規模化，導致高度依賴少數資深工程師、決策依賴過時資料、重複造輪子及影響評估緩慢的痛點。

## 技術優劣勢與評測對比
優勢：1. 結合圖資料庫（Neptune Analytics）與生成式 AI 代理（Bedrock Agent），提供真實且可驗證的自然語言解答；2. 影響分析時間縮短 50% 以上；3. 能主動識別成本優化機會並追蹤資料新鮮度。劣勢/限制：1. 高度依賴雲端特定服務與混合架構整合；2. 需維護龐大且動態更新的知識圖譜，初始架構與遷移成本較高。

## 應用場景的變化（Before → After）
Before：資料流向複雜且跨越混合架構（地端與雲端），工程師需手動翻閱多個應用的譜系資訊並仰賴專家經驗，變更評估耗時費力且易造成骨牌效應。After：透過自然語言對話機器人（CommDataIQ）在數秒內自動解析複雜相依性、模擬下游衝擊，將反應式的故障調查轉為積極主動的決策支援。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發：大型企業導入 GenAI 不應只停留在文字檢索（Standard RAG），而應結合「知識圖譜（Knowledge Graph）」與「代理工作流（Agentic Workflows）」來處理高度關聯與結構化的企業資產（如資料管線、程式碼相依性），這能有效降低盲點並大幅提升 TCO 效益。

## 建議應用場景
- 企業資料資產的自然語言探勘與資產盤點
- 資料管線變更的下游衝擊與相依性快速模擬
- 法規遵循與資料品質問題的根因追溯與主動修正

## 導入風險與治理提醒
涉及企業核心資料資產與內部系統相依性，需嚴格控管資料安全與存取權限（RBAC）；知識圖譜的自動更新機制需確保準確性，避免 AI 產生幻覺導致錯誤的影響評估。

## 版本與追蹤歷史
- 2026-12-09: 記錄澳洲聯邦銀行（CBA）透過 Amazon Bedrock 與 Neptune Analytics 實現 Agentic Data Lineage 的生產環境實踐。

## 參考來源
- https://aws.amazon.com/blogs/machine-learning/how-commonwealth-bank-of-australia-built-agentic-data-lineage/
