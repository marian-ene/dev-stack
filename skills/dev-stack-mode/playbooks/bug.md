# Bug fix playbook

**Code role:** `bug_fix` from `<meta-root>/.dev-stack/runtime.yaml`. Default reasoning is `medium`. This is the implementer model.

**Planning already ran** in dev-stack-mode under `roles.planning` (reasoning high): read the brain, grill, then one ask about spec and tasks. Size is already recorded, and the branch is already cut only in the repos in scope. This playbook does not map the meta folder and does not build the brain. The brain index is `<meta-root>/.dev-stack/brain/README.md` (`project.yaml` `docs_index`). If that file is missing and `<meta-root>/docs/brain/README.md` exists, it was read once and is not a write target. Specs and tasks, when written, are under `<meta-root>/.dev-stack/stories/`. On a small bug the operator may have skipped spec and tasks. The fix then follows what grill agreed. When spec and tasks exist, follow them.

**You own this task.** Plan, review, verify. Delegate investigation and implementation to delegates when useful; stay in the lead. Apply `roles.bug_fix` for **model** and **reasoning** on implementation and investigation delegates that are not panel judges or reviewers. Judges and reviewers do not use this role.

**Red then Green.** Every implementation, feature or bug, writes a failing test, runs it, then makes the change that makes it pass. A feature loads `tdd-plan` and does not stop there. A bug loads `tdd`, and that cheap failing test is required. `tdd-plan` and `tdd` stay separate. This playbook loads **tdd**. It does not load **tdd-plan** or **implement**.

**Stop before landing.** This playbook ends when the fix is **proven**. Do **not** commit, do **not** push, and do **not** open or update a pull request. The orchestrator handles the optional Shipping phase.

Be scientific. Every changed line traces to runtime evidence. Belt-and-suspenders changes that “might help” are hypotheses, not fixes—they do not apply. When evidence refutes a hypothesis, revert what it motivated. Apply the smallest change the evidence justifies, nothing more.

Copy the numbered steps below into the todo list in order.

1. **Reproduce** — Read the **control** skill and apply it. Reproduce the defect yourself on the surface where users see it (app, API, CLI, job). Do not ask the operator to reproduce unless you state a specific reason the surface cannot be driven yet—and only after you exhaust what you can run locally. If it will not fire on demand, narrow conditions, synthesize the trigger, or add temporary instrumentation until it does.

2. **Binary-search the cause** — Read **principle-fix-root-causes** and apply it. List candidate hypotheses, then rule them out until one survives. Seed hypotheses with a trace of the affected subsystem and regression history—read the **why** skill for commits and prior changes that explain when behavior shifted. Each pass, take the split that eliminates the most remaining problem space, gather runtime evidence, and discard falsified branches. When program state is unclear, instrument or log and read output while the code runs—do not guess. For a long hunt, repeat focused passes across sessions until the mechanism is clear. Confirm the surviving **mechanism** with runtime evidence before planning the fix or running a multi-reviewer pass on the intended patch.

3. **Plan the fix** — If the change crosses a function or module boundary, read the **architect** skill and apply it before editing implementation. Scope the fix brief for the panel; use `roles.bug_fix` only for non-panel investigation delegates.

4. **Apply the fix (panel)** — The contract is the spec and tasks when they were written, and the grill agreement when the operator skipped them. Run the panel for the recorded size before you treat any patch as final. The procedure is `../panels.md`. S: the lead names the fix, one reviewer, no runners or judges. M: 3 runners, 2 judges, 3 reviewers. L: 5, 3, 4, then one final review. Each runner that writes a fix reads **tdd** (`../tdd/SKILL.md` from the `dev-stack-mode` folder) once and writes the cheap failing test, runs it, then makes the change that makes it pass. That test is required. Do not skip it. Do not read **tdd-plan** or **implement**. Judges and reviewers use only their panel seats, never `roles.bug_fix`. S and M seats are non-Opus. The **leading session applies the fixes**. Keep the winning fix in the working tree. Read **principle-sequence-verifiable-units** once: one integrated check after the panel, in the working tree only (no commit, push, or PR). On S the lead writes that failing test before the fix.

5. **Code review** — Read **code-review** (`../code-review/SKILL.md` from the `dev-stack-mode` folder) and apply it to the winning diff. Use a `panels.no_reviewers` entry for model and reasoning. Do not use `roles.bug_fix` for this pass. The leading session applies confirmed findings.

6. **Verify on the same surface** — Read **principle-prove-it-works** and apply it on this surface. The original reproduction must pass. “Inconclusive” or verification on a different surface is not a pass—say so explicitly. Unit tests show branch behavior; they do not by themselves prove the user-visible bug is gone unless they encode that repro. **Stop here.** Report proof; leave working tree changes unstaged or staged only if the operator asked—still no commit, push, or PR from this playbook. The orchestrator then updates only the brain pages this change touched, under `roles.brain`. Telemetry: the lead writes this run's one file before the final reply, per `../telemetry.md`. This playbook is unfinished while that `run` line is missing.

## Reply

State what was broken, root cause, fix, and how you verified. Paste failing-then-passing reproduction output **verbatim**: first the failing run, then the passing run after the fix. If that output is missing, the playbook is not done. Remind the operator that landing is out of scope for all current playbooks.