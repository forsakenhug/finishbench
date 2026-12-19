---
name: branch-harbor
description: Close out a software branch or worktree without merging, deleting, or losing unrelated work by default. Use when deciding whether to keep, propose, merge, or hand off completed changes.
---

# Branch Harbor

1. Name the worktree, branch, base, and current revision. Review tracked and untracked work and separate the user's edits from this task. Do not stash, clean, rebase, force-push, or delete to make a report look green.
2. Compare the diff against the contract. Use Patch Window for review, then Claimcheck for the last real verification at this revision. Record any skipped checks and why.
3. Close out only the authorized way: keep local; open a proposal on the confirmed remote; merge into the confirmed target; or hand off the branch. Do not treat approval of one as approval of another.
4. A worktree can be removed only when it belongs to this task, is clean, contains no unique work the user needs, and removal is authorized. Keep it intact when unsure. No automatic cleanup.
5. Return revision, evidence, actual destination, and remaining step. An opened PR is not a merge; a merge is not a deploy.

## Preserve checkout identity

Capture the exact worktree path before changing directories. Check ignored/generated output only if it may be irreplaceable. For a detached head, preserve the revision on an authorized named branch or leave it in place. If a requested cleanup includes never-committed files, stop before removal and name the boundary; a clean status in another checkout is not evidence that this worktree is safe to remove.
