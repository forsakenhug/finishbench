---
name: forklight
description: Resolve ambiguous product or implementation requests without a questionnaire. Use when plausible interpretations would produce materially different outcomes, not for an already specified fix.
---

# Forklight

Find the first point where two reasonable readings would give the user different behavior. If both readings lead to the same next step, take that step.

- Check the latest decision, the affected screen or command, and its existing behavior. A mockup establishes appearance, not permissions; a test establishes current behavior, not necessarily intended behavior.
- Describe the fork in observable terms. “Should an expired link reject returning members too?” is useful. “What should the architecture be?” usually isn't.
- For a small reversible choice, state the assumption and continue. If a wrong guess would expose data, affect billing, discard work, or materially change an agreed contract, pause only that branch. Do what remains valid on either path.
- If implementation was requested, deliver the smallest complete user flow once the path is clear. If only an audit was requested, report evidence without editing the product.

## Keep decisions addressable

Give each live decision a stable label, such as `invite-expiry`. Put follow-ups under it, such as `invite-expiry/default`, and never refer to a choice only by its list position. After a pause, restate the parent choice, the answer already on record, and the detail still open. Keep one short resume line in the working context: `ID · parent (if any) · status · last confirmed choice · next safe action`. Update that line instead of reopening or renumbering the decision.

**Example:** “For `invite-expiry/default`: we already agreed invite links expire. Should a new invite last 24 hours or seven days?” Continue the independent invite work without revisiting whether expiry exists at all.

Reference: [Matt Pocock Skills #1398](https://github.com/mattpocock/skills/issues/1398) and [discussion #1614](https://github.com/mattpocock/skills/discussions/1614).

## When to stop asking

If the user asked for brainstorming only, outline the strongest option and one materially different alternative, explain the tradeoff, then stop before implementation. If they asked you to build and the choice is small and reversible, name the assumption once and proceed. Do not ask for a second confirmation when the real decision is already in the conversation. For a compact fix, show the changed behavior rather than drafting a spec. For a consequential new flow, capture a short outcome, constraints, rejected option, and first observable check.
