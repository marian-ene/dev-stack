---
name: setup-dev-stack
description: Configure dev-stack for a meta-workspace. Writes .dev-stack/runtime.yaml, git.yaml, and project.yaml. Harness-neutral. Run after cloning dev-stack into the meta root. Points at the project brain. Does not create it.
---

# Setup dev-stack

Writes at the meta root:

- **`.dev-stack/runtime.yaml`** — independent model and reasoning for each role and each individual L panel seat (maximum seats)
- **`.dev-stack/git.yaml`** — per-repo trunk and release, shared branch/PR kinds
- **`.dev-stack/project.yaml`** — points at `.dev-stack/brain/README.md` and `.dev-stack/brain/link-usage.json`. Does not create the brain.

Schemas: `examples/runtime.yaml`, `examples/git.yaml`, and `examples/project.yaml` in this repo.

A run's project output lives under `<meta-root>/.dev-stack/`: `brain/` (index, pages, link journal), `stories/<name>/`, plus `runtime.yaml`, `git.yaml`, and `project.yaml`. Nothing a run produces goes under `docs/`. The pack directory `dev-stack/` does not receive project pages. If `<meta-root>/docs/brain/` already exists, a later mode run may read it once. Setup does not copy it.

Do not ask about telemetry. Setup does not create `.dev-stack/telemetry/`. A mode run writes that folder itself.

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
- **Missing file:** use the Step 4 defaults. `planning` and `brain` are reasoning `medium`. Code roles (`feature_refactoring`, `bug_fix`, `perf_issue`) and `judgment_prose` are reasoning `medium`. Panel lists stay 3, 2, and 3 (L maximum).
- **Wrong version:** stop; archive the file before re-running.

Drop any role or panel key not in Step 4. Add `planning` and `brain` when missing. There is no `hillclimb` and no `swarm_workers`. Re-running overwrites `runtime.yaml` and `git.yaml`. It does not delete `.dev-stack/brain/` or `.dev-stack/stories/`.

## Step 2 — Baseline reasoning and map (confirm)

Adapt the setup **budget** flow to **reasoning** only (`low` | `medium` | `high`).

**(a) Ask for a baseline for code roles and panels.** Prefer `AskQuestion`. Labels:

- `medium` (fresh install default for implement; planning defaults to `medium`)
- `high` (raises code roles and panel seats; planning defaults to `medium`)
- `low` (lowers code roles and panel seats; planning defaults to `medium`)

Name the current code-role reasoning if the yaml already sets one.

**(b) Apply it.** Build a working table from the Step 4 defaults. On re-run, keep any role or panel seat the operator previously set unless they choose to reset.

- **`planning` and `brain` default to `medium`** on fresh setup; both may be customized independently. Keep their own configured values. `brain` stays a different model from implement.
- Set each **code role** (`feature_refactoring`, `bug_fix`, `perf_issue`) to the baseline, or keep its prior value. The fresh default for implement is `medium`.
- For **`judgment_prose`**, you may set reasoning one step below the baseline when baseline is `high`, if the operator agrees. Otherwise it follows the baseline. Fresh default is `medium`.
- Each **panel** seat gets its own `reasoning`. Default all seats to the baseline unless customized. Fresh default is `medium`.

**(c) Model and reasoning per role.** Show all 14 entries in a table with editable `model` and `reasoning` columns. Ask which entries to change. Allow an independent model and reasoning (`low`, `medium`, `high`) for each role and each indexed panel seat, even when other entries keep the baseline. Use the existing values on re-run. Accept any non-empty model string that does not contain `fast`, except Auto or default. Store the exact harness slug. Spawn later adds `[fast=false]`. Explain who uses each entry and why:

1. **Planning.** Who: `grill-reqs`, `to-spec`, `to-tasks`. Why: they settle behavior and the contract before any code. Default reasoning `medium` and model `inherit-session`.
2. **Brain.** Who: `project-mapping` and every brain page write or edit. Why: those pages are the project's business logic. Default reasoning `medium`; recommend a strong model (Sol or Opus) independent of implement.
3. **Implement.** Who: `feature_refactoring`, `bug_fix`, `perf_issue`. Why: the accepted issue, spec or agreement already holds the decisions, so these models write code. Ask for each role's model, offering the same slug for all as a shortcut. Default reasoning `medium`. Default model `inherit-session`.
4. **Judgment and prose.** Who: `judgment_prose`. Why: investigation, standalone review, and non-brain prose. Default reasoning `medium` and model `inherit-session`.
5. **Runners.** Who: `no_runners[0]`, `[1]`, `[2]`. Why: develop independent variants. Each may use the implement model; S and M seats remain non-Opus.
6. **Judges.** Who: `no_judges[0]`, `[1]`. Why: they pick among variants and must not use the implement model. S and M seats are non-Opus.
7. **Reviewers.** Who: `no_reviewers[0]`, `[1]`, `[2]`. Why: they attack the winner and must not use the implement model. Opus is allowed on at most one seat, and only on `no_reviewers[2]` when size is L.

