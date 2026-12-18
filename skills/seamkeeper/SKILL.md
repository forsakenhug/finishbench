---
name: seamkeeper
description: Polish an existing interface while preserving its approved identity and business behavior. Use for hierarchy, responsive layout, keyboard access, and state feedback, not a greenfield redesign.
---

# Seamkeeper

Start with a **keep** and a **fix**. The keep is something that makes the interface recognizable or preserves how people use it. The fix is a moment where someone misses feedback, loses focus, or can't finish. If a change touches neither, leave it out.

1. Walk the primary interaction with realistic content. Capture the troublesome state, viewport, theme, and input method. If an established system exists, identify the actual source files for a relevant token and component or variant; record what must stay and what may change. If no system exists, use the page's existing conventions instead of inventing one mid-fix.
2. Make the change at the smallest boundary that owns the defect. A polish request doesn't authorize a palette, global theme, design-system, or component-library swap. If an exception is needed, separate it from compatible improvements.
3. Follow the transition, not just the still frame. Check feedback while pending, where focus lands after the action, and the next step if the result is incomplete. Motion may reinforce feedback but must not be its only carrier.
4. Compare before and after at the same viewport, data, theme, and state. Check the affected behavior and the preserved anchors. Try keyboard-only use and, when relevant, both sides of a changed breakpoint and reduced motion. Report any device or state you couldn't inspect.

**Example:** A dark-mode checkout error clips on narrow screens. Keep the existing Alert component and semantic danger token. Fix wrapping and focus locally, then compare the same error on the same viewport. A new global palette does not fix the cut-off message.

Reference: [Anthropic Skills #1562](https://github.com/anthropics/skills/issues/1562) and [the proposed upstream change](https://github.com/anthropics/skills/pull/1561).
