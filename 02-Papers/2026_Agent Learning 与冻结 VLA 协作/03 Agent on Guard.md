---
title: "Agent on Guard: Self-Improving Runtime Intervention for Robust Robotic Manipulation"
date: 2026-12-25
type: paper
status: reading
tags: [paper, deep-reading]
authors: [Gengming Cui, Mingfei Han, Jiawei Zhang, Mozheng Liao, Yunkai Guo, Minghao Jin, Tingwen Du, Salman Khan, Xiaojun Chang, Zhihui Li]
venue: "LeapWing AI Technical Report / arXiv"
year: 2026
arxiv: "2611.30101v1"
code: ""
related_project: "动态环境下的机器人操作与 Agent Learning"
---

# Agent on Guard

## 0. 阅读状态与来源

- [原文](https://arxiv.org/html/2611.30101v1) · [PDF](https://arxiv.org/pdf/2611.30101v1) · [[泛读调研笔记]]。2026-11-23 预印本。中国科学技术大学、LeapWing AI、MBZUAI、中科院自动化所。
- 材料在 study-plan/papers/2611.30101v1-agent-guard-self-improving-runtime。PDF 14 页，SHA-256 为 a7d64fd23d15960e97d21f58d3628c8a600e4f601b88f1b17e9e9c5b06c2c5fa。核对 PDF 水印、正文源码及图表。未核实官方实现、专用权重或训练轨迹发布，未复现。
- 已读表 1、4 与图 6、7。下次对照表 2、3 与图 8，检查跨基准、在线与开发成本及真机证据边界。

### 12 月 25 日思考题 · 12 月 26 日已作答

1. 假设成功率从 60% 升至 75%，平均得分从 75 升至 85，平均完成时间从 30 秒增至 55 秒，推理成本增至 4 倍。如何评价学习效果？是否部署，依据是什么？
2. 掉落后立即接管补抓、先等待底层策略自行恢复，两条经验在各自场景中都很成功。如何保存两条经验？再次掉落时依据什么选择？

以上是讨论题，数字为假设。

**本人回答**　成功率和得分提高，部署要结合原推理成本和已有成功水平判断。经验应记录机器人姿态、任务阶段、进度、环境和时刻，按当前情况选择。

**AI 复盘**　30 秒到 55 秒指完成时间，开发学习耗时未知。假设每回合推理成本从 c 变为 4c，每 100 回合多成功 15 次，多花 300c，每多成功一次增加 20c 推理支出。另算占机时间和开发成本。两条成功经验都保留，同时记录失败、动作前几帧的变化、剩余步数、动作及后果。在相同状态和预算下比较两种选择，避免把场景容易误当成动作有效。D18 第 360 步只剩完整补抓所需的 160 步，再执行一步就失去该选项。

## 2. 核心概念与术语

Agent Learning 是本项目的研究范围。AoG 把系统继承并修订监控、恢复与交还程序称为物理 RSI。若采用更严格的[物理 RSI 证据分级](https://arxiv.org/html/2610.38266v1)，还要区分能力提高、改进过程改变、同起点同预算下新过程是否带来更大后续增益。另见[实验综述](https://arxiv.org/html/2612.06775v1)。术语不能构成方法优势。

## 3. 论文贡献与方法主线

### 第 5 站中 · 评价与迁移

![[AoG-tab01.png]]

§4.1–4.2，RoboDojo-Sim 全量 42 × 50 回合，五类能力等权平均。Precision 中 VPP2 的 SR 35.17% 高于 PhysicalRSI 1.0 的 32.50%，Score 43.03 低于 46.37。排序变化说明指标影响判断，无法从汇总表定位到具体失败步骤。

![[AoG-fig07.png]]

§4.3 在相同目标任务上对比冻结的不同来源程序，相对初始程序的成功率增量为 29.67、20.98、19.35 个百分点。后两组差 1.63 个百分点，不能据此断言相关性稳定有益。配对附录缺失见下。

本人独立提出核对条件与环境、先测新任务基线、同时保留部分进度。AI 补充检查配对中救回与退化回合、独立测试、相同资源与工具、跨轮波动。双罐可事后记录起点与终点分别哪些罐在篮，单独统计丢失既有成果，避免把反复抓起计作累积进度。未实施评分器。

### 第 5 站上 · §4.3 表 4

![[AoG-tab04.png]]

RoboDojo-Sim 开发评估每个配置 42 项任务各 5 场景，按五类能力宏平均。完整轨迹反馈 54.17%，局部反馈 49.00%，差 5.17 个百分点。比较的是更新时是否使用交还后的结果，不能推出某次掉落必然由交还过早造成。原文表中未给该差值的置信区间。

### 图 3 三问复盘

本人独立提出提起可兼有恢复与感知作用，列出恢复程序、交还条件和稳定性检查，主张按场景寻找更快且可靠的组合。尚待独立说明怎样用相同状态对照排除其他原因。AI 补充：接管说明谁控制，感知要看是否用新证据改变下一步。若交还前已滑、交还后才滑或已主动开爪，优先排查项不同。假设的 95/100 与 90/100 不证明普遍优势。

§4.4 笔与齿轮案例涉及方向，未单独估计姿态修正的边际收益。D18 脚本固定目标方向参数，没有独立验证罐体相对夹爪的姿态。将其作为解释差异的候选变量，暂不研究精确姿态控制。相邻工作见 [Zhao 等，任务导向抓取](https://proceedings.mlr.press/v155/zhao21c.html)。

### 第 4 站 · §4.2 图 3 双臂传钥匙

![[AoG-fig03.png]]

图 3（第 7 页）横向读时间，纵向比较独立 Agent、独立策略与 AoG。上排 Agent 第二次传递拿到了钥匙，但调姿时滑动。中排策略在钥匙落桌后空手继续接近锁。下排调整接收抓姿，递出手松开后抬起确认握持，旋转时仍保持，最终插入。前两种失败分别暴露出局部修复没有经受后续运动和必要前提丢失后仍然执行的问题。

§3.2 要求恢复到支持下一子目标的状态，§3.3 依据后续表现修订。图 3 未标出控制权交还的精确时刻，没有在同一中间状态比较不同恢复终点。不能仅凭下排成功判定某一帧最优。汤罐类比属于教学示意，旧 D18 工具未做抓起后交还实验。

### 第 3 站 · §3.2–3.3 修复、交还与跨轮更新

接管指决策权切换，恢复指修复阻碍后续任务的物理条件，交还指让原策略依据新观测重新规划动作。会话保持让 Agent 能复用程序和变量，但需要重新检查物体状态。每次先声明预期变化，执行短段并核验。当前子目标可由 Agent 完成，预算足够时也允许执行到终局。

| 完整轨迹中的证据 | 优先复查的对象 |
|---|---|
| 对象没有发生预期变化 | 恢复程序、适用条件 |
| 修复保持有效，交还后策略不前进 | 恢复终点、交还前提、延长接管是否有用 |
| 接管时已丢失必要支撑或抓持 | 监视条件、复查时机 |
| 修复成功但挤占后续步骤 | 恢复预算及留给原策略的余量 |

以上是修订线索，无法单凭一次失败认定原因。编程 Agent 在执行中形成可复用程序，回合末依据完整轨迹、最终结果、故障复发和动作消耗修订。下一轮继承指导、程序以及带有适用条件和反例的经验。§4.1 仿真每个基准和模型组合各 5 轮，§4.4 真机 4 轮。更新阶段两模型权重冻结，真机底层策略在此前微调过。评测不跨测试回合继承新反馈。未核实逐轮开发回合数、提示词、存储格式与候选淘汰规则。

![[AoG-fig02.png]]

图 2 上方的 Planner 维护子目标、控制者和复查条件。中间三部分依次表示何时接管、如何恢复、何时交还。下方记录交还后反馈，用完整轨迹修订下一轮。§3.1 式 1 在有交还的分支用 $t_o,t_0,t_1$ 标记观测、接管和交还。观测到接管之间策略仍执行，接管清队列，交还依据新观测生成新动作。§3.2 允许保持控制到任务结束。未见公开的统一代价权重或固定交还阈值。

### 讨论记录

本人提出先暂停再推理，指出恢复能力提高可改变干预选择，并提出按成功率、成本和延迟比较交还与继续。AI 补充：先核对下一子目标前提，交还后验证进展与复发。独立设计判据待查。[Tripwire](https://arxiv.org/html/2611.27182v4) 在触发后先停策略再唤醒 Agent。D18 脚本阻塞等回复，不能拿这条轨迹证明推理期间原策略继续运动。0.3 至 2.5 秒为教学假设。

## 1. 研究问题与边界

![[AoG-fig01.png]]

图 1a 左侧展示分类、叠积木和补数字任务的物理结果，中间是规划器协调介入、恢复和交还，右侧是观察、推理、接管和交还的时间关系。下方 b、c 分别汇总在线代价与任务表现。表 3 的在线代价不含开发迭代。

作者在 §1–2 对 Physical RSI 1.0、EmbodiedEvo 和 ASPIRE 的比较着重于决策何时可以改。真实状态会在推理中发生变化，恢复动作也消耗后续预算。作者因此联合修改控制分配与恢复程序，检查修复后原策略能否继续推进。§3.2 允许保留控制直至结束，交还取决于后续子目标前提。

### 本课题的判断与待核证据

双罐 D18 的补抓工具调用后结束回合。它支持特定状态下补抓有用，未检验交还。先撤下“按剩余时间选择是否检查或接管”“根据后续进展修订恢复流程”的独立新意。后续核对同状态分支对经验更新是否有额外价值，需要比较同预算完整轨迹更新和简单规则。未找到完全相同的主张不等于创新已成立。

§4.3 图 7 的源任务选择声称见附录 C。v1 源码 sec/04_experiments_gm.tex 第 368 行指向它，main.tex 第 68 行注释了附录引用，源码包未见对应文件。PDF 第 14 页止于参考文献。作者报告的迁移增益可以引用，具体配对与选取依据未核。

> [!info]- 12 月 25 日补查（UTC，计数为返回文本含链接标题行，含重复，索引截断量未知）
> 项目名、原文与邻近方法补查未定位独立附录或官方仓库。多次返回原作或聚合页，未用于证明不存在后续工作。
> 08:20:00 网页 · 12 · `"Agent on Guard" "2611.30101" github official code AoG robotic manipulation authors`
> 08:20:00 网页 · 8 · `"Agent on Guard" robotic interventions manipulation "handover" after:2026-11-24 arxiv inspection intervention learning`
> 08:20:00 网页 · 0 · `site:arxiv.org after:2026-12-20 "robot" "intervention" self-improving runtime robot manipulation recovery handover inspect`
> 08:21:09 网页 · 0 · `"Agent on Guard" "Gengming Cui" robot "Appendix C" site:github.com OR site:github.io OR site:leapwing.ai`
> 08:21:09 网页 · 2 · `"Agent on Guard" 机器人 接管 自我改进 中国科大 site:zhihu.com OR site:linux.do OR site:github.com`
> 08:21:09 网页 · 0 · `site:arxiv.org "RoboDoctor" robot recovery handover failure mode experience Zetta embodied manipulation`
> 08:20:00 文献 · 12 · `counterfactual branches learn whether to gather additional observation embodied manipulation intervention recovery time cost robotic policy verification`
> 08:21:09 文献 · 12 · `"Agent on Guard" "recovery" inspection counterfactual intervention collaboration policy switching opportunity cost resumption frozen robot agents`
