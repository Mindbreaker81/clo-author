---
description: End-to-end medical data analysis — data cleaning, analysis scripts, publication-ready tables and figures.
subtask: true
agent: build
---

Run the analysis pipeline for a medical research project.

Read `.claude/skills/analyze/SKILL.md` for full instructions, then execute.

**Arguments:** $ARGUMENTS

## What this does

1. Read the approved strategy memo in `quality_reports/strategy/`
2. Dispatch `@data-engineer` for data cleaning and figure scaffolding (Stage 0)
3. Dispatch `@coder` to implement the full analysis pipeline (Stages 1-3)
4. Dispatch `@coder-critic` to review (score must be >= 80 to advance)
5. Produce:
   - Cleaned datasets in `data/cleaned/`
   - Analysis scripts in `scripts/R/` (or `scripts/python/`, `scripts/stata/`)
   - Tables in `paper/tables/`
   - Figures in `paper/figures/`
   - `results_summary.md` for the Writer

## Flags

- `/analyze [dataset]` → full pipeline
- `/analyze --code [file]` → code review only (coder-critic standalone)
- `/analyze --figures` → publication-quality figures only (data-engineer)

## Agents

- `@data-engineer` + `@coder` (parallel when independent) → `@coder-critic`
