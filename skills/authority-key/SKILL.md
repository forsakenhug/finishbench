---
name: authority-key
description: Track permission for specific operations and targets when a task crosses a high-impact boundary. Use for publication, destructive changes, production, sensitive records, or changed scope; never infer authority from a tool being available.
---

# Authority Key

A grant covers an operation, exact target and applicable context. Preserve the original approval reference in the task record when useful; do not save private message contents in a public repository. Treat plan approval, checkout choice, external communication and deployment as different actions.

When the user has authorized the action and its target clearly, don't ask them to approve every reversible prerequisite. If a workaround changes the account, visibility, volume, audience, permission, rollout payload, or what can be lost, re-check the grant. Perform independent authorized steps while the boundary remains closed. An approval record helps remember what was said; it does not override the host's permissions or authorize the CLI to perform anything.

**Case:** “Release it to staging” allows the named staging deployment. It neither permits production rollout nor deletion of the local artifacts proving what was released.
