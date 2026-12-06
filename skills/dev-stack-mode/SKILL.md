---
name: dev-stack-mode
description: Entry point for rigorous engineering tasks in a meta-workspace. Routes to playbooks and other dev-stack skills. Run /setup-dev-stack first if you have not configured models and Cursor skill links.
---

# dev-stack mode

Orchestrator for non-trivial work. **Playbooks and full routing are not ported yet** — this stub exists so meta workspaces can register the entry skill after `/setup-dev-stack`.

## Before you start

1. **Meta root cwd** — workspace root must contain `dev-stack/` (clone of this repo).
2. **Setup** — If `.cursor/rules/dev-stack-models.mdc` is missing, run **`/setup-dev-stack`** first.
3. **Cursor links** — `.cursor/skills/dev-stack-mode/` should junction or copy to `dev-stack/skills/dev-stack-mode/` (see `adapters/cursor/workspace-install.md`).

## What to do today

Until playbooks ship, when the user invokes `/dev-stack-mode`:

1. Confirm setup completed (models rule present; `dev-stack/` exists).
2. Restate the user goal and acceptance criteria in your own words.
3. Open a todo list from the goal; apply dev-stack principles from `dev-stack/skills/principles/` when present.
4. Tell the user full playbook routing will land in a later dev-stack release; proceed with best-effort rigorous engineering.

## Worker delegate

When spawning subagents, first line of brief:

`Read <absolute-path-to>/dev-stack/skills/dev-stack-mode/SKILL.md before anything else.`

Resolve spawn and models per `dev-stack/adapters/cursor/spawn.md` when that file exists; until then use `.cursor/rules/dev-stack-models.mdc` role lines with Cursor `Task` like pstack `poteto-mode`.