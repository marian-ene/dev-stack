---
name: setup-dev-stack
description: Configure dev-stack for a meta-workspace. Writes .dev-stack/runtime.yaml and git.yaml. Harness-neutral. Run after cloning dev-stack into the meta root.
---

# Setup dev-stack

Writes at the meta root:

- **`.dev-stack/runtime.yaml`** — delegate reasoning and model per role
- **`.dev-stack/git.yaml`** — per-repo trunk and release, shared branch/PR kinds

Schemas: `examples/runtime.yaml` and `examples/git.yaml` in this repo.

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

## Step 5 — Confirm runtime

Tell the operator the absolute path of **`runtime.yaml`**. Re-running replaces the file.

## Step 6 — Git policy (same run)

Write **`<meta-root>/.dev-stack/git.yaml`**. Idempotent re-run may update it. Load existing `version: 1` and treat as current unless the operator resets.

### 6a — Enumerate repos

Start at the **meta root** unless the operator names a narrower **git root** (still under the meta folder).

Find every **git repository** under that root: each directory that is itself a repo or contains a `.git` at its root. Skip `dev-stack/` unless the operator includes it. Record each repo by a **stable key**: path relative to the meta root (e.g. `bb-api`, `bb-ui`). If only one repo exists, still use one entry under `repos`.

### 6b — Trunk per repo

For **each** enumerated repo, in that repo’s directory:

| Step | How |
|------|-----|
| **Trunk** | Run `git symbolic-ref refs/remotes/origin/HEAD` (after `fetch`) or inspect remote default branch. Record **`main`** or **`master`** (or the branch name the remote declares). |
| **Ambiguous** | If `origin/HEAD` is missing and both `main` and `master` exist on the remote, **ask for that repo only**. |
| **No remote** | Ask the operator for that repo’s trunk name. |

Do **not** assume one trunk for the whole meta folder.

### 6c — Current release per repo

For **each** repo, discover the latest branch matching `release/*` on that repo’s remote (commit date or version sort). Show the candidate for that repo; ask confirm or pick another `release/...` for that repo. Do not hardcode a version label. Sprint integration is that repo’s **`current_release`** branch (not its trunk).

If every repo shares the same release name, you may ask once and apply to all unless the operator wants per-repo values.

### 6d — Shared kinds (once per meta workspace)

| Question | How |
|----------|-----|
| **Feature branch pattern** | Operator supplies (e.g. `feature/{ticket}-{description}`). Placeholders: `{ticket}`, `{description}`, `{number}`. |
| **Bugfix pattern** | Default `bugfix/{number}`; confirm or override. |
| **Hotfix pattern** | Default `hotfix/{number}`; confirm or override. |

Kinds use symbolic **`cut_from`** and **`pr_targets`**: `trunk` and `current_release` resolve **inside the repo being edited** (that repo’s `repos.<key>.trunk` and `repos.<key>.current_release`).

### 6e — Confirm table

Show:

1. **Repos:** each key with `trunk` and `current_release`.
2. **Kinds:** `feature`, `bugfix`, `hotfix` with `cut_from`, `pr_targets`, `branch_pattern` (note that `trunk` / `current_release` mean per-repo values at run time).

Ask accept or edit fields.

### 6f — Write git.yaml

```yaml
version: 1
kinds:
  feature:
    cut_from: current_release
    pr_targets:
      - current_release
    branch_pattern: "<operator pattern>"
  bugfix:
    cut_from: current_release
    pr_targets:
      - current_release
    branch_pattern: "bugfix/{number}"
  hotfix:
    cut_from: trunk
    pr_targets:
      - trunk
      - current_release
    branch_pattern: "hotfix/{number}"
repos:
  <repo-key>:
    trunk: main
    current_release: release/<discovered>
  # one block per repo under the meta root
```

At run time, **`cut_from: trunk`** → that repo’s `trunk` branch; **`cut_from: current_release`** → that repo’s `current_release`. Same for each entry in **`pr_targets`**.

### 6g — Confirm git path

Tell the operator the absolute path of **`git.yaml`**.

## Step 7 — Verification harness (optional, once)

If the meta workspace has no documented way to drive the real app for proof, offer once that **create-verification-skill** can generate a repo-local `skills/verify-<app>/` skill when the operator wants it. Do not invent install steps or invoke skills that are not in the pack until the operator accepts.

## Step 8 — Verification upkeep (optional, once)

If a verification skill exists but the feature map may be stale, offer once that **maintain-verification-skill** can audit it. Do not invoke missing skills.

## Errors

| Situation | Message |
|-----------|---------|
| Pack not found | Clone `dev-stack/` under meta root |
| Invalid reasoning | Must be low, medium, or high |
| Wrong version | Archive runtime.yaml or git.yaml and re-run |
| No git remote | Ask operator for trunk and release branch names manually |