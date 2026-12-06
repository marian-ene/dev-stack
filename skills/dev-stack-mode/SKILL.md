---
name: dev-stack-mode
description: Entry orchestrator for a meta-workspace task. Requires .dev-stack/runtime.yaml from setup-dev-stack. Routes to feature_refactoring, bug_fix, or perf_issue and applies that role when delegating.
---

# dev-stack mode

Use at the start of non-trivial work when the workspace is a **meta root** (project repos plus `dev-stack/`).

## Resolve meta root

| Layout | Meta root |
|--------|-----------|
| `dev-stack/skills/dev-stack-mode/SKILL.md` exists under workspace | workspace root |
| `skills/dev-stack-mode/SKILL.md` at workspace root (pack-in-place) | workspace root |

## Step 1 — Load runtime

Read **`<meta-root>/.dev-stack/runtime.yaml`**.

- If missing: tell the operator to run **`setup-dev-stack`** first, then stop.
- If `version` is not `1`, stop and ask them to re-run setup or fix the file.
- Parse `roles` and `panels`. Panels **`no_runners`**, **`no_judges`**, **`no_reviewers`** are part of the schema for future parallel review flows; **do not invoke them in this skill version**.

## Step 2 — Understand the task

Restate the user goal and how they will know it is done. Open a todo list matched to the work.

## Step 3 — Pick playbook role

Choose **exactly one** role key from the user’s request:

| Role | Use when |
|------|----------|
| `feature_refactoring` | New behavior, extending or changing behavior with verification |
| `bug_fix` | Defect, regression, wrong output; reproduce then fix |
| `perf_issue` | Measured slowness, resource use, or latency to improve |

If the ask fits none of the three, say which two roles are closest, ask the operator to pick one, then continue.

**Tell the operator:** “Using role **&lt;key&gt;** for this task.”

## Step 4 — Apply runtime for delegation

When spawning a delegate for work under this playbook, read **`roles.<key>`** from the yaml:

| Field | Use |
|-------|-----|
| `reasoning` | Pass `low`, `medium`, or `high` to the harness when it supports a reasoning or effort level for subagents |
| `model` | If `inherit-session`, use the **same model as the current chat** (do not name a different model). If any other string, use that harness-specific slug for the delegate |

Do not use `hillclimb` or `judgment_prose` unless the operator explicitly names that kind of work; this orchestrator version only routes the three playbooks above.

## Step 5 — Execute

Work the todo list: gather evidence, change code in child repos as needed, verify against the user’s acceptance criteria. Keep replies focused on proof and outcomes.

Full playbook markdown under `dev-stack/skills/dev-stack-mode/playbooks/` may be added later; until then, apply rigorous engineering judgment for the chosen role.

## Step 6 — Hand back

Summarize what changed, what was verified, and what remains. Mention the role used.