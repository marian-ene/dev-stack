---
name: dev-stack-mode
description: Rigorous meta-workspace orchestrator. Feature and bug runs read the brain, grill, ask once about spec and tasks, size the task, confirm the release, then cut a branch only in the repos in scope. Shipping requires explicit opt-in.
disable-model-invocation: true
---

# dev-stack mode

Use at the **meta root**. This folder’s absolute path is `<mode>`.

| Layout | Meta root |
|--------|-----------|
| `dev-stack/skills/dev-stack-mode/SKILL.md` under the workspace | workspace root |
| `skills/dev-stack-mode/SKILL.md` at the workspace root | workspace root |

Read a skill when its phase starts, at most once. Do not preload the catalog.

## Non-negotiables

- Restate the goal and the smallest change that meets it, then proceed.
- **Delegates.** First kickoff line: `Read <mode>/worker.md before anything else.` Second line: the telemetry file path from [telemetry.md](telemetry.md). Attach `<meta>/.dev-stack/stories/<id>/context.md`. Attach a SKILL.md, a playbook, or a brain page only when a concrete finding needs that file. Spawn with the seat’s non-fast model and fast disabled, per [models.md](models.md). Do not launch built-in explore or computer-use.
- **Telemetry.** At the start, pick one new file under `<meta>/.dev-stack/telemetry/`. Read [telemetry.md](telemetry.md) once. Before the final reply, append the `run` line. A run without that line is not finished. Do not read the folder back.
- **Code.** Name the data shape first. Across a boundary, settle usage and types before implementation.
- **Red then Green.** Every implementation writes a failing test, runs it, then makes the change that makes it pass. A feature loads `tdd-plan` and does not stop there. A bug loads `tdd`, and that cheap failing test is required. The two skills stay separate. Before Red, verify the test project path exists.
- **Shipping is opt-in.** The lead runs [Shipping](#shipping) only with the operator's explicit approval for the work in scope. Implementation and review finish before commit, push, or PR.
- **Prose.** Read `../unslop/SKILL.md` once before the reply the operator will read. Drafts the operator asked for use `../technical-writing/SKILL.md` once.
- **Brain and stories** live under `<meta>/.dev-stack/`. Do not write them under `docs/` or inside the `dev-stack/` pack. If `docs/brain/README.md` exists, read it once.
- **Judges and reviewers** never use a code-role model. Panel counts and the Opus rule are in [panels.md](panels.md).
- **No fast models.** Never use a `-fast` slug or fast mode. Every spawn passes an explicit non-fast model and fast disabled (`"false"` where the platform expects a string). If that model is unavailable, stop and report. Do not fall back to fast. See [models.md](models.md).
- **TOON** is only for agent-to-agent handoffs. See [toon.md](toon.md). Brain pages and specs stay prose.
- A principle leaf is read when a step names it, once. Name the principle and the choice it changed. Cite only a leaf you read.

## Principles

Leaf name is `principle-<title>` under `skills/`, kebab case. Read that file when you apply it.

Core: laziness-protocol, foundational-thinking, redesign-from-first-principles, attack-the-premise, subtract-before-you-add, minimize-reader-load, outcome-oriented-execution, experience-first, exhaust-the-design-space, build-the-lever.

Architecture: model-the-domain, boundary-discipline, type-system-discipline, make-operations-idempotent, migrate-callers-then-delete-legacy-apis, separate-before-serializing-shared-state.

Verification: prove-it-works, fix-root-causes, sequence-verifiable-units, test-behavior-not-implementation, explain-the-number.

Delegation: guard-the-context-window, never-block-on-the-human.

Meta: encode-lessons-in-structure.

## Runtime

Read `<meta>/.dev-stack/runtime.yaml`. If it is missing, tell the operator to run **setup-dev-stack** and stop. Then apply [models.md](models.md): reject any `model` that contains `fast` or any `fast: true`. Run `../setup-dev-stack/scripts/check-models.sh` on that file when the script is present.

Also read `project.yaml` when it exists. `docs_index` is `.dev-stack/brain/README.md`. `journal` is `.dev-stack/brain/link-usage.json`.

- **`roles.planning`** — grill, to-spec, to-tasks. Default reasoning high.
- **`roles.brain`** — project-mapping and every brain page write or edit. Independent model and reasoning chosen at setup (Sol or Opus recommended).
- **Code roles** `feature_refactoring`, `bug_fix`, `perf_issue` — implement. Default reasoning medium.
- **`roles.judgment_prose`** — investigation and prose that is not a brain page.
- **`panels.*`** — L lists (3 runners, 2 judges, 3 reviewers). Size takes the first N seats per [panels.md](panels.md).
- Every role and panel seat has independent `model` and `reasoning` settings. Resolve and enforce them before performing that role's work, using [models.md](models.md). Lead-only instructions concern orchestration; substantive work uses its assigned role.

`inherit-session` means the original operator chat model. It is not a copy of another role or the model of the current delegate. Resolve it to that chat’s slug before spawn. If the slug is fast, stop and report.

## Lazy load

| Phase | Read once |
|-------|-----------|
| Run start | `telemetry.md`, `models.md` |
| Grill | `../grill-reqs/SKILL.md` |
| Spec, if the operator says yes | `../to-spec/SKILL.md` then `../to-tasks/SKILL.md` |
| Panel | `panels.md` |
| Feature implement | `../implement/SKILL.md`, which then reads `../tdd-plan/SKILL.md` |
| Bug fix | `../tdd/SKILL.md` |
| Code review | `../code-review/SKILL.md` |
| Brain touch or full-meta | `../project-mapping/SKILL.md` under `roles.brain` |
| Shipping, after approval and proof | `playbooks/shipping.md` |
| Named principle, unslop, teach, recall, correct, show-me-your-work | that skill, when the step starts |

## Feature and bug chain

Other playbooks do not run this chain. They read the brain index when it exists and do not start full-meta mapping.

1. **Read the brain.** `<meta>/.dev-stack/brain/README.md`, or `docs/brain/README.md` once if that is all that exists. Do not create the brain. Full-meta mapping is a separate operator request and writes only under `.dev-stack/brain/` with `roles.brain`.
2. **Grill.** `roles.planning`. One change. Code stays read-only. Page edits, if any, use `roles.brain`. Keep the agreement for implement when spec and tasks are skipped.
3. **Spec and tasks, one ask.** Recommend yes on a feature, skip on a small bug. Yes writes `.dev-stack/stories/<id>/spec.md` and `tasks/` under `roles.planning`. Each task states proof: surface, what is real vs mocked, exact assertions. No writes under `docs/`.
4. **Size, before any git action.** S, M, or L by [panels.md](panels.md). Append a `sizing` row to `.dev-stack/stories/<id>/decisions.tsv`: decision is S, M, or L, why is the signal that set it, evidence is the five signals. Write `context.md` once, under 150 lines.
5. **Release, then branch.** A release is one sprint. Confirm `git.yaml` `release.last_known` with the operator and update `release.last_known` and `repos.<key>.current_release` for repos in scope. Then cut the branch only in repos the spec names, or the grill agreement when the spec was skipped. Feature uses `kinds.feature`. A sprint bug uses `kinds.bugfix`. A production defect on trunk uses `kinds.hotfix`; ask once if unclear. Refactor and perf still use Git policy below, and they confirm the release before the cut.
6. **Playbook.** Feature code role `feature_refactoring`. Bug code role `bug_fix`. Panels follow the size. Red then Green. Code review uses a reviewer seat, not the code role. The leading session applies the fixes.
7. **Brain touch.** `roles.brain`. Only pages this change touched. Do not remap.
8. **Shipping decision.** Follow [Shipping](#shipping). Append a `close` row with the Shipping outcome as the decision, configured vs actual model for the lead and each delegate as evidence, and match or mismatch as the result. Actual is the harness slug that ran. Append the telemetry `run` line before the final reply.

## Shipping

Read the operator's Shipping choice at kickoff and honor any later change to it. The choice applies to the work in scope for this run.

Shipping ends when the PRs are open or updated. Merge is the operator's responsibility.

- If the operator asks for Shipping up front, finish the implementation and verification first, then run Shipping without asking again.
- If the operator asks to skip Shipping, leave the work in the working tree and close the run without asking.
- If the operator gave no preference, ask once after the work is proven and any required brain update is done: “Run Shipping now to commit and push the work and open or update the PRs?” Wait for an explicit yes before proceeding. A no leaves the work in the working tree.

Use this decision after a feature, bug, refactor, or perf run passes its required verification. A failed or inconclusive result blocks Shipping. Read `playbooks/shipping.md` only when there is both approval and proof. When Shipping follows implementation in the same run, use the same telemetry file and close the run after Shipping reports its outcome.

An explicit Shipping-only request routes directly to `playbooks/shipping.md` for the finished work. Resolve the intended repo and branch and check the existing proof before any Git or PR write. Ask only for scope that cannot be determined from the request and workspace. This route also works after an earlier run ended without Shipping.

## Git policy

For refactor and perf, run this before the first edit. For feature and bug, run it only at chain step 5.

1. Read `<meta>/.dev-stack/git.yaml`. If missing, stop and ask for setup.
2. Match the repo to a `repos` key. If ambiguous, ask once.
3. Fetch. Confirm the current release with the operator. Update `release.last_known` and that repo’s `current_release`. A release is one sprint.
4. Feature, refactor, or perf → `kinds.feature`. Sprint bug → `kinds.bugfix`. Production defect on trunk → `kinds.hotfix`.
5. `cut_from: trunk` uses that repo’s trunk. `cut_from: current_release` uses the confirmed release branch. Create the work branch from `branch_pattern`.
6. Say the repo, base, branch name, and kind.

Investigation and judgment do not cut a branch unless the operator asks. Shipping reads `pr_targets` when resolving the base branch for each PR.

## Playbooks

Match a primary file under `playbooks/`. Copy its steps, then run them. Tell the operator the playbook name and the code role. When implementation is the primary playbook, apply the Shipping decision after it returns. Use one telemetry file for the run, including any Shipping phase.

| Playbook | Code or runtime role | File |
|----------|----------------------|------|
| Feature | `feature_refactoring` | `feature.md` |
| Refactor | `feature_refactoring` | `refactor.md` |
| Bug fix | `bug_fix` | `bug.md` |
| Perf issue | `perf_issue` | `perf.md` |
| Investigation | `judgment_prose` | `investigation.md` |
| Judgment | `judgment_prose` | `judgment.md` |
| Prototype | `judgment_prose` | `prototype.md` |
| Figure it out | `feature_refactoring` | `../figure-it-out/SKILL.md` |
| Visual parity | `feature_refactoring` | `visual-parity.md` |
| Trace forensics | `judgment_prose` | `trace-forensics.md` |
| Session pickup | `feature_refactoring` or `judgment_prose` | `session-pickup.md` |
| Multi-phase plan | `judgment_prose` | `multi-phase-plan.md` |
| Shipping | code role that produced the change | `shipping.md` |

Session pickup uses `judgment_prose` when the rest is read-only. A plan with no implementation opens `multi-phase-plan.md`. Resuming one prior session opens `session-pickup.md`. If nothing else fits, ask the operator to pick between the two closest playbooks.

## Data investigation

One owner. One precise question. At most 6 read-only queries. Stop after 2 failures. Then use source, mappings, and tests.

## Reply

Append this run's telemetry `run` line first. Do not send the reply while that line is missing. State what changed, the proof, and open risks. State configured vs actual model for the lead and each delegate. Actual is the harness slug that ran, not the configured name. Flag a mismatch. For a feature or bug, name `roles.planning`, `roles.brain`, the code role, and the size. Do not summarize `.dev-stack/telemetry/`.
