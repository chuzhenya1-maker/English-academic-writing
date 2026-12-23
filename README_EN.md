<p align="center">
  <img src="assets/banner.svg" alt="English-academic-writing · Academic writing for Codex v1.0" width="100%">
</p>

<p align="center"><strong>Turn Chinese research notes and English drafts into clear, precise academic prose that reads naturally in your field.</strong></p>

<p align="center">
  <a href="https://github.com/chuzhenya1-maker/English-academic-writing/releases/download/v1.0/English-academic-writing-v1.0.zip"><strong>Download for Codex v1.0 ↓</strong></a>　·　<a href="#install">Install</a>　·　<a href="#prompts">Prompts</a>　·　<a href="#writing-guides">Writing guides</a>　·　<a href="README.md">简体中文</a>
</p>

## What matters when two algorithms are equally fast?

Here is a short Results paragraph you can try in Codex.

```text
$english-academic-writing
Write two sentences for Results.
Highlight the memory difference.
Keep the table reference.
Same files, median time of 8 ms for
both B and C. Peak memory use was
65 MB for B and 42 MB for C (Table 2).
```

> Algorithms B and C each had a median processing time of 8 ms on the same set of files (Table 2). **Peak memory use was 23 MB lower for C than for B** (42 vs. 65 MB).

The first sentence establishes the tie. The second tells readers which algorithm used less memory and by how much, while keeping both values available for comparison.

## Install

1. Download and extract the [Codex ZIP](https://github.com/chuzhenya1-maker/English-academic-writing/releases/download/v1.0/English-academic-writing-v1.0.zip).
2. Place the extracted `english-academic-writing` folder in `~/.codex/skills/`. If you already have a copy, move it to a backup location first.
3. Start a new Codex session and paste the example above. You can also describe your task in plain language.

<details>
<summary><strong>Check the installation path</strong></summary>

On Windows, press <kbd>Win</kbd> + <kbd>R</kbd> and enter `%USERPROFILE%\.codex\skills`. On macOS or Linux, open `~/.codex/skills/`. If you set `CODEX_HOME`, use its `skills` directory.

```text
~/.codex/skills/english-academic-writing/
├── SKILL.md
├── agents/
├── references/
└── scripts/
```

If the skill does not appear, check for an extra folder between `english-academic-writing` and `SKILL.md`. To invoke the skill explicitly, type `$english-academic-writing`.

</details>

## How much editing do you want?

> **Draft**　The samples was collected in May. An analysis of the samples was carried out in June.

| Request | Example output |
| --- | --- |
| Fix grammar only | The samples **were** collected in May. An analysis of the samples was carried out in June. |
| Polish both sentences | The samples were collected in May. **They were analyzed in June.** |
| Combine the steps | The samples were **collected in May and analyzed in June**. |

Drafting, translation and editing return clean English copy by default. Ask for a short explanation of the key edits, or request comments only if you want to revise the text yourself.

## Prompts

These examples use illustrative data. Expand a task and substitute your own material.

<details>
<summary><strong>Methods</strong>　Translate Chinese notes and retain who did what</summary>

```text
$english-academic-writing
Write two sentences in English for the Methods section.
研究团队逐字转录了 26 次访谈。两名编码员独立分析每份访谈稿，
通过讨论解决分歧。
```

> The research team transcribed 26 interviews verbatim. Two coders independently analyzed each transcript and resolved disagreements through discussion.

</details>

<details>
<summary><strong>Discussion</strong>　Separate observations from possible explanations</summary>

```text
$english-academic-writing
Write a Discussion paragraph explaining what the data support.
Two branches introduced a new catalogue and shelf signs on the same day.
In the first month, median time to find a book fell from 11 to 7 minutes.
We did not record whether readers used the signs.
```

> At the two branches, the median time to find a book fell from 11 to 7 minutes in the first month. Because both branches introduced the new catalogue and shelf signs on the same day, we cannot isolate the effect of the catalogue. We did not record whether readers consulted the signs.

</details>

<details>
<summary><strong>Abstract</strong>　Keep the right denominator under a word limit</summary>

```text
$english-academic-writing
Write an abstract excerpt of at most 40 words. Check the final word count.
300 people completed both surveys. In the second survey, 84 reported
a commute at least 10 minutes shorter. Of those 84, 52 had changed
their mode of transport.
```

> Of the 300 respondents who completed both surveys, 84 reported commutes at least 10 minutes shorter in the second survey. Of those 84 respondents, 52 had changed their mode of transport.

The second sentence makes the denominator for 52 explicit.

</details>

<details>
<summary><strong>Reviewer response</strong>　Distinguish completed revisions from work in progress</summary>

```text
$english-academic-writing
Draft a two-sentence response to a reviewer.
We added the 12-week follow-up period to the second paragraph of Methods.
We are still checking the subgroup counts.
```

> We have clarified in the second paragraph of the Methods section that follow-up lasted 12 weeks. We are still verifying the subgroup counts.

</details>

## Writing guides

The [skill instructions](SKILL.md) direct Codex to the relevant guides. The guides are written in Chinese and include English examples.

| Task | Reference |
| --- | --- |
| Choose terminology and tighten sentences | [Academic style](references/style.md) |
| Frame a research question and plan the work | [Proposals](references/proposal.md) · [Planning examples](references/appendices.md) |
| Synthesize evidence and identify a gap | [Introductions and literature reviews](references/introduction-review.md) |
| Describe procedures, report results and interpret findings | [Methods](references/methods.md) · [Results and discussion](references/results-discussion.md) |
| Summarize findings and meet abstract requirements | [Conclusions](references/conclusion.md) · [Abstracts and references](references/abstract-references.md) |
| Draft a cover letter or reply to reviewers | [Submission correspondence](references/submission.md) |

<details>
<summary><strong>Count words in an English abstract</strong></summary>

Save your abstract as `abstract.txt` in UTF-8. Run the following command from the folder containing `SKILL.md`. The [counter](scripts/count_words.py) uses only the Python 3 standard library.

```sh
python scripts/count_words.py abstract.txt
```

The counter includes structured abstract headings and excludes a separate final keywords section. A hyphenated word or an en dash range counts as one word. Follow the journal's counting rules when they differ.

</details>

Before submitting, check numerical values, citations and claims against your records. Include any journal requirements for spelling, formatting or length in your request.

---

[English-academic-writing v1.0](https://github.com/chuzhenya1-maker/English-academic-writing/releases/tag/v1.0) · [中文说明](README.md) · [MIT License](LICENSE)
