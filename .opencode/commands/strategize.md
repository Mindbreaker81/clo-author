---
description: Design a medical study or draft a protocol / registration plan. Dispatches Strategist and strategist-critic.
subtask: true
agent: build
---

Design an empirical strategy for a clinical research project.

Read `.claude/skills/strategize/SKILL.md` for full instructions, then execute.

**Arguments:** $ARGUMENTS

## What this does

1. Read the research spec in `quality_reports/research_spec_*.md` if it exists
2. Read `.claude/references/domain-profile.md`
3. Dispatch `@strategist` to produce:
   - `quality_reports/strategy/[project]/strategy_memo.md`
   - `quality_reports/strategy/[project]/analysis_plan.md`
   - `quality_reports/strategy/[project]/robustness_plan.md`
   - `quality_reports/strategy/[project]/bias_register.md`
4. Dispatch `@strategist-critic` to review (score must be >= 80 to advance)

## Modes

- `/strategize [question]` → standard study design memo
- `/strategize pap [question]` → pre-analysis plan / registration-ready protocol
- `/strategize protocol [question]` → full protocol for interventional work

## Agents

- `@strategist` (worker) → `@strategist-critic` (critic)
