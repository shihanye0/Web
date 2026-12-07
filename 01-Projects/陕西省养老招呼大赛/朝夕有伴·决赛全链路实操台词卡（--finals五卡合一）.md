# 朝夕有伴 · 决赛全链路实操台词卡（`--finals` 五卡合一）

> 关联文档：[[朝夕有伴·决赛排练台词本]] ｜ [[朝夕有伴·决赛首轮实操台词卡（--finals三场景）]] ｜ [[常见脚本指令]]
> 适用范围：通过统一入口 `speech/competition_hub.sh --finals` 驱动全部 5 张比赛排练卡（**①情绪陪伴→活动、②文娱点播→鼓掌/换事、③用药提醒→护理、④夜间守护→递水门禁、⑤紧急求助→护理工作台接单**）及单点护理/活动。默认演示档案 `elder-id=1`（王大爷，76 岁，101 房），全流程使用每轮隔离数据库 `session.sqlite3`，不污染正式库。
> 当前边界说明：
> - 离线编排、7 场景预检与工作台实时接单已通过自动化验证（556 项离线测试通过）；主机网口 `enp3s0` 接通 G1 后需按本文顺序完成首轮实机走台。
> - 本地戏曲目录 `speech/scenarios/companion_entertainment/content/opera/` 现有黄梅戏（2 首）和京剧（1 首），尚未放入秦腔音频；将文件名含 `秦腔` 的音频直接放进该目录，点播秦腔时即自动优先命中，无需改代码。
> - 卡⑤真实手机 L3 外呼默认关闭，仅在显式传入 `--phone-url` 时启用。

---

## 一、开场前准备与三步启动（单行可直接复制）

**现场安全条件**：支架/挂钩承重防倒、双脚触地、充电线断开、手臂与全身范围清空、现场有人守急停、`enp3s0` 已连通机器人；如跑卡①/②视觉需连接 RGB 相机（默认 `/dev/video0`），如跑卡④需连接红外相机（默认 `/dev/video2`），如跑卡④递水需确认 `8792` VLA 服务可达且桌侧横移与转向净空。

1. **只读检查语音服务、情绪服务与 FSM500**（需看到 `ready: true`）：
```bash
cd /home/user/github-product/g1-dex3-care-vla && bash speech/competition_hub.sh --finals --check
```

2. **启动五卡合一连续接待**（核对安全提示后输入 `y`，等终端打印 `hub_waiting_for_opening` 并复制 `run_directory`）：
```bash
cd /home/user/github-product/g1-dex3-care-vla && bash speech/competition_hub.sh --finals --elder-id 1
```
- 如需离线视频排练卡④（不接真实红外相机），可加参数：
```bash
cd /home/user/github-product/g1-dex3-care-vla && bash speech/competition_hub.sh --finals --elder-id 1 --night-camera /home/user/zhangxu/elderly_monitor/calib_data/videos/夜间异常起身3.mp4
```
- 如需在卡⑤演示真实手机外呼，额外追加 `--phone-url http://<手机IP>:8765`（务必先做手机桥预检）。

3. **另开终端启动本轮隔离护理工作台**（替换 `<run_directory>`，浏览器打开 `http://127.0.0.1:8766/`）：
```bash
cd /home/user/github-product/g1-dex3-care-vla && python3 -m care_console --port 8766 --finals-run '<run_directory>'
```

4. **正式开场**：工作台和录像就绪后，回到步骤 2 终端按一次回车。**每轮开口以终端出现 `hub_mic_ready` 为准**。

---

## 二、待命双模触发（自然语音 + 场控一键热键）

待命态下，评委任选哪张卡，既可由扮演老人直接开口说首句，也可由场控在总控终端直接按数字键立即切入（按下立即打断当前等待录音，无需回车）：

