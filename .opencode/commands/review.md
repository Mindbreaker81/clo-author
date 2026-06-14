---
description: Quality reviews for medical manuscripts, code, reporting guidelines, and full peer-review simulation.
subtask: true
agent: build
---

Unified review command that routes to the appropriate critics based on target and flags.

Read `.claude/skills/review/SKILL.md` for full instructions, then execute.

**Arguments:** $ARGUMENTS

## Routing Logic

### Auto-detect by file type (e.g., `/review paper/main.tex`)
- `.tex` paper file → `@writer-critic` + `@strategist-critic` + `@verifier`
- `.R`, `.py`, `.do`, `.jl` → `@coder-critic`
- talk file → `@storyteller-critic`

### Explicit flags
- `--peer [journal]` → `@editor` → `@domain-referee` + `@methods-referee` → editorial decision
- `--peer --r2 [journal]` → revision round (R&R) with memory of prior referee concerns
- `--stress [journal]` → hostile peer review
- `--methods` → `@strategist-critic` standalone study-design audit
- `--proofread` → `@writer-critic` standalone
- `--code` → `@coder-critic` standalone (no strategy memo comparison)
- `--reporting [guideline]` → focused checklist audit (consort | strobe | prisma | stard | tripod)
- `--all` → all relevant critics in parallel + weighted aggregate score

## Full Peer Review Flow (`--peer [journal]`)

1. **Desk review** — `@editor` checks fit, novelty, ethics; may desk reject
2. **Referee assignment** — two referees with different dispositions (CLINICAL, METHODOLOGICAL, EVIDENCE, ETHICAL, STATISTICAL, TRANSLATIONAL, SKEPTIC)
3. **Blind reports** — `@domain-referee` + `@methods-referee` run independently and in parallel
4. **Editorial decision** — `@editor` classifies concerns as FATAL / ADDRESSABLE / TASTE

Save all reports to `quality_reports/reviews/`.