**(d) Show and confirm.** Show every role and each of the L panel seats with `reasoning` and `model`. Explain that S/M/L set ceilings and that settled designs skip runners/judges, with independent review required for significant risk. See panels.md. Reasoning may escalate for concrete difficulty per models.md. Ask accept as-is or change specific entries. Validate model independence after resolving `inherit-session`. Say that every stored slug is non-fast and that a run spawns with `[fast=false]`.

## Step 3 — Validate

Every `reasoning` must be `low`, `medium`, or `high`. Every `model` must be a non-empty string. Reject fast-variant model slugs (for example `composer-2.5-fast`, including inline flow maps). Reject a whole key `fast` set to any YAML truthy value (`true`, `yes`, `on`, and quoted forms). Keys such as `breakfast` are fine. Run `scripts/check-models.sh` on the working yaml when the script is present. Fixture tests live in `tests/check-models/`.

## Step 4 — Write file

Create `<meta-root>/.dev-stack/` if needed. Overwrite **`runtime.yaml`** idempotently:

```yaml
version: 1
roles:
  planning:
    reasoning: medium
    model: <string>
  brain:
    reasoning: medium
    model: <sol-or-opus-slug>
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

Tell the operator the absolute path of **`runtime.yaml`**. Re-running replaces `runtime.yaml` and `git.yaml` only. It does not delete `.dev-stack/brain/` or `.dev-stack/stories/`.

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

A release is one sprint. Store the branch pattern and the last known release. Default pattern is `release/*`. Ask the operator to confirm or replace that pattern.

For **each** repo, discover the latest branch matching the pattern on that repo’s remote (commit date or version sort). Show the candidate. Ask confirm or pick another branch that matches the pattern. Do not hardcode a version label. That branch is the repo’s **`current_release`** and the workspace **`release.last_known`** when the repos share it. Sprint integration is `current_release`, not trunk.

If every repo shares the same release name, ask once and apply it to all unless the operator wants per-repo values. A later story confirms this release again before cutting a branch, and updates `git.yaml`.

### 6d — Shared kinds (once per meta workspace)

| Question | How |
|----------|-----|
| **Feature branch pattern** | Operator supplies (e.g. `feature/{ticket}-{description}`). Placeholders: `{ticket}`, `{description}`, `{number}`. |
| **Bugfix pattern** | Default `bugfix/{number}`; confirm or override. |
| **Hotfix pattern** | Default `hotfix/{number}`; confirm or override. |

Kinds use symbolic **`cut_from`** and **`pr_targets`**: `trunk` and `current_release` resolve **inside the repo being edited** (that repo’s `repos.<key>.trunk` and `repos.<key>.current_release`).

### 6e — Confirm table

Show:

1. **Release:** `pattern` and `last_known`. A release is one sprint.
2. **Repos:** each key with `trunk` and `current_release`.
3. **Kinds:** `feature`, `bugfix`, `hotfix` with `cut_from`, `pr_targets`, `branch_pattern` (note that `trunk` / `current_release` mean per-repo values at run time).

Ask accept or edit fields.

### 6f — Write git.yaml

```yaml
version: 1
release:
  pattern: release/*
  last_known: release/<confirmed sprint>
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

## Step 9 — Project brain pointer

Write **`<meta-root>/.dev-stack/project.yaml`**. Idempotent re-run may update it. This step records paths. It does **not** create `.dev-stack/brain/`, does not copy pages from another repository, and does not write project pages inside the `dev-stack/` pack. In pack-in-place, do not create a brain or stories in this repository.

Look for `<meta-root>/.dev-stack/brain/README.md` and, separately, `<meta-root>/docs/brain/README.md`.

- When `.dev-stack/brain/README.md` exists, tell the operator the brain is present (business logic and code).
- When only `docs/brain/README.md` exists, say a mode run may read that old brain once and that new writes go to `.dev-stack/brain/`. Do not copy it.
- When neither exists, say full-meta project-mapping, which the operator starts on purpose, creates `<meta-root>/.dev-stack/brain/README.md`. A feature or bug run only reads the brain and does not build it.

Default paths, relative to the meta root:

```yaml
version: 1
docs_index: .dev-stack/brain/README.md
journal: .dev-stack/brain/link-usage.json
```

If the operator names a different index or journal, accept it only when the path stays under `<meta-root>/.dev-stack/` and outside the `dev-stack/` pack directory. Refuse a path under `docs/` or inside the pack.

Tell the operator the absolute path of **`project.yaml`**, whether `.dev-stack/brain/README.md` is present, whether an old `docs/brain/README.md` exists, and that the pack does not hold the brain.

## Errors

| Situation | Message |
|-----------|---------|
| Pack not found | Clone `dev-stack/` under meta root |
| Invalid reasoning | Must be low, medium, or high |
| Fast model | Model slug must not contain fast. fast: true is not allowed |
| Wrong version | Archive runtime.yaml or git.yaml and re-run |
| No git remote | Ask operator for trunk and release branch names manually |
| Brain path inside the pack or under docs/ | Refuse. New brain and story writes stay under the meta root `.dev-stack/` |
