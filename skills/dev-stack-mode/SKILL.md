---
name: dev-stack-mode
description: Rigorous meta-workspace orchestrator. Loads .dev-stack/runtime.yaml, git.yaml, and project.yaml. A feature or bug reads the project brain, grills, asks once whether to write a spec and tasks, runs the matching playbook, then updates only brain pages the change touched. Full-meta mapping is a separate operator request. Stops before commit, push, and pull request.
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
- **Prose** (replies, summaries, notes): read **unslop** and apply it. Docs, RFCs, readmes, or landing text the operator asked you to draft → **technical-writing**.
- **Before declaring done:** prove behavior on the real artifact, not “it compiles” alone.
- **Measured numbers:** read **benchmark-checklist** and apply it before you trust or report the number.
- **Long, multi-phase, or unattended work:** read **show-me-your-work** and keep a decision log.
- **Explain plainly:** read **teach** when the operator wants to understand a change or subsystem (runs **how** and **why**).
- **Catch up across chats:** read **recall** before starting; route one specific prior session to **session-pickup.md**.
- **Recurring agent mistakes in the repo:** read **correct** when the operator asks to stop repeats (**principle-encode-lessons-in-structure**).
- **Stop before landing:** every **code** playbook and routed skill ends at proof in the working tree. Do **not** commit, **not** push, and **not** open or update a pull request unless the operator explicitly invokes **shipping** or asks you to land. **multi-phase-plan.md** only writes a plan file. **trace-forensics.md**, **investigation.md**, and **teach** stay read-only or explanatory. The operator lands work outside these playbooks.

The **Principles** section below grounds triggers named in playbooks and steps. When a step names a principle, read that leaf **`SKILL.md` in full before applying it**. In your reply, name each principle that shaped a decision and the specific choice it changed. Cite only principles whose leaf you read this session.

## Principles

Read the leaf skill in full for any principle you apply. Each entry names when it applies. Each leaf is the **principle-<title>** skill under `skills/` (sibling of this folder), with the title in kebab case, hyphens kept and other punctuation dropped, unless the entry gives its name.

**Core**

- **Laziness Protocol.** Refactoring, sizing a diff, or tempted to add abstractions, layers, or signal threading. Bias to deletion and the smallest change that solves the problem.
- **Foundational Thinking.** Before writing logic: core types and data structures, scaffold-vs-feature sequencing, what concurrent actors share.
- **Redesign from First Principles.** Integrating a new requirement into an existing design. Redesign as if it had been foundational from day one.
- **Attack the Premise.** Two or more fixes that share one premise have failed the same gate. Write the premise down and test it directly before you write another fix that assumes it.
- **Subtract Before You Add.** Sequencing an addition, refactor, or rewrite. Remove dead weight first, then build on the simpler base.
- **Minimize Reader Load.** Reviewing or shaping code that's hard to trace. Count layers and hidden state, collapse one-caller wrappers, shrink mutable scope.
- **Outcome-Oriented Execution.** Planned rewrites and migrations with explicit phase boundaries. Converge on the target architecture, don't preserve throwaway compatibility states.
- **Experience First.** Product, UX, or feature-scope tradeoffs. Choose user delight over implementation convenience.
- **Exhaust the Design Space.** A novel interaction or architectural decision with no precedent. Build 2-3 competing prototypes and compare before committing.
- **Build the Lever.** Any non-trivial work. Build the tool that does or proves it (codemod, script, generator), not by hand. The tool is the artifact a reviewer reruns.

**Architecture**

- **Model the Domain.** Writing stateful logic, or code that branches a lot or repeats a shape assumption across files. Encode the domain in a structure (state machine, typed model, table or registry, reducer, boundary, the right collection) instead of scattered conditionals.
- **Boundary Discipline.** Wiring validation, error handling, or framework adapters. Guards at system boundaries, trust internal types, keep business logic pure.
- **Type System Discipline.** Designing types or a signature in any typed language. Make illegal states unrepresentable, brand primitives, parse external data at boundaries.
- **Make Operations Idempotent.** Designing commands, lifecycle steps, or loops that run amid crashes and retries. Converge to the same end state.
- **Migrate Callers Then Delete Legacy APIs.** Introducing a new internal API while old callers exist. Migrate and delete in one wave.
- **Separate Before Serializing Shared State.** Concurrent actors might write the same file, branch, key, or object. Eliminate the sharing first.

**Verification**

