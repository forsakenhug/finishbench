---
name: run-rail
description: Execute an existing implementation plan in one session or resume it after interruption. Use actual checks and target identity rather than blindly following old plan steps.
---

# Run Rail

Locate the approved plan and selected checkout. Establish the branch and dirty baseline before edits. For implementation plans on a protected or shared branch, use a task branch or a separate worktree; don't silently change the reviewed target.

1. Reconcile each slice as pending, in progress, verified, or blocked. A checked box needs an observation for the same slice, revision, and surface. Record the intended acceptance check before an edit that makes the old tree unavailable.
2. Work the first unblocked slice to its observable result. Read the diff and record the real check, what was preserved, and the next slice. For simple plans, do this inline without spawning anyone.
3. If a plan assumes a path, public API, or condition that is no longer true, repair the smallest part of the plan. If acceptance, permission, or external effects would change, stop that slice and keep independent work moving.
4. After interruption, inspect the worktree, pending operations and latest receipt before repeating a step. Use Threadlift's handoff as a lead, not proof. Never repeat a side effect just because a status line is missing.
5. Run the smallest combined check after the final slice. Report incomplete slices plainly. Use Branch Harbor for the authorized handoff; execution alone never implies merge or deploy.

**Case:** A batch stops just after writing the migration. Check the migration and its intended target before deciding whether to retry any operation.
