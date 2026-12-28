# Repository Guidelines

## Clinical research in version 26.09

Use the pulmonary medicine defaults in `.claude/references/domain-profile.md`,
`journal-profiles.md` and `reporting-guidelines.md`. Use the clinical checklists
under `.claude/references/medical/` for the corresponding roles and commands.
Apply the current orchestration, scoring and submission checks in `.claude/rules/`.
Economics examples in the upstream guide illustrate the workflow only.
For evidence synthesis use the `systematic-review` skill.

## Project Structure & Module Organization

```
clo-author/
├── CLAUDE.md                  # Project config (fill in bracketed placeholders)
├── Bibliography_base.bib      # Centralized BibTeX bibliography
├── paper/                     # LaTeX manuscript (single source of truth)
│   ├── main.tex               # Primary paper file
│   ├── sections/              # Section-level .tex includes
│   ├── figures/               # Generated figures (.pdf, .png)
│   ├── tables/                # Generated tables (.tex)
│   ├── talks/                 # Beamer presentations
│   ├── quarto/                # Quarto RevealJS slides
│   ├── preambles/             # Shared LaTeX headers
│   ├── supplementary/         # Online appendix
│   └── replication/           # Replication package for deposit
├── data/raw/                  # Original untouched data (often gitignored)
├── data/cleaned/              # Processed datasets
├── scripts/                   # Analysis code (R, Stata, Python, Julia)
├── quality_reports/           # Plans, session logs, reviews, scores
│   ├── plans/                 # Saved plans from plan-first workflow
│   └── specs/                 # Requirements specs (YYYY-MM-DD_description.md)
├── explorations/              # Research sandbox
├── templates/                 # Session log, quality report, spec templates
├── master_supporting_docs/    # Reference papers and data documentation
├── .claude/                   # Claude Code infrastructure (source of truth)
│   ├── agents/                # Worker-critic agent definitions (.md)
│   ├── skills/                # Slash command implementations
│   ├── rules/                 # Governance, quality, workflow rules
│   ├── references/            # Journal profiles, domain profile
│   └── hooks/                 # Pre-compact, protect-files, post-compact
├── .codex/                    # OpenAI Codex infrastructure (derived)
│   ├── config.toml            # Project config
│   ├── agents/                # Agent definitions (.toml, generated)
│   ├── rules/                 # Execution rules (Starlark)
│   └── hooks/                 # Lifecycle hooks
└── .agents/                   # Shared skills (symlinks to .claude/skills/)
```

## Build & Compilation Commands

Paper compilation requires XeLaTeX with a 3-pass build:

```bash
cd paper && TEXINPUTS=preambles:$TEXINPUTS xelatex -interaction=nonstopmode main.tex
BIBINPUTS=..:$BIBINPUTS biber main
TEXINPUTS=preambles:$TEXINPUTS xelatex -interaction=nonstopmode main.tex
TEXINPUTS=preambles:$TEXINPUTS xelatex -interaction=nonstopmode main.tex
```

Talk compilation:

```bash
cd paper/talks && TEXINPUTS=../preambles:$TEXINPUTS xelatex -interaction=nonstopmode talk.tex
```

Quality scoring (Python):

```bash
python3 scripts/score.py
```

## Coding Style & Naming Conventions

- **Output organization:** `by-script` (default). Figures go to `paper/figures/<script_name>/`, tables to `paper/tables/<script_name>/`.
- **Specs:** `quality_reports/specs/YYYY-MM-DD_description.md`.
- **LaTeX:** XeLaTeX only. Preambles live in `paper/preambles/`. Use `biblatex` for bibliography management.
- **Scripts:** R is the default language; Stata, Python, and Julia also supported.
- **No sensitive data** in committed files. Raw data directories are typically gitignored.

## Quality Gates & Testing

This project uses a weighted aggregate scoring system (0-100) enforced by worker-critic agent pairs. Every creator artifact must be reviewed by its paired critic before advancing.

