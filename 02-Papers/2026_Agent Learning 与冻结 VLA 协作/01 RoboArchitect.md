---
title: "RoboArchitect: Automating the Design of Robotic Agents with Persistent Memory"
type: paper
date: 2026-12-18
status: reading
priority: P0
tags: [paper, deep-reading, AgentLearning, VLA]
authors: [Shengguang Wu, Suning Huang, Cherie Ho, Ria Doshi, Hao Zhu, Serena Yeung-Levy]
venue: arXiv
year: 2026
arxiv: "2610.42141v1"
code: "https://github.com/roboarchitect-ai/RoboArchitect"
related_project: "2026_Agent Learning 与冻结 VLA 协作"
---

# 01 RoboArchitect

## 0. 阅读状态与来源

**P0 核心精读 · 12 月 18 日完成配置，12 月 19 日开始第一轮。** 理解检查尚未作答。

[Zotero 中英对照版](zotero://open-pdf/library/items/4U8DZPAL) · [本机翻译进度](http://127.0.0.1:8890/)

12 月 18 日 22:27，DeepSeek 双语版生成成功，共 21 页。展开 Zotero 原条目，选择附件 `RoboArchitect-deepseek-compare`。正在翻译时看「翻译任务」，结束后看「翻译历史」。图表、数据和关键措辞以英文原文为准。

[在 Zotero 阅读 PDF](zotero://open-pdf/library/items/AMNDREDQ) · [定位条目](zotero://select/library/items/WIZUEGHP) · [课题文献](zotero://select/library/collections/4G8S2NQS) · [arXiv 原文](https://arxiv.org/html/2610.42141v1) · [PDF](https://arxiv.org/pdf/2610.42141v1) · [GitHub](https://github.com/roboarchitect-ai/RoboArchitect)

英文预印本 v1，2026-10-30，21 页。页码按 PDF 计。原图、实验和源码尚未核查。

### 第一轮 · 12 月 19 日 14:00–14:50

以下是阅读范围，和[[11-study-plan/具身智能学习与实践/00 具身学习首页|学习首页]]共用同一段 50 分钟。按首页时间分配，优先对照图 7a、7b 与图 6i。

- [ ] [第 1–2 页](zotero://open-pdf/library/items/AMNDREDQ?page=1) 读摘要与引言，找出作者要优化的对象。
- [ ] [第 3–4 页](zotero://open-pdf/library/items/AMNDREDQ?page=3) 看整体框架，分别画出程序优化和机器人执行的流程。标出 Coding Agent、Agent Harness 与 Frozen VLA 各自的输入和输出。
- [ ] [第 8–9 页](zotero://open-pdf/library/items/AMNDREDQ?page=8) 选一个恢复案例，追踪从发现异常到发出动作的过程，记录用到了哪些历史信息。
- [ ] 合上论文，回答下面五问，再回原文补证据。

### 理解检查

1. 谁在学习？学习的结果保存在哪里？
2. 哪些模型的参数始终不变？
3. Coding Agent 在什么阶段工作？它看到了哪些执行记录？
4. 机器人运行时，谁决定调用哪个工具？谁给出最终动作？
5. 如果程序完全绕过 VLA，成功率提高能证明什么？要证明 VLA 本身变强，还需要什么对照？

### 后续精读

- [ ] 第二轮｜细读方法和附录，区分程序修改、持久记忆更新与单次执行中的状态变化。
- [ ] 第三轮｜核查实验、消融与局限。重点查找执行途中外部扰动的测试，以及根据 VLA 自主恢复能力选择介入时机的证据。
- [ ] 第四轮｜检查源码和可运行范围，再决定复现深度。

原始 PDF 的 SHA-256 为 `ce5d4e09c911dd137dfeeaa70a98c6d4bfb4c5fff1067a41bc0b9e100a17aa73`。
