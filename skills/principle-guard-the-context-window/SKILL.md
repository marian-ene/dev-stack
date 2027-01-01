---
name: principle-guard-the-context-window
description: "Apply when context is filling up: large outputs, long files, repeated reads, fan-out planning. Use focused excerpts, compact handoffs and verified summaries; delegate bulk only when it reduces total cost."
disable-model-invocation: true
---

# Guard the Context Window

**Why:** Context overflow degrades reasoning quality, creates compression artifacts, and halts progress.

**Pattern:**
- **Size phases and cap scope.** Limit files per phase, set turn budgets, account for mechanism costs.
- **Spawn non-fast.** A subagent uses an explicit non-fast model and fast disabled. Do not launch built-in explore. See `../dev-stack-mode/models.md` when that file exists.

- **Reuse evidence.** Read relevant documents once per phase owner only if their contents are needed; pass verified findings instead of full history. Limit tool output to the current decision.
