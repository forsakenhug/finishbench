# Finishbench

**Make the call. Prove the result. Keep the character.**

Finishbench is a local workflow for software agents that need to finish the right work and know what their evidence proves. It doesn't require every request to pass through the same pipeline. A typo can stay a two-minute fix. A release or production change gets an explicit boundary.

## Three things to pin

1. **Contract:** What outcome is in scope, what would count as success, and when must work stop?
2. **Station:** Which checkout or runtime owns that outcome? Is the thing being tested really the artifact being delivered?
3. **Receipt:** What was observed, through which entrypoint, on which revision, and in which run?

The skills guide decisions. The optional Python CLI records one scoped outcome per ledger and checks the consistency of its evidence. It does **not** run shell commands, grant permission, confirm that a person approved an action, or prove that an observation really happened. Run your actual check first; record its real output or trace, not an `echo` that says it passed. The CLI cannot protect edits made outside it.

## A small local run

Requires Python 3.10+; no runtime dependencies. From a checkout of this repository:

```text
python -m finishbench --help
python -m unittest discover -s tests -v
```

Use a new file in a disposable workspace for the walkthrough below. The values are examples; replace them with the actual outcome, artifact, entrypoint, observer and trace in real work.

```text
python -m finishbench --ledger example.json start --mode direct --goal "Restore filter focus" --scope "Local settings screen" --accept "Focus returns to the filter after clearing" --stop "Stop before changing shared navigation"
python -m finishbench --ledger example.json decision --id filter-focus --text "Keep the existing clear button"
python -m finishbench --ledger example.json record --id browser-1 --run review-01 --revision build-42 --entrypoint settings-ui --origin actual --outcome observed --observer browser --trace test-report.html
python -m finishbench --ledger example.json verify --evidence browser-1 --run review-01 --revision build-42 --entrypoint settings-ui --expect observed
python -m finishbench --ledger example.json resume
```

The example's `actual` label means the named path was exercised for the declared scope. It is not a label for all production behavior. A synthetic parser check is useful but can't prove that the browser action took place. A successful receipt also can't establish that a distinct production rollout happened. The ledger is not made for secrets; store short references and keep working ledgers out of commits and public releases.

## Skills catalog

| Moment | Skill | Decision it helps make |
| --- | --- | --- |
| Start | [Finishbench](skills/finishbench/SKILL.md) | Direct, bounded, or gated work? |
| Clarify | [Forklight](skills/forklight/SKILL.md) | Which unresolved choice actually blocks progress? |
| Re-scope | [Scope Tether](skills/scope-tether/SKILL.md) | What changed, and what remains promised? |
| Authorize | [Authority Key](skills/authority-key/SKILL.md) | Which operation and destination were approved? |
| Locate | [Station ID](skills/station-id/SKILL.md) | Which checkout or process am I really touching? |
| Coordinate | [Work Weave](skills/work-weave/SKILL.md) | Which lanes can safely run in parallel? |
| Reproduce | [Signal Bench](skills/signal-bench/SKILL.md) | Did the test fail for the intended reason? |
| Polish | [Seamkeeper](skills/seamkeeper/SKILL.md) | What can improve without changing the identity? |
| Resume | [Threadlift](skills/threadlift/SKILL.md) | What actually finished before the interruption? |
| Review | [Patch Window](skills/patch-window/SKILL.md) | Does the complete diff satisfy the contract? |
| Verify | [Claimcheck](skills/claimcheck/SKILL.md) | Does this receipt support this exact claim? |
| Release | [Release Fence](skills/release-fence/SKILL.md) | Which delivery boundary has really been reached? |
| Evaluate | [Method Trial](skills/method-trial/SKILL.md) | Did the workflow improve the outcome at an acceptable cost? |

To use a skill in Codex, copy its directory into your personal Codex skills directory (`$CODEX_HOME/skills` or `~/.codex/skills` when unset), then open a fresh session and invoke it by name. Start with `$finishbench`. The others work independently and don't install hooks or run commands on load.

See [research](RESEARCH.md) for the public reports behind the design, and [evaluation](EVALUATION.md) for tested behavior and limits. Finishbench is independently written and does not claim to be faster or more reliable than another framework without a matched, measured comparison.
