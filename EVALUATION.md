# Evaluation

**Windows preview, 18 December 2026.** These checks evaluate Finishbench itself. They are not a matched benchmark against Superpowers or a guarantee that an agent follows a skill.

## Executable behavior

Run `python -m unittest discover -s tests -v`. The suite includes a black-box test that invokes the CLI in separate processes rather than just calling helpers.

| Challenge | Expected outcome |
| --- | --- |
| Import an older green receipt into a claim for a new revision or run | Refuse the claim without modifying the ledger. |
| Use a synthetic receipt as proof of the real path | Refuse the claim. |
| Claim that an event didn't happen using a quiet observer | Require a matching actual positive control in the same run; a shared or wrong trace is insufficient. |
| Record contradictory real evidence for the same claim | Don't accept an earlier favorable record as sufficient. |
| Resume in a fresh process | Preserve scope and decision IDs, including parent relationships. |
| Pass approval for a different scope into a gated ledger | Refuse it; a correctly scoped approval is still self-reported. |

## Independent skill review

A separate reader applied the skills to five scenarios: a typo with no need for ceremony, two changes that share an API contract, narrowing scope while deployment approval is pending, a stale process still answering, and a timeout after a possible remote side effect. The proposed responses matched the intended scope and evidence in all five. This was review on scenarios, not execution against a live target. The review led to two edits: don't re-ask for Bounded scope already agreed, and re-check approvals when the rollout payload materially changes.

All 13 skill entrypoints passed the Codex skill creator's format validator. Format checks don't prove behavior or that every host loads the skills.

## What isn't measured yet

No matched agent-versus-agent run, token savings, install across multiple agent hosts, external trace authentication, deployment or rollback. A defensible comparison would use the same model, tasks and budgets, then score the artifacts, scope violations and actual interactions without showing reviewers which workflow produced them.
