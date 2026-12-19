# Contribute to Finishbench

Fix one observable problem per change. Explain why an existing skill cannot cover it before adding a new one.

1. Record a compact contract: outcome, scope, closest alternative and acceptance check.
2. For a skill change, compare three prompts: one that should trigger the skill, a similar one that should not, and one where a user instruction intentionally narrows the task. Compare with and without the skill in the same client and model if possible. Keep outcomes separate from estimates and report manual versus automatic invocation.
3. Run `python -B -m unittest discover -s tests -v` and `python -B -m finishbench demo`. State whether you tested files, manifest parsing, discovery or actual agent behavior. A successful check at one level is not proof of the next.
4. In a proposed change, include the actual result, revision and check used. Remove private identifiers and source snippets you cannot share. Do not attach personal session logs. No unsolicited issue reports or account actions from a skill.

A useful report includes the client/version, expected versus observed behavior, and a short synthetic example. License rights are not implied by this guide.
