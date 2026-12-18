---
name: station-id
description: Confirm the exact checkout, branch, runtime and available tool capabilities before touching files or trusting verification. Use for multi-repo, remote, container or interrupted tasks.
---

# Station ID

Bind the action to the workspace that owns the affected file, not the directory that holds the plan. Record target path, repository identity, base revision, and whether work is already present. If you're testing a service, bind the endpoint to a version, digest or run-specific marker before interpreting a successful response.

A missing capability and a failing capability are different. Inspect the tool's current schema and known constraints; a timeout is not permission to switch to another account, rewrite a shared directory, or spawn an agent. If a write target cannot be verified, do read-only work and report the blocker.

**Case:** A docs repo contains the feature plan, but the API lives in a second checkout. Confirm both paths; only the API checkout is a code-writing target. A response from a process already listening before the run is not evidence for the new build.
