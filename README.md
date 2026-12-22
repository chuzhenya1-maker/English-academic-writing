<div align="center">

<img src="assets/banner.svg" alt="English-academic-writing Banner" width="100%">

<br/>

[![Release](https://img.shields.io/badge/Release-v1.0-2563eb?style=flat-square)](https://github.com/chuzhenya1-maker/English-academic-writing/releases)
[![Agents](https://img.shields.io/badge/Agents-Claude%20Code%20%7C%20Codex%20%7C%20Antigravity%20%7C%20Cursor%20%7C%20Gemini-0f172a?style=flat-square)](#1-分钟极速安装)
[![Dependencies](https://img.shields.io/badge/Dependencies-Zero-10b981?style=flat-square)](scripts/count_words.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-f59e0b?style=flat-square)](LICENSE)

**简体中文** · [English](./README_EN.md) · [真实效果对比](#真实场景效果对比) · [1 分钟极速安装](#1-分钟极速安装) · [10 大按需模块](#渐进式按需架构10-大专题模块) · [提示词模板](#开箱即用提示词模板)

</div>

---

## 为什么你需要这个学术写作 Skill？

很多科研人员用通用大模型写或改英文论文，往往会掉进**两个致命极端**：

1. **越界吹嘘与隐蔽幻觉（Overclaiming & Silent Hallucination）**  
   把 `p = 0.89` 写成 *"proves equivalent safety"*；把噪声从 `18.4 dB` 降到 `6.2 dB` 写成 *"eliminated baseline noise"*；看到前后时间相邻就擅自加上 *"Therefore"*；甚至当你的摘要（`N = 120`）与方法（`N = 128`）样本量不一致时，悄悄替你改掉数字、脑补统计软件和页行号。
2. **病态“防御性写作”（Pathological Defensive Writing）**  
   一旦要求“严谨”，模型又走向另一个极端：面对预注册双盲 RCT（`p < 0.001`）的确凿因果证据，还叠床架屋地写 *"may potentially tend to be associated with..."*；润色尖锐的方法学批判时擅自“和稀泥”钝化论点；写局限性时满篇 *"must be interpreted with extreme caution"* 提前把刀子递给审稿人；回复审稿恶评时未错先道歉，还把大段辩解塞进正文污染论文主线。

**`English-academic-writing` 的核心准则只有一条——双向证据校准（Bidirectional Evidence Calibration）：**

> **证据既是天花板，也是地板（Evidence sets both the ceiling and the floor）。**  
> 证据到哪里，论断就精确写到哪里：**证据不足时半步不越界，冲突数据强制隔离；证据确凿时直陈因果、锋芒不减、无错绝不致歉。**

---

## 真实场景效果对比

以下均来自独立上下文盲测的真实交付对比：

| 科研高频场景 | ❌ 通用 AI 常见翻车写法 | ✅ `English-academic-writing` 实际交付 |
|---|---|---|
| **1. 强因果双盲 RCT**<br>(`N = 420, p < 0.001`) | *"The novel regimen **may potentially help alleviate** resting pain to some extent and **seems to be associated with** lower nausea..."*（过度软化，丧失因果力度） | *"Among adults aged 18–75 years undergoing elective laparoscopic cholecystectomy, the novel analgesic regimen **significantly reduced** resting pain scores at 24 hours postoperatively..."*（强因果动词 + 精准人群定界） |
| **2. 耗时与倍速数学陷阱**<br>（中文：“耗时 3.8 ms，比基线 14.2 ms 快了 73.2%”） | *"...was 3.8 ms, which is **73.2% faster than** the baseline Transformer model (14.2 ms)."*（混淆时间相对降幅 `73.2%` 与速度倍数 `3.74×`，且耗时与模型未同类比较） | *"At a sampling rate of 500 Hz, the single-inference time of the lightweight convolutional model was 3.8 ms, **73.2% shorter than that of** the baseline Transformer model (14.2 ms)."* |
| **3. 非显著结果与降幅边界**<br>(`p = 0.84` / `18.4 → 6.2 dB`) | *"proving **identical readmission risk**"* / *"our filter **eliminated** baseline noise"*（把未检出差异当等效，把下降当清零） | *"**with no statistically significant difference** between the two groups (p = 0.84)"* / *"Our adaptive filter **reduced** baseline noise (mean power decreased from 18.4 dB to 6.2 dB)"* |
| **4. 尖锐学术批判润色**<br>（指出基准测试 38% 数据泄漏） | *"Leaderboard scores **might somewhat overestimate** generalization, although ChemBench-v1 remains a valuable benchmark..."*（擅自钝化锋芒、强行端水） | *"Leaderboard scores **substantially overestimate** true out-of-distribution generalization. Consequently, reported accuracy exceeding 95% **does not establish** zero-shot chemical reasoning; rather, it **reflects memorization**..."* |
| **5. 稿件内部数据/日期打架**<br>（4月10–25日随访，却写4月12日全量锁库） | 悄悄删掉其中一个日期，或自行猜测“分批锁库”替作者圆场 | 正文用方括号隔离原值：`between [April 10 and April 25, 2025] ... completed on [April 12, 2025]`，稿外单行点明时间悖论交作者核实，**绝不擅改原始记录** |
| **6. 审稿人无理恶评反驳**<br>（强求在 256 KB 微控制器上部署 70B 大模型） | *"We deeply apologize for this limitation..."* 并在论文正文里塞入 200 词解释为什么没用大模型 | **无错绝不道歉**：回复信用 `256 KB RAM / < 5 ms` 物理极限与配对 DeLong `p = 0.0006`（误报降低 `31.0%`）正面回击；**正文仅补 1 句客观硬件约束，绝不提及 LLM** |

---

## 四级编辑权限锁与自适应反馈

不再担心 AI “借润色之名重写你的逻辑”或“为一句话输出五百字说教”：

- **起草与重构（Draft & Restructure）**：支持从零散中文实验笔记、图表读数直接生成英文段落；先排段落论证功能，再落笔成文。
- **纯语言精修锁（Polish-Only Lock）**：当指定“仅润色”时，严锁原有论证顺序、LaTeX 公式（`$\alpha = 0.05$`）、引用标签（`\cite{...}`）及受试者逐字直接引语（如退出日志原话）；**对作者已写清楚的句子绝不做装饰性替换**。
- **纯整稿核查（Check-Only Audit）**：一字不改原稿，按 `位置｜原文短引｜问题及依据｜建议或待核问题` 排查跨章节样本分母、百分比 vs 百分点、统计推断越界与参考文献“有引无目 / 有目无引”。
- **长短自适应稿外说明**：
  - **单句 / 短片段（`≤ 3 句`）**：不分栏铺陈，仅在确有语义修正或硬冲突时附 **1–2 行极简批注**（无冲突免说明）；
  - **完整小节 / 整稿核查**：自动展开 **重要缺口 / 必须核对的事实 / 选择性文风建议** 三分栏审计清单；
  - **纯英文模式**：提示词注明“只给英文净稿”时，零中文夹杂。

---

## 渐进式按需架构：10 大专题模块

采用 **Progressive Disclosure（渐进式上下文加载）** 架构：主入口 [`SKILL.md`](SKILL.md) 仅 38 行，每次根据任务精准加载 **1–3 份**专题参考文档，节省约 75% 上下文开销并杜绝跨体裁规则串扰：

```mermaid
flowchart LR
    Router["SKILL.md<br/>权限判定与路由中枢"] --> U1["U1 学术文体<br/>style.md"]
    Router --> U2["U2 研究计划<br/>proposal.md"]
    Router --> U3["U3 引言与综述<br/>introduction-review.md"]
    Router --> U4["U4 研究方法<br/>methods.md"]
    Router --> U5["U5 结果及讨论<br/>results-discussion.md"]
    Router --> U6["U6 研究结论<br/>conclusion.md"]
    Router --> U7["U7 摘要及著录<br/>abstract-references.md"]
    Router --> U8["U8 投稿与返修<br/>submission.md"]
    Router --> App["附录 1–3 排期与流转<br/>appendices.md"]
    Router --> Chk["跨章节整稿核查<br/>manuscript-checks.md"]
    U7 --> Script["确定性摘要计词器<br/>scripts/count_words.py"]
```

| 模块文件 | 覆盖章节与核心质控点 |
|---|---|
| [`references/style.md`](references/style.md) | **U1 学术文体**：正式度校准、多词动词精确替换（区分 *reduce* 与 *eliminate*）、正式否定、句间因果/顺承衔接、直接引语保护 |
| [`references/proposal.md`](references/proposal.md) | **U2 研究计划**：工作题名拟定、研究问题与陈述句目标对齐、现有/待申请/第三方资源边界切割、可行性兜底 |
| [`references/introduction-review.md`](references/introduction-review.md) | **U3 引言与综述**：研究空间递进、引用时态切换、引用动词证据分级（*reported* vs *hypothesized* vs *challenged*）、拒绝对仅知标题的未读文献编造结论 |
| [`references/methods.md`](references/methods.md) | **U4 研究方法**：分析单位与分母锁定、主动/被动责任归属（禁止擅加 *independently / blinded*）、步骤时序悖论侦测、问卷八步核查 |
| [`references/results-discussion.md`](references/results-discussion.md) | **U5 结果及讨论**：图表三步叙述（禁用 *steadily* 掩盖中途回落）、百分点（*percentage points*）与相对变化区分、双向论断强度校准 |
| [`references/conclusion.md`](references/conclusion.md) | **U6 研究结论**：研究问题闭环回答、多站点局部反例保留（拒绝以偏概全）、受材料支撑的局限与下一步方向 |
| [`references/abstract-references.md`](references/abstract-references.md) | **U7 摘要及著录**：五要素向四栏/单段模板映射、严格词数控制（联动 `count_words.py`）、关键词可检索性、文内引文与文献表双向核查 |
| [`references/submission.md`](references/submission.md) | **U8 投稿通信**：致谢资助核对、Cover Letter（剔除未确认合规声明）、复合审稿意见拆解（`Comment / Response / Change and location`）、进行中分析不越权承诺 |
| [`references/appendices.md`](references/appendices.md) | **附录 1–3**：竞争性理论假设操作化提纲、短期论文倒排里程碑（含外部依赖截断点）、投稿系统各阶段流转应对 |
| [`references/manuscript-checks.md`](references/manuscript-checks.md) | **整稿交叉核查**：跨章节人数/分母一致性、指标优劣方向、统计等效谬误、引用归属错位与缩略语首次定义排查 |
| [`scripts/count_words.py`](scripts/count_words.py) | **确定性摘要计词工具**：Python 标准库零依赖实现，自动剔除文末 `Keywords` 栏（不误伤正文内 `keywords` 换行），统一短破折号 `18–75`、连字符、千分位小数、音标（`treatment-naïve`）、希腊字母（`TNF-α`）及上下标（`I²`, `SpO₂`）计词口径 |

---

## 1 分钟极速安装

本仓库遵循开放 [Agent Skills](https://agentskills.io) 目录标准，**零第三方依赖**（仅内置一个可选的 Python 标准库计词脚本）。

### 方式一：Skills CLI 一键安装（支持 Claude Code / Codex / Cursor 等 70+ Agent）

```bash
npx skills add chuzhenya1-maker/English-academic-writing
```

### 方式二：Claude Code

```bash
# 全局安装（所有项目可用）
git clone https://github.com/chuzhenya1-maker/English-academic-writing.git ~/.claude/skills/english-academic-writing

# 或仅安装到当前项目
git clone https://github.com/chuzhenya1-maker/English-academic-writing.git .claude/skills/english-academic-writing
```

### 方式三：Google Antigravity / Gemini CLI

```bash
# Antigravity 全局技能目录
git clone https://github.com/chuzhenya1-maker/English-academic-writing.git ~/.gemini/config/skills/english-academic-writing

# Gemini CLI 技能目录
git clone https://github.com/chuzhenya1-maker/English-academic-writing.git ~/.gemini/skills/english-academic-writing
```

**Windows PowerShell：**
```powershell
git clone https://github.com/chuzhenya1-maker/English-academic-writing.git "$HOME\.gemini\config\skills\english-academic-writing"
```

### 方式四：OpenAI Codex

在 Codex 对话中直接输入：
```text
$skill-installer install https://github.com/chuzhenya1-maker/English-academic-writing
```
或手动克隆至 `~/.codex/skills/english-academic-writing`（或 `~/.agents/skills/english-academic-writing`）。

### 方式五：网页版 ChatGPT / Claude / DeepSeek / Gemini（零命令行）

直接将 [`SKILL.md`](SKILL.md) 及你当前所写章节对应的 1 份 `references/*.md` 拖入聊天框，随后发送你的中文素材或英文草稿即可。

---

## 开箱即用提示词模板

安装后可通过 `/english-academic-writing`（Claude Code / Antigravity）、`$english-academic-writing`（Codex）显式调用，或直接用自然语言触发：

### 1. 从中文实验记录起草英文 Results & Discussion
```text
/english-academic-writing
请根据以下实验记录起草英文 Results & Discussion 核心段及 1 句 Conclusion：
- 设计：预注册双盲 RCT（N = 420，1:1 随机分组，24h 随访完成率 100%）
- 主要结局：24h 静息疼痛 VAS 均值 21.4 mm (SD 6.8) vs 36.9 mm (SD 7.2)，均值差 -15.5 mm (95% CI -16.8 至 -14.2, p < 0.001)
- 次要结局：恶心呕吐发生率 11.9% (25/210) vs 28.6% (60/210)，绝对风险降低 16.7 个百分点 (p < 0.001)
- 人群：18–75 岁择期腹腔镜胆囊切除术成人患者
```

### 2. 锁定 LaTeX 与论证结构的纯语言精修
```text
/english-academic-writing
请仅对下面这段英文做学术文体、语法与衔接精修，不要重排我的论证结构，保留所有 \cite{...} 和公式标记不变：
[粘贴你的英文段落]
```

### 3. 严格卡字数的四栏结构化摘要
```text
/english-academic-writing
请基于以下材料起草四栏结构化英文摘要（固定栏名：Objective, Methods, Results, Conclusion，禁止增设第五栏），正文含栏名严格控制在 150 词以内，并附 4 个英文 Keywords；若有前后冲突的数字请先从净稿隔离并提示我核实：
[粘贴你的中文摘要要点或正文节选]
```

### 4. 投稿前跨章节“排雷”体检（不改原稿）
```text
/english-academic-writing
只做整稿核查，不要替我改写原稿：请交叉核查下方 Abstract、Methods、Table 1、Discussion 和 References 在样本分母、指标方向、统计推断强度及引用归属上的所有冲突或隐患：
[粘贴你的稿件全文或各节草稿]
```

### 5. 不卑不亢的审稿意见逐点回复（Rebuttal）
```text
/english-academic-writing
我们收到了 Major Revision 决定信，请帮我分别起草 Resubmission Cover Letter 和 Point-by-Point Response。
以下是审稿人原话与我们团队的实际处理进展（未完成的实验请如实按进行中表述，不要替我们越权承诺）：
[粘贴审稿人意见 + 团队处理记录]
```

---

## 仓库结构

```text
English-academic-writing/
├── SKILL.md                          # 技能主控入口（权限判定、模块路由与五步质控流）
├── agents/
│   └── openai.yaml                   # Codex / OpenAI Agent 界面元数据
├── references/
│   ├── style.md                      # U1 学术文体、词汇精度、正式语法与语域边界
│   ├── proposal.md                   # U2 研究计划、问题收窄、资源边界与工作题名
│   ├── introduction-review.md        # U3 引言结构、引用时态/动词分级与文献综合
│   ├── methods.md                    # U4 方法要素、主被动责任、步骤时序与问卷核查
│   ├── results-discussion.md         # U5 图表叙述、百分点比较、因果与双向论断强度
│   ├── conclusion.md                 # U6 结论压缩、目的回扣、局部反例保留与局限
│   ├── abstract-references.md        # U7 摘要五要素映射、关键词筛选与文献表核查
│   ├── submission.md                 # U8 致谢、投稿信、决定信拆解与逐条审稿回复
│   ├── appendices.md                 # 附录 1–3：竞争假设提纲、倒排里程碑与投稿流转
│   └── manuscript-checks.md          # 跨章节高风险一致性核查规程与输出范式
├── scripts/
│   └── count_words.py                # 零依赖 UTF-8 英文摘要确定性计词脚本
├── assets/
│   └── banner.svg                    # 矢量项目题图
├── README.md                         # 中文说明文档
├── README_EN.md                      # English Documentation
└── LICENSE                           # MIT 开源协议
```

---

## License

本项目基于 [MIT License](LICENSE) 开源。欢迎提交 Issue / PR，也欢迎推荐给课题组同门与合作者！
