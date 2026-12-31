# Contributing to Acmt001

Thank you for your interest in contributing to Acmt001. This guide covers
the development workflow and standards.

## Development Setup

### Prerequisites

- Python 3.11+
- [Poetry](https://python-poetry.org/docs/#installation)
- Git with SSH commit signing configured

### Setup

```bash
# Clone and install
git clone git@github.com:sebastienrousseau/acmt001.git
cd acmt001
poetry install

# Verify
poetry run pytest tests/ -q
```

### On macOS

```bash
brew install python@3.12 poetry
```

### On Linux (Debian/Ubuntu)

```bash
sudo apt install python3 python3-pip
pip install poetry
```

### On WSL

```bash
sudo apt install python3 python3-pip
pip install poetry
# Ensure ~/.local/bin is in PATH
```

## Workflow

1. **Fork** the repository
2. **Create a branch** from `main`:
   ```bash
   git checkout -b feat/my-feature
   ```
3. **Make changes** — follow the coding standards below
4. **Run every gate CI runs** (tests at 99%+ coverage, ruff, black,
   mypy, bandit, the version check, examples and the benchmark), from
   the same hash-pinned requirements CI installs:
   ```bash
   make -f Makefile install
   make check
   ```
6. **Sign off, sign and commit**:
   ```bash
   git commit -s -S -m "feat: add my feature"
   ```
7. **Push** and open a pull request

## Commit Signing (Required)

All commits **must** be signed with SSH or GPG.

### SSH Signing

```bash
git config --global gpg.format ssh
git config --global user.signingkey ~/.ssh/id_ed25519
git config --global commit.gpgsign true
```

### Developer Certificate of Origin

Every commit in a pull request carries a `Signed-off-by:` trailer, which
the DCO workflow checks. It certifies that you have the right to submit
the work under this project's licence; [`DCO.txt`](DCO.txt) says what
you are certifying. `git commit -s` adds it.

### Commit Message Format

Use [Conventional Commits](https://www.conventionalcommits.org/):

```
feat: add LEI validation for account owners
fix: handle empty IBAN in account identification
docs: update README with API examples
test: add gold master for acmt.019
refactor: simplify XML data preparer dispatch
```

## Coding Standards

- **Line length:** 79 characters (enforced by Black + Ruff)
- **Type hints:** Required on all public functions (mypy strict)
- **Docstrings:** Required on all public classes and functions
- **Tests:** Every new feature must include tests; maintain 99%+ coverage

## Testing

```bash
# Full suite
poetry run pytest tests/ -v

# By marker
poetry run pytest -m integration      # End-to-end tests
poetry run pytest -m version_compat   # Version compatibility
poetry run pytest -m security         # Security tests

# Single file
poetry run pytest tests/test_version_matrix.py -v
```

## Pull Request Checklist

- [ ] All tests pass (`poetry run pytest`)
- [ ] Coverage remains at 99%+
- [ ] Linters pass (`ruff check`, `mypy`, `black --check`)
- [ ] Commits are signed
- [ ] PR title follows conventional commit format
- [ ] New features include tests and documentation

## License

By contributing, you agree that your contributions will be licensed under
the [Apache License 2.0](LICENSE).
