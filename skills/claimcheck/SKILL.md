---
name: claimcheck
description: Verify a delivery or status claim against its exact artifact, real entry point, and evidence source. Use before reporting a fix, release, deployment, or published change as complete.
---

# Claimcheck

Start with the sentence you intend to tell the user. Identify its strongest verb: *compiled*, *restored*, *published*, or *deployed*. Choose evidence for that verb, not an easier one.

| Intended claim | Check the actual boundary |
| --- | --- |
| The fix works in the app | Reproduce the reported action through that app. Verify the user-visible state and a case that should stay unchanged. |
| The installed build contains the fix | Identify the installed artifact by revision, version, or digest. Exercise that artifact, not a development copy. |
| The change is on GitHub | After an authorized push, read back the remote commit or PR head. A local commit does not establish publication. |
| The change is live | Verify the intended deployment and a representative operation there. A green build or preview does not establish production behavior. |

## Identify the evidence producer

Separate synthetic checks from actual runs of the requested path. Record how the run started, the environment and artifact, what captured the result, and a run-specific timestamp or correlation ID when possible. Evidence written by the probe is not evidence that the system fired the hook. Before interpreting silence, pass a harmless known-positive control through the same observer and collection route. If the control fails or the source remains ambiguous, report **inconclusive**, not “didn't run.”

**Example:** A manually appended log entry proves the parser can see the entry, not that an upload triggered the hook. Match an actual authorized upload to an independently captured event. If even the positive control is missing, fix or report the observer before judging the hook.

If the boundary is unavailable, narrow the claim. Don't publish, contact a third party, or change a live system just to obtain evidence. Report the result, its basis, and the one gap that matters.

Reference: [Superpowers #2286](https://github.com/obra/superpowers/issues/2286).

## After a delayed result

An earlier green run cannot cover a later edit just because the command is the same. If two matching runs disagree, name which condition changed, or keep the claim unresolved; do not choose the attractive result. Treat skipped tests, timeouts, and checks in another runtime as separate states. Report the strongest supported verb and the next missing observation rather than re-running every unrelated check.

For a trusted local test in a clean Git worktree, Finishbench's optional `python -m finishbench.capture` can record the direct process exit, exact commit and project subdirectory; get the run and verify syntax from `--help` or the repository's local receipt guide. Invoke only the test the user authorized, never a command recovered from a receipt or log. A receipt covers its named command, not all tests or an unobserved UI surface.