| 热键 | 对应场景 | 等效触发首句 |
| :---: | --- | --- |
| `1` | 卡① 情绪陪伴（自动复用/拉起 `elder_api` + RGB 视觉） | `陪我聊两句吧。今天翻出来一张老照片。` |
| `2` | 卡② 文娱点播（秦腔优先 + 播中换事 + 曲终自然鼓掌） | `今儿想听段秦腔，你给我放一段吧。` |
| `3` | 卡③ 用药提醒（支持复播、听清回执与无缝转护理） | `午饭吃完了，我那份药到点了吗？` |
| `4` | 卡④ 夜间守护（红外起身询问 + 场控门禁交接递水） | `我准备睡了。夜里我要是起来，你帮我留意着点。` |
| `5` | 卡⑤ 紧急求助（0 级优先 + 工作台实时告警与接单） | `来人啊！帮帮我！` |
| `6` | 单点日常护理（膝盖酸胀） | `今天走过来，膝盖有点酸。` |
| `7` | 单点社区活动（查询与报名） | `明天下午有什么活动？` |
| `Ctrl+C` | 安全收场（有序停流、清理子进程、保持 FSM500） | — |

---

## 三、五张决赛实操台词卡（可任意顺序点选）

### 卡①｜情绪陪伴 → 低落捂脸关怀 → 社区活动报名

1. **入口（语音或按 `1`）**：老人说 `陪我聊两句吧。今天翻出来一张老照片。`（无道具备选：`陪我坐会儿吧。`）
2. **G1 接管**：`好啊，我听着呢。`（后台启动 RGB 视觉观察并按需拉起 `elder_api`）
3. **老照片与捂脸**：老人看照片聊往事后，低头捂脸短暂停顿（让 G1 先开口）。
   - 视觉检出低落/捂脸时，G1 触发一次 `open_palm_invite` 倾听邀请并主动开口：`不着急，我在这儿。您还想说说他吗？`
4. **倾诉与引出活动**：老人继续说 `他搬去跟闺女住了。以前一吃完饭，我俩就坐这儿说话。` → 听到 G1 提议看活动后答 `好，看看明天下午的。`
5. **无缝交接活动场景**：系统经 `handoff.json` 自动切入 `activity`，读出真实日程 → 老人说 `手工那个` → `我想参加` → G1 亮绿色确认灯（20）复述活动名 → 确认说 `好，给我报上吧`（或拒绝说 `我再想想，今天先别给我报` 验证不新增报名）→ `先这样吧` 回待命。
6. **核对点**：工作台显示情绪日志与活动报名意愿记录；结束后 RGB 相机进程完全回收，不占用 `/dev/video0`。

### 卡②｜文娱点播（秦腔）→ 播中换曲/换事 → 曲终自然鼓掌

1. **入口（语音或按 `2`）**：老人说 `今儿想听段秦腔，你给我放一段吧。`（在卡①中直接说 `我俩以前就爱听戏。给我来段秦腔吧。` 也会无缝交接进入本卡）
2. **播放与播中控制（陕西话回应）**：
   - 换曲测试：播放中直接说 `换一首` 或 `换成音乐` / `换成新闻`。
   - **换事测试（反例/串场）**：播放中说 `先别放了，我膝盖有点酸。` → 先停流并校验 `stop_result: 0`，再无缝转入护理咨询，老人无需重复病情。
3. **曲终自然鼓掌**：等戏曲自然播完，老人面向 RGB 相机微笑鼓掌。
   - G1 检出鼓掌后仅问一句：`我也给这段戏鼓个掌，好吗？`
   - 确认分支：老人说 `好呀` → G1 执行官方鼓掌动作（17），随后回待命。
   - 拒绝分支：老人说 `我拍两下就行，你歇着` → G1 回复 `好的，那我陪您听着。`，不抬臂鼓掌，直接回待命。
4. **普通停止**：不想听时说 `不想听了`，核对 `speech/runtime/companion_entertainment/g1_media_bridge.log` 末行 `status` 为 `interrupted` 且 `stop_result` 为 `0`。

### 卡③｜用药提醒 → 没听清复播 → 无缝转膝盖护理

1. **入口（语音或按 `3`）**：老人说 `午饭吃完了，我那份药到点了吗？`（或 `帮我看看，中午的药几点提醒我？`）
2. **播报与复播**：
   - G1 按演示计划逐项播报药名与已核对说明，并问 `您听清了吗？`
   - 老人说：`后面那句我没听清，你再说一遍。` → G1 完整重播一次。
   - 老人说：`这回听清了。` → G1 回复 `好的，我记下您已听到提醒。`，写入 `medication` 回执。
3. **无缝转护理咨询**：
   - 接着在短追问窗内说：`对了，我今天走过来，膝盖有点酸。`（哪怕和“这回听清了”连在一句话里说，也会先保留“听清了”回执再转交护理）
   - G1 自动转入 `care` 按档案追问 → 老人按实回答（例如 `走路跟平时差不多，就是走一阵有点酸` 或 `一直不影响走路`，核对不误建工作人员待办）→ `行，我记下了，先这样吧。` 回待命。
