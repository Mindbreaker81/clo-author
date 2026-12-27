"""clo-author: infrastructure. Fictional clinical submission tests."""
import json
from pathlib import Path
import shutil
import tempfile
import unittest

import clinical
import pipeline
import score
import verify


REPO = Path(__file__).resolve().parents[1]


class ClinicalTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        for folder in ("quality_reports", "paper", "scripts"):
            (self.root / folder).mkdir()
        self.manuscript = self.root / "paper/main.md"
        self.checklist = self.root / "quality_reports/clinical.json"
        self.case = (REPO / "quality_reports/demo/bronchoscopy.md").read_text()
        self.manuscript.write_text(self.case)

    def complete_fixture(self, design):
        data = clinical.template(design)
        lines = []
        for key, row in data["checks"].items():
            text = f"Fictional test evidence for {key}."
            row.update(status="verified", excerpt=text, location="paper/main.md")
            lines.append(text)
        self.manuscript.write_text(self.case + "\n".join(lines))
        self.checklist.write_text(json.dumps(data))
        return data

    def test_four_designs_and_stale_evidence(self):
        for design in ("observational", "trial", "review", "diagnostic"):
            with self.subTest(design=design):
                self.complete_fixture(design)
                self.assertEqual(clinical.evaluate(self.root), [])
                self.manuscript.write_text(self.case)
                self.assertIn("ethics", clinical.evaluate(self.root))

    def test_reject_incomplete_or_wrong_design(self):
        for value in ("", "[]", "{}", "null"):
            self.checklist.write_text(value)
            self.assertTrue(clinical.evaluate(self.root))
        data = self.complete_fixture("diagnostic")
        data["design"] = "trial"
        self.checklist.write_text(json.dumps(data))
        self.assertTrue(clinical.evaluate(self.root))
        data = self.complete_fixture("trial")
        del data["checks"]["harms"]
        self.checklist.write_text(json.dumps(data))
        self.assertTrue(clinical.evaluate(self.root))

    def test_reject_outside_manuscript(self):
        data = self.complete_fixture("review")
        outside = self.root / "private.md"
        outside.write_text(self.manuscript.read_text())
        (self.root / "paper/link.md").symlink_to(outside)
        for location in ("paper/../private.md", "paper/link.md"):
            data["checks"]["bias"]["location"] = location
            self.checklist.write_text(json.dumps(data))
            self.assertIn("bias", clinical.evaluate(self.root))

    def test_reporting_audit_preserves_methodology_score(self):
        (self.root / "quality_reports/research_journal.md").write_text(
            "### 2026-12-27 — methods-referee\n**Score:** 92/100\n"
            "### 2026-12-27 — reporting-audit\n**Score:** N/A\n")
        ctx = pipeline.Context(self.root, None, None)
        self.assertEqual(ctx.latest["methods-referee"].score, 92)
        self.assertIsNone(ctx.latest["reporting-audit"].score)

    def test_manual_review(self):
        data = self.complete_fixture("review")
        data.update(synthesis_mode="narrative", no_code_reason="Manual qualitative synthesis only")
        self.checklist.write_text(json.dumps(data))
        self.assertFalse(clinical.narrative(self.root))
        (self.root / "quality_reports/synthesis.md").write_text("Extraction record, reports A and B")
        ctx = pipeline.Context(self.root, None, None)
        req = pipeline.parse_registry(REPO)["writer"]["REQUIRES"]
        self.assertTrue(all(x == pipeline.PASS for x, _ in pipeline.eval_requires(ctx, req)))
        self.assertEqual(clinical.evaluate(self.root), [])
        (self.root / "scripts/analysis.py").write_text("print(1)")
        self.assertFalse(clinical.narrative(self.root))
        self.assertTrue(clinical.evaluate(self.root))
        self.assertTrue(any(x == pipeline.FAIL for x, _ in pipeline.eval_requires(ctx, req)))

    def test_high_score_cannot_override_missing_evidence(self):
        config = Path(".claude/skills/new-project/config/quality-gates.json")
        (self.root / config.parent).mkdir(parents=True)
        shutil.copy(REPO / config, self.root / config)
        for module in ("clinical", "verify", "paper_coherence", "explainer_status"):
            shutil.copy(REPO / f"scripts/{module}.py", self.root / "scripts")
        overrides = {c["source"]: "100" for c in score.load_config(self.root)["components"].values()}
        def passed():
            result = score.compute(self.root, overrides, ["submission"])
            self.assertEqual(result["overall"], 100)
            return result["gates"][0]["passed"]
        self.assertFalse(passed())
        data = self.complete_fixture("diagnostic")
        self.assertTrue(passed())
        manual = self.complete_fixture("review")
        manual.update(synthesis_mode="narrative", no_code_reason="Manual qualitative synthesis only")
        self.checklist.write_text(json.dumps(manual))
        (self.root / "quality_reports/synthesis.md").write_text("Extraction record, reports A and B")
        del overrides["coder-critic"]
        self.assertTrue(passed())
        (self.root / "scripts/analysis.py").write_text("print(1)")
        self.assertFalse(passed())
        overrides["coder-critic"] = "100"
        data = self.complete_fixture("diagnostic")
        data["checks"]["verification"]["status"] = "pending"
        self.checklist.write_text(json.dumps(data))
        self.assertFalse(passed())
        self.assertEqual(verify.check_clinical(self.root).status, "FAIL")


if __name__ == "__main__":
    unittest.main()
