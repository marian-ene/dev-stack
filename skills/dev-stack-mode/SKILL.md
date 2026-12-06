---
name: dev-stack-mode
description: Entry orchestrator for a meta-workspace task. Requires .dev-stack/runtime.yaml. Routes to playbooks (feature, bug, perf, investigation, judgment, shipping) and applies the mapped role when delegating.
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

## Step 3 — Pick playbook and role

Choose **exactly one** playbook from the user’s request. Each playbook maps to a **runtime role key** (for `roles.<key>` in the yaml):

| Playbook | Runtime role | Use when |
|----------|--------------|----------|
| `feature_refactoring` | `feature_refactoring` | New behavior, extending or changing behavior with verification |
| `bug_fix` | `bug_fix` | Defect, regression, wrong output; follow **`playbooks/bug.md`** |
| `perf_issue` | `perf_issue` | Measured slowness, resource use, or latency to improve |
| `investigation` | `judgment_prose` | Understand and explain how or why something works; **read-only, no patch** |
| `judgment` | `judgment_prose` | Decision before build: list viable options, recommend one with reasons, **stop before implementation** |
| `shipping` | `feature_refactoring` | Finished work ready to land: commits, PR, CI; use **`feature_refactoring`** unless another role in the yaml clearly fits the ask better (e.g. bug-fix-only hotfix → `bug_fix`) |

If the ask fits none of the six, say which two playbooks are closest, ask the operator to pick one, then continue.

**Tell the operator:** “Playbook **&lt;name&gt;** — using runtime role **&lt;key&gt;**.”

## Step 4 — Apply runtime for delegation

When spawning a delegate, read **`roles.<key>`** for the role chosen in Step 3:

| Field | Use |
|-------|-----|
| `reasoning` | Pass `low`, `medium`, or `high` when the harness supports reasoning or effort for subagents |
| `model` | If `inherit-session`, use the **same model as the current chat**. Otherwise use the harness-specific slug in the yaml |

## Step 5 — Load playbook file (when defined)

Resolve the playbook directory:

- Meta layout: `dev-stack/skills/dev-stack-mode/playbooks/`
- Pack-in-place: `skills/dev-stack-mode/playbooks/`

| Playbook | File | Action |
|----------|------|--------|
| `bug_fix` | `bug.md` | Read in full. Copy its steps into the todo list verbatim order, then execute. |

Other playbooks: no file yet; execute per Step 6 bullets below.

## Step 6 — Execute

- **`bug_fix`:** Follow `playbooks/bug.md` after loading it in Step 5.
- **`investigation`:** Explore, cite evidence, deliver a clear write-up. Do **not** edit application code or open a PR.
- **`judgment`:** Enumerate options (tradeoffs, constraints), pick the better path with explicit reasoning, confirm with the operator if unclear. Do **not** implement or land changes until they ask to proceed on another playbook.
- **`shipping`:** Focus on commit hygiene, PR description, and CI status for work already done elsewhere in the todo flow.
- **Other playbooks (`feature_refactoring`, `perf_issue`):** Gather evidence, change code in child repos as needed, verify against acceptance criteria.

## Step 7 — Hand back

## Step 6 — Hand back

Summarize outcomes, verification, and what remains. State the playbook and runtime role used.