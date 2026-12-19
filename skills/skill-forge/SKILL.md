---
name: skill-forge
description: Write or revise an agent skill to solve a repeatable failure, then test when it triggers, when it stays silent, and whether behavior improves. Use for skill authoring, not product implementation.
---

# Skill Forge

1. Start with one observed failure or recurring job. Record the trigger, excluded near misses, intended behavior, and what kind of evidence would falsify improvement. If an existing skill already owns the next decision, strengthen it rather than adding a competing trigger.
2. Write the frontmatter and the shortest procedure that changes the next action. Use the client's available capabilities, not invented tool names. Put optional references under the same skill; keep safety and user-choice rules in the main body where they apply even if references are not loaded.
3. Test a matching prompt, an adjacent non-trigger, an explicit restriction from the user, and a resume or conflicting-evidence case where useful. Work in a disposable project with no credentials or real customer data. Record version, prompt, activation source, observable outcome, and measured cost where available.
4. Compare under matched settings using Method Trial. Separate format validation, skill discovery, explicit invocation, automatic routing, and full task outcome. When behavior fails, shorten or clarify the rule that failed; don't add pep talks or demonstrations that only repeat the instruction.
5. Package the same source across clients and document verified limitations. Static checks and thought experiments do not support model-performance claims. Nothing gets added to a user's startup configuration automatically.

**Case:** A release-verification skill starts for a typo. Keep the positive release trial, add a direct-typo negative control, and tighten discovery text without making explicit invocation unavailable.
