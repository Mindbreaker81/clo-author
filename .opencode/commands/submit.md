---
description: Submission pipeline — journal targeting, submission package, pre-submission audit, and final gate (score >= 95).
subtask: true
agent: build
---

Prepare for journal submission.

Read `.claude/skills/submit/SKILL.md` for full instructions, then execute.

**Arguments:** $ARGUMENTS

## Modes

- `/submit target` → Journal recommendations based on scope, impact, and fit
- `/submit package` → Assemble replication package in `paper/replication/`
- `/submit audit` → Full pre-submission checklist (reporting guideline, ethics statements, disclosure, data availability)
- `/submit final` → Final gate: overall score >= 95 AND all components >= 80

## Final Gate Requirements

Before submission is approved:
- Overall weighted score >= 95
- All components >= 80
- Verifier PASS (standard + submission mode)
- Ethics / consent / registration / conflicts / data-sharing statements present
- Correct reporting guideline checklist completed
- Replication package assembled

## Agents

- `@verifier` (submission mode) — mechanical checks
- `@domain-referee` + `@methods-referee` — final scientific quality check if not recently run
- `@orchestrator` — gate enforcement and final sign-off