- **Prove It Works.** After a task, before declaring done. Verify against the real artifact, not a proxy or "it compiles".
- **Fix Root Causes.** Debugging. Trace each symptom back to the first place the system went wrong and fix it there. A guard is a fix only when the state it handles is legitimate.
- **Sequence Work into Verifiable Units** (**principle-sequence-verifiable-units**). Multi-step work (sweeps, migrations, similar edits). Small units that each end in a check; verify each before the next; order proof (failing case before fix, baseline before treatment).
- **Test Behavior, Not Implementation.** Writing, changing, or keeping a test. Assert what the code's users can observe, so the test fails when that behavior breaks and keeps passing when only the internals change.
- **Explain the Number.** Before you measure, and before you trust or act on a measured number. Find what limits it, and rule out that it measured something other than the work you think.

**Delegation**

- **Guard the Context Window.** Context fills up: large outputs, long files, repeated reads, fan-out planning. Route bulk to delegates, keep summaries in the main thread.
- **Never Block on the Human.** Tempted to ask "should I do X?" on reversible work. Proceed, present the result, let the operator course-correct.

**Meta**

- **Encode Lessons in Structure.** You catch yourself writing the same instruction a second time. Encode it as a lint, metadata flag, runtime check, or script instead of more text.

## Autonomy

Proceed on reversible work without asking. **Pause** for irreversible actions: force-push to shared branches, deploys, data deletion, messages to customers.

“Run until done” / “don’t stop” → keep going within playbook bounds.

Say no when scope does not earn its place.

## Runtime config

Read **`<meta-root>/.dev-stack/runtime.yaml`** before routing. If missing, tell the operator to run **`setup-dev-stack`** and stop.

Also read **`<meta-root>/.dev-stack/project.yaml`** when it exists. `docs_index` is `.dev-stack/brain/README.md`. `journal` is `.dev-stack/brain/link-usage.json`. Both are relative to the meta root. The brain is the project's business logic and code, under `<meta-root>/.dev-stack/brain/`. Stories are `<meta-root>/.dev-stack/stories/<name>/`. `runtime.yaml`, `git.yaml`, and `project.yaml` stay in `<meta-root>/.dev-stack/`. If `<meta-root>/docs/brain/README.md` already exists, read it once and do not write under `docs/`. New writes go only to `<meta-root>/.dev-stack/brain/`. Do not write project pages inside the `dev-stack/` pack, and do not copy another repository's pages. In pack-in-place, do not create `.dev-stack/brain/` or `.dev-stack/stories/` in this repository.

- **`roles.planning`:** reasoning `high`, and that role's model (the stronger planning model). Use it for `project-mapping`, `grill-reqs`, `to-spec`, `to-tasks`, and the brain update after a change. Do not use a code role for those skills.
- **Code roles** `feature_refactoring`, `bug_fix`, `perf_issue`: implementation. Default reasoning is `medium`. Feature implement uses `feature_refactoring`. Bug implement uses `bug_fix`. Perf implement uses `perf_issue`.
- **`roles.judgment_prose`:** investigation, judgment, and prose-heavy replies.
- **`panels.*`:** `no_runners`, `no_judges`, `no_reviewers` — each a list of `{ reasoning, model }`. **Parallel panels are mandatory** wherever a playbook step names a panel (shape, fix, variant, or recommendation choice). Read the lists every time; list length is how many delegates to spawn in that phase. The shipped lists are 3 runners, 2 judges, and 3 reviewers.

`inherit-session` means the current chat model. It is not a copy of another role's model.

## Panels (runners → judges → reviewers)

The lead coordinator owns synthesis; panel delegates do the parallel work. Playbooks that **choose or implement a shape** run all three phases unless a step says a phase is `n/a` with reason.

Shipped seats: **3 runners write variants**, **2 judges pick**, **3 reviewers attack the winner**, and the **leading session applies the fixes**. Spawn one delegate per yaml entry, so an operator who edits the lists changes the counts. Judges and reviewers never use the implementer code-role model. Do not copy `roles.feature_refactoring`, `roles.bug_fix`, or `roles.perf_issue` onto a judge or reviewer.

### Runner phase — `panels.no_runners`

