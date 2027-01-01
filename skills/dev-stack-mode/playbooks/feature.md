# Feature playbook

**Code role:** `feature_refactoring` from `<meta-root>/.dev-stack/runtime.yaml`. Default reasoning is `medium`. This is the implementer model.

**Input.** Use the existing issue, spec/tasks or agreed requirements, recorded size and branch from dev-stack-mode. Reuse relevant brain findings.

**You own the design.** Plan, review, verify. Delegate implementation when useful; stay in the lead. Apply `roles.feature_refactoring` for **model** and **reasoning** on implementation delegates. Spawn with that non-fast model and fast disabled. Judges and reviewers do not use this role.

**Stop before landing.** This playbook ends when the work is **proven** on the matching surface. Do **not** commit, do **not** push, and do **not** open or update a pull request. The orchestrator handles the optional Shipping phase.

Copy the numbered steps below into the todo list in order.

1. **Trace the subsystem** — Map the affected subsystem: entry points, data flow, and files you may touch.

2. **Name the shape** — Reuse confirmed design. If uncertainty remains, read architect for boundary decisions and run only selected design phases per ../panels.md. Record the shape.
3. **Choose execution** — Keep one owner unless independent work provides concrete throughput benefit. Identify blockers and shared writes when parallelizing.
4. **Implement** — Follow ../implement/SKILL.md, including tdd-plan and Red–Green. Use the accepted issue/spec/agreement and existing code mechanisms. Apply blast-radius for uncertain caller impact. Delegate only scoped independent work or required role routing.
5. **Code review** — Implement handles the closing review using the decision from ../panels.md. Confirm findings are resolved; do not launch a second pass for the same diff. Significant risk requires independent review of the integrated diff and proof.
6. **Verify on the matching surface** — Read **principle-prove-it-works** and apply it. The success criteria from step 4 must pass on the surface users touch. When the requirement is pixel-exact UI equivalence to a reference, read **visual-parity.md** and run under **`feature_refactoring`** instead of eyeballing. “Inconclusive” or wrong-surface is not a pass—say so explicitly. **Stop here.** Report proof; leave working tree changes unstaged or staged only if the operator asked—still no commit, push, or PR from this playbook. The orchestrator checks owning brain pages against `.dev-stack/brain/README.md` (never skipping by assumption) and invokes `roles.brain` only for stale pages, listing them in `brain_pages_touched`. Telemetry: the lead writes this run's one file before the final reply, per `../telemetry.md`.

## Reply

State what you built, what you chose and why, and open decisions. Use tables for design alternatives when you compared options. The orchestrator handles approved Shipping.