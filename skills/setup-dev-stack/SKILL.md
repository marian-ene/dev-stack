---
name: setup-dev-stack
description: Configure dev-stack for a meta-workspace in Cursor. Verifies dev-stack/ at workspace root, wires skill discovery, detects models, writes .cursor/rules/dev-stack-models.mdc. Use for /setup-dev-stack, "setup dev-stack", or first-time meta workspace onboarding.
---

# Setup dev-stack

Configures a **meta-workspace** (one root folder containing app repos plus `dev-stack/`). Does **not** install from a marketplace. Assumes the human cloned [dev-stack](https://github.com/marian-ene/dev-stack) into `<meta-root>/dev-stack/`.

## User workflow (confirm with the operator)

1. Create a **meta root** folder with project repos inside.
2. Clone or copy **dev-stack** into that folder as `dev-stack/`.
3. Open the IDE on the **meta root** (not a child repo).
4. Run **`/setup-dev-stack`** as the first agent command.

## Step 0 — Preconditions (fail closed)

Resolve **workspace root** = Cursor workspace folder (cwd for the agent). All paths below are relative to it unless absolute.

**Check `dev-stack/`**

- Path required: `dev-stack/skills/setup-dev-stack/SKILL.md`
- If missing, **stop** with:

  `dev-stack is not at the workspace root. Clone https://github.com/marian-ene/dev-stack.git into ./dev-stack/ and open the parent folder as your workspace. Current workspace: <path>`

**Check harness (Cursor)**

- If the session can call **`Task`** with a `model` parameter, harness = **cursor**.
- Else **stop** with:

  `setup-dev-stack currently requires Cursor (Task tool for model detection). Other harnesses: see dev-stack/adapters/ — not automated yet.`

**Check meta workspace (soft)**

- If workspace root equals `dev-stack` (only this repo), **warn**: `You opened dev-stack itself. For work projects, open the parent meta folder that contains dev-stack/ as a child. Continue only if you intend to develop dev-stack itself.`

## Step 1 — Cursor skill discovery (workspace install)

Goal: `/setup-dev-stack` and `/dev-stack-mode` appear in the slash menu.

1. Read `dev-stack/adapters/cursor/workspace-install.md`.
2. If `.cursor/skills/setup-dev-stack/SKILL.md` is **missing** or not the same content as `dev-stack/skills/setup-dev-stack/SKILL.md`, offer once to run the **Windows junction** or **macOS/Linux symlink** commands from that doc (preferred), or copy both entry skills into `.cursor/skills/`.
3. On Windows with shell access, you may run the PowerShell block from workspace-install for `setup-dev-stack` and `dev-stack-mode` only.
4. Ensure `.cursor/rules/` exists (`New-Item -ItemType Directory -Force`).
5. If junction/symlink fails (permissions), tell the user to run workspace-install manually and **continue** setup if models can still be written.

## Step 2 — Detect available models

Enumerate model slugs acceptable to **`Task`** in this session. Never write a slug you have not confirmed.

- If none detected, ask the user to paste slugs they can use.
- Always valid aliases (not slugs): `inherit-parent`, `auto`.

## Step 3 — Load current state

Default role map = **Step 6 template** below.

If **`.cursor/rules/dev-stack-models.mdc`** exists at workspace root, read it. Treat `# budget` and each `role: value` as current choices. Drop lines for roles not in Step 6. If upgrading from an old file without `# defaults: 1`, treat missing metadata as first-generation and apply defaults from Step 6 unless the user clearly customized a role.

**Migration from pstack:** If you find `~/.cursor/rules/pstack-models.mdc` but no dev-stack file, offer once to import role lines (same keys) into `.cursor/rules/dev-stack-models.mdc`; do not delete the user's global file.

## Step 4 — Budget, map, and confirm

**(a) Budget.** Prefer `AskQuestion` with exact labels:

- `large — xhigh reasoning`
- `medium — high reasoning`
- `small — medium reasoning`

Name the current budget if the rule file has one. If none, say **large** matches dev-stack defaults.

**(b) Apply budget.** Ladder: `xhigh` > `high` > `medium` > `low`. `large` keeps default effort; `medium` lowers one step; `small` lowers two. No role above `xhigh`. Adjust the effort token on each slug (last token, or before trailing `fast`). `inherit-parent` and `auto` unchanged.

Opus 5.5: use `-fast` slugs. Fable and Gemini Neon: no `-fast` suffix (match pstack/setup-pstack behavior when those families appear in detected slugs).

**(c) Confirm.** Show every role and model; mark unknown slugs. Panel roles (`arena runners`, `arena cross-judge pool`, `interrogate reviewers`) use comma-separated lists. Ask accept or per-role overrides using detected slugs at `xhigh` or below plus `inherit-parent` and `auto`.

## Step 5 — Validate

Every concrete slug must be in the detected set and at `xhigh` or below.

## Step 6 — Write the rule

**Path:** `<workspace-root>/.cursor/rules/dev-stack-models.mdc`

Overwrite the whole file (idempotent). Shape:

```yaml
---
description: dev-stack per-role model choices (meta-workspace)
alwaysApply: true
---
# dev-stack model configuration. One line per role. Delete a line to fall back to the skill default.
# inherit-parent or auto: omit Task model; spawn generalPurpose.
# defaults: 1
# budget: large (xhigh)
# content-pack: dev-stack/
feature, refactoring: claude-opus-5-5-xhigh-fast
bug-fix: claude-opus-5-5-xhigh-fast
perf-issue: claude-opus-5-5-xhigh-fast
hillclimb: claude-opus-5-5-xhigh-fast
judgment and prose: claude-opus-5-5-xhigh-fast
arena runners: claude-fable-5-2-high, claude-opus-5-5-high-fast, gemini-4-neon-xhigh
arena cross-judge pool: claude-opus-5-5-high-fast, gemini-4-neon-xhigh
swarm workers: claude-opus-5-5-high-fast
interrogate reviewers: claude-fable-5-2-high, claude-opus-5-5-high-fast, gemini-4-neon-xhigh
```

Replace default slugs with validated choices from Step 4–5. Keep `# defaults: 1` and `# budget:` lines.

**Not written:** global `~/.cursor/rules/` (workspace-scoped on purpose for meta-workspace model).

## Step 7 — Confirm

Tell the user:

- Wrote `.cursor/rules/dev-stack-models.mdc` under the meta root.
- Skill links should be under `.cursor/skills/` per workspace-install.
- Start a **new chat** if slash skills or rules do not attach immediately.
- Re-running `/setup-dev-stack` updates the same files.

## Step 8 — Verification skill (optional, stub)

Check for `.cursor/skills/verify-*/SKILL.md` or a documented harness.

If none, offer once:

`Want a project-local verification skill so agents can prove behavior on the real app? A generator (/create-verification-skill) is not ported yet — track https://github.com/marian-ene/dev-stack/issues or add verify-* by hand.`

Do not invoke a missing skill. On yes, describe what will ship later and stop.

## Step 9 — Formal verification (optional, stub)

If no formal verification skill exists, offer once similarly; reference future `create-formal-verification-skill` port. Do not invoke.

## Errors (short messages)

| Condition | Message |
|-----------|---------|
| No `dev-stack/` | Clone into `./dev-stack/`; open parent as workspace. |
| Not Cursor | Task tool required today. |
| No models | Paste Task model slugs you have access to. |
| Invalid slug after validate | Name role; ask again. |

## References

- Meta layout: `dev-stack/docs` in Context repo or README Quick start.
- pstack lineage: setup flow adapted from `setup-pstack` (MIT, Cursor plugins).