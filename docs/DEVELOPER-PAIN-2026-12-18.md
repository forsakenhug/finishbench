# Developer field notes: stale tests and wrong workspaces

Snapshot: 18 December 2026 in Brazil. This is a targeted, nonrepresentative sample from GitHub search across five repositories. Seven issues and their 29 comments were recorded below as permalinks and summaries; bot replies are kept for context, not counted as independent demand. The links are public and no private logs or full transcripts are stored.

## Findings and decisions

- **False proof is a real problem, not unoccupied territory.** Existing tools in the Claude Code thread already check direct exits, edits or source hashes. We are not claiming to invent test receipts or rank these tools. The narrower experiment is a local receipt for a specific clean Git worktree **and** its project subdirectory, with no agent hook or account.
- **The location is part of the check.** A sibling worktree can have the same commit yet route tests, dependencies or skills differently. A monorepo root and its inner app are different entrypoints.
- **Coverage does not transfer across surfaces.** A command receipt documents one process, not the behavior of a simulator, browser or entire test suite. When that specific surface has not been observed, the report must say so.
- **Scope:** the [local receipt tool](LOCAL-TEST-RECEIPTS.md) rejects stale revisions, different worktrees or subprojects, dirty trees, and nonzero direct exit codes. It does not fix a client-launch bug, attest to an untrusted receipt, or guard ignored dependencies. Closed or already-addressed threads are evidence, not opportunities to post promotions.

### [Codex #66577](https://github.com/openai/codex/issues/66577)

An assertion of partial simulator verification was withdrawn because there was no matching evidence.

- [Comment](https://github.com/openai/codex/issues/66577#issuecomment-7543517055): The bot linked reports of similar unsupported completion claims.
- [Comment](https://github.com/openai/codex/issues/66577#issuecomment-7611535388): A reader asked how the reporter noticed, verified, and recovered from the false claim.

### [Claude Code #104504](https://github.com/anthropics/claude-code/issues/104504)

One team documented stale, narrowed and piped test claims; its observations are not a population estimate.

- [Comment](https://github.com/anthropics/claude-code/issues/104504#issuecomment-6368202589): Truth Firewall's author distinguishes current checks from historic Claude session evidence.
- [Comment](https://github.com/anthropics/claude-code/issues/104504#issuecomment-6688363166): Andon's author highlights pipeline exit masking and suggests checking run time against edit time.
- [Comment](https://github.com/anthropics/claude-code/issues/104504#issuecomment-6706701252): The Honestly author describes a Stop hook that relates test summaries to the last edit.
- [Comment](https://github.com/anthropics/claude-code/issues/104504#issuecomment-6709508996): An Andon update invalidates runs after structured edits; shell changes were not tracked at that point.
- [Comment](https://github.com/anthropics/claude-code/issues/104504#issuecomment-7441730191): A developer says commands held in shell variables escaped a simple string-based pipeline detector.
- [Comment](https://github.com/anthropics/claude-code/issues/104504#issuecomment-7615252415): The Credence author describes a direct test runner with exit-code and source-content recording.
- [Comment](https://github.com/anthropics/claude-code/issues/104504#issuecomment-7701851596): Andon now invalidates passes after shell commands outside a short read-only list; it cannot see editor changes outside the session.
- [Comment](https://github.com/anthropics/claude-code/issues/104504#issuecomment-7707437000): Credence's author reports comparisons around unchanged contents, empty commits and reverted edits.
- [Comment](https://github.com/anthropics/claude-code/issues/104504#issuecomment-7743027593): Andon's author confirms the observed difference and suggests the tools can complement one another.
- [Comment](https://github.com/anthropics/claude-code/issues/104504#issuecomment-7777238006): The Notched author describes re-running the actual test command after edits with bounded hook retries.

### [Superpowers #2429](https://github.com/obra/superpowers/issues/2429)

The current directory could control the workspace identity when the plan belonged elsewhere. This issue is closed.

- [Comment](https://github.com/obra/superpowers/issues/2429#issuecomment-6099926077): Marketplace installation exposed a second problem: the documented launch location could lack a Git checkout.
- [Comment](https://github.com/obra/superpowers/issues/2429#issuecomment-6399653580): A follow-up distinguishes a two-repository plan from two linked worktrees and explains why inferring the target from the plan alone is insufficient.

### [Superpowers #2166](https://github.com/obra/superpowers/issues/2166)

Creating a Git worktree did not actually rebind the Codex Desktop task. This issue is closed.

- [Comment](https://github.com/obra/superpowers/issues/2166#issuecomment-5312770087): The reporter proposes using a native workspace operation before edits.
- [Comment](https://github.com/obra/superpowers/issues/2166#issuecomment-5312782096): The UI could display parent-branch state, impeding review and PR submission.
- [Comment](https://github.com/obra/superpowers/issues/2166#issuecomment-5321552627): A collaborator confirms the mismatch and narrows the fix to what can be verified.
- [Comment](https://github.com/obra/superpowers/issues/2166#issuecomment-5336640736): The reporter retested an updated plugin and still reached a manual fallback through incomplete tool discovery.
- [Comment](https://github.com/obra/superpowers/issues/2166#issuecomment-5339981194): The reporter verified that a native operation creates a child bound to the intended worktree, without moving the parent.
- [Comment](https://github.com/obra/superpowers/issues/2166#issuecomment-5403863868): A later check narrows the gap to documentation and discovery of native workspace tools.
- [Comment](https://github.com/obra/superpowers/issues/2166#issuecomment-7563688792): A collaborator records the fix on dev and closes the report.

### [T3 Code #16524](https://github.com/pingdotgg/t3code/issues/16524)

A worktree opened the monorepo root instead of the selected subproject, losing project-scoped context.

- [Comment](https://github.com/pingdotgg/t3code/issues/16524#issuecomment-6022137093): A member confirms the likely cause in the separate worktree creation and session-cwd paths.
- [Comment](https://github.com/pingdotgg/t3code/issues/16524#issuecomment-6220178534): The reporter retested and links an earlier proposed fix that no longer matches current main.
- [Comment](https://github.com/pingdotgg/t3code/issues/16524#issuecomment-6304348435): The reporter says the mobile subproject's automation workflow was blocked.
- [Comment](https://github.com/pingdotgg/t3code/issues/16524#issuecomment-6923548511): A second user confirms a related working-directory impact for project scripts.
- [Comment](https://github.com/pingdotgg/t3code/issues/16524#issuecomment-6957571255): The reporter has a skill workaround but still needs the proper project cwd.
- [Comment](https://github.com/pingdotgg/t3code/issues/16524#issuecomment-7280087130): A Linux report adds that subproject instructions are not loaded at startup in the wrong directory.

### [Codex #66244](https://github.com/openai/codex/issues/66244)

An external audit found some pass claims did not establish real business behavior. Treat the private-product defects as the author's account, not Codex repository bugs.

- [Comment](https://github.com/openai/codex/issues/66244#issuecomment-7496206696): The bot links three related reports about reliability of completion claims.

### [Architecture Gatekeeper #567](https://github.com/flair-agency/architecture-gatekeeper/issues/567)

The job refused to review a merge artifact whose parents did not match its expected base/head pair.

- [Comment](https://github.com/flair-agency/architecture-gatekeeper/issues/567#issuecomment-6246517268): The maintainer separates a bounded adopted correction from the larger unresolved project scope.
