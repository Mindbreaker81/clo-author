---
description: Discovery phase — interview, literature search, data discovery, or ideation for clinical research.
subtask: true
agent: build
---

Launch the discovery phase of a medical research project.

Read `.claude/skills/discover/SKILL.md` for the full instructions, then execute the requested mode:

**Arguments:** $ARGUMENTS

## Mode routing

- `interview [topic]` → Structured PICO interview to formalize the clinical research question. Output: `quality_reports/research_spec_[topic].md`
- `lit [topic]` → Literature search via librarian + librarian-critic. Output: `quality_reports/literature/[project]/`
- `data [requirements]` → Data source search via explorer + explorer-critic. Output: `quality_reports/data-assessment/[project]/`
- `ideate [topic]` → Generate 3-5 research questions with design ideas and novelty ranking
- (no arguments) → Start with `interview` mode

## Agents

- `@librarian` for literature search, followed by `@librarian-critic` for review
- `@explorer` for data search, followed by `@explorer-critic` for review
- `@orchestrator` for multi-mode coordination

Read `.claude/references/domain-profile.md` and `.claude/references/reporting-guidelines.md` before starting.
