---
name: setup-dev-stack
description: Configure dev-stack runtime for a meta-workspace. Writes .dev-stack/runtime.yaml with per-role reasoning and model choices. Harness-neutral. Run after cloning dev-stack into the meta root.
---

# Setup dev-stack

Writes **`<meta-root>/.dev-stack/runtime.yaml`**. Skills read this file for delegate **reasoning** and **model**; SKILL defaults apply only when a role is unset.

Schema: `examples/runtime.yaml` in this repo.

## User workflow

1. Meta folder contains project repos and **`dev-stack/`**.
2. Workspace root = meta root.
3. First command: **`setup-dev-stack`**.

**Pack-in-place:** `skills/setup-dev-stack/SKILL.md` at workspace root → meta root is this repo; write `./.dev-stack/runtime.yaml`.

## Step 0 — Verify pack

| Layout | Check |
|--------|--------|
| Standard | `dev-stack/skills/setup-dev-stack/SKILL.md` |
| Pack-in-place | `skills/setup-dev-stack/SKILL.md` |

If missing, stop: clone dev-stack into `./dev-stack/` or open the dev-stack repository root.

## Step 1 — Load current state

Path: `<meta-root>/.dev-stack/runtime.yaml`

- **`version: 1`:** treat `roles` and `panels` as current values on re-run.
- **Missing file:** use defaults in Step 5 (all roles `reasoning: medium`, `model: inherit-session`; panels lengths 3, 2, 3).
- **Wrong version:** stop; archive the file before re-running.

Drop any role or panel key not in Step 5. There is no `hillclimb` and no `swarm_workers`.

## Step 2 — Baseline reasoning and map (confirm)

Adapt the setup **budget** flow to **reasoning** only (`low` | `medium` | `high`).

**(a) Ask for a baseline.** Prefer `AskQuestion`. Labels:

- `high`
- `medium` (fresh install default; matches skill defaults)
- `low`

Name the current baseline if the yaml already encodes one (majority of roles).

**(b) Apply it.** Build a working table from Step 5 defaults. On re-run, keep any role or panel seat the operator previously set unless they choose to reset.

- Set each **role** `reasoning` to the baseline, or keep its prior value if the operator keeps customized roles.
- For **`judgment_prose`**, you may set reasoning one step below the baseline when baseline is `high` (prose/judgment work), if the operator agrees.
- Each **panel** seat gets its own `reasoning`; default all seats to the baseline unless customized.

**(c) Models.** Default every role and panel seat to **`inherit-session`** (same model as the current chat). Offer once: use inherit-session everywhere? If not, ask per role and per panel seat. Accept any other string the operator types; do not validate against a vendor API.

**(d) Show and confirm.** Show every role and every panel list (3 + 2 + 3 seats) with `reasoning` and `model`. Ask accept as-is or change specific entries.

## Step 3 — Validate

Every `reasoning` must be `low`, `medium`, or `high`. Every `model` must be a non-empty string.

## Step 4 — Write file

Create `<meta-root>/.dev-stack/` if needed. Overwrite **`runtime.yaml`** idempotently:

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
  judgment_prose:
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

## Step 5 — Confirm

Tell the operator the absolute path written. Re-running this skill replaces the file. Other skills load it before spawning delegates.

## Step 6 — Verification harness (optional, once)

If the meta workspace has no documented way to drive the real app for proof, offer once that a project verification skill may be added later. Do not invent install steps or invoke skills that are not in the pack.

## Step 7 — Formal verification (optional, once)

If no formal verification skill exists, offer once similarly. Do not invoke missing skills.

## Errors

| Situation | Message |
|-----------|---------|
| Pack not found | Clone `dev-stack/` under meta root |
| Invalid reasoning | Must be low, medium, or high |
| Wrong version | Archive runtime.yaml and re-run |