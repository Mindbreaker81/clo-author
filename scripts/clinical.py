# clo-author: infrastructure
"""Clinical reporting checks for clo-author. Infrastructure, not analysis code."""
import argparse
import json
from pathlib import Path

COMMON = {
    "ethics": "Document oversight, consent or applicable exemption and data protection.",
    "population": "Specify eligibility, setting, dates and unit of analysis.",
    "outcomes": "Define outcomes, timing and denominators.",
    "uncertainty": "Report estimates with precision, limitations and missing information.",
    "transparency": "Locate funding, conflicts, protocol and access statements.",
}
DESIGNS = {
    "observational": ("STROBE", {
        "selection": "Trace recruitment, exclusions, follow-up and loss.",
        "confounding": "Justify adjustment and discuss residual confounding.",
        "temporality": "Relate exposure timing to outcomes and limit causal claims.",
    }),
    "trial": ("CONSORT 2025", {
        "registration": "Cite registration, protocol, analysis plan and amendments.",
        "assignment": "Explain random sequence, concealment, implementation and masking.",
        "flow": "Account for participants by arm, deviations and analysis sets.",
        "harms": "Report harm ascertainment and arm-specific denominators.",
    }),
    "diagnostic": ("STARD 2015", {
        "index": "Specify the index test, target condition and threshold selection.",
        "reference": "Describe reference standard, timing and blinding in both directions.",
        "verification": "Account for unverified and indeterminate results and selection bias.",
        "accuracy": "Cross-tabulate results and report sensitivity and specificity with intervals.",
    }),
    "review": ("PRISMA 2020", {
        "search": "Report databases, full queries, dates and registration status.",
        "screening": "Reconcile screening flow, exclusions and duplicate reports.",
        "bias": "Assess study bias, missing results and certainty by outcome.",
        "synthesis": "Justify pooling or narrative synthesis, heterogeneity and sensitivity analyses.",
    }),
}


def template(design):
    standard, specific = DESIGNS[design]
    return {"design": design, "guideline": standard, "checks": {
        key: {"prompt": text, "status": "pending", "location": "", "excerpt": ""}
        for key, text in {**COMMON, **specific}.items()}}


def metadata(root):
    try:
        data = json.loads((root / "quality_reports/clinical.json").read_text(encoding="utf-8"))
        return data if isinstance(data, dict) else {}
    except (OSError, ValueError):
        return {}


def narrative(root):
    """Only allow manual synthesis with documented reasons and no analysis scripts."""
    data = metadata(root)
    if data.get("design") != "review" or data.get("synthesis_mode") != "narrative":
        return False
    reason = data.get("no_code_reason")
    if not isinstance(reason, str) or len(reason.strip()) < 12:
        return False
    from verify import analysis_scripts
    ledger = root / "quality_reports/synthesis.md"
    try:
        return (not ledger.is_symlink() and bool(ledger.read_text().strip())
                and not analysis_scripts(root))
    except (OSError, ValueError):
        return False


def evaluate(root):
    path = root / "quality_reports/clinical.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        expected = template(data["design"])
        if data["guideline"] != expected["guideline"] or not isinstance(data["checks"], dict):
            return ["guideline or checks mismatch"]
        if data["checks"].keys() != expected["checks"].keys():
            return ["check keys differ from the selected design"]
    except (OSError, ValueError, TypeError, KeyError) as exc:
        return [f"missing or invalid quality_reports/clinical.json ({type(exc).__name__})"]
    if data.get("synthesis_mode") == "narrative" and not narrative(root):
        return ["manual synthesis needs a review design, justification, ledger and no analysis scripts"]
    problems = []
    for key, row in data["checks"].items():
        try:
            if row["status"] != "verified" or row["prompt"] != expected["checks"][key]["prompt"]:
                raise ValueError
            if Path(row["location"]).is_absolute():
                raise ValueError
            source = (root / row["location"]).resolve()
            source.relative_to(root.resolve() / "paper")
            excerpt = row["excerpt"]
            if (source.suffix not in {".tex", ".md", ".qmd"} or not isinstance(excerpt, str)
                    or len(excerpt.strip()) < 12 or excerpt not in source.read_text(encoding="utf-8")):
                raise ValueError
        except (OSError, TypeError, KeyError, ValueError, RuntimeError):
            problems.append(key)
    return problems


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--template", choices=DESIGNS)
    parser.add_argument("--root", type=Path, default=Path.cwd())
    args = parser.parse_args()
    if args.template:
        print(json.dumps(template(args.template), indent=2))
    else:
        errors = evaluate(args.root)
        if errors:
            print("Clinical evidence pending or invalid: " + ", ".join(errors))
            raise SystemExit(1)
        print("Clinical evidence locations checked. Scientific review remains the reviewers' responsibility.")
