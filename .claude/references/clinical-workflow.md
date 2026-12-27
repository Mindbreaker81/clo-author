# Clinical research workflow

Start with the clinical question, unit of analysis and primary design. Confirm these with the investigator. Apply the corresponding row below before using any optional analytical example. A clinical protocol determines the methods. Preserve the current orchestration contracts and critic independence. Keep identifiable records out of prompts and version control.

| Design key | Reporting reference | Review focus |
| --- | --- | --- |
| observational | [STROBE](https://www.strobe-statement.org/) | Define cohort entry, sampling and follow-up. Check confounding, temporal order and missingness. Distinguish association from causal claims. |
| trial | [CONSORT 2025](https://www.consort-spirit.org/) | Compare registration and protocol with reported outcomes. Audit concealment, masking, exclusions, assignment, deviations and harms by arm. |
| diagnostic | [STARD 2015](https://www.equator-network.org/reporting-guidelines/stard/) | Document index and reference tests, threshold selection, blinding, timing and verification. Reconcile cross-tabulations, indeterminate results and intervals. Diagnostic yield and sensitivity have different denominators. |
| review | [PRISMA 2020](https://www.prisma-statement.org/prisma-2020-checklist) | Trace queries, deduplication and selection. Check bias and certainty by outcome. Justify pooling, heterogeneity assessment or narrative synthesis. |

For multiple designs document the primary one here and review all additional applicable standards manually. For a protocol or an unsupported design, stop and agree on the appropriate checklist. These local prompts cover selected topics only. Review the complete official guidance and applicable extensions separately.

## Working through the checks

1. At project setup, use the relevant design key in place of diagnostic below. Keep existing reviews intact.

   ```bash
   (set -C; python3 scripts/clinical.py --template diagnostic > quality_reports/clinical.json)
   ```

2. The writer supplies a root-relative location under paper/ ending in .tex, .md or .qmd and an exact excerpt of at least 12 characters for each prompt. Use de-identified material. Document reasons for inapplicable items in the manuscript. Keep the checklist local.
3. Run /review --reporting. The reviewer evaluates the evidence independently and lists unresolved items. Only after confirmation by the investigator may the coordinator change the corresponding status from pending to verified. Reopen affected items after revisions.
4. Run python3 scripts/clinical.py and python3 scripts/score.py --gate submission. The first checks structure and literal excerpts. It cannot determine accuracy, completeness or whether a reviewer actually approved the content. The second also requires the weighted threshold, per-component minimum and understanding checks. Never infer scientific approval from an automated pass.

## Scoring

The strategist-critic uses the identification component (25 base points) for study design and risk of bias. Rate unsupported primary claims or missing essential design information as MAJOR ISSUES or CRITICAL ERRORS, documenting the reason. Use MINOR ISSUES for repairable reporting gaps and SOUND when the design supports the stated claims. Apply the verdict mapping in quality-gates.json. The optional theory component is only for a novel formal model. Do not assign a theory exercise to a routine clinical study. The methods referee checks the analysis against protocol, the domain referee checks applicability and the writer critic checks reporting. Report scores from scripts/score.py. Missing evidence blocks submission even with a high aggregate.

## Manual evidence synthesis

For a review with no analysis code set `synthesis_mode` to `narrative` in the local checklist and explain why in `no_code_reason` (at least 12 characters). Maintain `quality_reports/synthesis.md` with extraction provenance and synthesis decisions. Include each manual exhibit's exact repository-relative path on its own line. The verifier reviews that ledger. With a documented ledger and no analysis scripts, omit code scoring and replace code and generated-table prerequisites with the ledger. Retain the writer, both referees, verification and reporting checks. A review using analysis scripts or meta-analysis follows the normal code route.
