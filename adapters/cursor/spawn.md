# Cursor spawn conventions (stub)

Subagent spawning for dev-stack skills in Cursor.

| Concept | Cursor |
|---------|--------|
| Delegate spawn | `Task` tool |
| Default background | `run_in_background: true` |
| Inherit chat model | `inherit-parent` or `auto` on a role → omit `model`, use `generalPurpose` |
| Models | Read `.cursor/rules/dev-stack-models.mdc` at **workspace root** (meta folder) |

Full port from pstack `poteto-mode` Subagents section pending. Setup writes the models rule; mode and workflow skills consume it.