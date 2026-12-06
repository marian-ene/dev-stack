---
name: dev-stack-mode
description: Rigorous meta-workspace orchestrator. Loads .dev-stack/runtime.yaml and git.yaml, prepares branches, matches a playbook, applies runtime roles when delegating.
disable-model-invocation: true
---

# dev-stack mode

Bundled skills live at `../<name>/SKILL.md` from this file when present. Put this folder’s **absolute path** in every delegate kickoff.

Use at the **meta root** (project repos plus `dev-stack/`, or this repo when pack-in-place).

## Resolve meta root

| Layout | Meta root |
|--------|-----------|
| `dev-stack/skills/dev-stack-mode/SKILL.md` under workspace | workspace root |
| `skills/dev-stack-mode/SKILL.md` at workspace root | workspace root |

## Non-negotiables

- **First message:** restate the user’s goal and the smallest change that meets it, then proceed. Open delegate briefs and final reports with the goal.
- **Starting a delegate:** first kickoff line `Read <path>/worker.md before anything else.`, `<path>` = absolute path of this skill’s folder. Include the goal and task; include this SKILL path for context.
- **Code:** name the data shape first. Across a boundary, settle usage and types before implementation.
- **Prose** (replies, PR text, commit messages): clear and evidence-backed; cut filler.
- **Before declaring done:** prove behavior on the real artifact, not “it compiles” alone.
- **Measured numbers:** say what limits the number and whether it measures the work you think.
- **PR / land work:** use the **shipping** route when status is “get it merged”. The **bug_fix** playbook never commits or opens a PR.

Principle skills may ship under `dev-stack/skills/principles/` later; when present, read a leaf before applying it and name it in the reply if it changed a decision.

## Autonomy

Proceed on reversible work without asking. **Pause** for irreversible actions: force-push to shared branches, deploys, data deletion, messages to customers.

“Run until done” / “don’t stop” → keep going within playbook bounds.

Say no when scope does not earn its place.

## Runtime config

Read **`<meta-root>/.dev-stack/runtime.yaml`** before routing. If missing, tell the operator to run **`setup-dev-stack`** and stop.

- **`roles.*`:** `reasoning` (`low` | `medium` | `high`), `model` (`inherit-session` = current chat model).
- **`panels.*`:** documented for future arena/review flows; **do not fan out panels in this skill version**.

Code playbooks use `feature_refactoring`, `bug_fix`, or `perf_issue`. Investigation, judgment, and prose-heavy replies use `judgment_prose`.

## Git policy (before the first edit)

For playbooks **feature / refactoring**, **bug fix**, and **perf issue** only:

1. Read **`<meta-root>/.dev-stack/git.yaml`**. If missing, tell the operator to run **`setup-dev-stack`** and stop.
2. **Resolve the repo** the change belongs to: from task context, paths, or operator hint → match a key under **`repos`** (path relative to meta root). If ambiguous, **ask once** which repo.
3. In **that repo’s directory** (not the meta root unless that is the repo), **`fetch`** from its remote.
4. Load **`repos.<key>.trunk`** and **`repos.<key>.current_release`** for that repo only.
5. **Choose kind** from top-level **`kinds`**:
   - **Feature** or **perf** → `kinds.feature`.
   - **Bug** → sprint bug on the release line → `kinds.bugfix`; production defect on trunk → `kinds.hotfix`. If unclear, **ask once**, then cut the branch.
6. Resolve **`cut_from`** for this repo: `trunk` → that repo’s `trunk` branch name; `current_release` → that repo’s `current_release` branch name.
7. Check out that base at its **latest** commit **in that repo**, then create the work branch using the kind’s **`branch_pattern`** (fill `{number}`, `{ticket}`, `{description}` from the task).
8. Tell the operator: repo key, base branch, new branch name, and kind. Then run the playbook.

**Investigation** and **judgment** do not require a new work branch unless the operator asks.

**Shipping** (after work exists): same repo key and **`git.yaml`**. For the kind used, map each symbolic entry in **`pr_targets`** to that repo’s branch names (`trunk` → `repos.<key>.trunk`, `current_release` → `repos.<key>.current_release`). Open or update PRs to those branches in **that repo**:

- **Hotfix:** that repo’s trunk **and** that repo’s current release.
- **Bugfix / feature:** that repo’s current release unless the operator overrides.

The bug playbook still must not commit, push, or open a PR; shipping owns landing.

## Delegates

You own the task; delegates investigate or patch under your brief.

- Apply **`roles.<key>`** from the yaml for each delegate (`reasoning` + `model`).
- **Fresh delegates** for fix rounds and retries unless resuming saves costly state (checkout, uncommitted work, long-running process).
- You review the diff and write the summary; do not ship delegate output unchecked.

## Writing the reply

Short declarative sentences. Lead with what changes for the user. Label claims (measured, inferred, guess). Do not hand the operator a check you could run.

## Playbooks

**Match the task to one playbook below.** Open its file under `playbooks/` (kebab-case filename). **Copy numbered steps into the todo list first**, then execute.

Playbook directory:

- Meta: `dev-stack/skills/dev-stack-mode/playbooks/`
- Pack-in-place: `skills/dev-stack-mode/playbooks/`

| Playbook | Runtime role | Playbook file | Status |
|----------|--------------|---------------|--------|
| Feature / refactoring | `feature_refactoring` | `feature.md` | not shipped; execute with shape-first build + verify |
| Bug fix | `bug_fix` | **`bug.md`** | **shipped** |
| Perf issue | `perf_issue` | `perf-issue.md` | not shipped; measure baseline, then improve |
| Investigation | `judgment_prose` | `investigation.md` | not shipped; read-only explain |
| Judgment | `judgment_prose` | *(inline)* | options + recommendation; stop before code |
| Shipping | `feature_refactoring` | `shipping.md` | not shipped; commits, PR, CI |

If the ask fits none of the six, name the two closest playbooks, ask the operator to pick, continue.

**Tell the operator:** “Playbook **&lt;name&gt;** — runtime role **&lt;key&gt;**.”

### Inline: judgment (no file yet)

List viable options with tradeoffs, recommend one with reasons, confirm if unclear. Do not implement until the operator asks to continue on another playbook.

### Inline: investigation (until `investigation.md` ships)

Explore read-only; cite evidence; no patch, no PR.

### Inline: shipping (until `shipping.md` ships)

Land finished work: commits, PR body, CI. Resolve the **same repo key** as the work, then read **`git.yaml`** **`pr_targets`** for that repo’s branch names (hotfix → that repo’s trunk + current release; sprint bugfix/feature → that repo’s current release). Use runtime role **`feature_refactoring`** unless the operator names hotfix landing explicitly.

### Loaded playbooks

When **`bug.md`** applies: read it fully, copy its steps to the todo list verbatim, then run them under role **`bug_fix`**.

When other playbook files ship later, same rule: read → copy steps → execute under the table’s runtime role.

## Hand back

What changed, proof, open risks. State playbook and runtime role used.