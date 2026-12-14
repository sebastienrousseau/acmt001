<!--
Implementation plan, in the shape set by IMPLEMENTATION-PLAN-TEMPLATE.md
in sebastienrousseau/standards (one plan per product family, 14 sections,
fixed labels, the Engineering Scorecard and the REPO-STANDARD.md table).
The claude.ai artifact of the same title renders this file and is updated
in the same session.
-->

# acmt001 - Plan

**The alerts are closed, but 0.0.16 sits untagged, the packages still name an
unregistered domain as their home, and 34 message types remain skeletons;
release hygiene and message depth, not new features, stand between acmt001 and
10.**

This plan audits `sebastienrousseau/acmt001` at `f5a683b` on 2026-12-09 (release
v0.0.15 of 2026-10-29; 0.0.16 merged on `main` on 2026-12-06 but not tagged),
with its satellites `acmt001-lsp` at `7dcca5b` and `acmt001-mcp` at `f65a09c`,
against plan 1 ("acmt001 Implementation Plan", 2026-11-29), which it replaces.
The five engineering categories average 5.4 on their first scoring; plan 1's
twelve categories averaged 4.2 and map to 4.4 (section 5). Since plan 1 the ten
Dependabot alerts went to zero and the audit covers every requirement set, but
every finding about the domain, the README, template depth, documentation and
governance is still open, and the untagged release has turned the nightly Suite
Consistency check red in two of the three repositories.

| Field        | Value                                                                                             |
| ------------ | ------------------------------------------------------------------------------------------------- |
| Status       | Draft                                                                                             |
| As of        | 2026-12-09                                                                                        |
| Baseline     | `sebastienrousseau/acmt001` at `f5a683b`, release v0.0.15 (2026-10-29); 0.0.16 merged, not tagged |
| Family       | acmt001 (lead), acmt001-lsp, acmt001-mcp                                                          |
| Owner        | Sebastien Rousseau                                                                                |
| Next review  | 2027-01-08, or at the 0.0.16 release if sooner                                                    |
| Plan version | 2 (history in section 14)                                                                         |
| View         | <https://claude.ai/artifact/H2Pj3DsL24vzPuRVLS6jZa>                                               |

**Key Figures**

| Figure                                   | Value                                                                                                   | Source                                                                                         |
| ---------------------------------------- | ------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------- |
| Engineering average                      | 5.4 / 10, first scoring on these categories (plan 1: 4.2 over twelve other categories, 4.4 when mapped) | section 5, scored 2026-12-09                                                                   |
| Open Dependabot alerts across the family | 0 (10 on 2026-11-29)                                                                                    | `gh api "repos/sebastienrousseau/<repo>/dependabot/alerts?state=open" --jq length`, 2026-12-09 |
| Commits on `main` not in a release       | 24 (acmt001), 18 (acmt001-lsp), 16 (acmt001-mcp)                                                        | `gh api repos/sebastienrousseau/<repo>/compare/v0.0.15...main --jq .ahead_by`, 2026-12-09      |

**Engineering Scorecard**

| Category                      | Score   | Gap to 10 |
| ----------------------------- | ------- | --------- |
| Architecture and Features     | 5       | 5         |
| Performance and Resources     | 5       | 5         |
| Security and Supply Chain     | 6       | 4         |
| Verification and Reliability  | 7       | 3         |
| Product, DX and Observability | 4       | 6         |
| **Average**                   | **5.4** |           |

Scored by Claude on 2026-12-09 from the evidence below (was 4.2 on 2026-11-29
over plan 1's twelve categories, mapped to 5, n/a, 4, 6.5, 2.3 in the Score
History); not re-scored by the maintainer.

## 1. Status

### Status on 2026-12-09

