# Finishbench

**A green test on the wrong build isn't proof.**

Claimcheck is the quickest way into Finishbench: an evidence-first workflow for coding agents. This ~30-second demo replays real CLI output from a disposable example. The old check passed, but Finishbench rejects it for the new build. Only a matching receipt is eligible.

![Claimcheck demo: stale passing result rejected; current result accepted](assets/claimcheck-demo.gif)

## Try Claimcheck in two minutes

In a project checkout with Node.js and npm, install just the skill for Codex:

```sh
npx --yes skills@1.11.0 add forsakenhug/finishbench --project --skill claimcheck -a codex --copy -y
```

Open a new Codex session in that checkout and ask:

> Use $claimcheck. What can we legitimately claim from the evidence on this PR, and what still needs checking?

This installs only the skill instructions for the current project, not the Python CLI or any hooks. The Python CLI is optional and runs locally from a clone of this repository. The installer and isolated copy were checked on Windows; a fresh agent session was not part of that check.

**Using Claude Code, Antigravity, Cursor, Gemini CLI, Copilot, or something else?** See the [18-client install matrix](INSTALL.md), or [try Claimcheck in a browser chat](examples/claimcheck-in-any-chat.md) without installing anything.

**Try the real checks offline:** clone this repository and run `python -m finishbench demo`. No ledger setup and no third-party Python dependencies. It rejects a stale result and a simulated one, then accepts the receipt from the correct fixture run.

**Trying it on a real PR?** [Join the five-user pilot](https://github.com/forsakenhug/finishbench/issues/2). Tell us what it caught or what slowed you down. Don't share private code or logs.

Finishbench doesn't require every request to pass through the same pipeline. A typo can stay a two-minute fix. A release or production change gets an explicit boundary.

See [first-session examples and activation checks](docs/QUICKSTART-WORKFLOWS.md) for small fixes, multi-step changes, releases and resumed work.\n\n## Three things to pin

1. **Contract:** What outcome is in scope, what would count as success, and when must work stop?
2. **Station:** Which checkout or runtime owns that outcome? Is the thing being tested really the artifact being delivered?
3. **Receipt:** What was observed, through which entrypoint, on which revision, and in which run?

The skills guide decisions. The optional Python ledger CLI records one scoped outcome per ledger and checks the consistency of its evidence. It does **not** run shell commands, grant permission, confirm that a person approved an action, or prove that an observation really happened. Run your actual check first; record its real output or trace, not an `echo` that says it passed. The ledger cannot protect edits made outside it. Separately, the opt-in [local test receipt tool](docs/LOCAL-TEST-RECEIPTS.md) runs one command you explicitly supply and checks its actual exit status, worktree, subproject and commit.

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

For a new agent or session, `python -m finishbench --ledger example.json handoff` prints a portable, read-only brief. It omits trace and approval references but may contain private wording from the contract and decisions; review it before sharing. It carries no authority.

## Skills catalog

| Moment | Skill | Decision it helps make |
| --- | --- | --- |
| Start | [Finishbench](skills/finishbench/SKILL.md) | Direct, bounded, or gated work? |
| Clarify | [Forklight](skills/forklight/SKILL.md) | Which unresolved choice actually blocks progress? |
| Re-scope | [Scope Tether](skills/scope-tether/SKILL.md) | What changed, and what remains promised? |
| Plan | [Plan Slice](skills/plan-slice/SKILL.md) | What is the smallest verifiable step with a real dependency? |
| Run | [Run Rail](skills/run-rail/SKILL.md) | What is the first unfinished step, and what proves it? |
| Authorize | [Authority Key](skills/authority-key/SKILL.md) | Which operation and destination were approved? |
| Locate | [Station ID](skills/station-id/SKILL.md) | Which checkout or process am I really touching? |
| Isolate | [Worktree Dock](skills/worktree-dock/SKILL.md) | How can I work without touching the user's other changes? |
| Coordinate | [Work Weave](skills/work-weave/SKILL.md) | Which lanes can safely run in parallel? |
| Reproduce | [Signal Bench](skills/signal-bench/SKILL.md) | Did the test fail for the intended reason? |
| Diagnose software | [Fault Compass](skills/fault-compass/SKILL.md) | Where does correct behavior first turn wrong? |
| Polish | [Seamkeeper](skills/seamkeeper/SKILL.md) | What can improve without changing the identity? |
| Resume | [Threadlift](skills/threadlift/SKILL.md) | What actually finished before the interruption? |
| Review | [Patch Window](skills/patch-window/SKILL.md) | Does the complete diff satisfy the contract? |
| Diagnose skills | [Skill Lens](skills/skill-lens/SKILL.md) | Did files, client discovery, or behavior fail? |
| Finish branch | [Branch Harbor](skills/branch-harbor/SKILL.md) | What is safe to keep, propose, hand off or merge? |
| Review feedback | [Review Reply](skills/review-reply/SKILL.md) | Which finding is true, stale, or outside scope? |
| Delegate and review | [Review Relay](skills/review-relay/SKILL.md) | Can a worker and reviewer get to verified evidence without loops? |
| Verify | [Claimcheck](skills/claimcheck/SKILL.md) | Does this receipt support this exact claim? |
| Release | [Release Fence](skills/release-fence/SKILL.md) | Which delivery boundary has really been reached? |
| Author skills | [Skill Forge](skills/skill-forge/SKILL.md) | Which behavior now works, and when should this skill stay silent? |
| Evaluate | [Method Trial](skills/method-trial/SKILL.md) | Did the workflow improve the outcome at an acceptable cost? |

To use a skill in Codex, copy its directory into your personal Codex skills directory (`$CODEX_HOME/skills` or `~/.codex/skills` when unset), then open a fresh session and invoke it by name. Start with `$finishbench`. The others work independently and don't install hooks or run commands on load.

See the [commit study and 15 paired workflow trials](docs/SKILL-EVOLUTION.md). See the [workflow coverage map](docs/SUPERPOWERS-COVERAGE.md) and [contribution guide](CONTRIBUTING.md). See [research](RESEARCH.md) for the public reports behind the design, and [evaluation](EVALUATION.md) for tested behavior and limits. Finishbench is independently written and does not claim to be faster or more reliable than another framework without a matched, measured comparison.