| Gate       | Minimum Score | Requirement                        |
|------------|---------------|------------------------------------|
| Commit     | >= 80         | Weighted aggregate                 |
| PR         | >= 90         | Weighted aggregate                 |
| Submission | >= 95         | Aggregate + all components >= 80   |
| Talks      | Advisory      | Reported but non-blocking          |

Use `python3 scripts/score.py` for current weights and gates, including the conditional theory component. Check `python3 scripts/explainer_status.py --gate` before submission.

## Commit & Pull Request Guidelines

Commit messages follow a concise descriptive style. Examples from history:

```
Update working paper format: biblatex + polished preamble
Release v3.1.1: Output organization + path fixes + plan mode
Fix stale uppercase paths across agents, skills, and rules
```

- Use imperative mood or descriptive present tense.
- Prefix with `Fix`, `Add`, `Update`, `Release`, `Remove` as appropriate.
- Release commits include version and a brief summary of changes.
- PRs must pass the >= 90 quality gate before merge.

## Agent Architecture

The system uses adversarial worker-critic pairs. Critics review but never edit files; creators produce artifacts but never self-score. Max 3 rounds per pair before escalation (to a senior agent or the user).

| Worker          | Critic              | Domain                        |
|-----------------|---------------------|-------------------------------|
| librarian       | librarian-critic    | Literature coverage           |
| explorer        | explorer-critic     | Data feasibility              |
| strategist      | strategist-critic   | Study design strategy         |
| coder           | coder-critic        | Script quality                |
| data-engineer   | coder-critic        | Data pipeline                 |
| writer          | writer-critic       | Manuscript polish             |
| storyteller     | storyteller-critic  | Presentations                 |

Peer review uses `editor`, `domain-referee`, and `methods-referee` agents.

## Core Workflow Principles

1. **Plan first** -- enter plan mode before non-trivial tasks; save plans to `quality_reports/plans/`.
2. **Verify after** -- compile and confirm output at the end of every task.
3. **Single source of truth** -- `paper/main.tex` is authoritative; talks and supplements derive from it.
4. **Spec-then-plan** -- for complex tasks (>1 hour or >3 files), run requirements spec before planning.
5. **Memory persistence** -- corrections go in `MEMORY.md` as `[LEARN:category]` entries.

## Client support

This repository supports **Claude Code** (Anthropic), **OpenAI Codex**, **OpenCode 2** and **Pi**.

| Tool | Config Dir | Agent Format | Slash Commands | Skill Dir |
|------|-----------|-------------|----------------|-----------|
| Claude Code | `.claude/` | YAML frontmatter `.md` | `.claude/skills/*/SKILL.md` | `.claude/skills/` |
| OpenAI Codex | `.codex/` | TOML `.toml` | `.agents/skills/*/SKILL.md` (symlinks) | `.agents/skills/` |
| OpenCode | `.opencode/` | Generated Markdown subagents | `.opencode/commands/*.md` | `.claude/skills/` |
| Pi | `.pi/prompts/` | Use `.claude/agents/` as guidance | `.pi/prompts/*.md` | `.claude/skills/` |

**Source of truth:** `.claude/` directory.

- After modifying agents in `.claude/agents/`, run `scripts/sync_codex.sh` to regenerate Codex infrastructure.
- After changing roles or skills, run `python3 scripts/sync_clients.py` and `python3 scripts/test_clients.py`. Commit regenerated OpenCode agents, commands and Pi prompts together.

### Quick Start

**Claude Code:** `gh repo clone Mindbreaker81/clo-author && cd clo-author && claude`

**OpenAI Codex:** `gh repo clone Mindbreaker81/clo-author && cd clo-author && codex`

**OpenCode and Pi** — from a project checkout run `opencode` or `pi --prompt-template .pi/prompts`. See README.md for client limitations.

Neither client runs Claude's session-guard hooks. Pi prompt templates do not isolate workers or enforce read-only reviewer permissions. Keep critiques independent. When no independent reviewer is available, pause at the review gate.

### Protected Files (applies to all tools)

Do NOT modify without explicit user approval:
- `.claude/settings.json` / `.codex/config.toml` / `opencode.json`
- `strategy-memo-*.md`, `referee-report-*.md`, `quality-score-*.json`
