---
name: setup-dev-stack
description: Configure dev-stack runtime for a meta-workspace. Writes .dev-stack/runtime.yaml (roles and panels). Harness-neutral. Run once when dev-stack is cloned into the meta root, or when developing the pack in this repo.
---

# Setup dev-stack

Writes **`<meta-root>/.dev-stack/runtime.yaml`** in the locked schema (see Project Context `runtime-roles.yaml.md` or `examples/runtime.yaml` in this repo). Does not write IDE rules, junctions, or global config paths.

## User workflow

1. Meta folder contains project repos and **`dev-stack/`** (clone of this content pack).
2. Agent session **cwd / workspace root** = that meta folder.
3. First command: **`setup-dev-stack`**.

**Pack-in-place:** Workspace root is the dev-stack repo itself (`skills/setup-dev-stack/SKILL.md` exists at `./skills/...`). Meta root = workspace root; output is `./.dev-stack/runtime.yaml`.

## Step 0 — Resolve meta root and verify pack

| Layout | Check | Meta root |
|--------|--------|-----------|
| Standard | `dev-stack/skills/setup-dev-stack/SKILL.md` exists | workspace root |
| Pack-in-place | `skills/setup-dev-stack/SKILL.md` exists at workspace root | workspace root |

If neither holds, **stop:**

`Cannot find dev-stack content pack. Clone dev-stack into <workspace>/dev-stack/ or open the dev-stack repository root.`

## Step 1 — Load existing config (idempotent)

Path: `<meta-root>/.dev-stack/runtime.yaml`

- If present with `version: 1`, parse `roles` and `panels` as current values for re-run.
- If missing, use defaults below for every field.
- If present but wrong `version`, stop and ask the operator to archive the file before re-running.

**Defaults**

- Every role: `reasoning: medium`, `model: inherit-session`
- `panels.no_runners`: 3 entries (same shape each)
- `panels.no_judges`: 2 entries
- `panels.no_reviewers`: 3 entries
- Role `swarm_workers`: same shape as other roles

Do not add keys outside the locked schema.

## Step 2 — Collect reasoning (per role and panel seat)

Ask the operator to set **`reasoning`** for each item. Prefer `AskQuestion` with exactly: `low`, `medium`, `high`.

**Roles (one each):** `feature_refactoring`, `bug_fix`, `perf_issue`, `hillclimb`, `judgment_prose`, `swarm_workers`

**Panels:** ask per list index or “same as previous” / “all medium” to avoid fatigue:

- `panels.no_runners` — 3 seats
- `panels.no_judges` — 2 seats
- `panels.no_reviewers` — 3 seats

On re-run, show current values and ask what to change (all vs specific roles).

## Step 3 — Collect model (per role and panel seat)

For each role and panel entry, ask for **`model`**. Default and recommended: **`inherit-session`** (same model as the current chat).

- Accept any other string the operator types (harness-specific slug). **Do not** call vendor APIs to validate slugs.
- Offer once: “use inherit-session for everything?” to skip per-seat prompts.

## Step 4 — Confirm summary

Show the full tree that will be written (roles + three panel lists with lengths 3, 2, 3). Ask confirm or edit.

## Step 5 — Write file

Create `<meta-root>/.dev-stack/` if needed.

Write **`runtime.yaml`** exactly:

```yaml
version: 1
roles:
  feature_refactoring:
    reasoning: <low|medium|high>
    model: <string>
  bug_fix:
    reasoning: <low|medium|high>
    model: <string>
  perf_issue:
    reasoning: <low|medium|high>
    model: <string>
  hillclimb:
    reasoning: <low|medium|high>
    model: <string>
  judgment_prose:
    reasoning: <low|medium|high>
    model: <string>
  swarm_workers:
    reasoning: <low|medium|high>
    model: <string>
panels:
  no_runners:
    - { reasoning: <...>, model: <...> }
    - { reasoning: <...>, model: <...> }
    - { reasoning: <...>, model: <...> }
  no_judges:
    - { reasoning: <...>, model: <...> }
    - { reasoning: <...>, model: <...> }
  no_reviewers:
    - { reasoning: <...>, model: <...> }
    - { reasoning: <...>, model: <...> }
    - { reasoning: <...>, model: <...> }
```

Overwrite the whole file on each successful run.

## Step 6 — Confirm

Tell the operator:

- Absolute path written
- Other dev-stack skills should read this file before spawning delegates
- Re-run anytime to replace the file

## Optional follow-up (do not implement unless skill exists)

If the project has no behavioral verify harness, mention that a future **create-verification-skill** may be added to the pack; do not invent IDE install steps.

## Errors

| Situation | Message |
|-----------|---------|
| Pack not found | Clone `dev-stack/` under meta root or open dev-stack repo |
| Wrong cwd (child repo only) | Open parent meta folder that contains `dev-stack/` |
| Invalid reasoning token | Must be low, medium, or high |