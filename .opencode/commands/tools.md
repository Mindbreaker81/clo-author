---
description: Utility commands — compile LaTeX, validate bibliography, commit, check context status, deploy docs, or save a learning.
subtask: true
agent: build
---

Run utility operations on the project.

Read `.claude/skills/tools/SKILL.md` for full instructions, then execute.

**Arguments:** $ARGUMENTS

## Subcommands

- `/tools compile` → Compile `paper/main.tex` (XeLaTeX + biber, 3-pass)
- `/tools compile-talk [file]` → Compile a Beamer or Quarto talk
- `/tools validate-bib` → Check `Bibliography_base.bib` and `paper/references.bib` for errors
- `/tools commit` → Stage and commit current changes (enforces quality gate >= 80)
- `/tools context-status` → Show pipeline state: which phases are complete, what's next
- `/tools deploy` → Build and deploy the Quarto guide site (`guide/`)
- `/tools learn [observation]` → Save a `[LEARN]` entry to `MEMORY.md`
- `/tools journal [target]` → Lookup journal profile in `.claude/references/journal-profiles.md`
- `/tools score` → Run `scripts/quality_score.py` and show current weighted score

## Compile Command Details

```bash
cd paper && TEXINPUTS=preambles:$TEXINPUTS xelatex -interaction=nonstopmode main.tex
BIBINPUTS=..:$BIBINPUTS biber main
TEXINPUTS=preambles:$TEXINPUTS xelatex -interaction=nonstopmode main.tex
TEXINPUTS=preambles:$TEXINPUTS xelatex -interaction=nonstopmode main.tex
```