acmt001 is at v0.0.15 (2026-10-29) in all three packages. The 0.0.16 work merged
on 2026-12-04 and 2026-12-06 (#54 to #56 in acmt001, #37 to #39 in
acmt001-lsp, #134 to #136 in acmt001-mcp): it closes the ten Dependabot alerts
plan 1 found, floors `soupsieve` at 4.0.0 and `filelock` at 4.3.0, folds 21
dependency updates and splits the shared conformance test, but no tag was
pushed. Since 2026-12-07 the nightly Suite Consistency check fails in acmt001
and acmt001-mcp because their trees say 0.0.16 while PyPI has 0.0.15 (F16), and
the README and `SECURITY.md` already announce 0.0.16 as released (F18). The
`soupsieve` floor also broke Dependabot's pip job: 4.x needs Python 3.11.5 and
the package allows 3.11.0 (F17). The domain every package names as its home,
`acmt001.com`, is still unregistered (F1), and template depth is unchanged (F3).
`make check` passes locally and `pip-audit` finds nothing in any requirement
set. Next: move the homepage links off the domain, fix the solver conflict, then
tag 0.0.16 across the family.

| Measure              | Value                                                                                                                                                                                                                                                                                            | How It Was Measured                                                                                                                      |
| -------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------------------------------------------------- |
| Release              | v0.0.15, 2026-10-29T07:58:22Z, titled `acmt001 0.0.15` (acmt001-lsp 10:30:41Z, acmt001-mcp 10:36:20Z, same day); no v0.0.16 tag                                                                                                                                                                  | `gh release view --json tagName,publishedAt,name`; `gh api repos/sebastienrousseau/acmt001/git/ref/tags/v0.0.16` returns 404, 2026-12-09 |
| Default branch CI    | `CI` green at `f5a683b` (run 47690668249: 12 test legs on 3 OSes and Python 3.11 to 3.14, Lint and Type Check, Smoke Test); CodeQL, Fuzz, Security and Scorecard green; Suite Consistency red on 2026-12-07, 08 and 09 (run 48247297237); Dependabot Updates red on 2026-12-07 (run 47765427229) | `gh run list --branch main --limit 40`, `gh run view --log-failed`, 2026-12-09                                                           |
| Open alerts          | 0 Dependabot, 0 code scanning, 0 secret scanning, in each of the three repositories                                                                                                                                                                                                              | `gh api "repos/sebastienrousseau/<repo>/<kind>/alerts?state=open" --jq length`, 2026-12-09                                               |
| Open issues and PRs  | 0 issues; 3 PRs (#53, #57, #58, all Dependabot)                                                                                                                                                                                                                                                  | `gh issue list`, `gh pr list`, 2026-12-09                                                                                                |
| OpenSSF Scorecard    | 8.0 (Scorecard v5.6.0, run 2026-12-07T02:35:33Z): Code-Review 0, Contributors 0, CII-Best-Practices 2, Branch-Protection 3, Signed-Releases 6, License 9, the other twelve 10                                                                                                                    | `curl -s https://api.securityscorecards.dev/projects/github.com/sebastienrousseau/acmt001`, 2026-12-09                                   |
| Coverage             | 99.74% on CI (2,110 statements, branch coverage on; gate 99%); 99.89% locally, 1,079 tests passed                                                                                                                                                                                                | `CI` run 47690668249 test logs; `make check` at `f5a683b`, 2026-12-09                                                                    |
| Unreleased on `main` | 24 commits (acmt001), 18 (acmt001-lsp), 16 (acmt001-mcp)                                                                                                                                                                                                                                         | `gh api repos/sebastienrousseau/<repo>/compare/v0.0.15...main --jq .ahead_by`, 2026-12-09                                                |
| Sample XSD validity  | 33 of 34 valid, 0 invalid, 1 missing (`acmt.007.001.05`)                                                                                                                                                                                                                                         | `xsdcheck.py` (xmlschema, each `<type>.xml` against `<type>.xsd`) at `f5a683b`, 2026-12-09                                               |
| Template depth       | 3 to 15 placeholders per template (mean 9.5) against 19 to 674 `xs:element` declarations per schema                                                                                                                                                                                              | `grep -oE '[{]{2}[^}]*[}]{2}'` and `grep -c '<xs:element'` per template directory, 2026-12-09                                            |
| Vulnerabilities      | None in `requirements/audit.txt`, `build.txt`, `ci.txt`, `fuzz.txt` or `runtime.txt`                                                                                                                                                                                                             | `pip-audit --require-hashes --disable-pip -r <file>` per file, 2026-12-09                                                                |
| Website              | `acmt001.com` unregistered (RDAP 404, no A or NS record); `sebastienrousseau.github.io/acmt001/` 404; no Pages site                                                                                                                                                                              | `curl` RDAP, `dig +short`, `gh api repos/sebastienrousseau/acmt001/pages`, 2026-12-09                                                    |
| Adoption             | 1,164 downloads last month (acmt001), 564 (acmt001-mcp), 249 (acmt001-lsp); 1 star and 0 forks each                                                                                                                                                                                              | pypistats.org recent API; `gh repo view --json stargazerCount,forkCount`, 2026-12-09                                                     |
| Local gate           | `make check` passes (ruff, black, mypy on 46 files, bandit, complexity with 24 baselined offenders and none worse, version sources, 1,079 tests, examples, benchmark) in 99 s including the virtual environment install                                                                          | fresh worktree at `f5a683b`, 2026-12-09                                                                                                  |

| Item                                                      | State           | Evidence                                                                                            | What Is Left                                                    |
| --------------------------------------------------------- | --------------- | --------------------------------------------------------------------------------------------------- | --------------------------------------------------------------- |
| D6 Lockstep family at one version (plan 1 DM1)            | Done            | PR #12 (2026-08-29); three releases at 0.0.15                                                       | Nothing; acmt001-lsp's `main` still declares 0.0.15 (F21, P0.2) |
| D7 Dual licence `Apache-2.0 OR MIT` (plan 1 DM2)          | Partial         | `pyproject.toml:6`, `LICENSE-APACHE`, `LICENSE-MIT`; `README.md:655` still says Apache-2.0 only     | P0.5                                                            |
| D8 Python floor 3.11 (plan 1 DM3)                         | Done            | `pyproject.toml:28`; CI matrix 3.11 to 3.14                                                         | 3.11.5 question (D10)                                           |
| First CodeQL findings cleared                             | Done            | #19 (2026-10-23); 0 open code-scanning alerts on 2026-12-09                                         | Nothing                                                         |
| P0.1 Close the alerts and fold the dependency PRs (WP-S1) | Partial         | #56, acmt001-lsp #39, acmt001-mcp #134: 0 alerts; `security.yml:58-62` audits every requirement set | 15 Dependabot PRs open across the family (F22)                  |
| P0.2 Release 0.0.16 across the family (WP-S1, part)       | Next            | `pyproject.toml:3` says 0.0.16; CHANGELOG `[0.0.16] - 2026-12-06`; no tag                           | Bump acmt001-lsp, tag core, lsp, mcp in order                   |
| P0.3 Take every link off the unregistered domain (WP-W1)  | Open            | `pyproject.toml:9`, `README.md:57`, `README.md:650`; RDAP 404                                       | The whole item                                                  |
| P0.4 Let Dependabot's solver resolve again                | Open            | F17: run 47765427229, "soupsieve (4.0.1) requires Python >=3.11.5"                                  | The whole item                                                  |
| P0.5 READMEs on the family template and true (WP-H1)      | Open            | F5, F6, F18, F19                                                                                    | The whole item                                                  |
| P0.6 This plan in the repository (WP-D1)                  | Partial         | this pull request adds `docs/IMPLEMENTATION-PLAN.md`                                                | Merge; member READMEs link it                                   |
| P1.1 to P1.8                                              | Open            | section 7                                                                                           | See each item                                                   |
| P2.1 to P2.3                                              | Open or Blocked | section 7; D1 and D4 block two                                                                      | See each item                                                   |

**Next:** 0.0.16. First task: P0.3, pointing `homepage` at the repository in all
three `pyproject.toml` files, then P0.4, then the maintainer tags 0.0.16 (P0.2)
so the nightly check turns green.

### Earlier Status

- 2026-11-29 (plan 1, at `f1a03aa`, `5c7429f` and `e131d46`): all three at
  0.0.15; 10 Dependabot alerts (3 high) and 30 dependency PRs open;
  `acmt001.com` unregistered; 34 message types at skeleton depth; twelve
  categories averaged 4.2.

## 2. Decisions

### Open

| ID  | Question                                                                                                                                                                 | Options                                                                                                                                                                                                                                                                     | Recommendation                                                                                                                                           | Blocks          |
| --- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------- | --------------- |
| D1  | Commercial stance: does pain001's D10 (no hosted or paid work until a buyer and price are named) apply to acmt001? Pillars 4 and 5 stay undefined until this is answered | A: same as pain001 and pacs008 (free, adoption only); B: a paid route for banking-as-a-service platforms (support, bank profiles); C: decide after a first design partner                                                                                                   | A for now, unchanged from plan 1: the README's BaaS pitch still has no named user; C follows once one appears                                            | Section 4, P2.3 |
| D2  | What happens to `acmt001.com`?                                                                                                                                           | A: register it and publish the Sphinx manual there; B: point every link at a GitHub Pages manual now and register the domain only to hold it; C: drop the name and use the GitHub repository                                                                                | B, unchanged from plan 1. P0.3's first step (links to the repository URL) does not wait for D2                                                           | P0.3, P1.2      |
| D3  | Positioning, given that `acmt.001` to `acmt.003` are investment-fund account messages (built on `InvestmentAccount`) while the README pitches bank accounts and BaaS     | A: "account management across investment-fund and cash accounts", with a business area per message; B: focus depth on cash-account management (`acmt.007` to `acmt.024`) and switching (`acmt.027` to `acmt.037`), keep fund messages schema-only; C: keep the current text | A in the README now, then B for depth work                                                                                                               | P0.5, P1.1      |
| D4  | Which messages get full-depth templates first?                                                                                                                           | A: opening and closing (`acmt.007`, `acmt.019`) and identification verification (`acmt.023`, `acmt.024`); B: switching (`acmt.027` to `acmt.037`); C: all 34 at once                                                                                                        | A (Inferred: the cash-account flows a platform automates first); B follows as P2.1; C costs months                                                       | P1.1, P2.1      |
| D5  | Slim the core's runtime dependencies? FastAPI, uvicorn, httpx, pyarrow and cryptography install for every user of a message generator                                    | A: move them to `[api]` and `[parquet]` extras after one release of warnings; B: keep                                                                                                                                                                                       | A: the AGENTS.md section 11 rule; it breaks `pip install acmt001` users of the REST API and Parquet loader, so it needs a deprecation release            | P1.3            |
| D10 | How does the family satisfy `soupsieve >= 4.0.0` when 4.x needs Python 3.11.5?                                                                                           | A: raise the suite floor to `>=3.11.5` in all three; B: keep `>=3.11` and limit the floor with a `python_full_version >= "3.11.5"` marker in the docs group; C: drop the floor and accept the advisories for 3.11.0 to 3.11.4                                               | A: 3.11.5 shipped in August 2023 (Claimed, not re-checked), the docs group is not the only path to `soupsieve`, and one floor for the suite is D8's rule | P0.4            |

### Made

| ID  | Decision                                                                          | Date                                                    | Effect on the Plan                                                   |
| --- | --------------------------------------------------------------------------------- | ------------------------------------------------------- | -------------------------------------------------------------------- |
| D6  | The three packages release in lockstep at one version (plan 1 DM1)                | 2026-08-29 (PR #12)                                     | Every release tags all three; P0.2 bumps acmt001-lsp to 0.0.16 first |
| D7  | Ship the code under `Apache-2.0 OR MIT` (plan 1 DM2)                              | 2026-08-23 (acmt001-lsp #3)                             | README text still lags (F6, P0.5)                                    |
| D8  | Python floor 3.11 for the suite (plan 1 DM3)                                      | 2026-10-27 (`ff33b35`); acmt001-mcp on 2026-10-28 (#68) | D10 asks whether it becomes 3.11.5                                   |
| D9  | A year overflow is reported as an invalid document, not an exception (plan 1 DM4) | 2026-10-26 (#24)                                        | None                                                                 |

## 3. Snapshot

**What it does.** acmt001 turns CSV, JSON, JSONL, SQLite or Parquet rows into
ISO 20022 `acmt` account-management XML: 34 message types covering account
opening, maintenance, mandates, closing, identification verification and
switching. It validates IBAN, BIC and LEI, cleanses text to the SWIFT character
set, and validates every generated document against the bundled XSD before it is
written (`acmt001/xml/`, `acmt001/validation/`). It runs as a library, a Click
CLI, a FastAPI REST API with job endpoints, and, through its satellites, as an
MCP server and a language server for authoring the input files. It has no ADRs;
design records live in a Design History File (`docs/dhf/`, eight
reStructuredText documents: requirements, architecture, risk, verification,
traceability).

**Stack.** Python 3.11 minimum (`pyproject.toml:28`), Poetry build, one package
with 14 subpackages and 46 modules: 8,636 lines of non-test Python and 7,536 of
tests (`git ls-files`, at `f5a683b`), 746 `def test_` functions collected as
1,079 tests. 14 direct runtime dependencies (`pyproject.toml:22-37`),
hash-pinned requirement sets in `requirements/`, 34 templates each with its XSD,
0 ADRs, ten workflows, nine required checks.

**Family.** acmt001 (lead, v0.0.15), acmt001-lsp (language server, v0.0.15) and
acmt001-mcp (MCP server, v0.0.15, docs at
`sebastienrousseau.github.io/acmt001-mcp/`), released in lockstep (D6). Full
table in section 12.

**The plan.** This is plan 2. It replaces plan 1 ("acmt001 Implementation Plan",
2026-11-29: decisions D1 to D5 and DM1 to DM4, findings F1 to F15, work packages
WP-W1, WP-S1, WP-H1, WP-C1, WP-W2, WP-S2, WP-H2, WP-D1 in milestones M1 to M3
for 0.0.16 to 0.0.18). Of M1 (0.0.16), the alerts part of WP-S1 is done and
merged but unreleased; WP-W1 and WP-H1 are open. M2 and M3 are open. Every work
package keeps its WP ID in brackets on a P item; DM1 to DM4 become D6 to D9.

### Plan 1 Work Packages in This Plan

| Work Package                                                       | Plan 1 Milestone | Carried By | State                                |
| ------------------------------------------------------------------ | ---------------- | ---------- | ------------------------------------ |
| WP-W1 Take every link off the unregistered domain                  | M1 (0.0.16)      | P0.3       | Open                                 |
| WP-S1 Close the alerts and the dependency PRs, then release 0.0.16 | M1 (0.0.16)      | P0.1, P0.2 | Alerts Done; 15 PRs and the tag open |
| WP-H1 READMEs on the family template and true                      | M1 (0.0.16)      | P0.5       | Open                                 |
| WP-C1 Full-depth templates for four messages, codes from input     | M2 (0.0.17)      | P1.1       | Open                                 |
| WP-W2 Build and publish the manual                                 | M2 (0.0.17)      | P1.2       | Open                                 |
| WP-S2 Minimal runtime dependencies                                 | M3 (0.0.18)      | P1.3       | Open                                 |
| WP-H2 Governance files, provenance and Best Practices              | M3 (0.0.18)      | P1.4       | Open; acmt001-mcp now has most files |
| WP-D1 Put this plan in the repository                              | M3 (0.0.18)      | P0.6       | Partial (this pull request)          |

### Drift Between the Plan and the Code

| Plan Says                                                                    | Code or Repository Says                                                                                                                                                         | Action                                                                   |
| ---------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------ |
| Plan 1: M1 0.0.16 is Next; "branches `feat/v0.0.16` merged, unreleased"      | #54 to #56 merged 2026-12-04 to 06; still no tag on 2026-12-09; Suite Consistency red nightly in two repositories (F16)                                                         | P0.2                                                                     |
| Plan 1 F2: 10 open Dependabot alerts                                         | 0 in each repository on 2026-12-09                                                                                                                                              | Resolved by P0.1 (#56, acmt001-lsp #39, acmt001-mcp #134)                |
| Plan 1 F11: weekly pip-audit audits the runtime set only                     | `security.yml:58-62` audits every `requirements/*.txt`; `make audit` does the same                                                                                              | Resolved                                                                 |
| Plan 1 F3: templates against "123 to 600 elements"                           | 19 to 674: `acmt.033`, `acmt.035`, `acmt.036` and `acmt.037` declare 19, `acmt.003` 674                                                                                         | Resolved: F3 corrected                                                   |
| Plan 1 F12: release assets carry "no PEP 740 publish attestation"            | `release.yml:7` documents PyPI trusted publishing with PEP 740 attestations; v0.0.15's assets carry `.sig`, `.pem`, CycloneDX and SPDX files; Scorecard Signed-Releases still 6 | Partly wrong premise; P1.4 checks the attestations on the 0.0.16 release |
| Plan 1 F8: acmt001-mcp lacks `CODE_OF_CONDUCT.md` and templates              | acmt001-mcp now has `CODE-OF-CONDUCT.md`, `GOVERNANCE.md`, `SUPPORT.md`, `AGENTS.md`, `CITATION.cff`, `ROADMAP.md`, `LICENSES/` (#134); acmt001 and acmt001-lsp still lack them | Resolved for acmt001-mcp; P1.4 for the other two                         |
| Plan 1 WP-C1 test: "744 test functions" in the core                          | 746 `def test_` functions, 1,079 collected tests                                                                                                                                | Resolved                                                                 |
| Plan 1: PyPI downloads 950, 590, 265 a month                                 | 1,164, 564, 249 on 2026-12-09                                                                                                                                                   | Resolved: figures refreshed                                              |
| Plan 1: "the test suites were not run"                                       | `make check` passes in a fresh worktree                                                                                                                                         | Resolved                                                                 |
| README "Latest release: v0.0.16" and `SECURITY.md` "0.0.16, latest released" | No v0.0.16 tag or PyPI upload                                                                                                                                                   | P0.2 makes them true                                                     |
| Plan 1 used twelve categories (C1 to C8, P1 to P4)                           | The standard uses five engineering and eight repository categories                                                                                                              | Resolved: section 5, mapping in the Score History                        |
| Not in plan 1                                                                | Dependabot's pip job fails on the `soupsieve` floor (F17); 15 Dependabot PRs reopened after the fold (F22); README health example says version 0.0.1 (F19)                      | P0.4, P0.1, P0.5                                                         |

## 4. Commercial Lens

| Pillar              | Answer                                                                                                                                                                                                                                                                                                                            |
| ------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| What                | Generate valid ISO 20022 account-management messages from plain data files, locally. The open core (Apache-2.0 OR MIT) is the whole library, CLI, REST API, MCP server and language server. A paid tier could begin only at bank-specific profiles or support for platforms, which D1 has not decided; none is built in this plan |
| Why us              | The same author ships pain001, pacs008 and camt053, so payment, interbank, statement and account messages share loaders, validation, release machinery and a suite conformance test; IBAN, BIC and LEI checks are in the core; release assets are signed with SBOMs                                                               |
| Why now             | No dated regulatory driver for `acmt` messages was found (plan 1, Inferred; not re-checked). Agents reach tools through MCP, and acmt001-mcp is listed in the MCP registry (`server.json`), which makes the family findable without a website. The domain squat risk (F1) is the one time-bound item                              |
| Why this investment | P0 is about two days of work and removes a trust risk (F1), a red nightly (F16) and a broken update path (F17). Template depth (P1.1) is the product work and waits on D3 and D4. Advise against new message types before the 34 carry real content (section 9)                                                                   |
| Expected returns    | Undefined until D1. Under A: adoption, from public counters only (1,164 core downloads last month on 2026-12-09, 1 star). Under B or C: one design partner running a real account-opening flow through it (P2.3)                                                                                                                  |

**Not in scope commercially:** a hosted account-management service (it would
hold customer identity data), any claim of bank certification, telemetry, and
required accounts.

### The 2027 Horizon

- **No dated driver for account-management messages.** Plan 1 found no
  regulation that dates `acmt` adoption (Inferred, not re-checked on
  2026-12-09). For acmt001: depth and honesty (P1.1, P0.5) matter more than
  coverage of new message versions.
- **Agents connect through MCP.** The MCP specification's latest revision is
  dated 2026-07-28 (Read by the draft - Plan on 2026-12-08, not re-opened). For
  acmt001: acmt001-mcp is the agent entry point; its protocol quality belongs to
  the ISO 20022 MCP Servers plan (section 9).
- **The CRA's reporting duty applies to products on the market.** Art. 14
  reporting applies since 2026-09-11 and the rest from 2027-12-11; free software
  an individual publishes and does not monetise is not placed on the market
  (Read by the draft - Plan on 2026-12-08, not re-opened). For acmt001: D1
  option B would trigger the manufacturer duties from the first sale.

### Competitors

Stars from the GitHub API and downloads from pypistats.org on 2026-12-09.

| Tool                                                         | Adoption                                   | Best At                                                                   | Where acmt001 Stands                                                                                     |
| ------------------------------------------------------------ | ------------------------------------------ | ------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------- |
| Prowide ISO 20022 (Java, `prowide/prowide-iso20022`)         | 240 stars; pushed 2026-11-27               | Model classes for every ISO 20022 message, `acmt` included, at full depth | Prowide covers full depth; acmt001 generates from tabular data and validates, but at skeleton depth (F3) |
| Bank and BaaS-platform proprietary APIs                      | Not measured                               | Real account opening, with the bank's own checks                          | acmt001 produces the standard message, not a bank connection; it moves no files                          |
| Fund transfer-agent platforms (for `acmt.001` to `acmt.006`) | Not measured                               | Investment-fund account messaging in production                           | acmt001 models no fund-specific content beyond a skeleton (F5)                                           |
| pain001, pacs008, camt053 (same owner)                       | 11,581, 988 and 5,302 downloads last month | Payments, interbank transfers and statements                              | Complementary; the family shares their release machinery                                                 |

**Table stakes acmt001 lacks:**

- Full-depth content for the messages it lists (P1.1).
- A rendered manual at a URL that resolves (P1.2, P0.3).

**Advantages acmt001 can own:**

- **Local and free.** A spreadsheet of account changes in, XSD-valid messages
  out, with no service and no account.
- **Stated depth.** A per-message depth table generated from the data the tests
  use (P1.1), which no model-class library publishes.

### Research Baseline

This section does not apply: no research literature bears on a schema-driven
message generator; the standards it relies on (ISO 20022 schemas,
market-practice guidelines) are listed in section 13.

## 5. Scored Audit

### Engineering Scorecard

| Category                      | Score | Primary Bottleneck                                                                                            | Key Unlock to 10                                                                                                     |
| ----------------------------- | ----- | ------------------------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------------- |
| Architecture and Features     | 5/10  | 34 templates fill 3 to 15 fields of schemas with 19 to 674 elements; business codes hard-coded                | Full-depth templates for the D4 set with codes from input, and a generated depth table (P1.1); switching next (P2.1) |
| Performance and Resources     | 5/10  | Heavy runtime set for every user; the benchmark runs in CI but asserts nothing                                | Extras for API and Parquet (P1.3); a benchmark regression gate (P1.8)                                                |
| Security and Supply Chain     | 6/10  | The packages' homepage is an unregistered domain; CII 2; no REUSE or `KEYS.asc`                               | Links off the domain (P0.3); minimal runtime set (P1.3); governance and Best Practices (P1.4)                        |
| Verification and Reliability  | 7/10  | One gold-master record for 34 types; one sample missing; nightly check red; bundled XSDs not tied to a source | Per-message fixtures (P1.1); tag 0.0.16 (P0.2); schema provenance (P1.7)                                             |
| Product, DX and Observability | 4/10  | No rendered manual for core or LSP; README claims an unreleased version and a dead website; 1 star            | The manual (P1.2); a true README (P0.5); docs lint (P1.6)                                                            |

#### Architecture and Features: 5 to 10

**Strong.** Five loaders behind one entry point (`acmt001/data/loader.py`: CSV,
JSON, JSONL, SQLite, Parquet, each with a streaming variant); one generator
(`acmt001/xml/generate_xml.py`) rendering Jinja2 templates and validating
against the bundled XSD before writing; IBAN, BIC and LEI validators with typed
errors (`acmt001/validation/`); SWIFT charset cleansing with a report
(`acmt001/compliance/`); a FastAPI app with job endpoints
(`acmt001/api/app.py`); 34 message types, each with a template, an XSD and a
JSON schema, asserted by `tests/test_message_matrix.py`.

**Blockers.**

- Templates are skeletons: 3 to 15 placeholders against 19 to 674 schema
  elements (F3).
- `acmt.001.001.08` hard-codes `OpngTp/Cd NEWA` and `OwnrshTp/Cd CORP`
  (`template.xml:10`, `template.xml:18`), so a private individual's account is
  declared corporate (F4).
- No business area or depth per message in the README (F5).

**Plan blind spots.** Plan 1 put the depth manifest inside WP-C1 without a test
that ties the README table to it; P1.1 adds one.

**The 10/10 bar.** (1) Every supported message has a template that carries every
element a published usage guideline marks mandatory or commonly used, with a
fixture per guideline (P1.1, P2.1). (2) Every code comes from the input or a
documented default, never a literal in a template (P1.1). (3) The README's
message table carries business area and depth, generated from the manifest the
tests read (P1.1). **Gate:** `Test (all)` (required).

#### Performance and Resources: 5 to 10

**Strong.** Streaming loaders for every format; `benches/bench_generate_xml.py`
runs on every CI test leg and in `make check` and reports per-row cost (2.52 µs
a row at 100 rows locally on 2026-12-09, output size flat, since each message
describes one account).

**Blockers.**

- `pip install acmt001` installs FastAPI, uvicorn with `standard`, httpx,
  pyarrow and cryptography for every user (F9).
- The benchmark asserts nothing, so a slowdown merges green (F23).
- No memory or size limit on input files is documented (Inferred; not tested).

**Plan blind spots.** Plan 1 excluded performance from scoring ("no benchmark
was run"); a benchmark exists and runs in CI.

**The 10/10 bar.** (1) The core installs only what message generation needs; API
and Parquet behind extras (P1.3). (2) A committed benchmark baseline that CI
fails on a regression beyond a stated noise band (P1.8). (3) A documented
input-size limit with a test. **Gate:** the `CI` test legs (required), and a
`bench` check (to be required).

#### Security and Supply Chain: 6 to 10

**Strong.** 0 open alerts of every kind in all three repositories on 2026-12-09;
pip-audit over every hash-pinned requirement set on pull requests and weekly
(`security.yml:40-62`); CodeQL, Bandit and Atheris fuzzing as required checks;
`defusedxml` for parsing; actions pinned by SHA; signed release assets with SLSA
provenance, CycloneDX and SPDX SBOMs, PyPI trusted publishing (`release.yml`);
DCO on every commit; `SECURITY.md` with private reporting and response targets.

**Blockers.**

- `homepage = "https://acmt001.com"` in all three `pyproject.toml` files, and
  the domain is unregistered: whoever registers it controls the packages'
  "official" site (F1).
- Five heavy runtime dependencies widen the advisory surface (F9).
- Scorecard 8.0: CII-Best-Practices 2, Signed-Releases 6, Branch-Protection 3,
  Code-Review 0 (F12).
- No `REUSE.toml`, `LICENSES/` or `KEYS.asc` in the core (F8).

**Plan blind spots.** Plan 1 proposed registering `camt-exceptions.com` inside
WP-W1; it belongs to the ISO 20022 MCP Servers plan (section 9).

**The 10/10 bar.** (1) Every URL in package metadata and READMEs resolves,
checked in CI (P0.3). (2) Zero open alerts on two consecutive weeks, with
Dependabot's jobs green (P0.1, P0.4). (3) The minimal runtime set with an
inventory giving each dependency's reason (P1.3). (4) CII passing, REUSE lint
clean, `KEYS.asc` published (P1.4). Code-Review and Branch-Protection are
ceilings (below). **Gate:** `pip-audit (vulnerable dependencies)`, `CodeQL
Python analysis`, `Security Scan` (required); link check and REUSE (to be
required).

#### Verification and Reliability: 7 to 10

**Strong.** 99.74% branch-aware coverage on CI against a 99% gate; 12 test legs
on Linux, macOS and Windows across Python 3.11 to 3.14; Atheris fuzzing of the
text entry points as a required check; a complexity ratchet
(`scripts/check_complexity.py`, 24 baselined offenders, none worse); a
version-source agreement check; a suite conformance test shared by the family;
examples run in CI; 33 of 34 samples valid against their XSDs.

**Blockers.**

- The message matrix generates all 34 types from one account-opening record
  (`tests/test_message_matrix.py:19-20`); `tests/gold_master/` holds three files
  (F3).
- `acmt.007.001.05`, the type the README's validation example uses, has no
  sample (F14).
- Suite Consistency is red nightly in acmt001 and acmt001-mcp since 2026-12-07
  (F16).
- The bundled XSDs carry no recorded digest or source version (F24).
- acmt001-lsp has 4 test modules against the core's 37 (F15).

**Plan blind spots.** Plan 1 did not run the suites; they pass. It did not look
at the nightly checks, which went red after it.

**The 10/10 bar.** (1) A fixture per message and per usage guideline, with the
sample set at 34 of 34 (P1.1). (2) Every bundled XSD matches a recorded SHA-256
of the ISO 20022 download, checked in CI, and versions are checked against the
catalogue on a schedule (P1.7). (3) Every scheduled check green on the default
branch for two weeks (P0.2). (4) LSP tests cover every field the core templates
use (P1.1). **Gate:** `Test (all)`, `Atheris (text entry points)` (required);
`schemas-provenance` (planned).

#### Product, DX and Observability: 4 to 10

**Strong.** A CLI with dry-run validation; a REST API with OpenAPI and a
developer portal; an MCP server and a language server for the input files;
runnable examples executed in CI; structured JSON logging with PII redaction
(`acmt001/logging_schema.py`); typed validation errors with `*_safe` variants.

**Blockers.**

- No rendered manual for the core or the LSP: Sphinx is configured
  (`docs/conf.py`) and the Design History File is written, but no workflow
  builds or deploys it (F7).
- The README names `acmt001.com` as the website and documentation home
  (`README.md:57`, `README.md:650`) (F1), says "Latest release: v0.0.16" (F18),
  says "Enterprise-grade", lacks "When not to use", "Security" and "Stability
  guarantees", and its Licence section says Apache-2.0 only (F6); its health
  example shows version 0.0.1 (F19); it holds 30 em dashes (F20).
- Adoption: 1 star, 0 forks, 1,164 downloads last month.

**Plan blind spots.** Plan 1 counted the website as its own category (P3, scored
1); it is now inside this one.

**The 10/10 bar.** (1) A manual deployed on release with a sitemap and
`llms.txt` (P1.2). (2) The README on the family template, its claims tied to
tests, the release banner checked against the latest tag (P0.5). (3) A docs-lint
job (markdownlint, codespell, a U+2014 rule) required (P1.6). Adoption is a
ceiling. **Gate:** `Build docs` and `docs-lint` (to be required).

### Repository Standard

| #   | Category                        | Score   | Evidence                                                                                                                                                                                                                                                                                       | Gate That Holds It                                |
| --- | ------------------------------- | ------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------- |
| C1  | Identity and README             | 3       | Badges, Contents, Install, Quick Start, Licence. Costs: dead website link (F1), unreleased version announced (F18), no "When not to use", "Security" or "Stability guarantees", Apache-only licence text, "Enterprise-grade", 30 em dashes (F6, F20)                                           | none                                              |
| C2  | Documentation                   | 3       | `docs/` root with Sphinx `conf.py`, `index.rst` and an eight-part Design History File; in-README message table. Costs: nothing built or deployed (F7), no `DEVELOPMENT.md`, no `docs/ARCHITECTURE.md`, no ADRs, no link check                                                                  | none                                              |
| C3  | Build and Install UX            | 6       | `Makefile` with `install`, `check` (every CI gate), `audit`, `pip-compile`; `Dockerfile`; hash-pinned environments. Costs: heavy default install (F9); no generated manpage or completions                                                                                                     | `Smoke Test` (required)                           |
| C4  | Releases and Pre-built Binaries | 6       | Tag-triggered release, titles `acmt001 <version>`, sigstore signatures, SLSA provenance, CycloneDX and SPDX SBOMs, trusted publishing. Costs: 0.0.16 merged and untagged (F10, F16); Signed-Releases 6                                                                                         | `Version sources agree` (required); `release.yml` |
| C5  | Packaging and Distribution      | 5       | PyPI for all three, a `Dockerfile`, acmt001-mcp in the MCP registry. Costs: no `docs/packaging.md`, no distro or conda-forge presence, no published container image                                                                                                                            | `release.yml`                                     |
| C6  | Quality Gates in CI             | 7       | Nine required checks; 3 OSes by Python 3.11 to 3.14; coverage gate 99%; Atheris; CodeQL; Bandit; complexity ratchet; examples and benchmark run. Costs: no docs build or docs lint, no API-breakage check, benchmark not asserted (F23), Suite Consistency red (F16)                           | branch protection on `main` (9 contexts)          |
| C7  | Supply Chain and Security       | 5       | 0 alerts, pip-audit over every requirement set, hash-pinned requirements, pinned actions, `SECURITY.md`. Costs: unregistered homepage domain (F1), heavy runtime set (F9), CII 2 (F12), no REUSE or `KEYS.asc`, Dependabot's pip job failing (F17)                                             | `pip-audit (vulnerable dependencies)` (required)  |
| C8  | Community and Governance        | 3       | `CONTRIBUTING.md`, `SECURITY.md`, `DCO.txt`, pre-commit. Costs: no `CODE_OF_CONDUCT.md`, `GOVERNANCE.md`, `SUPPORT.md`, `AGENTS.md`, `CITATION.cff`, `ROADMAP.md`, issue or PR templates, `CODEOWNERS`, `.editorconfig` or `.devcontainer/` (F8); a generated file committed at the root (F13) | `Signed-off-by on every commit` (required)        |
|     | **Average**                     | **4.8** |                                                                                                                                                                                                                                                                                                |                                                   |

### Score History

| Date       | Engineering | Repository | Change and Reason                                                                                                                                                                                                                                                                                                                       |
| ---------- | ----------- | ---------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 2026-12-09 | 5.4         | 4.8        | Plan 2 at `f5a683b`: first scoring on the five engineering categories. Repository standard re-scored: C7 4 to 5 (0 alerts, full audit scope); the other seven unchanged                                                                                                                                                                 |
| 2026-11-29 | 4.4         | 4.6        | Plan 1 at `f1a03aa`: twelve categories averaged 4.2. Mapped onto the five as Architecture (P1 Correctness 6, P2 Standards conformance 4) 5, Performance n/a (excluded by plan 1), Security (C7) 4, Verification (C6 7, P1 6) 6.5, Product (C1 3, C2 3, P3 Website 1, P4 Adoption 2) 2.3, mean 4.4. C1 to C8 were 3, 3, 6, 6, 5, 7, 4, 3 |

### Ceilings Code Cannot Lift

| Item                                    | Today                                       | Ceiling Now               | What Lifts It                                                                       |
| --------------------------------------- | ------------------------------------------- | ------------------------- | ----------------------------------------------------------------------------------- |
| Scorecard Code-Review                   | 0 in all three (2026-12-07)                 | 0 with one maintainer     | A second reviewer approving pull requests                                           |
| Scorecard Contributors                  | 0                                           | 0                         | Contributors from other organisations                                               |
| Scorecard Branch-Protection             | 3 in all three                              | 3 to 5                    | Required approvals, possible only with a second reviewer                            |
| Bank acceptance of generated messages   | Unknown                                     | No bank has tested a file | A design partner or a bank test environment (P2.3)                                  |
| ISO 20022 and market-practice authority | Not ours                                    | Permanent                 | None: acmt001 cites sources, it is not one                                          |
| Adoption                                | 1 star, 0 forks, 1,164 downloads last month | Set by the market         | Users; P1.2 and P0.5 make acmt001 findable and believable, nothing makes it adopted |
| C8 Community and Governance             | 3                                           | 9                         | Files lift it to 9 (P1.4); 10 needs a second maintainer                             |

## 6. Findings

Line numbers are at `f5a683b` unless marked. F1 to F15 come from plan 1
(2026-11-29, at `f1a03aa`) with their evidence refreshed; F16 to F24 are new in
this version. Plan 1's category codes are replaced by the five engineering
categories.

| ID  | Severity | Category                      | Finding                                                                                                                                                                                                                                                 | Evidence                                                                                                                                  | Provenance | Fixed By               |
| --- | -------- | ----------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------- | ---------- | ---------------------- |
| F1  | High     | Security and Supply Chain     | `https://acmt001.com` is the homepage of all three packages and the documentation link in their READMEs, but the domain is not registered; whoever registers it controls the packages' "official" site                                                  | `pyproject.toml:9` here and in acmt001-lsp and acmt001-mcp; `README.md:57`, `README.md:650`; RDAP 404 and no A or NS record on 2026-12-09 | Verified   | P0.3                   |
| F2  | High     | Security and Supply Chain     | 10 open Dependabot alerts (soupsieve, opentelemetry-api) and 30 dependency PRs on 2026-11-29                                                                                                                                                            | 0 open alerts in each repository on 2026-12-09, after #56, acmt001-lsp #39 and acmt001-mcp #134                                           | Verified   | P0.1 (Done for alerts) |
| F3  | High     | Architecture and Features     | Every template fills 3 to 15 fields of a schema that declares 19 to 674 elements, and the message matrix generates all 34 types from one account-opening record, so "34 message types" means 34 minimal valid skeletons                                 | `acmt001/templates/*/template.xml`; `tests/test_message_matrix.py:19-20`; `tests/gold_master/` holds 3 files                              | Verified   | P1.1                   |
| F4  | Medium   | Architecture and Features     | `acmt.001.001.08` always sends `OpngTp/Cd NEWA` and `OwnrshTp/Cd CORP`, so a private individual's account is declared corporate                                                                                                                         | `acmt001/templates/acmt.001.001.08/template.xml:10`, `:18`                                                                                | Read       | P1.1                   |
| F5  | Medium   | Product, DX and Observability | `acmt.001` to `acmt.003` are built on `InvestmentAccount` but the README presents the family as bank-account lifecycle for BaaS platforms, with no business area per message                                                                            | XSDs under `acmt001/templates/acmt.00[1-3]*`; `README.md:47-56`                                                                           | Inferred   | P0.5                   |
| F6  | Medium   | Product, DX and Observability | The README is off the family template: no "When not to use", "Security" or "Stability guarantees"; "Enterprise-grade" at line 14; the Licence section says Apache-2.0 only while the badge and PyPI say `Apache-2.0 OR MIT`                             | `README.md:14`, `README.md:653-656`; heading list at `f5a683b`                                                                            | Verified   | P0.5                   |
| F7  | Medium   | Product, DX and Observability | No rendered documentation for the core or the LSP: `docs/` holds a Sphinx `conf.py`, `index.rst` and the Design History File but no workflow builds them; no `DEVELOPMENT.md` or `ARCHITECTURE.md`                                                      | `.github/workflows/` (ten files, none builds docs); `gh api repos/sebastienrousseau/acmt001/pages` 404                                    | Verified   | P1.2                   |
| F8  | Medium   | Security and Supply Chain     | acmt001 and acmt001-lsp lack `CODE_OF_CONDUCT.md`, `GOVERNANCE.md`, `SUPPORT.md`, `AGENTS.md`, `CITATION.cff`, `ROADMAP.md`, issue and PR templates, `.editorconfig`, `.devcontainer/`, `KEYS.asc` and REUSE metadata; acmt001-mcp now has most of them | file listings on 2026-12-09                                                                                                               | Verified   | P1.4                   |
| F9  | Medium   | Performance and Resources     | The core installs FastAPI, uvicorn (`standard`), httpx, pyarrow and cryptography for every user, though only the REST API and the Parquet loader need them                                                                                              | `pyproject.toml:32-37`                                                                                                                    | Read       | P1.3                   |
| F10 | Medium   | Verification and Reliability  | `main` is 24, 18 and 16 commits ahead of v0.0.15 in the three repositories (3 to 7 on 2026-11-29)                                                                                                                                                       | `gh api .../compare/v0.0.15...main`, 2026-12-09                                                                                           | Verified   | P0.2                   |
| F11 | Low      | Security and Supply Chain     | The weekly pip-audit audited the runtime set only                                                                                                                                                                                                       | Fixed: `security.yml:58-62` loops over every `requirements/*.txt`                                                                         | Verified   | P0.1 (Done)            |
| F12 | Low      | Security and Supply Chain     | Scorecard CII-Best-Practices 2 in all three; Signed-Releases 6 (core), 4 (lsp), 8 (mcp). Plan 1's "no PEP 740 attestation" was a wrong premise: `release.yml:7` publishes them                                                                          | Scorecard runs of 2026-12-07; `release.yml:1-10`                                                                                          | Verified   | P1.4                   |
| F13 | Low      | Community and Governance      | A generated file, `output_acmt001.xml`, is committed at the repository root                                                                                                                                                                             | `git ls-files output_acmt001.xml` at `f5a683b`                                                                                            | Verified   | P1.4                   |
| F14 | Low      | Verification and Reliability  | `acmt.007.001.05`, the type the README's validation example uses, has no sample XML, so the sample set covers 33 of 34                                                                                                                                  | `ls acmt001/templates/acmt.007.001.05` lists the XSD and `template.xml` only                                                              | Verified   | P1.1                   |
| F15 | Low      | Verification and Reliability  | acmt001-lsp has 4 test modules against the core's 37                                                                                                                                                                                                    | `git/trees/main?recursive=1` for acmt001-lsp (`conftest.py` excluded); `ls tests/test_*.py` here, 2026-12-09                              | Verified   | P1.1                   |
| F16 | High     | Verification and Reliability  | The nightly Suite Consistency check fails in acmt001 and acmt001-mcp since 2026-12-07: "tree is 0.0.16 but PyPI has 0.0.15. Either the release was never tagged, or the tree is behind"                                                                 | runs 48247297237 (acmt001) and 48247449265 (acmt001-mcp), 2026-12-09                                                                      | Verified   | P0.2                   |
| F17 | Medium   | Security and Supply Chain     | Dependabot's pip update job fails: `soupsieve >= 4.0.0` (docs group) needs Python 3.11.5 while the package allows 3.11, so Poetry's solver rejects every update                                                                                         | run 47765427229, 2026-12-07: "soupsieve (4.0.1) requires Python >=3.11.5 ... version solving failed"; `pyproject.toml:28`, `:61`          | Verified   | P0.4                   |
| F18 | Medium   | Product, DX and Observability | The README says "Latest release: v0.0.16" and links a tag that does not exist; `SECURITY.md` lists 0.0.16 as the latest released version                                                                                                                | `README.md:17`, `README.md:666`; `SECURITY.md:10`; tag lookup 404                                                                         | Verified   | P0.2                   |
| F19 | Low      | Product, DX and Observability | The README's health example prints `"version":"0.0.1"`; the API returns `__version__`                                                                                                                                                                   | `README.md:405`; `acmt001/api/app.py:174`                                                                                                 | Read       | P0.5                   |
| F20 | Low      | Product, DX and Observability | 30 em dashes in `README.md`, 5 in `CHANGELOG.md`, 3 in `SECURITY.md`, 1 in `CONTRIBUTING.md`, and no docs-lint job to stop more                                                                                                                         | `grep -c` of U+2014, 2026-12-09; `.github/workflows/`                                                                                     | Verified   | P1.6                   |
| F21 | Low      | Architecture and Features     | acmt001-lsp's `main` declares 0.0.15 with a populated `[Unreleased]` section while acmt001 and acmt001-mcp declare 0.0.16, against the lockstep rule (D6)                                                                                               | acmt001-lsp `pyproject.toml:3` and `CHANGELOG.md`, 2026-12-09                                                                             | Verified   | P0.2                   |
| F22 | Low      | Security and Supply Chain     | 15 Dependabot PRs open after the fold: 3 here (#53, #57, #58), 3 in acmt001-lsp (#33, #40 pygls 3.0.0, #41), 9 in acmt001-mcp (#137 to #145)                                                                                                            | `gh pr list`, 2026-12-09                                                                                                                  | Verified   | P0.1                   |
| F23 | Low      | Performance and Resources     | `benches/bench_generate_xml.py --quick` runs on every test leg but asserts nothing, so a slowdown merges green                                                                                                                                          | `ci.yml:47`; `Makefile` `bench` target                                                                                                    | Read       | P1.8                   |
| F24 | Low      | Verification and Reliability  | The 34 bundled XSDs carry no recorded digest or source URL, and their versions were never compared with the ISO 20022 catalogue                                                                                                                         | `acmt001/templates/*/*.xsd`; no manifest in the tree                                                                                      | Verified   | P1.7                   |

## 7. The Plan

Every item is marked Kept, Modified, Added or Cut against plan 1. Plan 1's work
packages keep their WP IDs in brackets. Each phase is shippable on its own. Work
lands on one `feat/vX.X.X` branch per release (patch bump +0.0.1) through one
pull request per repository, released in lockstep (D6); commits are
conventional, DCO signed off and carry an `Assisted-by:` trailer; a bug fix
starts with a test seen to fail. Effort: S up to 3 days, M 1 to 2 weeks, L 3 to
4 weeks (Inferred). Owner: Sebastien Rousseau for every item.

Every item keeps the family's invariants: generated XML validates against the
bundled XSD before it is written; output is part of the stability contract (a
change to generated XML is breaking even when no signature moves); coverage at
or above 99%; cyclomatic at most 10, cognitive at most 15, 60 lines per function
and 500 per file, with a baseline that only shrinks; hash-pinned requirements;
README, CHANGELOG and examples updated in the same pull request.

### P0: Critical Fixes and Live Obligations (0.0.16)

| Item                                                      | Mark                                                         | State   | Change                                                                                                                                                                                                                          | Done When                                                                                                                                                                                                                                             |
| --------------------------------------------------------- | ------------------------------------------------------------ | ------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| P0.1 Close the alerts and fold the dependency PRs (WP-S1) | Modified: the release is split out as P0.2                   | Partial | Fold each repository's Dependabot PRs into `feat/v0.0.16`; constrain advised packages so no affected version resolves; audit every requirement set                                                                              | `gh api ".../dependabot/alerts?state=open" --jq length` returns 0 and `gh pr list --author app/dependabot` is empty in all three. **Partial 2026-12-06:** alerts 0 (#56, acmt001-lsp #39, acmt001-mcp #134); audit scope fixed; 15 PRs reopened (F22) |
| P0.2 Release 0.0.16 across the family (WP-S1, part)       | Modified: split from WP-S1                                   | Next    | Bump acmt001-lsp to 0.0.16; tag and release core, lsp, mcp in that order with notes in the standard format                                                                                                                      | `gh release view v0.0.16` shows `<repo> 0.0.16` in all three, and the next Suite Consistency run is green in all three                                                                                                                                |
| P0.3 Take every link off the unregistered domain (WP-W1)  | Kept                                                         | Open    | Set `homepage` to the repository URL now (any D2 option); `documentation` to the manual once P1.2 deploys; replace the README links; a link check over package metadata and READMEs                                             | `curl -s https://pypi.org/pypi/<pkg>/json` lists no project URL that fails `curl -fsI`, for all three packages                                                                                                                                        |
| P0.4 Let Dependabot's solver resolve again                | Added                                                        | Open    | Apply D10: raise the suite floor to `>=3.11.5` (or the marker of option B) in all three                                                                                                                                         | `poetry lock --check` passes; the next Dependabot pip job is green                                                                                                                                                                                    |
| P0.5 READMEs on the family template and true (WP-H1)      | Kept                                                         | Open    | Restructure the three READMEs to the README template; add "When not to use", "Security" and "Stability guarantees"; the dual-licence grant; business area per message (D3); drop "Enterprise-grade"; correct the health example | `grep -ciE '^## (when not to use\|security\|stability)' README.md` returns 3 in each repository                                                                                                                                                       |
| P0.6 Put this plan in the repository (WP-D1)              | Modified: moved from M3 to P0; no longer waits on the manual | Partial | Commit the plan as `docs/IMPLEMENTATION-PLAN.md` in acmt001; link it from the satellites' READMEs                                                                                                                               | The file is on `main` and both satellite READMEs link it. **Partial 2026-12-09:** this pull request adds the file                                                                                                                                     |

### P1: Core Architecture and Performance (0.0.17 to 0.0.18)

| Item                                                                  | Mark                                       | State | Change                                                                                                                                                                                                                                                                        | Done When                                                                                                                                                        |
| --------------------------------------------------------------------- | ------------------------------------------ | ----- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| P1.1 Full-depth templates for four messages, codes from input (WP-C1) | Kept                                       | Open  | For the D4 set, template every element a published usage guideline marks mandatory or commonly used; codes from input with documented defaults; a gold-master record and a sample per message; LSP tests for the new fields; a depth manifest that generates the README table | `test_acmt001_ownership_from_input` passes; `xsdcheck.py` reports 34 valid, 0 missing; the manifest marks four messages "full"                                   |
| P1.2 Build and publish the manual (WP-W2)                             | Kept                                       | Open  | A `docs.yml` workflow that builds `docs/` with `-W` and deploys to GitHub Pages on release; `DEVELOPMENT.md`; `docs/ARCHITECTURE.md` drawn from the Design History File; sitemap and `llms.txt`                                                                               | `curl -o /dev/null -w '%{http_code}' https://sebastienrousseau.github.io/acmt001/` returns 200                                                                   |
| P1.3 Minimal runtime dependencies (WP-S2)                             | Kept                                       | Open  | Move FastAPI, uvicorn and httpx to `[api]` and pyarrow to `[parquet]`; lazy imports with an error naming the extra; one release of `DeprecationWarning`; a committed dependency baseline                                                                                      | In a clean environment `import acmt001` loads neither `fastapi` nor `pyarrow`; `pip install acmt001` resolves at least four fewer top-level packages than 0.0.15 |
| P1.4 Governance files, provenance and Best Practices (WP-H2)          | Kept                                       | Open  | Add the standard files to acmt001 and acmt001-lsp (acmt001-mcp's set as the model); `REUSE.toml` and `LICENSES/`; `KEYS.asc`; confirm the PEP 740 and SLSA attestations on 0.0.16; the CII questionnaire; delete `output_acmt001.xml` and ignore `output_*.xml`               | `scripts/check_suite_consistency.py` file checks pass; Scorecard Signed-Releases at least 8 and CII at least 5 in all three                                      |
| P1.5 Lockstep release checklist                                       | Added                                      | Open  | A `RELEASING.md` (acmt001-mcp has one) naming the tag order and a post-merge step that tags within a day, so a merged release cannot sit untagged                                                                                                                             | `RELEASING.md` exists in all three and the Suite Consistency job links it in its failure message                                                                 |
| P1.6 Docs lint                                                        | Added                                      | Open  | A `docs-lint` job: markdownlint, codespell and a rule that fails on U+2014 in Markdown; replace the 39 em dashes                                                                                                                                                              | `grep -c` of U+2014 in `README.md`, `SECURITY.md`, `CONTRIBUTING.md` is 0 and `docs-lint` is required                                                            |
| P1.7 Schema provenance                                                | Added: was a 10/10 bar condition in plan 1 | Open  | A manifest of each bundled XSD's SHA-256, source URL and catalogue version; a CI job that checks the digests; a scheduled job that compares versions with the ISO 20022 catalogue                                                                                             | `schemas-provenance` passes on 34 of 34 and fails when one XSD byte changes                                                                                      |
| P1.8 Benchmark regression gate                                        | Added                                      | Open  | Commit a benchmark baseline; CI fails when per-row cost rises beyond a stated noise band                                                                                                                                                                                      | A pull request that adds a 2x slowdown fails the `bench` check                                                                                                   |

### P2: Differentiators Backed by Research (0.0.19 and later)

| Item                                  | Mark                       | State   | Change                                                                                                                                                                  | Done When                                                     |
| ------------------------------------- | -------------------------- | ------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- |
| P2.1 Full-depth switching messages    | Added: D4 option B after A | Open    | Template `acmt.027` to `acmt.037` (switching) at full depth, with fixtures, after P1.1's pattern                                                                        | The depth manifest marks the eleven switching messages "full" |
| P2.2 Output stability check           | Added                      | Open    | A golden-output test per message against the last release's output, and an API surface check, so a change to generated XML fails unless the CHANGELOG marks it breaking | Changing one template element fails the check                 |
| P2.3 Validation with a design partner | Added                      | Blocked | One real account-opening flow from a design partner or a bank test environment, run through acmt001 and accepted                                                        | A dated acceptance record in `docs/`; blocked on D1           |

### Item Detail

#### P0.1. Close the Alerts and Fold the Dependency PRs (WP-S1)

- **Problem:** F2 and F11 are fixed; F22: 15 Dependabot PRs open across the
  family (#53, #57, #58 here; #33, #40, #41 in acmt001-lsp; #137 to #145 in
  acmt001-mcp), among them pygls 3.0.0, a major version.
- **Change:** fold the PRs into each repository's `feat/v0.0.16` with the `make
  pip-compile` commands so only the named package moves; hold pygls at 2.x
  unless the LSP tests pass on 3.0.0, and record the decision in the CHANGELOG.
- **Files:** `pyproject.toml`, `poetry.lock`, `requirements/*.in`,
  `requirements/*.txt`, `.github/workflows/*.yml`, `CHANGELOG.md` in all three.
- **Interface:** none.

```text
gh pr list --author app/dependabot --state open   # empty in all three
```

- **Test first:** the existing test and audit jobs on each fold; for pygls
  3.0.0, the LSP suite on the bumped lock before deciding.
- **Done when:** 0 open alerts and 0 open Dependabot PRs in all three.
- **Gate:** `pip-audit (vulnerable dependencies)` (required, and weekly).
- **Breaking:** none.
- **Rollback:** revert the fold commit.
- **Effort:** S · **Depends on:** P0.4 (the solver) · **Owner:** Sebastien
  Rousseau

#### P0.2. Release 0.0.16 Across the Family (WP-S1, Part)

- **Problem:** F10, F16, F18, F21. 0.0.16 merged on 2026-12-06 in acmt001 and
  acmt001-mcp and was never tagged; acmt001-lsp's `main` still declares 0.0.15;
  the README and `SECURITY.md` announce a release that does not exist; the
  nightly check is red.
- **Change:** bump acmt001-lsp to 0.0.16 and date its CHANGELOG; tag `v0.0.16`
  (signed, annotated `<repo> v0.0.16`) in core, lsp, mcp order; release titles
  `<repo> 0.0.16` with Highlights, What's Changed and Checksums; audit the live
  release afterwards.
- **Files:** acmt001-lsp `pyproject.toml`, `acmt001_lsp/__init__.py`,
  `CHANGELOG.md`; tags in all three.
- **Interface:** PyPI 0.0.16 for all three.

```text
git tag -s v0.0.16 -m "acmt001 v0.0.16" && git push origin v0.0.16
gh release view v0.0.16 --json name,body
```

- **Test first:** the failing Suite Consistency run 48247297237 is the red
  check; it must turn green after the tag.
- **Done when:** `gh release view v0.0.16 --json name` returns `<repo> 0.0.16`
  in all three and the next scheduled Suite Consistency run succeeds in all
  three.
- **Gate:** `Suite Consistency` (scheduled), `Version sources agree` (required).
- **Breaking:** none.
- **Rollback:** yank 0.0.16 on PyPI if an install breaks; tags stay.
- **Effort:** S · **Depends on:** P0.3, P0.4 (folded into the same release) ·
  **Owner:** Sebastien Rousseau

#### P0.3. Take Every Link off the Unregistered Domain (WP-W1)

- **Problem:** F1. `pyproject.toml:9` (the same line in the satellites) and
  `README.md:57`, `README.md:650` point at `https://acmt001.com`, which does not
  resolve and is unregistered (RDAP 404 on 2026-12-09).
- **Change:** set `homepage` to `https://github.com/sebastienrousseau/acmt001`
  (and the satellites' repository URLs) now; set `documentation` to the manual
  once P1.2 deploys; replace the README links; register `acmt001.com`
  defensively under D2 option B; add a link-check step over package metadata and
  READMEs.
- **Files:** `pyproject.toml` and `README.md` in all three;
  `.github/workflows/ci.yml` (link check).
- **Interface:** PyPI project URLs change on the 0.0.16 upload.

```toml
homepage = "https://github.com/sebastienrousseau/acmt001"
```

- **Test first:** a link-check step that fails on today's `pyproject.toml`
  because `acmt001.com` does not resolve.
- **Done when:** `curl -s https://pypi.org/pypi/acmt001/json | jq -r
  '.info.project_urls[]'` lists no URL that fails `curl -fsI`, for all three
  packages.
- **Gate:** `Link check` (to be required).
- **Breaking:** none.
- **Rollback:** revert; the old URLs return on the next upload.
- **Effort:** S · **Depends on:** none for the links; D2 for registration ·
  **Owner:** Sebastien Rousseau

#### P0.4. Let Dependabot's Solver Resolve Again

- **Problem:** F17. `soupsieve = ">=4.0.0"` (`pyproject.toml:71`) needs Python
  3.11.5 while `python = ">=3.11,<4.0"` (`pyproject.toml:28`); Poetry rejects
  the docs group and Dependabot's pip job fails (run 47765427229).
- **Change:** under D10 option A, `python = ">=3.11.5,<4.0"` in all three, with
  the classifiers Poetry derives and the suite conformance test's floor check
  updated in its canonical copy.
- **Files:** `pyproject.toml`, `poetry.lock`, `tests/test_suite_conformance.py`
  (canonical copy), `CHANGELOG.md` in all three.
- **Interface:** the minimum Python becomes 3.11.5.

```toml
python = ">=3.11.5,<4.0"
```

- **Test first:** `poetry lock --check` with the docs group fails today with the
  solver message; passes after.
- **Done when:** the lock resolves and the next Dependabot pip job is green.
- **Gate:** `Version sources agree`, `Test (all)` (required); Dependabot
  Updates.
- **Breaking:** for users on Python 3.11.0 to 3.11.4 (CHANGELOG "Removed", `!`
  marker).
- **Rollback:** revert the floor and drop the `soupsieve` floor to a marker
  (option B).
- **Effort:** S · **Depends on:** D10 · **Owner:** Sebastien Rousseau

#### P0.5. READMEs on the Family Template and True (WP-H1)

- **Problem:** F5, F6, F19, and F18 until P0.2 ships. Missing honesty, security
  and stability sections; "Enterprise-grade"; Apache-only licence text; no
  business area or depth per message; a stale health example.
- **Change:** restructure the three READMEs to the README template (camt053's is
  the nearest model); add "When not to use" (no bank connection, skeleton depth
  for most messages, not a fund platform), "Security", "Stability guarantees"
  (output is part of the contract); the dual-licence grant; "Business area" and
  "Depth" columns per D3; derive the release banner from the latest tag.
- **Files:** `README.md` in all three.
- **Interface:** none.

```text
## When not to use acmt001
## Security
## Stability guarantees
```

- **Test first:** a README section check in the suite conformance test that
  fails on today's files for the three missing headings.
- **Done when:** the check passes in all three and `grep -c 'Enterprise-grade'
  README.md` returns 0.
- **Gate:** `Test (all)` through the conformance test (required).
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S · **Depends on:** D3 · **Owner:** Sebastien Rousseau

#### P0.6. Put This Plan in the Repository (WP-D1)

- **Problem:** the plan lived only as an artifact; the template makes the
  repository copy the source.
- **Change:** add `docs/IMPLEMENTATION-PLAN.md` (this pull request); link it
  from the READMEs of acmt001-lsp and acmt001-mcp; keep the artifact and the
  file in step at every update.
- **Files:** `docs/IMPLEMENTATION-PLAN.md`; `README.md` in the satellites.
- **Interface:** none.

```text
docs/IMPLEMENTATION-PLAN.md
```

- **Test first:** not applicable (a document); P1.6's docs lint will cover it.
- **Done when:** the file is on `main` and both satellite READMEs link it.
- **Gate:** `docs-lint` once P1.6 ships.
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P1.1. Full-Depth Templates for Four Messages, Codes From Input (WP-C1)

- **Problem:** F3, F4, F14, F15. Skeleton templates (3 to 15 fields), hard-coded
  `NEWA` and `CORP`, one gold-master record for 34 types, no `acmt.007` sample,
  thin LSP tests.
- **Change:** for the D4 set (`acmt.007`, `acmt.019`, `acmt.023`, `acmt.024`),
  template every element a published usage guideline marks mandatory or commonly
  used; take codes from input with documented defaults; one gold-master record
  and one sample per message; LSP tests for the new fields; a per-message depth
  manifest that generates the README table.
- **Files:** `acmt001/templates/acmt.007.001.05/`, `acmt.019.001.04/`,
  `acmt.023.001.04/`, `acmt.024.001.04/`, `acmt.001.001.08/template.xml`,
  `acmt001/schemas/*.schema.json`, `tests/gold_master/`,
  `tests/test_message_matrix.py`, acmt001-lsp `tests/`.
- **Interface:** new optional input columns per message (listed in the JSON
  schemas); `ownership_type` and `opening_type` for `acmt.001`.

```python
generate_xml_string(rows, "acmt.001.001.08", template, xsd)
# rows may carry ownership_type="SIGL"; the default stays "CORP" for one release, with a warning
```

- **Test first:** `test_acmt001_ownership_from_input` asserts a row with
  `ownership_type="SIGL"` produces `<OwnrshTp><Cd>SIGL</Cd>`; fails today.
  Per-message tests assert each new mandatory field appears and validates.
- **Done when:** the tests pass, `xsdcheck.py` reports 34 valid and 0 missing,
  and the manifest marks the four messages "full".
- **Gate:** `Test (all)` (required in core and lsp).
- **Breaking:** output, for `acmt.001` callers relying on the hard-coded codes
  after the warning release; CHANGELOG "Changed".
- **Rollback:** revert; templates are data files.
- **Effort:** L · **Depends on:** D3, D4 · **Owner:** Sebastien Rousseau

#### P1.2. Build and Publish the Manual (WP-W2)

- **Problem:** F7. Sphinx and the Design History File exist but nothing builds
  or deploys them for the core or the LSP.
- **Change:** a `docs.yml` workflow that builds `docs/` with warnings as errors
  on pull requests and deploys to GitHub Pages on release (custom domain only
  under D2 option A); `DEVELOPMENT.md`; `docs/ARCHITECTURE.md` from
  `docs/dhf/software-architecture-document.rst`; sitemap and `llms.txt`.
- **Files:** `.github/workflows/docs.yml`, `docs/`, `DEVELOPMENT.md`.
- **Interface:** new URL `https://sebastienrousseau.github.io/acmt001/`.

```text
make docs   # sphinx-build -W -b html docs/ docs/_build/html
```

- **Test first:** the docs job, added first without deploy, fails today on any
  Sphinx warning or passes; the 404 on the Pages URL is the red state.
- **Done when:** the Pages URL returns 200 and `pyproject.toml` `documentation`
  points at it.
- **Gate:** `Build docs` (to be required).
- **Breaking:** none.
- **Rollback:** disable the Pages deployment.
- **Effort:** M · **Depends on:** P0.3 · **Owner:** Sebastien Rousseau

#### P1.3. Minimal Runtime Dependencies (WP-S2)

- **Problem:** F9. Five heavy runtime dependencies install for every user.
- **Change:** move FastAPI, uvicorn and httpx to `[api]` and pyarrow to
  `[parquet]`; import them lazily with an error that names the extra; one
  release (0.0.17) of `DeprecationWarning` when the API or Parquet loader runs
  without the extra; a committed dependency baseline that CI holds.
- **Files:** `pyproject.toml`, `requirements/runtime.in`, `acmt001/api/`,
  `acmt001/parquet/`, `acmt001/cli/`, `DEPRECATIONS.md`.
- **Interface:** `pip install acmt001[api]`, `pip install acmt001[parquet]`.

```text
pip install "acmt001[api,parquet]"
```

- **Test first:** a test in a clean environment with only the core installed
  asserts `import acmt001` pulls neither `fastapi` nor `pyarrow`; fails today.
- **Done when:** the test passes and `pip install acmt001` resolves at least
  four fewer top-level packages than 0.0.15.
- **Gate:** `Test (all)` plus a dependency-baseline job.
- **Breaking:** yes: REST API and Parquet users need the extra; recorded in
  `DEPRECATIONS.md` one release ahead.
- **Rollback:** move the dependencies back to the main group.
- **Effort:** M · **Depends on:** D5 · **Owner:** Sebastien Rousseau

#### P1.4. Governance Files, Provenance and Best Practices (WP-H2)

- **Problem:** F8, F12, F13. Missing governance files in acmt001 and
  acmt001-lsp; CII 2; Signed-Releases 6 and 4; a committed output file.
- **Change:** add the standard files with acmt001-mcp's set (#134) as the model;
  `REUSE.toml` and `LICENSES/`; `KEYS.asc` with a verification guide; check the
  PEP 740 and SLSA attestations on the 0.0.16 release assets; complete the CII
  questionnaire; delete `output_acmt001.xml` and add `output_*.xml` to
  `.gitignore`.
- **Files:** root files in acmt001 and acmt001-lsp;
  `.github/workflows/release.yml`, `provenance.yml`; `.gitignore`.
- **Interface:** none.

```text
CODE_OF_CONDUCT.md GOVERNANCE.md SUPPORT.md AGENTS.md CITATION.cff ROADMAP.md REUSE.toml LICENSES/ KEYS.asc
```

- **Test first:** the file-presence checks in
  `scripts/check_suite_consistency.py`, extended to these files, fail today.
- **Done when:** the checks pass; Scorecard Signed-Releases at least 8 and CII
  at least 5 in all three.
- **Gate:** `Suite Consistency`, plus a REUSE job (to be required).
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** M · **Depends on:** P0.2 (attestations on a real release) ·
  **Owner:** Sebastien Rousseau

#### P1.5. Lockstep Release Checklist

- **Problem:** F16. A merged release sat untagged for three days and nothing but
  a nightly check noticed.
- **Change:** a `RELEASING.md` in acmt001 and acmt001-lsp (acmt001-mcp has one)
  naming the order (core, lsp, mcp), the tag and title formats and the
  post-publish audit; the Suite Consistency failure message links it.
- **Files:** `RELEASING.md`, `scripts/check_suite_consistency.py`.
- **Interface:** none.

```text
RELEASING.md: "Order", "Tag", "Release title", "Post-publish audit"
```

- **Test first:** a conformance check that fails when `RELEASING.md` is absent;
  fails today in acmt001 and acmt001-lsp.
- **Done when:** the check passes in all three.
- **Gate:** `Test (all)` through the conformance test (required).
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P1.6. Docs Lint

- **Problem:** F20. 39 em dashes across four Markdown files and no job that
  lints prose, links or spelling.
- **Change:** a `docs-lint` job running markdownlint, codespell and a U+2014
  rule over `*.md` and `docs/`; replace the existing em dashes; add the job to
  the required checks.
- **Files:** `.github/workflows/ci.yml`, `.markdownlint.yaml`, `.codespellrc`,
  `README.md`, `CHANGELOG.md` (from 0.0.17 on), `SECURITY.md`,
  `CONTRIBUTING.md`.
- **Interface:** none.

```text
! grep -rn $'\u2014' --include='*.md' .
```

- **Test first:** the job fails on today's tree (30 em dashes in `README.md`).
- **Done when:** the job passes and is a required check.
- **Gate:** `docs-lint` (to be required).
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** S · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P1.7. Schema Provenance

- **Problem:** F24. Nothing ties a bundled XSD to its ISO 20022 download or says
  whether a newer version exists.
- **Change:** `acmt001/schemas/MANIFEST.json` with each XSD's SHA-256, source
  URL and catalogue version; a CI job that recomputes the digests; a scheduled
  job that compares versions with the catalogue and opens an issue on a newer
  one.
- **Files:** `acmt001/schemas/MANIFEST.json`, `scripts/check_schemas.py`,
  `.github/workflows/ci.yml`, `.github/workflows/schemas.yml`.
- **Interface:** none.

```json
{"acmt.007.001.05": {"sha256": "...", "source": "https://www.iso20022.org/...", "catalogue_version": "..."}}
```

- **Test first:** a test that flips one byte of a copied XSD and expects the
  check to fail; fails today (no check).
- **Done when:** `schemas-provenance` passes on 34 of 34.
- **Gate:** `schemas-provenance` (to be required).
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** M · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P1.8. Benchmark Regression Gate

- **Problem:** F23. The benchmark runs on every leg and asserts nothing.
- **Change:** commit a per-row cost baseline from
  `benches/bench_generate_xml.py`; CI compares against it and fails beyond a
  stated noise band measured on ten runs.
- **Files:** `benches/bench_generate_xml.py`, `benches/baseline.json`,
  `.github/workflows/ci.yml`.
- **Interface:** `--check benches/baseline.json`.

```text
python benches/bench_generate_xml.py --quick --check benches/baseline.json
```

- **Test first:** a pull request that adds a deliberate sleep to the render path
  fails the check; passes today.
- **Done when:** the check is required and the reintroduction pull request is
  blocked.
- **Gate:** `bench` (to be required).
- **Breaking:** none.
- **Rollback:** drop `--check`.
- **Effort:** S · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P2.1. Full-Depth Switching Messages

- **Problem:** F3 for `acmt.027` to `acmt.037`, the account-switching flow.
- **Change:** repeat P1.1's pattern for the eleven switching messages, with
  fixtures per message.
- **Files:** `acmt001/templates/acmt.027.001.06/` to `acmt.037.001.02/`,
  `acmt001/schemas/`, `tests/gold_master/`.
- **Interface:** new optional input columns per message.

```text
acmt001 --xml-message-type acmt.027.001.06 --data-file switch.csv
```

- **Test first:** per-message tests for each mandatory element; fail today.
- **Done when:** the manifest marks the eleven messages "full".
- **Gate:** `Test (all)` (required).
- **Breaking:** output, for callers of the switching messages; CHANGELOG
  "Changed".
- **Rollback:** revert.
- **Effort:** L · **Depends on:** P1.1 · **Owner:** Sebastien Rousseau

#### P2.2. Output Stability Check

- **Problem:** the README's stability rule (P0.5) says generated XML is part of
  the contract, but no test holds it.
- **Change:** golden outputs per message from the last release, compared on
  every pull request; a public API surface snapshot.
- **Files:** `tests/golden/`, `tests/test_output_stability.py`,
  `tests/test_api_surface.py`.
- **Interface:** none.

```text
pytest tests/test_output_stability.py
```

- **Test first:** changing one template element fails the check.
- **Done when:** both tests are in `Test (all)`.
- **Gate:** `Test (all)` (required).
- **Breaking:** none.
- **Rollback:** revert.
- **Effort:** M · **Depends on:** P1.1 · **Owner:** Sebastien Rousseau

#### P2.3. Validation With a Design Partner

- **Problem:** no bank or platform has accepted a generated file (ceiling,
  section 5).
- **Change:** run one real account-opening flow from a design partner or a bank
  test environment through acmt001 and record the result, whatever it is.
- **Files:** `docs/validation/` (new).
- **Interface:** none.

```text
docs/validation/YYYY-MM-DD-<partner>.md
```

- **Test first:** not applicable (an outside acceptance).
- **Done when:** a dated acceptance or rejection record exists and its fixes are
  planned.
- **Gate:** none possible.
- **Breaking:** none.
- **Rollback:** not applicable.
- **Effort:** M · **Depends on:** D1 · **Owner:** Sebastien Rousseau

### Release Map

| Release  | Phase | Items                                                                         | Breaking                                      | Categories Lifted                                                                      | Target             |
| -------- | ----- | ----------------------------------------------------------------------------- | --------------------------------------------- | -------------------------------------------------------------------------------------- | ------------------ |
| 0.0.16   | P0    | P0.1, P0.3, P0.4, P0.5 folded into the merged 0.0.16, then P0.2 tags it; P0.6 | Yes if D10 A: Python 3.11.5 minimum           | Security and Supply Chain, Verification and Reliability, Product, DX and Observability | Next (2026-12)     |
| 0.0.17   | P1    | P1.1, P1.2, P1.5, P1.6; P1.3's deprecation warnings                           | Yes: `acmt.001` code defaults after a warning | Architecture and Features, Product, DX and Observability                               | 2027-01 (Inferred) |
| 0.0.18   | P1    | P1.3, P1.4, P1.7, P1.8                                                        | Yes: extras for API and Parquet               | Performance and Resources, Security and Supply Chain                                   | 2027-02 (Inferred) |
| 0.0.19   | P2    | P2.1, P2.2                                                                    | Yes: switching output                         | Architecture and Features, Verification and Reliability                                | 2027-03 (Inferred) |
| After D1 | P2    | P2.3                                                                          | No                                            | Verification and Reliability                                                           | After D1           |

Plan 1's map (M1 0.0.16, M2 0.0.17, M3 0.0.18) is Modified: WP-D1 moved to P0;
P1.5 to P1.8 and P2 are new. Every release also clears the hygiene gate (alerts,
pip-audit) first, ships a CHANGELOG section and standard notes, and passes the
nine required checks in each repository. Dependencies: P0.4 before P0.1 and
P0.2; P0.3 before P1.2; P1.1 before P2.1 and P2.2; P0.2 before P1.4's
attestation check.

**This week:** (1) P0.3, the homepage links off `acmt001.com` in all three; (2)
P0.4 after the owner answers D10; (3) the maintainer tags 0.0.16 across the
family (P0.2).

## 8. Risks and Trade-offs

| Risk or Trade-off                                                                                             | Likelihood | Impact | Mitigation                                                            | Trigger to Act                                 |
| ------------------------------------------------------------------------------------------------------------- | ---------- | ------ | --------------------------------------------------------------------- | ---------------------------------------------- |
| Someone registers `acmt001.com` and serves a lookalike or malicious page from the packages' official homepage | Medium     | High   | P0.3 in the 0.0.16 release; register the name defensively (D2)        | Any DNS record appears for the domain          |
| A red nightly becomes normal and hides a real failure                                                         | Medium     | Medium | Tag 0.0.16 (P0.2); `RELEASING.md` (P1.5)                              | Any scheduled check red for more than two days |
| Raising the floor to 3.11.5 breaks users on early 3.11 patches                                                | Low        | Low    | `!` in the CHANGELOG; D10 option B as the fallback                    | An issue from a 3.11.0 to 3.11.4 user          |
| Template depth takes longer than estimated                                                                    | High       | Medium | Limit P1.1 to the four D4 messages; mark the rest "skeleton" honestly | P1.1 exceeds three weeks                       |
| The positioning change (D3) reads as a downgrade                                                              | Low        | Low    | State what works, per message, with tests behind it                   | Feedback after 0.0.16                          |
| Lockstep cost: three releases for one core fix                                                                | Low        | Low    | Batch fixes per release                                               | A release takes more than half a day           |
| The extras split (D5) breaks REST users silently                                                              | Medium     | Medium | A deprecation-warning release first; the error names the extra        | Issues after 0.0.18                            |
| pygls 3.0.0 changes the language server's API                                                                 | Medium     | Medium | Hold at 2.x until the LSP suite passes on 3.0.0 (P0.1)                | Dependabot #40 cannot fold green               |
| One maintainer caps review-based scores and bus factor                                                        | High       | Medium | Recorded as ceilings; required checks stand in for review             | A second maintainer offers                     |

## 9. Not to Build

- **Cut** new `acmt` message types beyond the 34: none until the existing ones
  carry real content (F3); carried from plan 1.
- **Cut** a bank connection, EBICS or file transport: the README's "When not to
  use" will say so (P0.5); carried from plan 1.
- **Cut** registering `camt-exceptions.com` inside this plan (plan 1 WP-W1,
  part): the ISO 20022 MCP Servers plan owns it.
- **Cut** MCP-layer work for acmt001-mcp (passmcp shadowing, the GLEIF call
  outside the configured proxy, the catalogue budget): the ISO 20022 MCP Servers
  plan, WP-Q1 to WP-Q3, carried from plan 1.

**Unchanged and still out of scope:** a hosted account-management service; any
claim of bank certification; telemetry; required accounts; full depth for all 34
messages in one release (D4 C).

## 10. Definition of Done

The plan is complete when:

- every Engineering Scorecard category and every Repository Standard category
  meets its 10/10 bar on the default branch;
- every bar's gate is a required status check;
- the last two releases kept every category (no waivers);
- every claim in the README and docs points to the test or benchmark that proves
  it;
- the ceilings in section 5 are lifted or still recorded with their reason.

## 11. Method and Evidence

- **Read:** plan 1 (artifact `81c3f78c`, version `1795959469-d47a`) in full;
  `README.md`, `CHANGELOG.md`, `SECURITY.md`, `CONTRIBUTING.md`,
  `pyproject.toml`, `Makefile`, `complexity-baseline.json`, `.github/workflows/`
  (ten files), `docs/` (Sphinx and the Design History File listing),
  `acmt001/templates/` (34 directories), `tests/test_message_matrix.py`,
  `tests/gold_master/`, at `f5a683b` on 2026-12-09; acmt001-lsp and acmt001-mcp
  file listings, `pyproject.toml` and `CHANGELOG.md` through the GitHub API. The
  repository has no `AGENTS.md`, `ROADMAP.md` or earlier
  `docs/IMPLEMENTATION-PLAN.md`. The draft - Plan (artifact `4809b427`) was read
  as the model.
- **Not done:** the satellites' suites and the fuzz targets were not run; the
  bundled XSDs were not compared with the ISO 20022 downloads and the catalogue
  was not fetched; no market-practice guideline (SMPG, national switching
  services) was read; the regulatory and MCP dates in section 4 were taken from
  the draft - Plan (checked 2026-12-08) and not re-opened; the Python 3.11.5
  release date in D10 was not re-checked.

| Command                                                                                                  | Result                                                                                                                                                                                                                                                    | Date       |
| -------------------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- | ---------- |
| `git fetch origin`; `git worktree add -b docs/plan-standard <wt> origin/main`                            | worktree at `f5a683b` (the local clone sits on `docs/banner-cloudcdn`, left untouched)                                                                                                                                                                    | 2026-12-09 |
| `make install` steps and `make check` (in the worktree)                                                  | pass: ruff "All checks passed!", black clean, mypy "no issues found in 46 source files", bandit "No issues identified", complexity "24 baselined offenders, none worse", 1,079 passed, coverage 99.89%, examples and benchmark ran; 99 s with the install | 2026-12-09 |
| `pip-audit --require-hashes --disable-pip -r requirements/<set>.txt` for the five sets                   | "No known vulnerabilities found" for each                                                                                                                                                                                                                 | 2026-12-09 |
| `gh release view --json tagName,publishedAt,name` (three repos)                                          | v0.0.15, 2026-10-29, titles `<repo> 0.0.15`                                                                                                                                                                                                               | 2026-12-09 |
| `gh api repos/sebastienrousseau/acmt001/git/ref/tags/v0.0.16`                                            | 404                                                                                                                                                                                                                                                       | 2026-12-09 |
| `gh api repos/sebastienrousseau/<repo>/compare/v0.0.15...main --jq .ahead_by`                            | 24, 18, 16                                                                                                                                                                                                                                                | 2026-12-09 |
| `gh pr list --state merged --search "merged:>=2026-11-29"` (three repos)                                 | #54, #55, #56; lsp #37, #38, #39; mcp #134, #135, #136                                                                                                                                                                                                    | 2026-12-09 |
| `gh run list --branch main --limit 40` (three repos)                                                     | `CI` success at `f5a683b` and `f65a09c`; Suite Consistency failure 12-07 to 12-09 in acmt001 and acmt001-mcp, success in acmt001-lsp; Dependabot Updates failure in acmt001 on 12-07                                                                      | 2026-12-09 |
| `gh run view 48247297237 --log-failed`                                                                   | "acmt001: tree is 0.0.16 but PyPI has 0.0.15"                                                                                                                                                                                                             | 2026-12-09 |
| `gh run view 47765427229 --log-failed`                                                                   | "soupsieve (4.0.1) requires Python >=3.11.5 ... version solving failed"                                                                                                                                                                                   | 2026-12-09 |
| `gh run view 47690668249 --log`                                                                          | 12 test legs success; "Total coverage: 99.74%"; 1,078 passed, 1 skipped (Windows)                                                                                                                                                                         | 2026-12-09 |
| `gh api ".../{dependabot,code-scanning,secret-scanning}/alerts?state=open" --jq length` (three repos)    | 0, 0, 0 in each                                                                                                                                                                                                                                           | 2026-12-09 |
| `gh issue list`, `gh pr list` (three repos)                                                              | 0 issues each; 3, 3 and 9 open PRs, all Dependabot                                                                                                                                                                                                        | 2026-12-09 |
| `gh api repos/sebastienrousseau/<repo>/branches/main/protection --jq '.required_status_checks.contexts'` | 9 contexts in each                                                                                                                                                                                                                                        | 2026-12-09 |
| `curl -s https://api.securityscorecards.dev/projects/github.com/sebastienrousseau/<repo>`                | 8.0, 7.9, 8.2 (runs of 2026-12-07)                                                                                                                                                                                                                        | 2026-12-09 |
| `curl https://rdap.verisign.com/com/v1/domain/acmt001.com`; `dig +short acmt001.com A`, `NS`             | 404; no records                                                                                                                                                                                                                                           | 2026-12-09 |
| `curl -L https://sebastienrousseau.github.io/acmt001/`; `gh api repos/sebastienrousseau/acmt001/pages`   | 404 (redirects to sebastienrousseau.com/acmt001/); 404                                                                                                                                                                                                    | 2026-12-09 |
| `xsdcheck.py acmt001/templates` (xmlschema 4)                                                            | valid 33, invalid 0, missing 1 (`acmt.007.001.05`)                                                                                                                                                                                                        | 2026-12-09 |
| `grep -oE '[{]{2}[^}]*[}]{2}'` per `template.xml`; `grep -c '<xs:element'` per XSD                       | 3 to 15 placeholders (mean 9.5); 19 to 674 elements                                                                                                                                                                                                       | 2026-12-09 |
| `git ls-files 'acmt001/*.py' \| xargs wc -l`; same for `tests/`                                          | 8,636 non-test, 7,536 test lines; 46 modules                                                                                                                                                                                                              | 2026-12-09 |
| `grep -c` U+2014 in `README.md`, `CHANGELOG.md`, `SECURITY.md`, `CONTRIBUTING.md`                        | 30, 5, 3, 1                                                                                                                                                                                                                                               | 2026-12-09 |
| pypistats.org `api/packages/<pkg>/recent`                                                                | last month: acmt001 1,164, acmt001-mcp 564, acmt001-lsp 249; pain001 11,581, pacs008 988, camt053 5,302                                                                                                                                                   | 2026-12-09 |
| `gh api repos/prowide/prowide-iso20022`                                                                  | 240 stars, pushed 2026-11-27                                                                                                                                                                                                                              | 2026-12-09 |

## 12. Family Members

| Repository                      | Role                                | Latest Release                                                                                                            | Plan Coverage                                                                                                                                    |
| ------------------------------- | ----------------------------------- | ------------------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------ |
| `sebastienrousseau/acmt001`     | Lead: library, CLI and REST API     | v0.0.15 (2026-10-29); 0.0.16 merged at `f5a683b`, untagged; CI green, Suite Consistency red; 0 alerts and issues, 3 PRs   | This plan                                                                                                                                        |
| `sebastienrousseau/acmt001-lsp` | Language server for the input files | v0.0.15 (2026-10-29); `main` at `7dcca5b` declares 0.0.15, 18 commits ahead; all checks green; 0 alerts and issues, 3 PRs | This plan; its README does not link the plan yet (P0.6)                                                                                          |
| `sebastienrousseau/acmt001-mcp` | MCP server                          | v0.0.15 (2026-10-29); 0.0.16 merged at `f65a09c`, untagged; CI green, Suite Consistency red; 0 alerts and issues, 9 PRs   | This plan for releases and repository hygiene; MCP-layer quality in the ISO 20022 MCP Servers plan; its README does not link the plan yet (P0.6) |

## 13. Sources

Repository facts read on 2026-12-09 at `f5a683b` (acmt001), `7dcca5b`
(acmt001-lsp) and `f65a09c` (acmt001-mcp) with git, gh and the native tools.
Outside sources checked on the same day unless marked.

- Read plan 1, "acmt001 Implementation Plan" (2026-11-29),
  <https://claude.ai/artifact/H2Pj3DsL24vzPuRVLS6jZa>
- Read the model plan, draft - Plan (2026-12-09), artifact `4809b427`
- Unverified the pain001, pacs008, camt053 and ISO 20022 MCP Servers plans cited
  by plan 1 were not re-read for this version:
  <https://claude.ai/artifact/DGfkAAC22pEyju44kskoo7>,
  <https://claude.ai/artifact/YMoDxSryKrWmPzy1Z2wn9i>,
  <https://claude.ai/artifact/F6MyDMoj1HTYG9bd4bSh8m>,
  <https://claude.ai/artifact/PaRaVtfA49c1dX6ZbF5pbu>
- Verified repositories: <https://github.com/sebastienrousseau/acmt001>,
  <https://github.com/sebastienrousseau/acmt001-lsp>,
  <https://github.com/sebastienrousseau/acmt001-mcp>
- Verified OpenSSF Scorecard API,
  <https://api.securityscorecards.dev/projects/github.com/sebastienrousseau/acmt001>
  and the two satellites (runs of 2026-12-07)
- Verified pypistats.org download counts for acmt001, acmt001-lsp, acmt001-mcp,
  pain001, pacs008 and camt053 (2026-12-09)
- Verified Verisign RDAP for `acmt001.com`,
  <https://rdap.verisign.com/com/v1/domain/acmt001.com> (404)
- Verified GitHub API star count and last push for Prowide ISO 20022,
  <https://github.com/prowide/prowide-iso20022>
- Read REPO-STANDARD.md and IMPLEMENTATION-PLAN-TEMPLATE.md in
  `sebastienrousseau/standards`
- Read MCP specification 2026-07-28; EU CRA Art. 14 and 71, recitals 15, 18, 20
  (checked by the draft - Plan on 2026-12-08; not re-opened)
- Unverified the ISO 20022 message catalogue: whether each bundled `acmt`
  version is the latest was not checked (P1.7)
- Unverified market-practice guidelines for account opening and switching (SMPG,
  national switching services) were looked for by plan 1 and not read
- Claimed Python 3.11.5's release in August 2023 (D10), not re-checked

## 14. Plan History

| Plan Version | Date       | Change                                                                                                                                                                                                                                                                                     |
| ------------ | ---------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 1            | 2026-11-29 | "acmt001 Implementation Plan", first plan, from the audit at `f1a03aa`, `5c7429f` and `e131d46`: D1 to D5, DM1 to DM4, F1 to F15, WP-W1 to WP-D1 in M1 to M3; twelve categories averaged 4.2                                                                                               |
| 2            | 2026-12-09 | Rewritten to the acmt001 - Plan standard; facts refreshed at f5a683b. Every WP, decision and finding ID kept (DM1 to DM4 as D6 to D9); P0.2, P0.4, P1.5 to P1.8, P2.1 to P2.3, D10 and F16 to F24 added; scored on the five engineering categories (5.4) and the repository standard (4.8) |
