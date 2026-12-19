---
name: signal-bench
description: Design a small behavioral check that fails for the intended reason and proves the user-visible outcome. Use for regressions, flaky behavior, or translating requirements into tests.
---

# Signal Bench

Name the input, boundary and wrong observable result before writing the assertion. Run a known-good control through the same route to prove the observer is working. A syntax error, missing dependency, unexpected wrapper exit, or mismatched environment is a broken bench, not a behavioral failure. Derive expected numbers from rules or independently computed fixtures, not the current output.

For a hang or flaky path, isolate a bounded trigger and collect before/after outcomes; one recent success does not explain the original failure. Keep existing user files intact: create the faulty variant in a disposable fixture, not by reverting a live checkout. Use synthetic data rather than copying transactions, patient records, secrets, or customer documents into tests.

**Case:** A denied invite test imports the wrong module. Fix the harness first. Only a real rejection or acceptance mismatch establishes the failing behavior.

## Red, green, preserve

1. **Red:** Observe the wrong behavior at the intended boundary. If the test is green on the old implementation, name what fault it cannot catch and improve the stimulus or assertion. A deliberately wrong variant may help in a disposable fixture, not in the user's live checkout.
2. **Green:** Make the smallest behavior change, rerun the same check and its unchanged control, and record the actual run.
3. **Preserve:** If you refactor, rerun the checks at that revision. A test that only pins private structure or exact incidental wording is not a regression check unless that detail is part of the public contract. When only docs changed, verify links or examples instead of manufacturing a failing unit test.

When the user explicitly requested tests at the end, respect that sequence; state what before-change observation is missing rather than pretending the red phase happened.
