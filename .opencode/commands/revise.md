---
description: R&R cycle — classify referee comments and route to appropriate agents for revision.
subtask: true
agent: build
---

Process referee comments and orchestrate the revision cycle.

Read `.claude/skills/revise/SKILL.md` for full instructions, then execute.

**Arguments:** $ARGUMENTS (path to referee report file, or paste report content)

## What this does

1. Read the referee reports (from `quality_reports/reviews/` or provided path)
2. Classify each comment:
   - **NEW ANALYSIS** → `@coder` → `@coder-critic` → `@writer` updates
   - **CLARIFICATION** → `@writer` → `@writer-critic`
   - **DISAGREE** → flagged for user review (Claude never autonomously pushes back)
   - **MINOR** → `@writer`
3. Track which comments are resolved and which are pending
4. Produce a response letter mapping each referee comment to the specific change made

## Rules

- Each comment gets its own routing
- DISAGREE items always require user decision
- The response letter must map every comment to a specific change (or documented disagreement)
- After all changes: `@writer-critic` reviews the full revised manuscript
