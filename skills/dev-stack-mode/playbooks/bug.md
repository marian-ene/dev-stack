# Bug fix playbook

**Runtime role:** `bug_fix` from `<meta-root>/.dev-stack/runtime.yaml`

**You own this task.** Plan, review, verify. Delegate investigation and implementation to delegates when useful; stay in the lead. Apply `roles.bug_fix` for **model** and **reasoning** on each delegate.

**Stop before landing.** This playbook ends when the fix is **proven**. Do **not** commit, do **not** push, and do **not** open or update a pull request. The operator lands work outside playbooks.

Be scientific. Every changed line traces to runtime evidence. Belt-and-suspenders changes that “might help” are hypotheses, not fixes—they do not apply. When evidence refutes a hypothesis, revert what it motivated. Apply the smallest change the evidence justifies, nothing more.

Copy the numbered steps below into the todo list in order.

1. **Reproduce** — Read the **control** skill and apply it. Reproduce the defect yourself on the surface where users see it (app, API, CLI, job). Do not ask the operator to reproduce unless you state a specific reason the surface cannot be driven yet—and only after you exhaust what you can run locally. If it will not fire on demand, narrow conditions, synthesize the trigger, or add temporary instrumentation until it does.

2. **Binary-search the cause** — Read **principle-fix-root-causes** and apply it. List candidate hypotheses, then rule them out until one survives. Seed hypotheses with a trace of the affected subsystem and regression history—read the **why** skill for commits and prior changes that explain when behavior shifted. Each pass, take the split that eliminates the most remaining problem space, gather runtime evidence, and discard falsified branches. When program state is unclear, instrument or log and read output while the code runs—do not guess. For a long hunt, repeat focused passes across sessions until the mechanism is clear. Confirm the surviving **mechanism** with runtime evidence before planning the fix or running a multi-reviewer pass on the intended patch.

3. **Plan the fix** — If the change crosses a function or module boundary, read the **architect** skill and apply it before editing implementation. Scope the fix brief for the panel; use `roles.bug_fix` only for non-panel investigation delegates.

4. **Apply the fix (panel)** — Run **runners → judges → reviewers** per **dev-stack-mode** Panels before you treat any patch as final: each runner in `panels.no_runners` implements a competing fix at the root cause (read **tdd** when applicable); lead picks with reasons; judges in `panels.no_judges` compare outputs using **only** their panel entry models; reviewers in `panels.no_reviewers` attack the chosen patch. Keep the winning fix in the working tree. Read **principle-sequence-verifiable-units**: one integrated check after the panel, in the working tree only (no commit, push, or PR).

5. **Verify on the same surface** — Read **principle-prove-it-works** and apply it on this surface. The original reproduction must pass. “Inconclusive” or verification on a different surface is not a pass—say so explicitly. Unit tests show branch behavior; they do not by themselves prove the user-visible bug is gone unless they encode that repro. **Stop here.** Report proof; leave working tree changes unstaged or staged only if the operator asked—still no commit, push, or PR from this playbook.

## Reply

State what was broken, root cause, fix, and how you verified. Paste failing-then-passing reproduction output **verbatim**: first the failing run, then the passing run after the fix. If that output is missing, the playbook is not done. Remind the operator that landing is out of scope for all current playbooks.