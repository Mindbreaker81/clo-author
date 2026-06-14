---
description: Draft medical manuscript sections with IMRAD defaults, structured abstracts, and humanizer pass.
subtask: true
agent: build
---

Draft paper sections or apply the humanizer pass.

Read `.claude/skills/write/SKILL.md` for full instructions, then execute.

**Arguments:** $ARGUMENTS

## Modes

- `/write intro` → Introduction (800-1400 words)
- `/write methods` → Methods / Statistical Analysis (900-1400 words)
- `/write results` → Results (800-1500 words)
- `/write discussion` → Discussion (700-1200 words)
- `/write conclusion` → Conclusion (300-600 words)
- `/write abstract` → Structured abstract (150-300 words: Background/Methods/Results/Conclusions)
- `/write full` → All sections in order
- `/write humanize [file]` → Strip AI writing patterns from existing prose

## Quality Self-Check (before presenting)

- Relevant reporting guideline reflected?
- Structured abstract used when drafting abstract?
- Primary outcomes and analysis populations described consistently?
- Effect estimates reported with 95% CI and clinical context?
- Harms / safety language present when relevant?
- No overstated causal claims?
- All cited tables / figures actually exist?

## Agents

- `@writer` (drafts) → `@writer-critic` (reviews polish and reporting completeness)

Output: `paper/sections/[section].tex`