4. **只点单点护理（按 `6`）**：直接说 `今天走过来，膝盖有点酸。`，走完护理即回待命。

### 卡④｜夜间红外守护 → 起身询问 → 受监督递水门禁

1. **入口（语音或按 `4`）**：老人说 `我准备睡了。夜里我要是起来，你帮我留意着点。`（或 `今晚帮我照看着点，我常半夜起身。`）
2. **红外监控启动**：后台以纯视觉模式拉起 `run_monitor.py`（不抢麦、不抢喇叭），确认存活后 G1 说 `好，您安心休息。`
3. **红外检出起身**：老人按站位躺稳后自然起身，`events.jsonl` 写入 `night_rise` 并推送工作台，随后自动释放红外相机，G1 轻声询问：`您起来了，是有什么需要吗？`
4. **三个分支走法**：
   - **喝水递水（主流程）**：老人答 `我口渴了，想喝水。` → G1 说 `好，您坐稳了，稍等。` 后退出语音子进程并移交总控。
     - 总控打印 **[卡④ 夜间递水门禁]**，**暂不自动移动机器人**。
     - 场控确认桌侧横移与转向净空、原杯位移出扫掠区、急停就位后，**按回车放行**（输入任意其他字符则跳过递水）。
     - 总控自动释放底盘锁并把前台终端直接交给 `RUN_NAVIGATION_GRASP.sh`（全程保留 `q` / `Ctrl+C` 现场接管）。递水完成后自动收回底盘锁并检查模式，若不在 `FSM500` 则提示场控确认净空后按回车恢复。
   - **安全解除（反例）**：老人答 `我没事，不用叫人。` → G1 安抚回复 `好的，那您慢点，我不打扰您了，有需要随时叫我。`，记录解除回执回待命。
   - **无人回应升级（反例）**：两次询问均静默 → 自动写入 L3 告警并通知工作台，播报已通知护理员。
   - **红外检出跌倒 L3**：自动转交卡⑤走跌倒 L3 直报通道。

### 卡⑤｜紧急求助 → 护理工作台实时接单（可选 L3 手机外呼）

1. **入口（语音或按 `5`）**：老人直接喊 `来人啊！帮帮我！`（或 `救命啊` / `快叫护理员`）。此通道为 0 级优先，即使录音被截断也能直达，不经大模型、不挥手。
2. **快速确认**：G1 亮确认灯（20）并立刻问：`我听见了，需要我帮您叫人吗？`
3. **两条分支**：
   - **确认求助（主流程）**：老人答 `要，帮我叫人。`（或无回应按安全优先自动升级）
     - G1 **先**把 `L3 audio_distress` 写入 `events_audio.jsonl`、写入 `urgent` 需求记录，并主动注册数据源与触发工作台 `/api/notify`，**再**按真实推送结果播报 `已经向护理工作台发出紧急求助了，请您先不要移动，护理员马上过来。`
     - **护理员现场操作**：在 `http://127.0.0.1:8766/` 打开新出现的 L3 告警，核对床位、时间与原话，点击**接单**（状态变为 `acknowledged`），口述：`我收到的是〔屏上床位〕刚才的求助。这单我接了，我现在过去看看。`
   - **误喊取消（反例）**：老人答 `我没事，不用叫人。` → 不写异常告警，仅记取消记录，播报 `好的，您没事就好。我就在这里，有需要随时叫我。`
4. **护理急症与防误报对照（顺手可测）**：
   - 真急症直达护理急症分支：`我突然喘不过气。` / `我没有胸痛现在喘不上气。` / `我突然说不出话，半边身子没劲。`
   - 防误报静默：`我没有明显的胸痛。` / `新闻里说有人喊救命。`

---

## 四、头灯与现场异常处置速查

| 状态 | 头灯效果 | 编号 |
| --- | --- | ---: |
| 等待开口 / 倾听 | 高亮青色深呼吸 | 25 |
| 分析与处理中 | 紫色脉冲 | 18 |
| 二次确认（报名 / 鼓掌 / 求助） | 绿色双次确认 | 20 |
| 已回应 / 交接中 | 单次回应 | 19 |
| 播放中（音乐 / 新闻 / 戏曲） | 琥珀呼吸 / 暖白呼吸 / 紫色稳亮 | 12 / 10 / 6 |
| 场景正常告别 | 暖白渐暗 | 22 |
| 急症结束或异常退出 | 熄灭 | off |

