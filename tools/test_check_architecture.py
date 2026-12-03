import unittest

from check_architecture import REQUIRED, violations


class ArchitectureTests(unittest.TestCase):
    def setUp(self):
        self.entries = dict.fromkeys(REQUIRED, "100644")
        self.entries["skills/example/SKILL.md"] = "100644"
        self.entries["skills/example/references/guide.md"] = "100644"
        self.readme = "[example](skills/example/SKILL.md)"

    def check(self):
        return violations(self.entries, self.readme)

    def test_valid(self):
        self.assertEqual(self.check(), [])

    def test_missing_definition(self):
        del self.entries["skills/example/SKILL.md"]
        self.assertTrue(any("missing skills/example/SKILL.md" in e for e in self.check()))

    def test_proposal_and_nested_definitions(self):
        for path in ["docs/proposals/reader/SKILL.md", "skills/example/nested/SKILL.md"]:
            with self.subTest(path=path):
                self.entries[path] = "100644"
                self.assertTrue(any(path in e for e in self.check()))
                del self.entries[path]

    def test_nonregular_resources(self):
        for mode in ["120000", "160000"]:
            with self.subTest(mode=mode):
                self.entries["skills/example/external"] = mode
                self.assertTrue(any("non-regular" in e for e in self.check()))

    def test_catalog_drift(self):
        for readme in ["", self.readme + "\n" + self.readme, self.readme + "\n[extra](skills/extra/SKILL.md)"]:
            with self.subTest(readme=readme):
                self.readme, original = readme, self.readme
                self.assertTrue(any("README skill link count" in e for e in self.check()))
                self.readme = original

    def test_missing_governance(self):
        del self.entries["ARCHITECTURE.md"]
        self.assertIn("missing governance file: ARCHITECTURE.md", self.check())


if __name__ == "__main__":
    unittest.main()
