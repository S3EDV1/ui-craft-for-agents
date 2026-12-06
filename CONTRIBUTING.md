# Contributing

Thanks for looking. This repository follows the standard in
[github-repo-standards](https://github.com/S3EDV1/github-repo-standards).

## Before you start

- Open an issue before a large change.
- One pull request, one idea.
- Do not commit secrets. A pre-commit hook with `gitleaks` is configured in
  `.pre-commit-config.yaml`; install it with `pip install pre-commit && pre-commit install`.

## Run it locally

```bash
npm install    # or: pip install -e .
npm test       # or: pytest
```

## Commit messages

This project uses [Conventional Commits](https://www.conventionalcommits.org/en/v1.0.0/):
`feat:`, `fix:`, `docs:`, `chore:`, `ci:`, `refactor:`, and `BREAKING CHANGE:` when a change breaks users.

## Pull requests

Fill in the pull request template. A maintainer reviews within five working days.

## License

By contributing you agree that your contribution is licensed under the terms in [LICENSE](LICENSE).
