# Changelog

## 0.3.0

- Add a read-only install doctor, plus Skill Lens to separate installed files, host discovery and actual invocation.
- Add Fault Compass for regression diagnosis and Branch Harbor for branch handoff and cleanup decisions.
- Add native Antigravity and Gemini CLI metadata without hooks. Keep one catalog of 16 skills.
- Add an equivalence map, contribution criteria and package regression checks.

Verified in Windows: 35 tests passed, one symbolic-link case was skipped because Windows denied link creation. The offline demo passed. A project-scoped install matched all 16 skills in two physical destinations for four client IDs. Codex discovery and the Claude Code manifest were checked; no model call or marketplace listing was tested.
