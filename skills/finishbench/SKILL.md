---
name: finishbench
description: Route engineering work by cost of getting it wrong. Use for a software change, handoff, or delivery that needs a clear scope and evidence without a mandatory ceremony. Not a replacement for workspace permissions.
---

# Finishbench

A task has a **contract** (what to change and preserve), a **station** (the actual workspace/runtime), and a **receipt** (what was observed, where, and from which revision). A plan, an approved idea, and a passing test are not substitutes for each other.

| Route | When | First move |
| --- | --- | --- |
| Direct | One reversible change, clear target, observable outcome | Work inline. State the expected behavior and run the smallest discriminating check. No separate plan file or agent by default. |
| Bounded | Multiple modules, handoff, unclear workspace, or nontrivial regression | Record the agreed contract, check dependencies, and resume from facts. Ask only about unresolved material scope. |
| Gated | External effect, sensitive data, irreversible change, or explicitly required approval | Do authorized preparation and stop only the gated action. Approval of a design is not approval to change a remote, spend, or publish. |

Route only to skills that would change the next action: `forklight` or `scope-tether` for intent; `authority-key` for permissions; `station-id` for workspace; `work-weave` for independent changes; `signal-bench` for a behavioral test; Fault Compass to trace a regression; `seamkeeper` for UI; `threadlift` after interruption; `patch-window` before review; `claimcheck` and `release-fence` for delivery. `method-trial` evaluates the workflow itself. Skill Lens diagnoses installation and activation; Branch Harbor closes out a branch without altering shared state by default.

The optional offline CLI records the contract and validates receipt consistency. Use `python -m finishbench --help` from the repository; no hooks are needed. If it isn't available, keep the compact contract and receipt in the current task record instead. Do not invent permissions or proof either way.

## Choose the next owner, not the whole catalog

Use Plan Slice to design bounded work; Run Rail for inline execution of an existing plan; Review Relay only for authorized delegated implementation and independent review. Worktree Dock isolates a conflicting checkout. Patch Window makes the review request; Review Reply handles findings already received. Skill Forge authors the skill; Method Trial measures whether it works. A standalone question or a narrow reversible fix does not inherit every workflow. Avoid bootstrapping the workflow again on each turn or inside a task already dispatched.
