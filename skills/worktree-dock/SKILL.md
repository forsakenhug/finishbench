---
name: worktree-dock
description: Select and set up an isolated Git branch or worktree for a change that would interfere with existing edits or another active task. Not needed for routine edits on a clean task branch.
---

# Worktree Dock

1. Inspect the current repo root, worktree inventory, base revision, branch, and both staged and untracked work. Choose a task branch on the existing clean checkout if that solves the conflict; otherwise use a separate worktree under an authorized project directory. Protect the user's chosen storage and current session.
2. Before creating an isolated worktree, confirm the target directory and branch are unused and the base is the intended commit. Don't overwrite existing paths, choose a third-party remote automatically, or move present edits. A task branch created from a clean base does not carry changes from another working tree.
3. Verify the new absolute workspace, branch and revision after creation. Check where commands will run and whether dependencies or generated files are available there. Run the smallest meaningful baseline check; report an existing failure without fixing unrelated issues. Install only within authorization.
4. Keep all later writes bound to that workspace. On a new session, verify it again instead of trusting the paths in an old plan. Worktree cleanup belongs to Branch Harbor after checking the exact path has no uncommitted, untracked or unique work.
5. Return the worktree, branch, baseline result, and what happened to the original checkout. Default: original edits remain untouched; ownership and cleanup are not assumed.

**Case:** A project has an unrelated staged edit. Create a task worktree from the agreed commit, leave the index alone, and commit only the task's own files.
