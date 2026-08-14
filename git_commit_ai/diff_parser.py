import re
import subprocess
from typing import List, Tuple

SECRET_PATTERNS: List[Tuple[re.Pattern, str]] = [
    (re.compile(r'sk-[a-zA-Z0-9]{32,}', re.IGNORECASE), '[REDACTED_OPENAI_KEY]'),
    (re.compile(r'ghp_[a-zA-Z0-9]{36}', re.IGNORECASE), '[REDACTED_GITHUB_TOKEN]'),
    (re.compile(r'AKIA[0-9A-Z]{16}', re.IGNORECASE), '[REDACTED_AWS_KEY]'),
    (re.compile(r'(?:api[_-]?key|secret|password)\s*[:=]\s*["\']?([a-zA-Z0-9_\-\.]{8,})["\']?', re.IGNORECASE), r'\1:[REDACTED_SECRET]'),
]

class GitDiffParser:
    @staticmethod
    def get_staged_diff() -> str:
        """Safely fetch git diff --staged using subprocess array (no shell=True)."""
        try:
            cmd = ["git", "diff", "--staged"]
            res = subprocess.run(cmd, capture_output=True, text=True, check=True)
            return res.stdout
        except (subprocess.SubprocessError, FileNotFoundError) as e:
            return ""

    @staticmethod
    def sanitize_diff(diff_text: str) -> str:
        """Sanitize secret keys and credentials from diff text."""
        sanitized = diff_text
        for pattern, replacement in SECRET_PATTERNS:
            sanitized = pattern.sub(replacement, sanitized)
        return sanitized

    @staticmethod
    def generate_commit_summary(diff_text: str) -> str:
        """Generate a structured commit summary draft from sanitized git diff."""
        sanitized = GitDiffParser.sanitize_diff(diff_text)
        if not sanitized.strip():
            return "chore: no staged changes found"

        added_files = re.findall(r'^\+\+\+ b/(.+)$', sanitized, re.MULTILINE)
        deleted_files = re.findall(r'^--- a/(.+)$', sanitized, re.MULTILINE)

        changes_summary = []
        if added_files:
            changes_summary.append(f"modified/added files: {', '.join(set(added_files[:5]))}")
        
        feat_type = "feat" if any("feature" in f or "new" in f for f in added_files) else "fix" if "fix" in sanitized.lower() else "refactor"
        
        subject = f"{feat_type}: update {len(set(added_files))} file(s)"
        body = f"\n\nSummary of changes:\n- " + "\n- ".join(changes_summary) if changes_summary else ""
        return subject + body
