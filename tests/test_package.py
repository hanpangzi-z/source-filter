import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "source-filter" / "SKILL.md"


class TestPackage(unittest.TestCase):
    def test_required_files_exist(self):
        for relative in (
            "README.md",
            "LICENSE",
            ".gitignore",
            ".codex-plugin/plugin.json",
            "examples/filter-decisions.md",
            "skills/source-filter/SKILL.md",
        ):
            path = ROOT / relative
            self.assertTrue(path.is_file(), f"missing {relative}")
            self.assertGreater(path.stat().st_size, 0, f"empty {relative}")

    def test_skill_frontmatter(self):
        text = SKILL.read_text(encoding="utf-8")
        self.assertTrue(text.startswith("---\n") or text.startswith("---\r\n"), text[:40])
        parts = text.split("---", 2)
        self.assertGreaterEqual(len(parts), 3)
        frontmatter = parts[1]
        self.assertIn("name: source-filter", frontmatter)
        self.assertIn("description:", frontmatter)

    def test_readme_points_to_skill_and_examples(self):
        readme = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("skills/source-filter/SKILL.md", readme)
        self.assertIn("examples/filter-decisions.md", readme)
        self.assertIn("https://github.com/hanpangzi-z/source-filter", readme)


if __name__ == "__main__":
    unittest.main()
