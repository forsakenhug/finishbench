---
name: review-relay
description: Run an authorized implementer-to-reviewer loop for nontrivial independent engineering work. Keep reviews traceable to the exact diff and stop repeated speculative fix rounds.
---

# Review Relay

Use only when delegation is available and authorized and a second reviewer is worth its cost. For a small deterministic change, use Patch Window inline. Set the review budget and expected stop condition before dispatch.

1. Give the implementer slice ID, base, permitted paths, intended behavior, acceptance check, and prohibited effects. One writer owns a slice. Use Work Weave if truly independent slices can run in parallel.
2. Read the implementer's actual diff and checks. Give the reviewer the intended base and exact head, contract, changed paths, and real receipts. Ask first whether the change meets the contract, then whether it introduces avoidable risk. Do not substitute a worker summary for review input.
3. Triage findings through Review Reply. Reuse the implementer for a confirmed, scoped correction when possible. Require new evidence for the fix, and give the reviewer the delta plus the affected behavior. No silent scope expansion or new agents for each small edit.
4. Stop if the same issue comes back without new evidence, the review budget is reached, or reviewers conflict on the acceptance criterion. Report the exact unresolved check; don't keep cycling or claim agreement.
5. Integrate only verified slices; test shared behavior in the integrated tree. Handoff includes unmerged changes, false positives, and checks that couldn't run.

**Reviewer input:** slice, base, head, acceptance, paths, facts observed, gaps. **Reviewer output:** severity, file or symbol, consequence, and a check to confirm or close the finding.
