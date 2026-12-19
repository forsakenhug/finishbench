---
name: fault-compass
description: Trace a reproducible software failure to its first wrong boundary before changing code. Use for regressions, failures that span components, or intermittent behavior; not an offensive security workflow.
---

# Fault Compass

1. Capture expected and observed behavior at the real entrypoint with a small, benign example. Record the version, fixture and one positive control. For intermittent errors, wait for a meaningful condition rather than adding arbitrary sleeps.
2. Walk the path from entry to output. Locate the first boundary where a known-good input or state becomes wrong. Use the smallest safe observation there, with fake data where possible. Distinguish a missing log from proof that the event did not happen.
3. State one cause that predicts a new observation. Change one relevant variable in a local reversible check. If evidence disagrees, revise the hypothesis before editing. After repeated contradictory results, report the competing explanations instead of stacking fixes.
4. Add a discriminating regression check, fix the earliest responsible boundary, then verify the original entrypoint and its nearby control. Do not remove validation or widen permissions to make a check pass.
5. Report the first wrong boundary, the observed evidence after the fix, and coverage limits. For security-sensitive findings, keep to defensive review and remediation; do not generate payloads or reproduction steps that enable exploitation.

## Chase observable state, not timing guesses

For an intermittent failure, name the signal that would prove readiness and bound the wait. Record which attempt first diverged and establish an unchanged positive control. If independent subsystems disagree, choose the next observation that distinguishes their hypotheses. Don't mask the problem with a longer sleep or a broad catch; report unresolved causes when the existing surface cannot distinguish them.
