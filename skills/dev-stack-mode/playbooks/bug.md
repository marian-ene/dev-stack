# Bug fix playbook

**Runtime role:** `bug_fix` from `<meta-root>/.dev-stack/runtime.yaml`

**You own this task.** Plan, review, verify. Delegate investigation and implementation to delegates when useful; stay in the lead. Apply `roles.bug_fix` for **model** and **reasoning** on each delegate.

Be scientific. Every shipped line traces to runtime evidence. Belt-and-suspenders changes that “might help” are hypotheses, not fixes—they do not ship. When evidence refutes a hypothesis, revert what it motivated. Ship the smallest change the evidence justifies, nothing more.

Copy the numbered steps below into the todo list in order.

1. **Reproduce** — Reproduce the defect yourself on the surface where users see it (app, API, CLI, job), using the project’s verification path when one exists. Do not ask the operator to reproduce unless you state a specific reason the surface cannot be driven yet—and only after you exhaust what you can run locally. If it will not fire on demand, narrow conditions, synthesize the trigger, or add temporary instrumentation until it does.

2. **Binary-search the cause** — List candidate hypotheses, then rule them out until one survives. Seed hypotheses with a trace of the affected subsystem and **regression history** from commits and prior changes. Each pass, take the split that eliminates the most remaining problem space, gather runtime evidence, and discard falsified branches. When program state is unclear, instrument or log and read output while the code runs—do not guess. For a long hunt, repeat focused passes across sessions until the mechanism is clear. Confirm the surviving **mechanism** with runtime evidence before planning the fix or running a multi-reviewer pass on the intended patch.

3. **Plan the fix** — If the change crosses a function or module boundary, settle caller usage, types, and shape **before** editing implementation. Delegate the patch to a delegate scoped to the fix; use `roles.bug_fix` from runtime.yaml.

4. **Verify on the same surface** — The original reproduction must pass. “Inconclusive” or verification on a different surface is not a pass—say so explicitly. Unit tests show branch behavior; they do not by themselves prove the user-visible bug is gone unless they encode that repro.

5. **Stage verifiable history** — Order commits so the failing reproduction (or failing test) appears before the fix in history when practical. When the bug has a **cheap local test path**, write the failing test first, then the fix. Skip test-first when the test would be expensive, integration-heavy, or unclear. Prefer small, reviewable commits that each end in a checkable state.

6. **Open for review** — Open or update a pull request with a clear title and body: what broke, root cause, fix, and verification. Land only after checks you trust have run.

## Reply

State what was broken, root cause, fix, and how you verified. Paste failing-then-passing reproduction output verbatim when you have it.