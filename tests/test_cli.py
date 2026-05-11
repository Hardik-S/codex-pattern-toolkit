import subprocess
import sys
import unittest


class CliTests(unittest.TestCase):
    def run_cli(self, *args: str) -> str:
        completed = subprocess.run(
            [sys.executable, "-m", "codex_pattern_toolkit", *args],
            check=True,
            capture_output=True,
            text=True,
        )
        return completed.stdout

    def test_list_outputs_all_pattern_slugs(self) -> None:
        output = self.run_cli("list")

        self.assertIn("legacy-modern-surface", output)
        self.assertIn("portfolio-orchestrator", output)
        self.assertIn("portfolio-worker", output)
        self.assertIn("quality-lag-fixer", output)

    def test_render_runbook_outputs_selected_pattern_only(self) -> None:
        output = self.run_cli("runbook", "portfolio-orchestrator")

        self.assertIn("# Portfolio Orchestrator", output)
        self.assertIn("Refresh the worker queue", output)
        self.assertNotIn("# Portfolio Worker", output)


if __name__ == "__main__":
    unittest.main()
