---
card_id: aws-quick-agentic-bi-migration
name: AWS Quick Agentic BI Migration
category: enterprise-case
enterprise_pillars:
- enterprise-integration
- ai-engineering
tags:
- agentic workflow
- aws
- aws quick
- bi migration
- bi-migration
- generative ai
- power bi
- powerbi
pm_score: 4.05
maturity: production-ready
deployment_mode: cloud-api
license: unknown
github_repo: ''
github_stars: 0
primary_url: https://aws.amazon.com/blogs/machine-learning/centralize-your-dashboards-in-aws-quick-with-agentic-bi-migration/
first_seen: '2026-12-26'
last_updated: '2026-12-26'
---

# AWS Quick Agentic BI Migration

> **TL;DR**：AWS 推出內建於 AWS Quick 的代理式 BI 遷移工具，能透過自然語言對話將 Tableau 或 Power BI 儀表板自動轉換為 AWS QuickSight 分析報表。

- **主連結**：[https://aws.amazon.com/blogs/machine-learning/centralize-your-dashboards-in-aws-quick-with-agentic-bi-migration/](https://aws.amazon.com/blogs/machine-learning/centralize-your-dashboards-in-aws-quick-with-agentic-bi-migration/)
- **PM 評分**：`4.05 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`cloud-api` | **授權**：`未註明`

## 解決的企業痛點
解決了企業在更換 BI 系統（如從 Tableau/Power BI 轉移至 AWS）時，手動重建圖表、計算欄位、篩選器與參數所耗費的大量人力與時間瓶頸，並消除技術債與積壓清單。

## 技術優劣勢與評測對比
優勢：支援解析複雜的 Tableau LOD 表達式與 Power BI DAX 量值；提供預先審核計畫與遷移報告（標註已遷移、近似或未完成項目）；大幅縮短 BI 系統切換週期。劣勢/限制：僅讀取儀表板設計與源檔案，不載入資料模型，需額外綁定並準備 Quick 資料集；每次遷移限單一儀表板；高度依賴 AWS Quick 企業版授權與特定的 Author/Admin Pro 角色。

## 應用場景的變化（Before → After）
過去：分析師需雙螢幕手動比對，逐一重建圖表、改寫計算欄位、重新綁定參數，跨系統遷移費時且容易出錯。現在：上傳原廠儀表板檔案，透過 Quick Chat 對話審核遷移計畫，一鍵生成可用分析草稿與差異報告，實現自動化遷移。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發：跨系統遷移（Migration）是 AI Agent 落地高價值企業內部流程的絕佳切入點。透過『生成-審核-修正』的 Agentic Workflow，能有效降低企業更換雲端基礎設施的阻力與 TCO 轉移成本。

## 建議應用場景
- 將企業內部龐大的 Tableau/Power BI 報表資產批量轉移至 AWS Quick
- 跨部門雲端架構升級時的 BI 儀表板自動重構
- 透過自然語言查詢與分析遷移後的企業統一數據儀表板

## 導入風險與治理提醒
需確保上傳的儀表板源檔案不包含違規的機敏資料；自動化生成的『近似（approximated）』計算欄位與圖表需有人工覆核機制，以避免商業邏輯或公式轉譯錯誤導致報表失真。

## 版本與追蹤歷史
- 2026-12-26: AWS 官方於機器學習部落格推出內建於 AWS Quick Chat 的代理式 BI 遷移功能（支援 Tableau 與 Power BI）。

## 參考來源
- https://aws.amazon.com/blogs/machine-learning/centralize-your-dashboards-in-aws-quick-with-agentic-bi-migration/
