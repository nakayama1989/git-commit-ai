import argparse
import sys
from .diff_parser import GitDiffParser

def main():
    parser = argparse.ArgumentParser(
        description="git-commit-ai: Generate sanitized, AI-ready Git commit message drafts."
    )
    parser.add_argument("--diff-file", help="Optional path to a saved diff file for testing")
    args = parser.parse_args()

    if args.diff_file:
        try:
            with open(args.diff_file, "r", encoding="utf-8") as f:
                diff_text = f.read()
        except Exception as e:
            print(f"Error reading diff file: {e}", file=sys.stderr)
            sys.exit(1)
    else:
        diff_text = GitDiffParser.get_staged_diff()

    summary = GitDiffParser.generate_commit_summary(diff_text)
    print("--- Generated Commit Message Draft ---")
    print(summary)
    print("-------------------------------------")

if __name__ == "__main__":
    main()
