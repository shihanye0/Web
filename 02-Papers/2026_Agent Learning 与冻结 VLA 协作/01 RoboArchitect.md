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

**P0 核心精读 · 12 月 19 日第一轮。** 已答动机三问、控制权四问和消融设计三问，见 [[#13.4 问答日志（带读过程）]]。已核对 §4.2 与图 7a、7b、6i。下一步对照 PLAMI §3.4 和表 1 的重试单位。原五问仍待完整复述，未核对运行代码或复现实验。

[Zotero 中英对照版](zotero://open-pdf/library/items/4U8DZPAL) · [本机翻译进度](http://127.0.0.1:8890/)

12 月 18 日 22:27，DeepSeek 双语版生成成功，共 21 页。展开 Zotero 原条目，选择附件 `RoboArchitect-deepseek-compare`。正在翻译时看「翻译任务」，结束后看「翻译历史」。图表、数据和关键措辞以英文原文为准。

[在 Zotero 阅读 PDF](zotero://open-pdf/library/items/AMNDREDQ) · [定位条目](zotero://select/library/items/WIZUEGHP) · [课题文献](zotero://select/library/collections/4G8S2NQS) · [arXiv 原文](https://arxiv.org/html/2610.42141v1) · [PDF](https://arxiv.org/pdf/2610.42141v1) · [GitHub](https://github.com/roboarchitect-ai/RoboArchitect)

英文预印本 v1，2026-10-30，21 页。页码按 PDF 计。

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

## 5. 关键图与证据

### 5.1 图表索引

- [图 7a、7b，第 16 页](zotero://open-pdf/library/items/AMNDREDQ?page=16) 对照 [§4.2 第 7 页](zotero://open-pdf/library/items/AMNDREDQ?page=7)。左、右两列比较程序修订前后的不同执行记录。
- [图 6i，第 15 页](zotero://open-pdf/library/items/AMNDREDQ?page=15) 对照 [§4.2 第 6 页](zotero://open-pdf/library/items/AMNDREDQ?page=6)。通用 X-VLA 在该设置下被程序策略替代。

### 5.2 接管与避免接管

![[RoboArchitect-fig07ab-控制权.png]]

**读图纠偏**。正文用了 “hand control back”，但图 7b 的图注明说修订版 “no longer takes the arm”。夹爪在 VLA 控制下接近目标时，Harness 仍可检查进度并决定保持原有动作来源。仅凭该图不能推出同一回合中曾先夺权再交还。要找实际介入后再查询 VLA 的例子，可读 §4.2 对图 3a 的说明。

### 5.3 程序全程替代

![[RoboArchitect-fig06i-程序替代.png]]

## 13. 阅读记录

### 13.4 问答日志（带读过程）

**2026-12-19 · 动机三问**。以下保留实际回答的含义，补充和待验证的设想分开记录。

1. **微调和 RoboArchitect 分别改了什么？** 初答提到微调解决执行问题，RoboArchitect 自动化人工设计 Harness 的流程。需补准优化对象。微调更新策略的可训练参数，本文的 Coding Agent 查看执行记录并改写 Harness 代码。区分谁改程序和谁在运行时发动作。
2. **权重不变，为什么还能提高成功率？** 初答联系到以前项目中的状态机和重试。这个类比说明外围逻辑能改变执行过程。重试成功可以计入系统成功率，还要单独核对每次尝试由谁执行、尝试预算是否一致。
3. **程序独立完成抓取能证明 VLA 学会了吗？** 初答为不能，判断正确。待补充证据。若保持场景、初态和预算一致，禁用 VLA 后应记录哪些动作和结果？这是拟议对照，尚未执行。

**2026-12-19 · 控制权四问**。保留初答和参考答案，区分论文描述与个人设计。

1. **为什么接管？** 初答正确，夹爪迟迟未接近物体。图 7a 中微调后的 X-VLA 在桌面上方扫动却不下降。回合后段仍未接近白球，程序借助指点工具定位，直接控制机械臂下探并抓取。该段没有给出数值阈值。
2. **已经由 VLA 控制，何来交还？** 初答准确识别旧程序把已开的抽屉推回。修订版避免多余接管，抽屉保持打开。图 7a 与 7b 是不同任务，不能串成一次接管和交还。见 [[#5.2 接管与避免接管]]。
3. **是谁完成了勺子任务？** 初答为 VLA 失败、程序帮助后成功。关键补充是通用 X-VLA 在该环境每步都要求夹爪全开。最终执行抓取和放置的是视觉程序策略，不能据此归功于 VLA。
4. **如何决定是否介入？** 初答为失败就接管、成功交给 VLA。待改进处是执行中尚未完成也可能正在进步。设计示例：先检查目标是否已完成，再看当前阶段的进度。仍在接近就继续，持续停滞或反复偏离才考虑介入，恢复后重新评估。最终成败与动作来源分开记录。此处是拟议规则，非论文已验证的统一触发算法。

**消融设计三问 · 课堂假设，非论文结果，未运行实验**

1. **怎样拆分贡献？** 初答独立提出 A 仅 VLA、B 仅程序、C 程序带持久记忆、D 两者协作，用 C−B、D−A、D−B 分别比较记忆、Harness 和 VLA。修正点是明确 D 关闭记忆，补 E 作为带记忆的完整系统。若 D 开启记忆，则应与 C 比较 VLA 增益。

| 组别 | VLA | Harness | 跨回合持久记忆 |
|---|---|---|---|
| A | 开 | 关 | 关 |
| B | 关 | 开 | 关 |
| C | 关 | 开 | 开 |
| D | 开 | 开 | 关 |
| E | 开 | 开 | 开 |

差值按成功率的百分点计算。D−A 衡量无记忆时加入整套 Harness 的效果，D−B 衡量无记忆时允许调用 VLA 的效果。E−C 与 E−D 分别衡量完整系统移除 VLA 和持久记忆的影响。C−B 只回答纯程序使用记忆的效果。各项无需相加，记忆可能改变 VLA 的作用。

2. **85% 与 83%**。初答认为主要依靠程序，或两者差别不大。若其余条件一致，只能确认观测成功率相差 2 个百分点。缺少配对结果、样本量和不确定性，不能断言等效或推断完整系统里由谁抓取。
3. **85% 与 15%**。初答认为系统高度依赖 VLA 执行动作。移除后低 70 个百分点，支持该配置依赖 VLA 的可用性。关键作用可能仅出现在某个阶段。需查动作来源与执行轨迹，不能说 VLA 独立完成了 70% 的任务。

**实验约束**。同一任务与初态配对，固定判据、时间和重试预算。禁用 VLA 后沿用预先定义的程序分支，若另写控制器则另列基线。带记忆组从同一记忆快照开始，固定任务顺序并隔离读写。记录两组都成功、仅一组成功和都失败的回合，以及关键动作由谁发出。