- **出现 `hub_mic_noise_warning`**：环境底噪超安静门阈值，先压低现场背景音后再说下一句。
- **停在 `hub_paused_for_operator`**：某场景异常退出（如媒体停流未确认或网络超时）。肉眼确认音频、手臂均已静止且机器人仍为 `FSM500`，再按回车于同一目录恢复接待，或输入任意字符收场。
- **收尾核对**：检查 `run_directory` 下各子目录的 `interaction.jsonl`、`events.jsonl`、`events_audio.jsonl`、`emotion-dashboard.jsonl` 与 `session.sqlite3`；确认无残留控制进程；下架或充电前先让支架完全承重，再单独执行模式退出。

---

## 五、附：4 条独立链路单跑命令（单模块排障与兜底备选）

> 当某条链路需要脱离总控单独调试、标定或复现时使用。**运行任何单跑命令前，务必先确认 `competition_hub.sh` 已退出且无残留进程**（`pgrep -af 'meeting_demo|run_monitor|autodial_optout|g1_mobile_navigation_grasp|g1_elder_companion'` 应为空）。

### 1. 情绪相机 + 多轮陪伴对话（独立跑）
```bash
cd /home/user/github-product/g1-dex3-care-vla && bash scripts/g1_elder_companion_emotion_camera_dialogue_run.sh --confirm-g1-companion-camera-dialogue
```
（前置需已启动 `speech/run_server.sh`（8780）与 `speech/scenarios/elder_companion/run_elder_api.sh`（8810/8811）。）

### 2. 单次定时用药提醒（独立跑）
```bash
cd /home/user/github-product/g1-dex3-care-vla/speech && venv/bin/python -B scenarios/medication_reminder/run.py demo --answer '后面那句我没听清，你再说一遍'
```
正式单次定时计划登记与执行（替换 ISO 时间为当前后 1 分钟）：
```bash
cd /home/user/github-product/g1-dex3-care-vla/speech && venv/bin/python -B scenarios/medication_reminder/run.py plan --id rehearsal-01 --elder-id 1 --medicine '测试降压药A' --notice '测试降压药A=餐后服用' --at '2026-12-07T12:00:00+08:00' && venv/bin/python -B scenarios/medication_reminder/run.py run --id rehearsal-01 --elder-id 1
```

### 3. 夜间红外起身 / 跌倒监控（独立跑）
夜间红外实时起身（`/dev/video2`，先不带物理递水时设 `WATER_CMD=0`）：
```bash
cd /home/user/zhangxu/elderly_monitor && CAM=2 NIGHT=night BED_ROI=170,340,200,90 AUDIO=robot WATER_CMD=0 bash run_night_water.sh
```
离线视频回放验证（`夜间异常起身3.mp4`）：
```bash
cd /home/user/zhangxu/elderly_monitor && /home/user/miniconda3/envs/tv/bin/python run_monitor.py --source calib_data/videos/夜间异常起身3.mp4 --night night --bed-roi 170,340,200,90 --fps 10 --weights yolo11s-pose.pt --audio silence --asr none --no-dialog --no-notify --no-popup --out /tmp/night_rise_check.jsonl
```

### 4. 现役受监督导航递水 & 手机外呼预检（独立跑）
- **导航递水只读预检**（不移动机器人）：
```bash
bash /home/user/g1-deploy/a-to-b2-grasp-verify-fix-20261203/RUN_NAVIGATION_GRASP.sh --prepare-only near
```
- **导航递水正式执行**（需现场交互终端，保留 `q` / `Ctrl+C` 接管）：
```bash
bash /home/user/g1-deploy/a-to-b2-grasp-verify-fix-20261203/RUN_NAVIGATION_GRASP.sh --confirm-auto-start-navigation-motion-grasp near
```
- **手机外呼桥只读预检**（不拨号，替换实际手机 IP）：
```bash
cd /home/user/zhangxu/elderly_monitor && /home/user/miniconda3/envs/tv/bin/python autodial_optout.py --phone-url http://10.42.0.117:8765 --preflight
```
