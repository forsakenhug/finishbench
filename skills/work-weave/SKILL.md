---
name: work-weave
description: Split a change into safe parallel work only when file ownership, shared contracts, dependencies and review cost make tasks genuinely independent. Use for multi-part implementations with available, authorized workers.
---

# Work Weave

List deliverables with paths they may write, shared interfaces they rely on, and prerequisites. Do not count different filenames as independence if the edits redefine the same schema, selectors, generated outputs, or migration order. Nail down the shared contract first or run those tasks in sequence.

For each worker keep task ID, owner, write scope, base revision, and stop condition. Prefer inline work when coordination costs more than the edit. If an authorized worker is unavailable, finish the independent part inline; don't silently switch to a more privileged or expensive route. On integration, verify the shared contract in the combined tree, not just each worker's checks in isolation.

**Case:** API handler and generated client have disjoint files but share a response schema; validate that contract before splitting work.

## Dispatch packet

Give each lane a slice ID, its allowed paths, read-only dependencies, base revision, expected artifact, check, and stop rule. Use a read-only reviewer or researcher when findings overlap; never give two writers authority over the same result. Before integration, reject stale results whose base would change assumptions. If there is no genuine independence, execute serially with Run Rail.
