---
description: Design and draft a systematic review or meta-analysis workflow, including search strategy, screening plan, extraction grid, and PRISMA-aligned outputs.
subtask: true
agent: build
---

Design and execute a systematic review or meta-analysis.

Read `.claude/skills/systematic-review/SKILL.md` for full instructions, then execute.

**Arguments:** $ARGUMENTS (PICO question or review topic)

## What this does

1. Formalize the PICO question and eligibility criteria
2. Design the search strategy (PubMed, Cochrane, EMBASE, ClinicalTrials.gov, grey literature)
3. Create the PRISMA 2020 flow diagram template
4. Design the screening protocol and data extraction grid
5. Plan the meta-analytic methods (pooling, heterogeneity, publication bias)
6. Register the protocol in PROSPERO if not already done

## Agents

- `@librarian` → systematic search strategy + initial screening
- `@librarian-critic` → coverage audit and PRISMA compliance
- `@strategist` → meta-analytic design and heterogeneity plan
- `@strategist-critic` → design validity check
- `@coder` → pooling scripts (R: `meta`, `metafor`, `robumeta`)

## Outputs

- `quality_reports/systematic-review/search_strategy.md`
- `quality_reports/systematic-review/prisma_flow.md`
- `quality_reports/systematic-review/extraction_grid.md`
- `quality_reports/strategy/[project]/analysis_plan.md`
