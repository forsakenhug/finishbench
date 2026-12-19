# Check test evidence against the real checkout

A printed “passed” is not the tool's exit code. A run from a sibling worktree, a different subproject, or the previous commit doesn't prove the current target passed. This opt-in tool tests exactly one command you supply and records what happened. The existing Finishbench ledger remains read-only with respect to commands: it never executes a stored command.

Run from the **Finishbench** checkout, but point to the target project's exact worktree. Substitute a known full commit ID, a trusted test executable, and its real scope. The target worktree must be clean. Put the redirected JSON **outside** the target worktree.

```powershell
python -B -m finishbench.capture run --repo D:/example/test-worktree --project app --head FULL_COMMIT -- python -B -m unittest discover -s tests > D:/example/run.json
python -B -m finishbench.capture verify --repo D:/example/test-worktree --project app --head FULL_COMMIT --receipt D:/example/run.json
```

- Exit 0 means the direct process returned 0 and the clean commit/worktree checks matched. Exit 1 is a captured nonzero process. Exit 2 means it refused or couldn't establish the run. No command is started when the declared checkout is wrong.
- The receipt names the exact command, worktree, subproject, full commit, UTC interval and actual exit code. Test output goes to stderr so it does not contaminate the JSON. Don't wrap the test in another shell pipeline or a script that suppresses failures: this records the direct process, not each process it might spawn.
- `verify` does not execute anything from the receipt. It rejects a stale revision, dirty tree, sibling worktree, different subproject or nonzero receipt. It is a consistency check, not a signature or protection from a fabricated JSON file.
- Only the named test command is evidenced, not full coverage. Untracked nonignored changes invalidate the check. Dependencies, ignored state, externally connected devices, and changes made and reverted during the same run are outside scope. Build evidence is not simulator or UI evidence.
- It is not a sandbox. Execute only commands and repositories you trust. The record may contain local paths and command arguments; review and redact before sharing it. Nothing uploads the file or installs a hook.

See [public reports that motivated the checks](DEVELOPER-PAIN-2026-12-18.md).
