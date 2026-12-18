---
name: scope-tether
description: Track scope changes during implementation without silently dropping prior commitments. Use after a narrowing request, new constraint, or conflict with an accepted deliverable.
---

# Scope Tether

Keep stable outcome IDs with one of `active`, `deferred`, `removed`, or `blocked`; keep the previous user decision attached. A narrowing request affects only the named outcome unless keeping another would conflict. Reclassify an outcome rather than erasing it. For each changed item, state the smallest difference and what remains unchanged. Ask one decision only if two remaining requirements cannot both be met; keep doing work that is valid either way.

Before handoff, map each active outcome to a changed artifact or a verified existing behavior. An item with no evidence is pending even if the plan mentioned it. Record discoveries as facts, not silent changes in acceptance.

**Case:** “Skip the admin export for now” defers export. It does not drop CSV validation or retry behavior already agreed for the public upload.
