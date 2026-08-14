import unittest
from git_commit_ai.diff_parser import GitDiffParser

class TestGitDiffParser(unittest.TestCase):
    def test_sanitize_diff_secrets(self):
        dummy_sk = "sk-" + "a" * 32
        dummy_ghp = "ghp_" + "b" * 36
        diff_text = f"""
+ API_KEY = "{dummy_sk}"
+ GITHUB_TOKEN = "{dummy_ghp}"
+ print("Added features")
"""
        sanitized = GitDiffParser.sanitize_diff(diff_text)
        self.assertNotIn(dummy_sk, sanitized)
        self.assertNotIn(dummy_ghp, sanitized)
        self.assertIn("[REDACTED_OPENAI_KEY]", sanitized)
        self.assertIn("print(\"Added features\")", sanitized)

    def test_summary_generation(self):
        diff_text = "+++ b/src/main.py\n--- a/src/main.py\n+ def fix_bug(): pass\n"
        summary = GitDiffParser.generate_commit_summary(diff_text)
        self.assertIn("fix", summary)
        self.assertIn("src/main.py", summary)

if __name__ == "__main__":
    unittest.main()
