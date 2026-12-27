# clo-author: infrastructure
"""Check the clinical profile, generated agents, skill links and Codex hooks."""
import json
from pathlib import Path
import subprocess
import sys
import tomllib
import unittest

import yaml


ROOT = Path(__file__).resolve().parents[1]
CLAUDE = ROOT / ".claude"
CODEX = ROOT / ".codex"


class CodexTests(unittest.TestCase):
    def test_agents(self):
        agents = {p.stem for p in (CLAUDE / "agents").glob("*.md")}
        self.assertEqual(agents, {p.stem for p in (CODEX / "agents").glob("*.toml")})
        for name in agents:
            with self.subTest(agent=name):
                src = (CLAUDE / "agents" / f"{name}.md").read_text()
                _, meta, body = src.split("---", 2)
                agent = tomllib.loads((CODEX / "agents" / f"{name}.toml").read_text())
                self.assertEqual(agent["name"], name)
                self.assertEqual(agent["description"], yaml.safe_load(meta)["description"].strip())
                self.assertIn(body.strip(), agent["developer_instructions"])
                if name.endswith("-critic"):
                    self.assertEqual(agent["sandbox_mode"], "read-only")
                if name == "orchestrator":
                    self.assertIn("Codex-Specific Dispatch", agent["developer_instructions"])

    def test_skills(self):
        links = ROOT / ".agents/skills"
        for skill in (CLAUDE / "skills").glob("*/SKILL.md"):
            self.assertEqual((links / skill.parent.name / "SKILL.md").resolve(strict=True), skill)
        self.assertTrue((links / "systematic-review/SKILL.md").is_file())

    def test_clinical_references(self):
        refs = CLAUDE / "references"
        self.assertIn("Pulmonary Medicine", (refs / "domain-profile.md").read_text())
        for group in ("agents", "skills", "rules"):
            for ref in (refs / "medical" / group).glob("*.md"):
                source = CLAUDE / group / (ref.stem + "/SKILL.md" if group == "skills" else ref.name)
                self.assertIn(str(ref.relative_to(ROOT)), source.read_text())

    def test_hooks(self):
        tomllib.loads((CODEX / "config.toml").read_text())
        for groups in json.loads((CODEX / "hooks.json").read_text())["hooks"].values():
            for group in groups:
                for hook in group["hooks"]:
                    script = hook["command"].split(")/")[1].rstrip('"')
                    self.assertTrue((ROOT / script).is_file())
        for command, blocked in [("cat config.toml", False), ("echo bad > config.toml", True)]:
            result = subprocess.run(
                [sys.executable, CODEX / "hooks/pre-bash-guard.py"],
                input=json.dumps({"tool_input": {"command": command}}),
                text=True, capture_output=True, check=True,
            )
            if blocked:
                self.assertEqual(json.loads(result.stdout)["hookSpecificOutput"]["permissionDecision"], "deny")
            else:
                self.assertFalse(result.stdout)


if __name__ == "__main__":
    unittest.main()
