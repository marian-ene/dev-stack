---
name: recall
description: "Reconstruct your recent working context from your own chat history, live state, and the shared record (user reports, prior fixes, incidents), then hand back a tight current-state brief. Use for 'recall my work on X', 'catch me up', 'what have I been working on', 'where did I leave off', before starting or resuming work."
disable-model-invocation: true
---

# Recall

**Before you start or resume work, you rebuild the operator's recent working context and hand back a tight capsule of where things stand now and what to do next.**

Keep it tight and on-topic. Read only what the in-scope threads need, then stop.

Your context lives in two records. Your own chat history holds what you did and decided. The shared record holds everything that happened around the same code under other names: symptoms users keep reporting, fixes that shipped and got reverted, errors still firing in prod. That second record lives in source control, the issue tracker, chat channels, long-form docs, and error tracking when available.

1. **Classify, then route.** One specific prior chat or branch to resume is the **session-pickup** playbook (`playbooks/session-pickup.md`), not this skill. Recall loads working context across recent chats before you act. If the operator already gave you a full state capsule (paths, branch, the change), use it and skip the mining.
2. **Lock the scope before searching.** Pin the window ("recent" is a real range, default the last 7 days), the topic if named, and the workspace (default the active one). Never read another project's transcripts without being asked. State the scope back.
3. **Fan out across chat history when needed.** For many chats, delegate read-only slices under **`roles.judgment_prose`** and read **principle-guard-the-context-window**. Spawn with that non-fast model and fast disabled: order candidates by modification time, grep the topic first, read only matching regions, skip the current chat and noise. Each delegate returns topic, goal, decisions, open threads, corrections, and artifacts with chat identifiers. For one or two chats, search directly.
4. **Sweep the shared record** whenever the topic names a feature, file, subsystem, area, or bug. Ask what is the current state, what was tried and did not hold, and what users still report. Use MCP connectors when available; skip unavailable sources and say so. Skip this step only for pure activity recall with no named target.
5. **Verify against live state.** Check branches, diffs, and open work with `git` and forge tools when available.
6. **Write the brief** to the contract below. Group by thread. Stay on the named topic.

## Output contract

Lead with the capsule, then the thread status, then the problems, then the next move.

- **Capsule.** At most 5 bullets. What this work is and where it stands overall.
- **Threads.** One line each, prefixed with exactly one status tag: `[merged #N]`, `[open PR #N]`, `[in flight <branch>]`, `[verified, uncommitted]`, `[reverted #N]`, or `[planned, not started]`.
- **Problems.** At most 5, the recurring ones.
- **Next move.** The single most useful next action, concrete.

Write the brief through the **unslop** skill. Sanitize private context before any public output.

**Reply:** the brief, to the contract above.

This skill does not commit, push, or open pull requests.