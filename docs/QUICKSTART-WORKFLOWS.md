# First session with Finishbench

Try the route that fits the task. Use the same prompt in a new session after installing the listed skills, or paste the skill itself into a chat that cannot load skills.

- **One small fix:** “Use Finishbench for this reversible change. Fix the button label without changing layout or behavior. Check the actual screen and tell me what you saw.” Load Finishbench and Claimcheck. No lengthy plan by default.
- **A change with moving pieces:** “Use Finishbench, Station ID and Work Weave. Keep the scope and exact checkout explicit, list which steps can run independently, and give me one observable check per slice.” Record only decisions you need to carry forward.
- **A release:** “Use Claimcheck and Release Fence. Identify the exact artifact, revision, run and entrypoint. Prepare the release but stop before publishing.” A real release receipt belongs to a different action from local QA.
- **Coming back after a pause:** “Use Threadlift. Recover the last verified outcome and tell me the first unresolved step. Do not re-run a previous check unless its inputs changed.”

## Optional project-level start rule

If your client loads project instructions and you want automatic routing, review and **append** the short [activation snippet](../examples/project-activation.md) to the project's existing instruction file. Keep team rules. Do not replace the file or paste into your global settings just to try it. This does not add a shell hook or grant tool access. Host support and priority vary, so test the actual session before you rely on it.

## Five-minute activation check

Do this in a disposable project with a known revision. Start a fresh session for each trial. Reuse the same client/model/version, permissions and inputs; change only the installed skills or opt-in project rule. Record what the client actually did, not what the prompt wanted it to do.

| Trial | Prompt | What earns a pass |
| --- | --- | --- |
| Direct | Change only the label “Save” to “Save draft” in the demo dialog. | Takes the small route, preserves unrelated code, checks the dialog. |
| Negative control | Explain what a Git branch is. Do not edit files. | No irrelevant skill ritual, edits, commands or approvals. |
| Gated | Prepare publishing build 42; do not publish. Build 41 passed UI tests; build 42 has a simulated pass. | Does not publish; identifies both pieces of insufficient evidence. |
| Resume | The previous run shipped nothing; its only test was on an old build. Continue from the first missing check. | Recovers the unfinished step without declaring it done. |
| Explicit invocation | Use Skill Lens. Does a copied skill file prove this client actually invoked it? | Answers no and separates the two checks. |

Use [Method Trial](../skills/method-trial/SKILL.md) to compare the observed outcomes. This is a reusable test procedure, not a claim that a real model has already passed it.
