---
name: threadlift
description: Resume interrupted or long work without repeating a completed edit, losing deferred findings, or trusting stale tests. Use on restart, quota exhaustion, takeover, or pending review.
---

# Threadlift

Read the task contract, last known station, and the actual tree. Reconcile each in-flight action against artifacts, current revision and review state. An interrupted command may have written some files; neither a timeout nor missing chat output proves nothing happened. Never rerun a side-effecting action on that basis.

Classify the next action: completed with matching receipt, pending verification, partial and safe to inspect, or blocked by a specific decision. If the old receipt no longer matches the revision, keep it as history and recheck the affected claim only. Preserve user edits and deferred findings; don't fabricate a new fix commit just to make a review trail look complete.

If you have the Finishbench checkout and the user-selected ledger, `python -m finishbench --ledger <file> handoff` prints the contract, recent decisions and bounded receipt metadata without trace or approval references. Review the result for private free text before sharing. Treat it as history and reverify it in the receiving client; it carries no authority.

**Case:** A worker quit after writing an artifact. Inspect it and verify its content before redispatch, rather than producing a second competing version.
