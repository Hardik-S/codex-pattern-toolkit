import unittest

from codex_pattern_toolkit.patterns import get_pattern, list_patterns
from codex_pattern_toolkit.renderers import render_runbook, render_skill


class PatternRegistryTests(unittest.TestCase):
    def test_registry_contains_the_four_extracted_workflows(self) -> None:
        slugs = {pattern.slug for pattern in list_patterns()}

        self.assertEqual(
            {
                "legacy-modern-surface",
                "portfolio-orchestrator",
                "portfolio-worker",
                "quality-lag-fixer",
            },
            slugs,
        )

    def test_pattern_captures_verification_and_blocker_discipline(self) -> None:
        worker = get_pattern("portfolio-worker")

        self.assertIn("Vercel production smoke", worker.verification)
        self.assertIn("auth-ok", worker.blocker_states)
        self.assertIn("dirty-worktree-entangled", worker.blocker_states)
        self.assertTrue(any("two equivalent failures" in rule for rule in worker.rules))


class RendererTests(unittest.TestCase):
    def test_runbook_rendering_is_actionable_and_evidence_backed(self) -> None:
        runbook = render_runbook(get_pattern("quality-lag-fixer"))

        self.assertIn("# Quality Lag Fixer", runbook)
        self.assertIn("\n## Goal\n", runbook)
        self.assertIn("## Preconditions", runbook)
        self.assertIn("four newer completed worker turns", runbook)
        self.assertIn("Target:", runbook)
        self.assertIn("Preflight result:", runbook)
        self.assertIn("Next safe action:", runbook)

    def test_skill_rendering_has_valid_frontmatter_and_no_readme_noise(self) -> None:
        skill = render_skill(get_pattern("legacy-modern-surface"))

        self.assertTrue(skill.startswith("---\nname: legacy-modern-surface\n"))
        self.assertIn("description: Use when", skill)
        self.assertIn("## Verification", skill)
        self.assertIn("node --check", skill)
        self.assertNotIn("README.md (required)", skill)


if __name__ == "__main__":
    unittest.main()
