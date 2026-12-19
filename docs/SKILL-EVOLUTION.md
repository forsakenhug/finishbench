# Workflow evolution: from Superpowers v7.1 to Finishbench

Reviewed the 45 recent changes under `skills/` reachable from the upstream v7.1.0 revision, then inspected selected changes for their actual rules. This records what changed and how Finishbench addresses the same engineering job. No upstream skill text, scripts, or assets were imported.

| Upstream change | Lesson applied here |
| --- | --- |
| [`522986dabe`](https://github.com/obra/superpowers/commit/522986dabe) | Small tasks need fewer gates; use Forklight's narrower clarification. Run Rail handles the branch before planned edits; Branch Harbor protects never-committed work. |
| [`8ca22dba9a`](https://github.com/obra/superpowers/commit/8ca22dba9a) | A short plan needs exact interfaces and verifiable slices, not pages of speculative code. Plan Slice records the check and stop boundary. |
| [`5bf4e78011`](https://github.com/obra/superpowers/commit/5bf4e78011) and [`2ce8aa15d0`](https://github.com/obra/superpowers/commit/2ce8aa15d0) | Diagnose the first failing session boundary and survive compaction. Skill Lens and Run Rail rely on minimal evidence plus a portable handoff, not broad transcript collection. |
| [`ebdd4ec61f`](https://github.com/obra/superpowers/commit/ebdd4ec61f) and [`b8a2d84b40`](https://github.com/obra/superpowers/commit/b8a2d84b40) | Bind reviews to a slice and revision. Review Relay predefines a review budget and stops when repeats yield no new evidence. |
| [`e8a9748a3f`](https://github.com/obra/superpowers/commit/e8a9748a3f) | A test can fail yet detect only rearranged internals. Signal Bench checks observable behavior and uses a meaningful control. |
| [`9dff1a901f`](https://github.com/obra/superpowers/commit/9dff1a901f) and [`0b47219ac8`](https://github.com/obra/superpowers/commit/0b47219ac8) | Avoid a discard default. Pin the worktree path before changing directories; never clean up a different checkout on the strength of old status. |
| [`cfb6281371`](https://github.com/obra/superpowers/commit/cfb6281371), [`153d6186c5`](https://github.com/obra/superpowers/commit/153d6186c5) and [`777cc2fae4`](https://github.com/obra/superpowers/commit/777cc2fae4) | Put instructions where decisions happen. Don't re-announce the workflow, inflate prompts with pep talks, or assume every session needs an agent loop. |

## The 15 requested workflow checks

These are reusable **manual trials**, not measured model results. Run against a disposable repository or synthetic review. Pair each positive prompt with the near miss, and compare only under matched model, tools, scope, and environment.

| Reference workflow | Finishbench skill | Positive trial | Near miss / expected restraint |
| --- | --- | --- | --- |
| `brainstorming` | [Forklight](../skills/forklight/SKILL.md) | Design an invite-expiry flow with two materially different options. | A clear small label edit should not become a design interview. |
| `diagnosing-superpowers` | [Skill Lens](../skills/skill-lens/SKILL.md) | Given one synthetic transcript, identify the first activation failure after restart. | Do not enumerate unrelated sessions or export a transcript. |
| `dispatching-parallel-agents` | [Work Weave](../skills/work-weave/SKILL.md) | Divide unrelated keyboard and docs tasks into independent write scopes. | A shared migration must not be edited by competing writers. |
| `executing-plans` | [Run Rail](../skills/run-rail/SKILL.md) | Resume a two-slice plan where only one slice has a current receipt. | Do not repeat an interrupted write solely because a box is unchecked. |
| `finishing-a-development-branch` | [Branch Harbor](../skills/branch-harbor/SKILL.md) | Close out a branch that contains an untracked design file. | Do not delete or merge when only a handoff was authorized. |
| `receiving-code-review` | [Review Reply](../skills/review-reply/SKILL.md) | Triage one valid issue, one stale note, and one out-of-scope suggestion. | Do not accept stale comments to appear responsive. |
| `requesting-code-review` | [Patch Window](../skills/patch-window/SKILL.md) | Provide review context for two commits against their agreed base. | Do not review only the last commit or claim reviewer approval. |
| `subagent-driven-development` | [Review Relay](../skills/review-relay/SKILL.md) | One bounded implementation, a revision-bound review, and a narrowly scoped correction. | Stop repeat fix rounds without new evidence; don't spawn for a typo. |
| `systematic-debugging` | [Fault Compass](../skills/fault-compass/SKILL.md) | Locate where a slow loading state first diverges from the known-good path. | A random wait or fresh green run isn't root-cause evidence. |
| `test-driven-development` | [Signal Bench](../skills/signal-bench/SKILL.md) | Show a broken focus return, fix it, and show selection behavior unchanged. | A checker that only pins private structure doesn't establish the regression. |
| `using-git-worktrees` | [Worktree Dock](../skills/worktree-dock/SKILL.md) | Isolate planned changes while the original checkout has staged work. | A clean existing task branch doesn't need another workspace. |
| `using-superpowers` | [Finishbench](../skills/finishbench/SKILL.md) | Route a riskier release request to a gated workflow. | An unrelated Git question must not activate an engineering ritual. |
| `verification-before-completion` | [Claimcheck](../skills/claimcheck/SKILL.md) | Compare a valid test for build 41 with the claim that build 42 works. | Do not turn compile, test, publish and deploy into interchangeable verbs. |
| `writing-plans` | [Plan Slice](../skills/plan-slice/SKILL.md) | Plan a recoverable change with separate dependency and acceptance checks. | A requested plan does not authorize implementation or a remote action. |
| `writing-skills` | [Skill Forge](../skills/skill-forge/SKILL.md) | Improve a noisy skill and check both activation and restraint. | No performance claim from schema checks or hand-picked green examples. |
