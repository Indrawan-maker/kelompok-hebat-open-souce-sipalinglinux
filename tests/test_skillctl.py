import tempfile
import unittest
from pathlib import Path

import skillctl


class TestSkillCtl(unittest.TestCase):
    def test_discover_all_skills(self):
        skills = skillctl.discover_skills()
        self.assertGreaterEqual(len(skills), 14)
        names = {s.name for s in skills}
        self.assertIn("karpathy-ponytail-token-saver", names)
        self.assertIn("sdlc-01-planning", names)
        self.assertIn("sdlc-06-attack-and-secure", names)

    def test_validate_all_skills_pass(self):
        rc = skillctl.cmd_validate(skillctl.DEFAULT_SKILLS_DIR)
        self.assertEqual(rc, 0)

    def test_token_audit_saves_over_70_percent(self):
        stats = skillctl.cmd_audit_token(skillctl.DEFAULT_SKILLS_DIR)
        self.assertGreater(stats["full_tokens"], stats["index_tokens"])
        self.assertGreaterEqual(stats["saved_percent"], 70.0)

    def test_install_single_skill_and_agents_md(self):
        with tempfile.TemporaryDirectory() as tmp:
            target = Path(tmp)
            rc = skillctl.cmd_install(
                ["karpathy-ponytail-token-saver", "sdlc-04-development"],
                install_all=False,
                target_dir=target,
                generate_agents_md=True,
                skills_dir=skillctl.DEFAULT_SKILLS_DIR,
            )
            self.assertEqual(rc, 0)
            self.assertTrue(
                (target / ".agents" / "skills" / "karpathy-ponytail-token-saver" / "SKILL.md").exists()
            )
            self.assertTrue((target / "AGENTS.md").exists())


if __name__ == "__main__":
    unittest.main()
