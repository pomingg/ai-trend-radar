---
card_id: gh-ryanduguid-australian-accounting-skills
name: Australian Accounting Skills
category: agent-skill
enterprise_pillars:
- agentic-workflows
- enterprise-integration
tags:
- accounting
- accounting-automation
- agent-skills
- australian-tax
- automation
- compliance
- finance
- finance-ai
pm_score: 4.6
maturity: poc-ready
deployment_mode: open-weights
license: Apache-2.0
github_repo: ryanduguid/australian-accounting-skills
github_stars: 26
primary_url: https://github.com/ryanduguid/australian-accounting-skills
first_seen: '2026-12-12'
last_updated: '2026-12-12'
---

# Australian Accounting Skills

> **TL;DR**：專為澳洲會計師與稅務實務工作者設計的 125 個 AI Agent 技能集合。核心突破在於提供標準化工作底稿與合規檢查，涵蓋 BAS、月結、薪資與信託等複雜流程。

- **主連結**：[https://github.com/ryanduguid/australian-accounting-skills](https://github.com/ryanduguid/australian-accounting-skills)
- **PM 評分**：`4.6 / 5.0` | **成熟度**：`poc-ready` | **部署模式**：`open-weights` | **授權**：`Apache-2.0`

## 解決的企業痛點
解決了會計事務所與企業財務部門在處理澳洲稅務（ATO）與合規事務時，人工撰寫工作底稿耗時、法規變更頻繁導致漏看，以及難以將通用 LLM 轉化為具備垂直領域專業工作流程的痛點。

## 技術優劣勢與評測對比
優勢：內建 125 個高度垂直的會計與稅務 Agent 技能、整合主要資料來源以因應法規變動、支援 Claude Code 與 Codex 等主流外掛或通用 Agent 框架（符合 SKILL.md 標準）。劣勢/限制：高度侷限於澳洲稅務與會計準則（ATO/ASIC），對其他國家（如台灣、美國）無直接參考價值；仍需專業會計師進行最終審查與合規簽署。

## 應用場景的變化（Before → After）
過去：澳洲會計師在處理 Business Activity Statement (BAS) 或年度結算時，需手動查閱 ATO 法規、整理散亂的試算表並產出工作底稿，耗時且易有人為疏漏。現在：透過 Agent 技能自動導引工作流程並對齊最新法規，直接產出可供審查的工作底稿，大幅縮短前置作業時間。

## 企業 AI PM 視角（So What?）
示範了領域知識（Domain Knowledge）如何以「Agent Skill / SKILL.md」模組化型態注入通用 AI 開發工具。對跨國企業或會計事務所而言，此模式可作為建立自家內部垂直產業 Agent 標準工作流的架構參考。

## 建議應用場景
- 會計事務所自動化編製澳洲營業稅（BAS）與月結工作底稿
- 企業內部人資與財務部門處理薪資稅務（Payroll & FBT）合規檢查
- 信託與公司法規遵循（如 Division 7A）的自動化合規審查與報告草擬

## 導入風險與治理提醒
採用 Apache-2.0 授權，具備較高的開源友善度。但涉及稅務合規與財務報表產出，AI 生成內容必須由具備資格的專業會計師（Authorised human reviewer）進行最終審查與確認，企業需自負法規遵循與簽證責任。

## 版本與追蹤歷史
- 2026-12-12: 發布 v0.12.0 版本，包含 125 個標準化會計與稅務 Agent 技能及其對應驗證工作流。

## 參考來源
- https://github.com/ryanduguid/australian-accounting-skills
