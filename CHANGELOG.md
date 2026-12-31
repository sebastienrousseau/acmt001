# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.0.18] - Unreleased

### Added

- The wheel and the source archive carry the manual page: `pip install` puts
  `acmt001(1)` into `share/man/man1` below the prefix. `make wheel-man` stages
  the page in the data folder of the wheel format, `pyproject.toml` includes
  it, and `make wheel-check`, run in CI and before a release, fails when a
  wheel has no page.
- `process_files` and `generate_xml` take `output_dir`, the folder for the
  generated file.

### Changed

- softprops/action-gh-release 3.1.1 (#71).

### Fixed

- `acmt001 -o DIR` failed in nearly every case: the command changed into DIR
  before it read its input, so a relative template was looked for in DIR and
  one given by full path was refused as outside the working directory. The
  command now stays where it is, reads its input from there and writes only
  into DIR. A link in DIR that leads elsewhere is refused.
- The REST API ignored `output_dir`: `/api/generate` and its asynchronous form
  wrote into `acmt001/templates/<type>/`, over the shipped sample in a source
  checkout. They now write into `output_dir`, or into the working directory.
- `--help`, the manual page and the README say where the file goes without
  `-o`: beside the template.

## [0.0.17] - 2026-12-31

### Added

- A manual page, `acmt001(1)`. `make man` generates it from the
  parser of the command line, with `scripts/gen_cli_docs.py`; what the
  parser does not know (exit status, examples) is in
  `scripts/man_pages.py`. A test compares the page with `--help`, in both
  directions.
- `GNUmakefile`: `make install` and `make uninstall` with `PREFIX` and
  `DESTDIR` for the launcher and its page, as in pain001. `make man-check`,
  run in CI, installs into an empty folder and fails when a program has
  no page or `man` gives a warning.
- `acmt001 --version` (`-V`) prints the version.

### Changed

- With GNU make, `make install` is now the Unix install. For the CI
  environment in `.venv`, use `make -f Makefile install`.
- Dependency updates folded from Dependabot (#64, #66 to #69) into
  `requirements/`: opentelemetry-api 1.46.2 (runtime), filelock 4.7.0,
  urllib3 2.8.1 and docutils 0.23.2 (audit and build), and the
  codeql-action and other action pins.

### Security

- `docutils >= 0.23.1` in the build tree: earlier releases have
  GHSA-c3cf-rq9c-2hg9 and GHSA-v94f-35v7-v735.

## [0.0.16] - 2026-12-06

### Changed

- The shared suite conformance file is split by theme into
  `tests/test_suite_conformance.py` (versioning, the coverage gate, the
  Python floor) and `tests/test_suite_conformance_tooling.py` (shipped
  files, toolchain, CI), each within the 500-line file ceiling and each
  with its own canonical stamp. Every assertion is unchanged;
  `_dev_spec` is split into helpers to bring it under the complexity
  ceilings, and a new check fails if either file goes missing.
- The copy also catches up with the canonical one: the release-workflow
  check accepts a published GitHub release as well as a tag push, and
  the scheduled-check test matches `pypi` as a bare word rather than
  the `pypi.org` hostname, which CodeQL read as URL sanitisation.
- Dependency updates, regenerated with `make pip-compile`'s uv
  commands so only the named package moves: click 8.5.1, fastapi
  0.165.1, anyio 4.16.0 and pyarrow 26.0.1 (runtime), pytest-benchmark
  5.3.1, ruff 0.17.6 and complexipy 9.0.0 (CI). The docs group allows
  pydata-sphinx-theme 0.24 and sphinx-design 0.8.
- complexipy 9 scores `scripts/check_complexity.py::compare` at
  cognitive 18, so it is split into two helpers with the same output,
  and the baseline shrinks `_redact_pii_from_dict` from 24 to 20.

### Security

- `requirements/audit.in` floors `filelock >= 4.3.0` and
  `requirements/audit.txt` locks 4.3.3 (it pinned 4.2.4), so none of the
  30 filelock advisories published on 2026-12-04 (GHSA-jcf5-mpj4-xfg8
  and 29 others, all fixed in 4.3.0) can resolve. Only filelock moved.
- The docs group floors `soupsieve >= 4.0.0` (it allowed 2.9.0), so
  no release affected by GHSA-6655-6qjp-jx7x, GHSA-7g44-g9rc-x53w
  (fixed in 3.0.2) or GHSA-mmhr-3c5m-f64f (fixed in 4.0.0) can
  resolve.

## [0.0.15] - 2026-10-29

The suite ships `0.0.15` together so its manuals build on Sphinx 9:
`acmt001-lsp` and `acmt001-mcp` follow this release and require it. The
library itself is unchanged.

### Changed

- The docs group allows Sphinx 9 (`sphinx = ">=7,<10"`), with
  `sphinx-design` `<0.8`, `myst-parser` `<6` and
  `sphinx-autodoc-typehints` `<4`, whose older ranges held Sphinx below 9.
- `docs/conf.py` no longer points `html_static_path` at a missing
  `docs/_static`, so the manual builds with `-W` and no warnings.

## [0.0.14] - 2026-10-27

The suite moves to Python 3.11 and ships `0.0.14` together:
`acmt001-lsp` and `acmt001-mcp` follow this release and require it.

### Security

- `requirements/audit.txt`, the Security workflow's pip-audit
  environment, is compiled for Python 3.12, the only Python that installs
  it, and floors `filelock` at `>=4.2.1` (GHSA-9vhv-jxww-xfm5,
  GHSA-567q-5qvw-pf92, GHSA-v4x8-3wr5-3wq8). The Python 3.10 split had
  pinned `filelock 4.1.0`; 4.2.1 needs Python 3.11.

### Removed

- **Python 3.10 is no longer supported; the floor is 3.11**, a decision
  taken for the whole `acmt001` suite, which now shares one floor
  (`acmt001-mcp` moved first, when Hypothesis 6.170.12 stopped
  resolving on 3.10). `pyproject.toml` declares
  `python = ">=3.11,<4.0"` (and the classifiers Poetry derives from
  it), ruff, black and mypy target 3.11, the CI test matrix runs 3.11
  to 3.14, and `make pip-compile` compiles for 3.11. The `tomli`
  backport is gone from the dev group and `requirements/ci.in`;
  `scripts/check_suite_consistency.py` and
  `tests/test_package_version.py` import the stdlib `tomllib`
  directly. `requirements/ci.txt`, `runtime.txt` and `build.txt` are
  recompiled for 3.11, which only removes the 3.10 forks: no pin for
  3.11 or newer moves. The README, `CONTRIBUTING.md` and the design
  history file (which still said 3.9 to 3.12) state the new range.

### Changed

- `JobStatus`, `DataSourceType` and `MessageType` in `acmt001.api` are
  `enum.StrEnum` rather than `(str, Enum)` (ruff UP042 on the 3.11
  target). Members still compare equal to their string values and
  serialise the same way in API responses; `str()` and `format()` of a
  member now give its value (`"pending"`) instead of
  `"JobStatus.PENDING"`.
- The docs group allows Sphinx 8 (`sphinx = ">=7,<9"`, #23).
- GitHub Actions pins move to `actions/setup-python` v7.1.0 and
  `github/codeql-action` v4.39.1 (#22).

### Fixed

- `validate_xml_string_via_xsd` and `validate_via_xsd` return `False`
  for a date whose year the XSD date types cannot hold (for example
  `222222222026-01-15T10:30:00`), instead of letting elementpath's
  `OverflowError` escape. Generation reports it as its usual
  `RuntimeError` for XML that fails validation.
- The Sphinx manual reads its release from `pyproject.toml`;
  `docs/conf.py` had said `0.0.1` since the first release.

## [0.0.13] - 2026-10-23

A hotfix for `0.0.12`, which is yanked from PyPI. `acmt001-lsp` and
`acmt001-mcp` ship `0.0.13` with it, so the suite keeps one version.

### Fixed

- `acmt001.services._IDENTIFIER_VALIDATORS` is back. `0.0.12` moved it
  to `acmt001._service_ops`, and `acmt001-mcp 0.0.11` reads it from
  `acmt001.services` at import time, so `pip install acmt001-mcp`
  resolved `acmt001 0.0.12` and the server failed to start with
  `AttributeError`. A test now pins every name `acmt001-lsp` and
  `acmt001-mcp` read from `acmt001.services`.

## [0.0.12] - 2026-10-23

Security and supply-chain hardening. The version moves from `0.0.9`
straight to `0.0.12`, skipping `0.0.10` and `0.0.11`, so that `acmt001`,
`acmt001-lsp` and `acmt001-mcp` ship one number again: `acmt001-mcp`
already published `0.0.11`.

### Security

- **`cryptography` is floored at `>=50.0.0`** (PYSEC-2026-3552), so no
  affected release can resolve under this package.
- The development and CI toolchain is floored past published
  advisories: `black ^26.10.1` (CVE-2026-114134), and `anyio`,
  `opentelemetry-api`, `certifi`, `urllib3` and, in the optional docs
  group, `soupsieve`, wherever they resolve.

### Fixed

- `validate_via_xsd` and `validate_xml_string_via_xsd` return `False`
  for a document carrying a DTD or entity declaration, as documented,
  instead of letting defusedxml's refusal escape as an exception. The
  refusal itself is unchanged.

### Added

- Hash-pinned `requirements/*.txt` trees compiled with uv from
  `requirements/*.in`; every install in CI and in the Dockerfile uses
  them.
- CodeQL, OpenSSF Scorecard, DCO, Atheris fuzzing, a version-sources
  check, bandit and pip-audit workflows.
- Release provenance: SLSA build attestations, keyless signatures, PEP
  740 attestations on PyPI, and CycloneDX and SPDX SBOMs on the GitHub
  release.
- A complexity gate (cyclomatic 10, cognitive 15, Halstead difficulty
  30, 60 lines per function, 500 per file) against a committed baseline
  that may only shrink.

### Changed

- Version aligned to `0.0.12` across the suite.
- The Poetry dev group mirrors what CI installs; unused tools are
  dropped.
- The README badge row follows the suite's single style.
- The service functions live in `acmt001._service_ops`, which the REST
  API imports directly; `acmt001.services` re-exports them unchanged, so
  `services.load_openapi()` no longer forms an import cycle with
  `acmt001.api.app`.
- `validate_path` returns the resolved path it checked, rather than one
  rebuilt from the allowed base. The result is the same.
- The optional docs group accepts `myst-parser` up to 4,
  `sphinx-autodoc-typehints` up to 2 and `pydata-sphinx-theme` up to
  0.17.
- `jsonschema` is accepted up to 4.26 (the `<4.25` cap kept Python 3.9,
  which is no longer supported); the hash-pinned trees move to 4.26.0.

## [0.0.9] - 2026-08-29

Aligns the `acmt001` suite on one version number, and adds the two gates
that were missing: a benchmark and a scheduled drift check.

### Added

- `benches/bench_generate_xml.py` measures what an acmt message costs to
  build. It reports output size beside the timings because the two are
  easy to confuse: handing many rows to a single-account message type
  makes the per-row cost fall while the output stays one message, which
  reads as a batching win and is the opposite.
- `scripts/check_suite_consistency.py` and a scheduled `Suite
  Consistency` workflow compare this tree, and every published member of
  the suite, against PyPI. A member left a release behind still installs
  and still passes its own tests; only the index disagrees, and only if
  somebody looks.
- `tests/test_suite_conformance.py`, the shared suite conformance gate.
- `SECURITY.md`, which the conformance gate requires and this repository
  did not ship.

### Changed

- Version aligned to `0.0.9` across `acmt001`, `acmt001-lsp` and
  `acmt001-mcp`. These three ship as one suite and had drifted to
  `0.0.5`, `0.0.2` and `0.0.8` respectively.

## [0.0.5] - 2026-08-28

### Changed

- **`xmlschema` moves to `>=4.3.2,<5.0.0`,** from `>=3.4.0 <4.0.0`.

  The cap was the last thing in the suite holding xmlschema at 3.
  `pain001` and `camt053` are both on 4, so `iso20022-mcp[all]` — which
  installs this package alongside them — could not resolve at all: pip
  reported `ResolutionImpossible` rather than anything that named the
  cause.

  No source change was needed. This package touches exactly two names
  from the library, `xmlschema.XMLSchema` and
  `xmlschema.XMLSchemaException`, and both are unchanged across the
  major. The full suite passes on 4.3.2 (1020 tests, 99.89% coverage).

- **`constants.VERSION` and `__version__` are no longer asserted against
  a hand-edited literal.** Two tests pinned the string `"0.0.4"`, so
  every release failed them until someone edited the number — churn that
  checked nothing, because `test_package_version.py` already ties all
  five restatements of the version together. They now compare against
  the package and against the semver shape.

### Added

- A floor test for the `xmlschema` constraint, mirroring the
  `cryptography` one. An upper cap that excludes the version a sibling
  package requires is invisible until a dependent tries to install both,
  and then it surfaces as an unexplained resolver failure.

## [0.0.4] - 2026-08-18

### Fixed

- `cryptography` is now `>=48.0.1,<51.0.0`. The published `0.0.3` caps it
  at `<50.0.0`, which makes `cryptography 50.0.0` — the release that
  patches a high-severity advisory — unresolvable for this package and
  everything that depends on it. `acmt001-mcp` inherits that ceiling and
  cannot take the patched version while it stands.

  The cap was precautionary rather than load-bearing: the full suite
  passes unchanged on 50.0.0 (1015 tests, 99.89% coverage).

### Added

- `tests/test_package_version.py`, pinning `__version__` to
  `pyproject.toml`, `constants.VERSION` and the newest `CHANGELOG.md`
  heading, and asserting the `cryptography` constraint actually admits
  50.0.0. Five files restate the version independently and nothing tied
  them together.

## [0.0.3] - 2026-07-16

The **co-install** cut. Relaxes the exact pins that prevented the ISO 20022
MCP suite (`iso20022-mcp[all]`) from resolving alongside camt053, pacs008,
and pain001. No API or functional changes.

### Changed

- **click** relaxed from `==8.1.7` to `>=8.1,<9` (camt053 requires a newer
  click; pain001/pacs008 already accept `>=8.1,<9`).
- **rich** relaxed from `==13.7.1` to `>=13.7.1,<16` (matches camt053;
  pacs008 currently caps the suite at `<14`).
- **markupsafe** relaxed from `==2.1.5` to `>=2.1.5,<4` (camt053 resolves
  markupsafe 3.x; pacs008 caps `<3.0` - the range spans both).

## [0.0.2] - 2026-07-11

The **security** cut. Raises the minimum versions of three dependencies to
non-vulnerable releases so the library (and its downstream companions such as
`acmt001-mcp`) resolve patched transitive dependencies. No API or functional
changes; the full test suite (1015 tests, 99.89% coverage) passes unchanged.

### Security

- **cryptography** bumped from `>=44.0.1,<47.0.0` to `>=48.0.1,<50.0.0`
  (resolves the vulnerable-OpenSSL-in-wheels advisory; not imported directly
  by acmt001).
- **pyarrow** bumped from `>=18.0.0,<19.0.0` to `>=23.0.1,<26.0.0`
  (resolves the IPC pre-buffering use-after-free advisory; used only by the
  optional Parquet loader, verified against pyarrow 25).
- **pygments** unpinned from the exact `2.18.0` to `>=2.20.0,<3.0.0`
  (resolves the GUID-matching ReDoS advisory; transitive via `rich`).

## [0.0.1] - 2026-06-16

### Added

- Initial release of the acmt001 library for ISO 20022 acmt Account
  Management messages (account opening, maintenance, closing,
  identification, and switching)
- Support for all 34 ISO 20022 acmt message types (acmt.001 through
  acmt.037), including Account Opening Request (acmt.007.001.05),
  Account Closing Request (acmt.019.001.04), the mandate-amendment
  messages (acmt.016.001.05, acmt.018.001.05), and the full
  account-switching suite (acmt.027.001.06 through acmt.037.001.02)
- Multi-source data ingestion: CSV, JSON, JSONL, SQLite, Parquet
- Jinja2-based XML template engine with XSD validation
- SWIFT compliance module: charset validation, field length enforcement,
  transliteration, and silent rejection prevention
- FastAPI REST API with async job management, message-type and
  identifier endpoints, and an interactive developer portal (Scalar,
  Swagger UI, ReDoc)
- Companion package `acmt001-mcp`: a Model Context Protocol server
  exposing acmt001 as agent tools (Python 3.10+)
- Companion package `acmt001-lsp`: a Language Server for authoring
  account-data JSON with diagnostics, completion, and hover (Python 3.10+)
- Shared service facade (`acmt001.services`) backing the CLI, API, MCP,
  and LSP interfaces
- Click-based CLI for batch processing
- IBAN, BIC, and LEI validators
- JSON schema validation for all supported message types
- Path traversal protection and security hardening

[0.0.1]: https://github.com/sebastienrousseau/acmt001/releases/tag/v0.0.1