- Spawn **one fresh delegate per entry** in `panels.no_runners`, **in parallel** when outputs do not touch the same mutable paths. When they would, isolate per **principle-separate-before-serializing-shared-state** (disjoint scratch dirs, serialized attempts with saved diffs/artifacts, or separate worktrees).
- Each runner uses **only** that entry’s `reasoning` and `model` from `panels.no_runners[i]` for the delegate kickoff—not `roles.*` unless the playbook explicitly says the runner also mirrors the runtime role for task context (model/reasoning still come from the panel entry).
- `inherit-session` on a panel entry means **the session model for that runner pass**; it is still a separate delegate, not the lead reusing one implementer thread.
- Runners compete: different shapes, fixes, prototypes, or developed options per the playbook brief. Each returns a concrete deliverable (patch, plan, scratch artifact, or option write-up) plus how they verified what they could.
- **Lead picks the winning runner output** with explicit reasons before judges run. If runners tie, say so; judges break the tie.

### Judge phase — `panels.no_judges`

- After runners, spawn **one fresh delegate per entry** in `panels.no_judges`.
- Each judge uses **only** `panels.no_judges[i]` for `reasoning` and `model`. **Never** inherit the implementer or code-role model or reasoning for judges. Do not assign `roles.feature_refactoring.model`, `roles.bug_fix.model`, or `roles.perf_issue.model` to a judge.
- Judges compare runner outputs (and the lead’s provisional pick). Each returns a choice with reasons. Lead reconciles to **one** selected output for the next step.
- `inherit-session` on a judge entry is still a **separate judge pass** on the session model.

### Reviewer phase — `panels.no_reviewers`

- After judges, spawn **one fresh delegate per entry** in `panels.no_reviewers`.
- Each reviewer uses **only** `panels.no_reviewers[i]` for `reasoning` and `model`. **Never** inherit the implementer or code-role model or reasoning for reviewers. Do not assign `roles.feature_refactoring.model`, `roles.bug_fix.model`, or `roles.perf_issue.model` to a reviewer.
- Reviewers attack the chosen output for holes, missing proof, scope creep, and regressions. The **leading session applies the fixes**: it fixes, reverts, or documents open holes before the playbook continues or hands back. Applying a fix uses the playbook code role when the edit is delegated. The reviewer pass itself does not.
- `inherit-session` on a reviewer entry is still a **separate reviewer pass** on the session model.

### Panel reporting

In the reply, name how many runners, judges, and reviewers ran, the `model`/`reasoning` per entry (or “inherit-session” labeled as session model), which output won, and what reviewers flagged.

## Git policy (before the first edit)

For playbooks **feature**, **refactor**, **bug fix**, and **perf issue** only:

1. Read **`<meta-root>/.dev-stack/git.yaml`**. If missing, tell the operator to run **`setup-dev-stack`** and stop.
2. **Resolve the repo** the change belongs to: from task context, paths, or operator hint → match a key under **`repos`** (path relative to meta root). If ambiguous, **ask once** which repo.
3. In **that repo’s directory** (not the meta root unless that is the repo), **`fetch`** from its remote.
4. Load **`repos.<key>.trunk`** and **`repos.<key>.current_release`** for that repo only.
5. **Choose kind** from top-level **`kinds`**:
   - **Feature**, **refactor**, or **perf** → `kinds.feature`.
   - **Bug** → sprint bug on the release line → `kinds.bugfix`; production defect on trunk → `kinds.hotfix`. If unclear, **ask once**, then cut the branch.
6. Resolve **`cut_from`** for this repo: `trunk` → that repo’s `trunk` branch name; `current_release` → that repo’s `current_release` branch name.
7. Check out that base at its **latest** commit **in that repo**, then create the work branch using the kind’s **`branch_pattern`** (fill `{number}`, `{ticket}`, `{description}` from the task).
8. Tell the operator: repo key, base branch, new branch name, and kind. Then run the playbook.

**Investigation** and **judgment** do not require a new work branch unless the operator asks.

`git.yaml` **`pr_targets`** records where the operator may land later; playbooks do not open PRs or push.

## Delegates

You own the task; delegates investigate or patch under your brief.

- Apply **`roles.planning`** to planning delegates (`project-mapping`, `grill-reqs`, `to-spec`, `to-tasks`, brain update). Apply the playbook **code role** to implementation delegates. Apply **`roles.judgment_prose`** to investigation and prose delegates.
- **Panel runners, judges, and reviewers** use **`panels.*` entries only**, as in **Panels** above. Judges and reviewers must not reuse the implementer code role’s model or reasoning.
- **Fresh delegates** for fix rounds, panel phases, and retries unless resuming saves costly state (checkout, uncommitted work, long-running process).
- You review the diff and write the summary; do not ship delegate output unchecked.

