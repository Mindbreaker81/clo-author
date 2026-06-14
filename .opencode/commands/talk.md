---
description: Create, audit, or compile a presentation (Beamer or Quarto RevealJS) from the paper.
subtask: true
agent: build
---

Create or audit a presentation from the paper.

Read `.claude/skills/talk/SKILL.md` for full instructions, then execute.

**Arguments:** $ARGUMENTS

## Modes

- `/talk full-length` → 40-50 slides, 45-60 min (grand rounds, plenary, invited seminar)
- `/talk seminar` → 25-35 slides, 30-45 min (department or journal club)
- `/talk short` → 10-15 slides, 15 min (conference oral)
- `/talk lightning` → 3-5 slides, 5 min (fast talk / poster spotlight)
- `/talk --quarto [format]` → Quarto RevealJS output instead of Beamer
- `/talk audit [file]` → run `@storyteller-critic` on an existing talk
- `/talk compile [file]` → compile Beamer (XeLaTeX) or Quarto talk

## Agents

- `@storyteller` → narrative arc + slide drafting + compilation
- `@storyteller-critic` → visual quality, narrative flow, content fidelity, scope

## Output

- **Beamer:** `paper/talks/[format]_talk.tex`
- **Quarto:** `paper/quarto/[format]_talk.qmd`

Talk scores are **advisory** — non-blocking for commits and PRs.
