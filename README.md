<p align="center">
  <img src="assets/banner.svg" alt="English-academic-writing · Codex 英文学术写作技能 v1.0" width="100%">
</p>

<p align="center"><strong>从中文研究笔记到英文论文，让表达正式、准确、自然，符合学科规范。</strong></p>

<p align="center">
  <a href="https://github.com/chuzhenya1-maker/English-academic-writing/releases/download/v1.0/English-academic-writing-v1.0.zip"><strong>下载 Codex 版 v1.0 ↓</strong></a>　·　<a href="#安装">安装</a>　·　<a href="#常用指令">常用指令</a>　·　<a href="#写作指南">写作指南</a>　·　<a href="README_EN.md">English</a>
</p>

## 同一组数据，怎样写出重点？

两种算法一样快，但内存占用不同。读者最需要看到哪一处差异？

```text
$english-academic-writing
用两句英文写 Results，保留表号。
突出两种算法的内存差异。
处理同一批文件时，B 和 C 的中位耗时
均为 8 ms。峰值内存分别为 65 MB
和 42 MB（表 2）。
```

> Algorithms B and C each had a median processing time of 8 ms on the same set of files (Table 2). **Peak memory use was 23 MB lower for C than for B** (42 vs. 65 MB).

先交代两种算法的共同点，再把差值放到主句里。读者能直接看出 **谁更省内存、省了多少**，也能核对原始数值。

## 安装

1. [下载 Codex 安装包](https://github.com/chuzhenya1-maker/English-academic-writing/releases/download/v1.0/English-academic-writing-v1.0.zip) 并解压。
2. 将解压出的 `english-academic-writing` 文件夹放进 `~/.codex/skills/`。如果已安装旧副本，先移出备份，再放入新文件夹。
3. 在 Codex 中新建会话，粘贴上面的示例。也可以直接说“请把这段中文写成英文论文的 Methods”。

<details>
<summary><strong>检查安装路径</strong></summary>

Windows 用户可按 <kbd>Win</kbd> + <kbd>R</kbd>，输入 `%USERPROFILE%\.codex\skills`。macOS 或 Linux 用户可打开 `~/.codex/skills/`。如果自行设置了 `CODEX_HOME`，使用其下的 `skills` 目录。

```text
~/.codex/skills/english-academic-writing/
├── SKILL.md
├── agents/
├── references/
└── scripts/
```

如果找不到技能，检查 `SKILL.md` 外面是否多套了一层文件夹。需要明确指定技能时，输入 `$english-academic-writing`。

</details>

## 同一段话的三种改法

从只改一个动词到合并两个步骤，你可以指定改写幅度。

> **原稿**　The samples was collected in May. An analysis of the samples was carried out in June.

| 你的要求 | 英文示例 |
| --- | --- |
| 只改语法 | The samples **were** collected in May. An analysis of the samples was carried out in June. |
| 润色并保留两句 | The samples were collected in May. **They were analyzed in June.** |
| 合成一句 Methods | The samples were **collected in May and analyzed in June**. |

起草、翻译和润色默认交付英文净稿。想了解原因，可以加一句“用中文说明最重要的两处改动”。只想找问题，就说“只检查，先不改写”。

## 常用指令

下面是模拟研究材料。展开任意一项，把数据和原文换成自己的即可。

<details>
<summary><strong>中文 → Methods</strong>　把研究步骤写清楚</summary>

```text
$english-academic-writing
写两句英文 Methods，保留执行者和操作顺序。
研究团队逐字转录了 26 次访谈。两名编码员独立分析每份访谈稿，
通过讨论解决分歧。
```

> The research team transcribed 26 interviews verbatim. Two coders independently analyzed each transcript and resolved disagreements through discussion.

</details>

<details>
<summary><strong>Discussion</strong>　区分观察结果与可能原因</summary>

```text
$english-academic-writing
写一段英文 Discussion。两处分馆同一天更换了检索目录和书架标识。
第一个月，找到一本书的中位用时从 11 分钟降到 7 分钟。
没有记录读者是否使用标识。请解释这些数据能说明什么。
```

> At the two branches, the median time to find a book fell from 11 to 7 minutes in the first month. Because both branches introduced the new catalogue and shelf signs on the same day, we cannot isolate the effect of the catalogue. We did not record whether readers consulted the signs.

</details>

<details>
<summary><strong>Abstract</strong>　压缩字数，保留分母和筛选条件</summary>

```text
$english-academic-writing
把调查结果写成不超过 40 词的英文摘要片段，定稿后复算词数。
两轮调查都回复的有 300 人。其中 84 人在第二轮的通勤时间
至少缩短了 10 分钟，这 84 人中有 52 人更换了通勤方式。
```

> Of the 300 respondents who completed both surveys, 84 reported commutes at least 10 minutes shorter in the second survey. Of those 84 respondents, 52 had changed their mode of transport.

注意 `52` 的分母是 `84`。将这句话压缩成一个百分比时，尤其需要说明对应人群。

</details>

<details>
<summary><strong>审稿回复</strong>　区分已经完成和仍在进行的工作</summary>

```text
$english-academic-writing
请根据实际进度，用两句英文回复审稿人。
已在 Methods 第 2 段补充随访时长为 12 周。亚组人数仍在核对。
```

> We have clarified in the second paragraph of the Methods section that follow-up lasted 12 weeks. We are still verifying the subgroup counts.

</details>

## 写作指南

从[技能入口](SKILL.md)按任务选用对应指南。也可以直接打开下表中的文件查例句。

| 你正在做什么 | 可以查阅 |
| --- | --- |
| 精简长句，选择动词和学科搭配 | [学术文体](references/style.md) |
| 拟定题目，形成研究问题和计划 | [开题与研究计划](references/proposal.md) · [计划示例与日程](references/appendices.md) |
| 综合文献，说明研究空白 | [引言与综述](references/introduction-review.md) |
| 描述步骤，报告图表，讨论机制 | [方法](references/methods.md) · [结果与讨论](references/results-discussion.md) |
| 收束论证，压缩摘要，整理引用 | [结论](references/conclusion.md) · [摘要与参考文献](references/abstract-references.md) |
| 写投稿信、致谢和审稿回复 | [投稿通信](references/submission.md) |

<details>
<summary><strong>单独计算英文摘要词数</strong></summary>

将摘要保存为 UTF-8 编码的 `abstract.txt`，在包含 `SKILL.md` 的目录中运行。此[脚本](scripts/count_words.py)只使用 Python 3 标准库。

```sh
python scripts/count_words.py abstract.txt
```

默认计入结构化摘要的小标题，排除文末单列的关键词栏。连字符词和用短破折号连接的范围各算一词。若期刊另有规定，按期刊口径核对。

</details>

提交前请对照研究记录核实数字、引文归属和结论范围。期刊有特定要求时，把格式、拼写或字数限制一起发给 Codex。

---

[English-academic-writing v1.0](https://github.com/chuzhenya1-maker/English-academic-writing/releases/tag/v1.0) · [English README](README_EN.md) · [MIT License](LICENSE)
