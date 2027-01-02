---
card_id: gh-jztan-pdf-mcp
name: pdf-mcp
category: enterprise-tool
enterprise_pillars:
- enterprise-rag
tags:
- agentic-rag
- cjk
- document-parsing
- mcp
- ocr
- pdf
- pdf-processing
pm_score: 4.6
maturity: production-ready
deployment_mode: self-hostable
license: MIT
github_repo: jztan/pdf-mcp
github_stars: 190
primary_url: https://github.com/jztan/pdf-mcp
first_seen: '2027-01-02'
last_updated: '2027-01-02'
---

# pdf-mcp

> **TL;DR**：基於 Model Context Protocol (MCP) 的 Agentic RAG 工具包，支援單一 PDF 或整個資料夾的智慧檢索。
核心突破在於提供頁面級證據追蹤、混合檢索、表格/圖表解析以及對 CJK（含日文直排）與掃描檔 OCR 的原生支援。

- **主連結**：[https://github.com/jztan/pdf-mcp](https://github.com/jztan/pdf-mcp)
- **PM 評分**：`4.6 / 5.0` | **成熟度**：`production-ready` | **部署模式**：`self-hostable` | **授權**：`MIT`

## 解決的企業痛點
解決企業在處理大型 PDF 或大量文件時常見的 Context Overflow（上下文溢出）、盲目信任萃取文字（無法核對原始版面）、表格與圖表資訊遺失、多欄位/日文等特殊排版順序錯亂，以及資安隱患（未過濾隱藏文字與提示詞注入攻擊）。

## 技術優劣勢與評測對比
優勢：
1. 支援混合檢索（BM25 關鍵字 + 語義檢索），精準度高。
2. Agent 動態選擇檢索與選讀頁面，節省大量 Token（最高可達 97.3% 詞庫不進入上下文）。
3. 支援頁面渲染比對，可直接核對印刷原文與萃取文字，具備防範隱藏提示詞注入機制。
4. 支援 CJK 複雜排版（如日文直排）、表格結構化與向量圖表座標萃取。
5. 具備 SQLite 快取機制與 CPU 批次編碼優化（亦可選配 CUDA）。
劣勢/限制：
1. 需透過 MCP 相容客戶端（如 Claude Desktop 或 Claude Code）執行。
2. 初次啟動需下載約 250MB 元件與相依模型，首次初始化需花費數分鐘。
3. 高度依賴 Agent 的工具調用策略，若模型推理能力不足可能影響檢索效率。

## 應用場景的變化（Before → After）
Before：企業面對數百頁的財報、法規或技術規格書，過去往往必須將整份檔案塞進 LLM 造成 Context 爆框，或因傳統 RAG 僅切塊（Chunking）導致表格錯亂、上下文丟失、無法核對出處，且難以處理日文排版與掃描檔。
After：透過 pdf-mcp，AI Agent 可以自主決定何時搜尋、精準讀取特定頁面，並提供帶有頁碼的確切證據截錄，讓企業在審計、合約審查、技術手冊查詢時能 100% 進行人工複查。

## 企業 AI PM 視角（So What?）
對 AI PM 而言，這是一套極具價值的文件處理標準架構擴充。透過 MCP 協定，能無縫將強大的 Agentic PDF 處理能力外掛至現有的辦公室 AI 工具（如 Claude Desktop）。在成本控制上，選讀關鍵頁面的機制能大幅降低 API 費用；在合規與信任度上，頁面級證據追蹤與防範提示詞注入設計，有效解決了企業最擔心的「AI 幻覺」與「資安漏洞」痛點。

## 建議應用場景
- 企業法規與合約審查（需逐頁追蹤法條與條款依據）
- 大型財務報表與技術規格書的多文件交叉比對
- 多語言（包含 CJK 語系及直排版面）掃描 PDF 檔案的自動化結構萃取

## 導入風險與治理提醒
採用 MIT 授權條款，對企業商用相對友善。需注意潛在的提示詞注入攻擊（工具內建防範機制，會將隱藏文字標記為不可信），並確保所使用的 MCP 客戶端（如 Claude Desktop）符合企業內部資安合規規範。

## 版本與追蹤歷史
- 2027-01-02: 推出基於 MCP 的 Agentic RAG 解決方案，支援混合檢索、頁面級證據追蹤、CJK 排版與防提示詞注入。

## 參考來源
- https://github.com/jztan/pdf-mcp
