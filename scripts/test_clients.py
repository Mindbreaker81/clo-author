"""clo-author: infrastructure. Check generated OpenCode and Pi files without providers."""
import json
import unittest

from sync_clients import ROOT, CLAUDE, generate, source, GUARDS


class ClientTests(unittest.TestCase):
    def test_regeneration(self):
        for path, output in generate():
            with self.subTest(path=path):
                self.assertEqual(path.read_text(encoding="utf-8"), output)

    def test_permissions(self):
        config = json.loads((ROOT / "opencode.json").read_text())
        self.assertNotIn("model", config)
        for original in (CLAUDE / "agents").glob("*.md"):
            tools, body = source(original)
            header, prompt = source(ROOT / ".opencode/agents" / original.name)
            with self.subTest(role=original.stem):
                self.assertEqual(header["mode"], "subagent")
                self.assertNotIn("model", header)
                self.assertIn(body, prompt)
                effects = {r["action"]: r["effect"] for r in header["permissions"]}
                self.assertEqual(effects["*"], "deny")
                if original.stem.endswith(("-critic", "-referee")) or original.stem == "editor":
                    for action in ("edit", "shell", "subagent"):
                        self.assertEqual(effects.get(action, effects["*"]), "deny")
                if "Bash" in tools["tools"]:
                    self.assertEqual(effects["shell"], "ask")

    def test_commands(self):
        for path in (CLAUDE / "skills").glob("*/SKILL.md"):
            name = path.parent.name
            for client in (".pi/prompts", ".opencode/commands"):
                meta, prompt = source(ROOT / client / (name + ".md"))
                with self.subTest(client=client, command=name):
                    self.assertNotIn("model", meta)
                    if name in GUARDS:
                        self.assertIn("No protection was activated", prompt)
                        self.assertNotIn("$ARGUMENTS", prompt)
                    else:
                        self.assertIn(path.relative_to(ROOT).as_posix(), prompt)
                        self.assertEqual(prompt.count("$ARGUMENTS"), 1)
                        self.assertIn("clinical-workflow.md", prompt)
                        if client == ".pi/prompts":
                            self.assertIn("Do not self-score", prompt)


if __name__ == "__main__":
    unittest.main()
