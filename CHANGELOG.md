# Changelog

## Unreleased

- Add an opt-in local test receipt that binds a directly invoked process and exit code to a specific clean worktree, subproject and commit. Verification does not run the stored command.
- Index seven public issues and all 29 comments reviewed, including related work and reports already addressed.

## 0.5.0

- Add six standalone workflows: Plan Slice, Run Rail, Review Reply, Review Relay, Worktree Dock, and Skill Forge.
- Strengthen the nine existing workflows that cover the rest of the requested reference set; keep the same single 22-skill catalog.
- Document what we learned from upstream commit changes and add 15 paired, reproducible manual trials. Tests check workflow coverage and packaging, not model behavior or comparative superiority.

Verified locally: 37 tests passed and one symbolic-link case was skipped by Windows; the demo passed. The installer matched all 22 files in two physical roots for five agent IDs. Codex discovered all six additions without making a model call.

## 0.4.0

- Package the shared skill catalog for Cursor, Devin CLI, Kimi Code, Muse and Pi. Document the manual Hermes route separately.
- Add a portable read-only handoff export across clients, excluding trace and approval references.
- Add optional project activation, practical first-session examples, and a five-case activation test procedure with a negative control.
- Run the test suite and disposable demo in CI on Windows, Linux and macOS, against Python 3.10 and 3.14. No model credentials or live model calls in CI.

## 0.3.0

- Add a read-only install doctor, plus Skill Lens to separate installed files, host discovery and actual invocation.
- Add Fault Compass for regression diagnosis and Branch Harbor for branch handoff and cleanup decisions.
- Add native Antigravity and Gemini CLI metadata without hooks. Keep one catalog of 16 skills.
- Add an equivalence map, contribution criteria and package regression checks.

Verified in Windows: 35 tests passed, one symbolic-link case was skipped because Windows denied link creation. The offline demo passed. A project-scoped install matched all 16 skills in two physical destinations for four client IDs. Codex discovery and the Claude Code manifest were checked; no model call or marketplace listing was tested.
