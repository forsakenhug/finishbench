---
name: plan-slice
description: Write a small, executable implementation plan for a bounded change with real dependencies or handoffs. Skip plan files for clear reversible edits.
---

# Plan Slice

Read the acceptance path before naming files. Reverse the plan from the user-visible result: what must be true at the boundary, and what smallest implementation gets there?

1. Record the existing behavior, one target outcome, non-goals, and the exact checkout. Use stable symbols and actual paths; mark unknown targets as discovery tasks, not facts.
2. Create only slices that can be verified independently or unblock a successor. Each slice names its ID, dependencies, permitted paths, observable check, and stop condition. Include positive and unchanged controls only when they distinguish success from a false pass.
3. Order the first end-to-end slice before polish, optional cleanup, or variants. Drop abstractions that are not required by the current contract. Never bake commands into the plan that you could not justify in the current environment.
4. Check the plan for hidden dependencies: shared schema, generated files, migration order, remote actions, and device-only checks. Separate authorized local work from the first gated action. If the user asked for a plan only, stop before editing.
5. A plan is a working hypothesis. Update only the slice affected by a new fact, preserving its decision and the acceptance criterion. A local plan file does not authorize committing existing staged changes.

**Slice example:** `F2 <- F1 | src/filter.ts | clearing restores keyboard focus; ordinary filter selection is unaffected | stop before changing shared navigation`.
