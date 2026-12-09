---
card_id: gh-fr0ster-mcp-abap-adt
name: mcp-abap-adt
category: mcp-tool
enterprise_pillars:
- enterprise-integration
- agentic-workflows
tags:
- abap
- adt
- developer-tools
- enterprise-integration
- mcp
- sap
pm_score: 4.6
maturity: poc-ready
deployment_mode: self-hostable
license: Apache-2.0
github_repo: fr0ster/mcp-abap-adt
github_stars: 117
primary_url: https://github.com/fr0ster/mcp-abap-adt
first_seen: '2026-12-09'
last_updated: '2026-12-09'
---

# mcp-abap-adt

> **TL;DR**：這是一個專為 SAP 打造的 Model Context Protocol (MCP) 伺服器，支援 SAP BTP ABAP Cloud 與地端 ECC/S/4HANA 系統。核心突破在於讓 AI Agent 透過 ADT 進行安全的 CRUD 與關聯分析，實現企業級的 AI 輔助 ABAP 開發。

- **主連結**：[https://github.com/fr0ster/mcp-abap-adt](https://github.com/fr0ster/mcp-abap-adt)
- **PM 評分**：`4.6 / 5.0` | **成熟度**：`poc-ready` | **部署模式**：`self-hostable` | **授權**：`Apache-2.0`

## 解決的企業痛點
傳統 AI 助教在面對封閉且高度複雜的 SAP ABAP 核心與地端/雲端系統時，常因缺乏真實系統元數據（Metadata）與原始碼脈絡而流於「瞎猜（Vibe Coding）」。這項工具解決了 AI 無法直接與 SAP ADT 互動、無法安全讀寫程式碼與進行影響分析（Impact Analysis）的痛點。

## 技術優劣勢與評測對比
優勢：
1. 支援完整的 CRUD 操作、物件啟動、Where-used 影響分析與版本 Diff，並在 26.1.0 支援局部原始碼更新（Source Parts & Unified Diff）。
2. 支援企業級安全性驗證，包含 JWT/XSUAA 與 service-key 認證。
3. 定位明確（AI Pairing, Not Vibing），強調以事實為依據的嚴謹開發。
劣勢/限制：
1. 屬於開源早期階段（GitHub Stars 117），生態系與企業維運文件尚在建立中。
2. 需嚴格控管 AI 對核心 SAP 系統的寫入權限，若授權不當可能造成系統損壞。
3. 高度依賴 SAP ADT (ABAP Development Tools) 介面與目標系統的版本相容性。

## 應用場景的變化（Before → After）
應用場景的變化（Before → After）：
Before：資深 ABAP 開發者需手動在 Eclipse ADT 查詢 Where-used、比對版本、手動修改與激活程式碼，AI 只能提供片段且脫離系統現況的語法建議。
After：AI Agent 透過 MCP 直接對接 SAP 系統，在改動前自動執行全面影響分析、精準比對原始碼差異、進行區域更新並呼叫系統激活，大幅加速 SAP 擴充功能的開發與維護循環。

## 企業 AI PM 視角（So What?）
對 AI PM 的啟發：
1. 產品選型：若企業內部深度使用 SAP 且正在導入 Cursor、Claude Desktop 等支援 MCP 的 AI 開發工具，此專案是極佳的開發者生產力外掛。
2. TCO 成本：可顯著降低 SAP 客製化開發與升級時的人力試錯成本，縮短資深 ABAP 顧問的除錯時間。
3. 導入建議：初期應先部署 Read-only 版本（-ro）進行程式碼審查與影響分析，待驗證安全性後再逐步開放具備 CRUD 與激活能力的完整版本。

## 建議應用場景
- SAP 升級與維護前的程式碼 Where-used 影響分析與關聯性檢索
- AI 輔助的 ABAP 企業客製化開發與單元程式碼異動（CRUD 與部分更新）
- SAP BTP ABAP Cloud 與地端 ECC/S/4HANA 的程式碼審查與自動化文件生成

## 導入風險與治理提醒
風險與治理提醒：
1. 授權與資安：必須確保 AI 代理僅透過具備最小權限原則（Least Privilege）的技術帳號（JWT/XSUAA）連線 SAP，嚴防未授權的資料外洩或生產環境破壞。
2. 變更控制：雖然工具支援寫入與啟用，企業仍須維持標準的 SAP 變更請求（Transport Request）與合規審批流程，不宜完全由 AI 自動直上生產環境。

## 版本與追蹤歷史
- 2026-12-09: 支援 SAP BTP ABAP Cloud 與地端 ADT 的完整 CRUD、JWT 認證及 26.1.0 的局部原始碼更新與差異比對功能。

## 參考來源
- https://github.com/fr0ster/mcp-abap-adt
