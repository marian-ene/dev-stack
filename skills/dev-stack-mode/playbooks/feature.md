# Feature playbook

**Code role:** `feature_refactoring` from `<meta-root>/.dev-stack/runtime.yaml`. Default reasoning is `medium`. This is the implementer model.

**Planning already ran** in dev-stack-mode under `roles.planning` (configured reasoning, default high): read the brain, grill, then one ask about spec and tasks. Size is already recorded, and the branch is already cut only in the repos in scope. This playbook does not map the meta folder and does not build the brain. The brain index is `<meta-root>/.dev-stack/brain/README.md` (`project.yaml` `docs_index`). If that file is missing and `<meta-root>/docs/brain/README.md` exists, it was read once and is not a write target. Specs and tasks, when written, are under `<meta-root>/.dev-stack/stories/`. When spec and tasks were written, they are the contract for the configured implement model. When the operator skipped them, follow what grill agreed.

**You own the design.** Plan, review, verify. Delegate implementation when useful; stay in the lead. Apply `roles.feature_refactoring` for **model** and **reasoning** on implementation delegates. Spawn with that non-fast model and fast disabled. Judges and reviewers do not use this role.

**Stop before landing.** This playbook ends when the work is **proven** on the matching surface. Do **not** commit, do **not** push, and do **not** open or update a pull request. The orchestrator handles the optional Shipping phase.

Copy the numbered steps below into the todo list in order.

1. **Trace the subsystem** — Map the affected subsystem: entry points, data flow, and files you may touch.

2. **Name the shape (panel)** — Read the **architect** skill when this step starts, once. Run the panel for the recorded size. The procedure is `../panels.md` (from this playbook’s parent folder). S: 1 runner, 1 judge, 1 reviewer. M: 2 runners, 2 judges, 2 reviewers. L: 3 runners, 2 judges, 3 reviewers; `no_reviewers[2]` is the final review seat and the only Opus seat. Judges and reviewers use only their panel seats, never `roles.feature_refactoring`. S and M seats are non-Opus. The **leading session applies the fixes**. **Record the chosen shape** before continuing.

3. **Throughput checkpoint** — Write four todo items. A dimension that genuinely does not apply (single file, no parallel work) keeps its item with `n/a: <reason>` rather than being dropped:
   - **Blocking first steps.** Gates run before parallel implementation.
   - **Independent workstreams.** Disjoint files, services, or layers may proceed in parallel. Shared writes serialize.
   - **Shared mutable state.** Read **principle-separate-before-serializing-shared-state** and apply it. Default to splitting the target; serialize only for real invariants.
   - **Smallest safe decomposition.** If one owner is best, name why.

4. **Implement** — **Red then Green.** Every implementation, feature or bug, writes a failing test, runs it, then makes the change that makes it pass. A feature loads `tdd-plan` and does not stop there. A bug loads `tdd`, and that cheap failing test is required. `tdd-plan` and `tdd` stay separate. When the change could break distant callers or the diff is small but you do not trust it yet, read **blast-radius** and apply it before coding. Read **implement** (`../implement/SKILL.md` from the `dev-stack-mode` folder) and follow it. It loads **tdd-plan** (`../tdd-plan/SKILL.md`) only to name the test, then writes that failing test and runs it before production code, then makes the change that makes it pass. Do not stop after the plan. Do not load **tdd** (`../tdd/SKILL.md`); that skill is the bug’s cheap failing test. The spec and tasks are the contract when they exist. When the operator skipped them, the contract is the grill agreement. Delegate or implement with a tight scope: file paths, the named data shape per **principle-model-the-domain**, and success criteria. Use `roles.feature_refactoring` from runtime.yaml (reasoning medium unless the operator changed it). Spawn with that non-fast model and fast disabled. Read **principle-sequence-verifiable-units** and apply it: build one unit, verify, then the next—in the working tree only (no commit, push, or PR). When several valid shapes remain (error handling, abstraction layer, test structure), pick one with explicit tradeoffs in the reply; do not stall waiting on a nested delegate. Surgical edits; re-ground against source for upstream-derived files. Port shared-primitive improvements to all consumers and verify each.

5. **Code review** — Read **code-review** (`../code-review/SKILL.md` from the `dev-stack-mode` folder) and apply it to the diff from step 4. Use a `panels.no_reviewers` entry for model and reasoning. Do not use `roles.feature_refactoring` for this pass. The leading session applies confirmed findings. If step 4 already returned this review and the leading session applied the fixes, confirm the list is closed and do not review a second time.

6. **Verify on the matching surface** — Read **principle-prove-it-works** and apply it. The success criteria from step 4 must pass on the surface users touch. When the requirement is pixel-exact UI equivalence to a reference, read **visual-parity.md** and run under **`feature_refactoring`** instead of eyeballing. “Inconclusive” or wrong-surface is not a pass—say so explicitly. **Stop here.** Report proof; leave working tree changes unstaged or staged only if the operator asked—still no commit, push, or PR from this playbook. The orchestrator then updates only the brain pages this change touched, under `roles.brain`. Telemetry: the lead writes this run's one file before the final reply, per `../telemetry.md`. This playbook is unfinished while that `run` line is missing.

Code-coupled work (one feature, one migration) stays with a single owner using the checkpoint inline. That owner may parallelize internally after blocking steps. Parent-level parallel work is for slices that produce independent artifacts (audits, cross-subsystem investigation, competing experiments). Rewrite the checkpoint at phase boundaries; prefer a fresh owner over chained interrupts.

## Reply

State what you built, what you chose and why, the throughput checkpoint, and open decisions. Use tables for design alternatives when you compared options. Remind the operator that landing is out of scope for all current playbooks.