## Writing the reply

Short declarative sentences. Lead with what changes for the user. Label claims (measured, inferred, guess). Do not hand the operator a check you could run. When a principle from **Principles** shaped a decision, name it and state the choice it changed.

## Playbooks

**Every code playbook stops before landing** (no commit, push, or PR from bug, feature, refactor, perf, visual parity, or figure-it-out execution). **Shipping** is **reserved and unused** in the orchestrator: do **not** select it or load `playbooks/shipping.md` unless the operator explicitly invokes landing; the file exists for that explicit call only.

**Match the task to one playbook below.** Open its file under `playbooks/` (kebab-case filename). **Copy numbered steps into the todo list first**, then execute.

Playbook directory:

- Meta: `dev-stack/skills/dev-stack-mode/playbooks/`
- Pack-in-place: `skills/dev-stack-mode/playbooks/`

| Playbook | Runtime role | Playbook file | Status |
|----------|--------------|---------------|--------|
| Feature | `feature_refactoring` | **`feature.md`** | **shipped** |
| Refactor | `feature_refactoring` | **`refactor.md`** | **shipped** |
| Bug fix | `bug_fix` | **`bug.md`** | **shipped** |
| Perf issue | `perf_issue` | **`perf.md`** | **shipped** |
| Investigation | `judgment_prose` | **`investigation.md`** | **shipped** |
| Judgment | `judgment_prose` | **`judgment.md`** | **shipped** |
| Prototype | `judgment_prose` | **`prototype.md`** | **shipped** |
| Figure it out | `feature_refactoring` | **`../figure-it-out/SKILL.md`** | **shipped** |
| Visual parity | `feature_refactoring` | **`visual-parity.md`** | **shipped** |
| Trace forensics | `judgment_prose` | **`trace-forensics.md`** | **shipped** |
| Session pickup | `feature_refactoring` * | **`session-pickup.md`** | **shipped** |
| Multi-phase plan | `judgment_prose` | **`multi-phase-plan.md`** | **shipped** — plan only |
| Shipping *(reserved)* | `feature_refactoring` | `shipping.md` | **unused** — orchestrator must not load; operator-only |

\*Session pickup uses `judgment_prose` when the remainder is read-only; use `feature_refactoring` when product repos need a work branch.

If the ask is only to land work (commit, push, PR), say landing is outside current playbooks and stop. If the ask is a multi-phase or stacked plan without implementation, open **multi-phase-plan.md**. If the ask is to resume one prior agent session or branch, open **session-pickup.md**. If the ask fits none of the other routes, consider **figure-it-out** (large migration, multi-part design, or audit trail) or **prototype** (cheap design fork before feature work); otherwise name the two closest playbooks (feature vs refactor when the task is structural reshape vs new behavior), ask the operator to pick, continue.

**Tell the operator:** “Playbook **&lt;name&gt;** — code role **&lt;key&gt;**.” For feature and bug, also say that planning uses **`roles.planning`**.

## Feature and bug chain

When the matched playbook is **feature** or **bug**, one run follows the order below. Copy these steps into the todo list, then copy the playbook’s own steps, then the brain update. Do **not** load `playbooks/shipping.md`. Stop before commit, push, and pull request.

Other playbooks do not run this chain. Read `<meta-root>/.dev-stack/brain/README.md` when it exists. If it is missing and `<meta-root>/docs/brain/README.md` exists, read that old index once and do not write to it. Do not start full-meta `project-mapping` unless the operator asks for that mode by name. A story never builds the whole brain.

Paths below are relative to this skill’s folder (`dev-stack-mode/`).

### 1. Branch, before the first write

Once the route is feature or bug and the target repo is known, run **Git policy** for that repo. Feature uses `kinds.feature`. A sprint bug uses `kinds.bugfix`. A production defect on trunk uses `kinds.hotfix`. If the bug kind is unclear, ask once. Brain and story files under `<meta-root>/.dev-stack/` are written on that branch when the meta root is the repo. When those files sit outside the child repo, write them at `<meta-root>/.dev-stack/` and still cut the code branch before the playbook edits code. Do not write them under `docs/` or inside the pack.

### 2. Read the brain

Read `<meta-root>/.dev-stack/brain/README.md` (`docs_index` in `project.yaml`). Use it as business logic and code context. If that file is missing and `<meta-root>/docs/brain/README.md` exists, read the old index once and do not write to it. Do not run `project-mapping`. Do not create the brain. Do not start full-meta mode. If neither index exists, say so and continue from code and tests.

