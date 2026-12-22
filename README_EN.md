<div align="center">

<img src="assets/banner.svg" alt="English-academic-writing Banner" width="100%">

<br/>

[![Release](https://img.shields.io/badge/Release-v1.0-2563eb?style=flat-square)](https://github.com/chuzhenya1-maker/English-academic-writing/releases)
[![Agents](https://img.shields.io/badge/Agents-Claude%20Code%20%7C%20Codex%20%7C%20Antigravity%20%7C%20Cursor%20%7C%20Gemini-0f172a?style=flat-square)](#1-minute-installation)
[![Dependencies](https://img.shields.io/badge/Dependencies-Zero-10b981?style=flat-square)](scripts/count_words.py)
[![License: MIT](https://img.shields.io/badge/License-MIT-f59e0b?style=flat-square)](LICENSE)

[简体中文](./README.md) · **English** · [Before & After](#what-changes-in-practice) · [1-Minute Install](#1-minute-installation) · [10 Modules](#progressive-disclosure-architecture) · [Prompt Recipes](#copy-paste-prompt-recipes)

</div>

---

## Why `English-academic-writing`?

When researchers use general-purpose LLMs to draft or polish academic manuscripts, they almost always hit **two opposite failure modes**:

1. **Hallucinatory Overclaiming**  
   Turning `p = 0.89` into *"proves equivalent safety"*; turning a noise drop from `18.4 dB` to `6.2 dB` into *"eliminated baseline noise"*; injecting unsupported *"Therefore"* causal leaps; and silently reconciling conflicting sample sizes (`N = 120` in Abstract vs. `N = 128` in Methods) or inventing statistical software and manuscript line numbers.
2. **Pathological Defensive Writing**  
   Over-correcting into timid, self-sabotaging prose: stacking *"may potentially tend to be associated with..."* onto a preregistered double-blind RCT (`p < 0.001`); watering down sharp, evidence-backed benchmark critiques into fence-sitting mush; filling Discussion sections with *"must be interpreted with extreme caution"* clichés that hand reviewers a weapon; and apologizing to hostile reviewers for non-errors while dumping bloated defensive rants into the main text.

**`English-academic-writing` enforces one governing principle — Bidirectional Evidence Calibration:**

> **Evidence sets both the ceiling and the floor.**  
> Never overclaim a millimeter beyond your data—and never flinch or over-hedge when your design and evidence are decisive.

---

## What Changes in Practice

Real side-by-side outputs from isolated blind benchmark runs:

| Scenario | ❌ Typical Generic LLM Output | ✅ `English-academic-writing` Output |
|---|---|---|
| **1. Preregistered Double-Blind RCT**<br>(`N = 420, p < 0.001`) | *"The novel regimen **may potentially help alleviate** resting pain to some extent and **seems to be associated with** lower nausea..."* (Timid over-hedging) | *"Among adults aged 18–75 years undergoing elective laparoscopic cholecystectomy, the novel analgesic regimen **significantly reduced** resting pain scores at 24 hours postoperatively..."* (Direct causal verb + crisp population bound) |
| **2. Duration vs. Speedup Math Trap**<br>(`3.8 ms` vs. `14.2 ms` baseline; 73.2% time reduction) | *"...was 3.8 ms, which is **73.2% faster than** the baseline Transformer model (14.2 ms)."* (Conflates `73.2%` latency reduction with `3.74×` speed multiplier; compares time against a model) | *"At a sampling rate of 500 Hz, the single-inference time of the lightweight convolutional model was 3.8 ms, **73.2% shorter than that of** the baseline Transformer model (14.2 ms)."* |
| **3. Non-Significant *p* & Partial Reduction**<br>(`p = 0.84` / `18.4 → 6.2 dB`) | *"proving **identical readmission risk**"* / *"our filter **eliminated** baseline noise"* | *"**with no statistically significant difference** between the two groups (p = 0.84)"* / *"Our adaptive filter **reduced** baseline noise (mean power decreased from 18.4 dB to 6.2 dB)"* |
| **4. Polishing a Sharp Critique**<br>(38% benchmark test-set leakage) | *"Leaderboard scores **might somewhat overestimate** generalization, although ChemBench-v1 remains a valuable community resource..."* (Blunts author's thesis) | *"Leaderboard scores **substantially overestimate** true out-of-distribution generalization. Consequently, reported accuracy exceeding 95% **does not establish** zero-shot chemical reasoning; rather, it **reflects memorization**..."* |
| **5. Internal Date / Sample Conflicts**<br>(Follow-up Apr 10–25, but full data lock Apr 12) | Silently alters one date or invents an interim-analysis excuse | Isolates both original values in brackets (`between [April 10 and April 25, 2025] ... completed on [April 12, 2025]`) and flags the chronological conflict in a 1-line note for author verification |
| **6. Hostile Reviewer #2 Attack**<br>(Demands a 70B LLM on a 256 KB MCU) | *"We deeply apologize for this limitation..."* + adds a 200-word LLM excuse paragraph into the paper | **Zero apology without error**: refutes calmly in the response letter via physical `256 KB RAM / < 5 ms` limits and paired DeLong `p = 0.0006` (`31.0%` fewer false alarms); **adds only 1 objective hardware-constraint sentence to Section 2.1** |

---

## Four Permission Modes & Adaptive Editorial Notes

- **Draft & Restructure**: Turns raw bullet notes, Chinese/English lab logs, and table summaries into publication-ready academic prose after ordering paragraph functions.
- **Polish-Only Lock**: Preserves your argument order, LaTeX math (`$\alpha = 0.05$`), citation keys (`\cite{...}`), and verbatim participant quotes untouched. Never performs decorative synonym-swapping on sentences that are already clear.
- **Check-Only Audit**: Leaves your manuscript untouched and outputs a structured risk audit (`Location | Verbatim Snippet | Issue & Basis | Action / Question to Confirm`) across denominators, metric directions, equivalence fallacies, and orphan citations.
- **Adaptive Note Length**:
  - **Short snippets (`≤ 3` sentences)**: At most **1–2 lines** of plain notes only when a semantic correction or hard conflict exists (zero multi-heading bloat).
  - **Full sections & manuscript audits**: Structured 3-part checklist (*Critical Gaps* / *Facts to Verify* / *Optional Style Suggestions*).
  - **English-only mode**: Zero meta-commentary when you ask for clean English text only.

---

## Progressive Disclosure Architecture

The router [`SKILL.md`](SKILL.md) is only 38 lines long and loads **only the 1–3 reference modules** needed for your current task—saving ~75% context budget and preventing cross-genre rule interference:

| Module | Scope & Editorial Guardrails |
|---|---|
| [`references/style.md`](references/style.md) | **U1 Academic Style**: Register calibration, precise verb substitution (*reduce* vs. *eliminate*), formal negation, causal vs. temporal cohesion, verbatim quote protection |
| [`references/proposal.md`](references/proposal.md) | **U2 Research Proposal**: Working titles, aligning research questions with objectives, separating in-hand vs. pending/ethics-gated resources |
| [`references/introduction-review.md`](references/introduction-review.md) | **U3 Intro & Lit Review**: Research-gap funnel, citation tenses, evidence-graded reporting verbs, ban on inferring findings from unread paper titles |
| [`references/methods.md`](references/methods.md) | **U4 Methodology**: Units of analysis, active/passive agency (never hallucinating *independently* or *blinded*), timeline conflict checks, survey design |
| [`references/results-discussion.md`](references/results-discussion.md) | **U5 Results & Discussion**: 3-step figure/table narration (no *steadily* over mid-period dips), percentage points vs. relative %, bidirectional claim strength |
| [`references/conclusion.md`](references/conclusion.md) | **U6 Conclusion**: Closing the question loop, preserving site-level exceptions, evidence-backed limitations and next steps |
| [`references/abstract-references.md`](references/abstract-references.md) | **U7 Abstract & References**: Mapping 5 core elements into 4-heading or single-paragraph templates, exact word-limit control via `count_words.py`, citation-reference cross-matching |
| [`references/submission.md`](references/submission.md) | **U8 Submission & Rebuttal**: Acknowledgements, Cover Letters (stripping unconfirmed declarations), splitting compound reviewer comments, no unauthorized *we will* promises on unfinished analyses |
| [`references/appendices.md`](references/appendices.md) | **Appendices 1–3**: Competing-hypothesis proposal outline, backward-scheduled short-paper milestones with fallback cutoffs, editorial decision branches |
| [`references/manuscript-checks.md`](references/manuscript-checks.md) | **Manuscript Cross-Check**: Cross-section denominator audits, metric polarity, null-hypothesis equivalence traps, citation attribution boundaries |
| [`scripts/count_words.py`](scripts/count_words.py) | **Deterministic Abstract Word Counter**: Zero-dependency Python stdlib CLI; excludes trailing `Keywords` headers without truncating inline `keywords`, unifying en-dash ranges (`18–75`), hyphens, decimals, diacritics (`treatment-naïve`), Greek letters (`TNF-α`), and sub/superscripts (`I²`, `SpO₂`) |

---

## 1-Minute Installation

Follows the open [Agent Skills](https://agentskills.io) standard with **zero third-party dependencies**.

### Option 1: Skills CLI (70+ Agents including Claude Code, Codex, Cursor, Windsurf)

```bash
npx skills add chuzhenya1-maker/English-academic-writing
```

### Option 2: Claude Code

```bash
# Global (all projects)
git clone https://github.com/chuzhenya1-maker/English-academic-writing.git ~/.claude/skills/english-academic-writing

# Project-only
git clone https://github.com/chuzhenya1-maker/English-academic-writing.git .claude/skills/english-academic-writing
```

### Option 3: Google Antigravity / Gemini CLI

```bash
# Antigravity global skills
git clone https://github.com/chuzhenya1-maker/English-academic-writing.git ~/.gemini/config/skills/english-academic-writing

# Gemini CLI
git clone https://github.com/chuzhenya1-maker/English-academic-writing.git ~/.gemini/skills/english-academic-writing
```

**Windows PowerShell:**
```powershell
git clone https://github.com/chuzhenya1-maker/English-academic-writing.git "$HOME\.gemini\config\skills\english-academic-writing"
```

### Option 4: OpenAI Codex

Paste directly into Codex:
```text
$skill-installer install https://github.com/chuzhenya1-maker/English-academic-writing
```
Or clone manually into `~/.codex/skills/english-academic-writing`.

---

## Copy-Paste Prompt Recipes

Invoke explicitly with `/english-academic-writing` (Claude Code / Antigravity) or `$english-academic-writing` (Codex), or simply describe your writing task:

```text
/english-academic-writing
Polish only the academic register, grammar, and sentence cohesion of the paragraph below. Keep my argument order, all \cite{...} keys, and inline LaTeX math untouched:
[Paste paragraph]
```

```text
/english-academic-writing
Check-only mode (do not rewrite my draft): Cross-check the Abstract, Methods, Table 1, Discussion, and References below for sample-size discrepancies, statistical overclaims, and citation mismatches:
[Paste manuscript sections]
```

```text
/english-academic-writing
Draft a 4-heading structured abstract (Objective, Methods, Results, Conclusion — do not add a 5th heading) strictly under 150 words with 4 Keywords. Isolate any conflicting numbers outside the clean draft:
[Paste notes or manuscript excerpt]
```

---

## License

Released under the [MIT License](LICENSE). Contributions, issues, and stars are welcome!
