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

**P0 核心精读 · 12 月 18 日完成配置，12 月 19 日开始第一轮。** 已答动机三问，见 [[#13.4 问答日志（带读过程）]]。下方五问仍待完整复述。下一步读 §4.2 末段，核对程序接管、交还和绕过策略的条件。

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

## 1. 研究问题与边界

摘要与引言（预印本 v1，第 1 页）提出，能否让编程模型根据机器人执行记录诊断失败、修改外围控制程序并再次评估？优化阶段修改 Harness，模型权重保持冻结。执行阶段由程序决定何时查询策略、调用视觉工具或直接控制机械臂。系统成功率单独不能识别策略的贡献。

## 13. 阅读记录

### 13.4 问答日志（带读过程）

**2026-12-19 · 动机三问**。以下保留实际回答的含义，补充和待验证的设想分开记录。

1. **微调和 RoboArchitect 分别改了什么？** 初答提到微调解决执行问题，RoboArchitect 自动化人工设计 Harness 的流程。需补准优化对象。微调更新策略的可训练参数，本文的 Coding Agent 查看执行记录并改写 Harness 代码。区分谁改程序和谁在运行时发动作。
2. **权重不变，为什么还能提高成功率？** 初答联系到以前项目中的状态机和重试。这个类比说明外围逻辑能改变执行过程。重试成功可以计入系统成功率，还要单独核对每次尝试由谁执行、尝试预算是否一致。
3. **程序独立完成抓取能证明 VLA 学会了吗？** 初答为不能，判断正确。待补充证据。若保持场景、初态和预算一致，禁用 VLA 后应记录哪些动作和结果？这是拟议对照，尚未执行。

**下一次先读后答**。读 [§4.2 末段](zotero://open-pdf/library/items/AMNDREDQ?page=6) 至第 7 页，找到作者描述“机器人正在接近目标”的句子。原文给了什么判断依据？有没有写明阈值？再核对 [第 16 页](zotero://open-pdf/library/items/AMNDREDQ?page=16) 的案例。程序完全替代策略的对照见 [第 15 页](zotero://open-pdf/library/items/AMNDREDQ?page=15)。