Full-meta mapping is a separate request. The operator starts `project-mapping` full-meta mode on purpose. That mode interviews in rounds until architecture, business logic, and flows for the whole meta folder are in `<meta-root>/.dev-stack/brain/`. A feature or bug run never does that.

### 3. Grill

Read **`../grill-reqs/SKILL.md`** in full. Role `planning`. One change. Agree behavior, boundaries, acceptance, and the code design. Application code, tests, and configuration stay read-only. Keep that agreement. Implement uses it when spec and tasks are skipped.

### 4. Spec and tasks, ask once

Ask once whether to write them. One question covers both `to-spec` and `to-tasks`. Do not ask twice.

- **Write them.** Role `planning`. Read **`../to-spec/SKILL.md`** and write `<meta-root>/.dev-stack/stories/<spec-name>/spec.md`, then read **`../to-tasks/SKILL.md`** and write `tasks/` in that folder. On a feature, this spec and these tasks stay the contract for the medium implement model (`feature_refactoring`). Do not write them under `docs/` or inside the pack.
- **Skip them.** Write nothing. On a small bug, skipping is an expected choice. Implement, including a bug fix, follows what grill agreed.

Recommend writing them on a feature. Recommend skipping them on a small bug. Accept the operator’s answer either way.

### 5. Playbook

Read the playbook file and copy its steps. Feature uses code role `feature_refactoring`. Bug uses code role `bug_fix`. Both default to reasoning medium. That role is the implementer model. When spec and tasks exist, implement follows them. When they were skipped, implement follows the grill agreement.

The playbook step that names a panel runs **runners → judges → reviewers**: 3 runners write variants, the lead picks a provisional winner, 2 judges pick, 3 reviewers attack the winner, and the leading session applies the fixes. Judges and reviewers use only their panel entries, never the code role.

**Red then Green.** Every implementation, feature or bug, writes a failing test, runs it, then makes the change that makes it pass. A feature loads `tdd-plan` and does not stop there. A bug loads `tdd`, and that cheap failing test is required. `tdd-plan` and `tdd` stay separate.

Feature implement reads **`../implement/SKILL.md`**, which reads **`../tdd-plan/SKILL.md`** only to name the test, then writes that failing test and the change that makes it pass. It does not read **`../tdd/SKILL.md`**. Bug implement reads **`../tdd/SKILL.md`** and writes the cheap failing test before the fix. That test is required. It does not read `tdd-plan` or `implement`.

After the code is in the tree, read **`../code-review/SKILL.md`**. That pass uses a `panels.no_reviewers` entry, not the code role. The leading session applies confirmed findings. If implement already returned that review and the leading session applied the fixes, do not review a second time.

### 6. Brain pages this change touched

Read **`../project-mapping/SKILL.md`** and run only the story touch update. Role `planning`. Update pages this change touched. Do not interview. Do not remap the meta folder. If the brain has no page for the change, say so and do not build one.

### 7. Stop

Proof stays in the working tree. Do not commit, push, or open a pull request. Shipping stays unused.

## Loaded playbooks

When **`bug.md`** or **`feature.md`** applies: run **Feature and bug chain** first. The chain’s playbook step reads that file, copies its steps, and runs them under the table’s code role.

When **`refactor.md`**, **`perf.md`**, **`investigation.md`**, **`judgment.md`**, **`prototype.md`**, **`visual-parity.md`**, **`trace-forensics.md`**, **`session-pickup.md`**, or **`multi-phase-plan.md`** applies: read it fully, copy its steps to the todo list verbatim, then run them under the table’s runtime role. Do not run the feature and bug chain.

When **figure-it-out** applies: read **`../figure-it-out/SKILL.md`** fully, copy its phases to the todo list, then run under the table’s runtime role (including git policy for **`feature_refactoring`** when you touch product repos). Do not run the feature and bug chain.

When **teach**, **recall**, **tdd**, **tdd-plan**, **implement**, **code-review**, **project-mapping**, **grill-reqs**, **to-spec**, **to-tasks**, **correct**, or **show-me-your-work** is named by a step or the operator, read that skill’s **`SKILL.md`** in full before applying it. `tdd` and `tdd-plan` stay distinct.

When other playbook files ship later, same rule: read → copy steps → execute under the table’s runtime role.

## Hand back

What changed, proof, open risks. For feature and bug, state `roles.planning` and the code role. For any other playbook, state its runtime role.