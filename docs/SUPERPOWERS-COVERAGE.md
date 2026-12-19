# Finishbench workflow coverage

This map compares the workflows and installation surfaces in the supplied Superpowers v7.1.0 overview with Finishbench. It is a capability map, not a measured head-to-head result. Finishbench's rule is to scale the process with the risk and to bind claims to the actual run, revision and entrypoint.

| User job | Finishbench route | Difference |
| --- | --- | --- |
| Explore intent and agree what to build | Forklight + Scope Tether | Ask only about choices that would change the outcome. Keep the user's established decisions. |
| Write an actionable plan | Finishbench bounded route + Plan Slice | Each slice names its paths, dependencies, observable check and stop condition. A reversible one-line fix does not need a separate plan. |
| Isolate parallel work | Station ID + Worktree Dock | Use a separate worktree only when useful and authorized; establish exact location and baseline first. |
| Execute a plan inline or with agents | Run Rail + Review Relay + Threadlift | Independent lanes only, single owner per file, integration owner, and evidence preserved across handoff. Inline is the default. |
| Develop from a failing check | Signal Bench | Verify the intended failure, fix it, and verify the control. Never delete user edits to enforce a method. |
| Debug a regression | Fault Compass | Trace where behavior first goes wrong; don't confuse an absent log with an absent event. |
| Request and act on review | Patch Window + Review Reply | Compare against the contract and full diff; verify the review finding before applying it; recheck the new revision. |
| Finish a branch | Branch Harbor | Keep, propose, merge and remove are separate operations. No automatic cleanup. |
| Verify and deliver | Claimcheck + Release Fence | Distinguish observed, simulated, stale, published and deployed. |
| Diagnose an agent session or install | Skill Lens + local doctor | Distinguish files, host discovery and behavior. No automatic transcript collection, telemetry or reporting. |
| Author or improve a skill | Skill Forge + Method Trial | Compare intended trigger, near miss and conflicting instruction; document runtime checks separately from file checks. |
| Start the skills workflow | Finishbench entry skill + explicit launch prompt | Portable instructions. No forced startup hook, external logo, or telemetry. |

The [commit study and 15 paired trials](SKILL-EVOLUTION.md) map each requested workflow to its current standalone skill.

## Integration boundaries

See [installation](../INSTALL.md) for the verified portable IDs and native manifests. A file copy, manifest validation, skill discovery, fresh-session activation, update, and marketplace listing are different states. The last two are not inferred from the first four. Devin, Kimi, Muse, Cursor, and Pi now have skill-only package manifests; Hermes has a documented manual route, not a native plugin. The compatibility reports distinguish packaging checks from live activation. If the host accepts custom instructions but not Agent Skills, use the [manual prompt](../examples/claimcheck-in-any-chat.md). No account or startup permissions are needed to run the demo.

Original comparison source: [Superpowers v7.1.0](https://github.com/obra/superpowers/tree/522986dabe61efd8bee711a6ffe30df679cf6195). Adapter references: [Antigravity plugin authoring](https://antigravity.google/docs/build-plugins/), [Gemini CLI extensions](https://geminicli.com/docs/extensions/reference/). No Superpowers skill text, tooling or artwork is bundled.
