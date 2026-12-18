# Install Finishbench

Finishbench ships one portable set of [Agent Skills](https://agentskills.io/specification). The same source is installed across clients, rather than maintaining a fork of each skill for each client. No startup hooks, background processes, MCP servers, or API keys are required. The optional Python CLI is separate.

## Install the two entry skills

From the project checkout where you want the skills, install for the client you actually use:

```sh
npx --yes skills@1.11.0 add forsakenhug/finishbench --project --skill finishbench claimcheck --agent codex --copy -y
```

To install the whole catalog, change `--skill finishbench claimcheck` to `--skill '*'`. To install for several clients from the same checkout, give multiple IDs after `--agent`. Start a new session, confirm the skills are visible in that client's skill menu or inventory if it has one, and ask “Use the Finishbench skill to choose the workflow” or “Use Claimcheck to verify this PR.” Invocation syntax differs between clients; you don't need to write `$claimcheck` in every app.

| Client | Agent ID | Where the pinned installer placed the files |
| --- | --- | --- |
| Claude Code | `claude-code` | `.claude/skills/` |
| Codex, Antigravity, Antigravity CLI | `codex`, `antigravity`, `antigravity-cli` | `.agents/skills/` |
| Cursor, Gemini CLI, GitHub Copilot, OpenCode | `cursor`, `gemini-cli`, `github-copilot`, `opencode` | `.agents/skills/` |
| Amp, Cline, Droid, Kimi Code CLI, Goose, Zed | `amp`, `cline`, `droid`, `kimi-code-cli`, `goose`, `zed` | `.agents/skills/` |
| Qwen Code | `qwen-code` | `.qwen/skills/` |
| Windsurf | `windsurf` | `.windsurf/skills/` |
| Roo Code | `roo` | `.roo/skills/` |
| Grok Build | `grok` | `.grok/skills/` |

These 18 IDs were accepted together in a fresh Windows project for **Finishbench and Claimcheck**. Shared destinations account for fewer physical copies. The installed content was compared with the repository. **Codex independently discovered both project copies** in its local diagnostic, without a model run. **Claude Code validated the local plugin manifest** in strict mode. Neither fact proves every editor version loads or invokes the skills; the other rows verify installer routing and files, not host invocation.

For other supported clients, use the [installer's agent catalog](https://github.com/vercel-labs/skills/blob/v1.11.0/docs/agents.md) and confirm the resulting files and client discovery. Project scope is the default recommendation here: global paths and IDE variants differ. Keep the installer's lockfile when your team needs reproducible skill versions. Pass `--no-telemetry` if you want to turn off installation telemetry for that invocation.

## Local plugin packages

The repository has [portable Agent Plugins metadata](https://developers.openai.com/plugins/build/plugins), an OpenAI compatibility manifest at `.codex-plugin/plugin.json`, and a [Claude Code manifest](https://code.claude.com/docs/en/plugins/manifest-reference) at `.claude-plugin/plugin.json`. They point at the existing skills, not copies. They do not imply a listing in any plugin directory. Use the project install above for the verified Codex route. For a local Claude Code plugin preview, from this repository use `claude --plugin-dir .`; for a non-interactive manifest check, use `claude plugin validate --strict .`.

Superpowers uses several client-specific bootstraps and adapters; its [porting guide](https://github.com/obra/superpowers/blob/522986dabe61efd8bee711a6ffe30df679cf6195/docs/porting-to-a-new-harness.md) explains why those vary between clients. Finishbench keeps startup explicit: no automatic loading is needed to try one skill or the offline demo.

## Browser chats and clients without skills

Try [the portable Claimcheck prompt](examples/claimcheck-in-any-chat.md). Paste it as an ordinary message in a fresh chat. The assistant can evaluate the evidence you provide, but cannot inspect a checkout or run a verification unless it has a tool with that access. Don't paste private source, logs, or credentials.
