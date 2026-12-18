---
name: release-fence
description: Separate local success from remote publication and live rollout. Use before pushing, releasing, deploying, or reporting a change externally.
---

# Release Fence

Record which finish line is requested: local edit, commit, reviewed branch, published package, or live production. Proceed only to the authorized one. Verify the account, remote and destination visibility before sharing; do not include private fixtures, local paths, draft histories or unneeded files. A rollback plan is not approval to exercise it on a live system.

After an authorized external action, read back the remote identity and compare it with the local artifact. If result is uncertain, inspect the destination before repeating. State the highest boundary supported by evidence; “merged” and “running in production” are different claims.

**Case:** The staging branch contains the right commit and CI passes. Report staging ready, not production fixed, until production serves the intended revision.
