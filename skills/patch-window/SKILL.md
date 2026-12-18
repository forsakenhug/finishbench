---
name: patch-window
description: Review a whole change against its agreed outcomes instead of assuming the last commit contains the work. Use for PR review, multiple commits, or reconciling an implementation with scope.
---

# Patch Window

Pin the pre-change base and the exact head under review. Include tracked and relevant uncommitted changes separately; on a stacked branch, compare with the intended parent. Avoid reviewing only the last commit unless that really is the complete change. Give reviewers the smallest coherent diff and the contract IDs it is meant to fulfill; follow stable symbols instead of brittle line numbers in old plans.

For each finding name an observable consequence, path, and severity. Do not smuggle a redesign into review. Close the loop with the affected test or independent check, and carry worthwhile deferred items forward without calling them fixed. If a reported feature cannot be located in the diff or proven unchanged in the base, label it unverified.

**Case:** Commit one changes endpoint access and commit two renames a label. A review of the label commit cannot certify the access change.
