---
description: Full research pipeline from idea to paper. Orchestrates all phases — discovery, strategy, analysis, writing, peer review, and submission.
agent: build
---

Launch a full medical research project from scratch.

Read `.claude/skills/new-project/SKILL.md` for full instructions, then execute.

**Arguments:** $ARGUMENTS (research topic, or "interactive" for a guided start)

## Pipeline

```
Phase 1: Discovery
  ├── /discover interview → Research Spec + Domain Profile
  ├── /discover lit      → Literature Synthesis + BibTeX
  └── /discover data     → Data Assessment

Phase 2: Strategy  (depends on Phase 1)
  └── /strategize        → Strategy Memo + Robustness Plan

Phase 3: Execution  (depends on Phase 2)
  ├── /analyze           → Scripts + Tables + Figures
  └── /write             → Paper Sections

Phase 4: Peer Review  (depends on Phase 3)
  ├── /review --all      → Comprehensive Quality Score
  └── /review --peer     → Simulated Peer Review

Phase 5: Submission  (depends on Phase 4, score >= 95)
  └── /submit final      → Final Gate + Package
```

## User Interaction Points (pipeline pauses here)

1. After interview → approve research spec
2. After strategy memo → approve identification strategy
3. After data analysis → review results before writing
4. After peer review → review feedback before revision
5. Before submission → approve journal choice

## Agents

`@orchestrator` manages the full pipeline, dispatching agents in dependency order and enforcing quality gates at each phase transition.

This is the only command that is **always orchestrated** — all other commands can also be run as standalone tasks.
