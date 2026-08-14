# 🤖 git-commit-ai

> **Generate secret-sanitized, AI-ready Git commit messages.**

`git-commit-ai` inspects `git diff --staged`, automatically redacts any secrets/tokens/credentials in the diff, and outputs structured commit message drafts.

## 🚀 Usage

```bash
pip install -e .
git add .
git-commit-ai
```

## 📜 License
MIT License
