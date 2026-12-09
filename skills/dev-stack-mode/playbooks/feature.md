# Feature playbook

**Runtime role:** `feature_refactoring` from `<meta-root>/.dev-stack/runtime.yaml`

**You own the design.** Plan, review, verify. Delegate implementation when useful; stay in the lead. Apply `roles.feature_refactoring` for **model** and **reasoning** on each delegate.

**Stop before landing.** This playbook ends when the work is **proven** on the matching surface. Do **not** commit, do **not** push, and do **not** open or update a pull request. The operator lands work outside playbooks.

Copy the numbered steps below into the todo list in order.

1. **Trace the subsystem** — Map the affected subsystem: entry points, data flow, and files you may touch.

2. **Name the shape (panel)** — Read the **architect** skill and apply it to frame the decision. Run **runners → judges → reviewers** per **dev-stack-mode** Panels: each runner in `panels.no_runners` proposes and optionally sketches a distinct data shape (state machine vs scattered booleans, registry vs branching, typed model vs repeated assumptions) with the smallest proof they can run; lead picks; judges in `panels.no_judges` compare runner outputs (not the implementer role’s model); reviewers in `panels.no_reviewers` hole-check the winner. **Record the chosen shape** before continuing.

3. **Throughput checkpoint** — Write four todo items. A dimension that genuinely does not apply (single file, no parallel work) keeps its item with `n/a: <reason>` rather than being dropped:
   - **Blocking first steps.** Gates run before parallel implementation.
   - **Independent workstreams.** Disjoint files, services, or layers may proceed in parallel. Shared writes serialize.
   - **Shared mutable state.** Read **principle-separate-before-serializing-shared-state** and apply it. Default to splitting the target; serialize only for real invariants.
   - **Smallest safe decomposition.** If one owner is best, name why.

4. **Implement** — When the change could break distant callers or the diff is small but you do not trust it yet, read **blast-radius** and apply it before coding. Delegate or implement with a tight scope: file paths, the named data shape per **principle-model-the-domain**, and success criteria. Use `roles.feature_refactoring` from runtime.yaml. Read **principle-sequence-verifiable-units** and apply it: build one unit, verify, then the next—in the working tree only (no commit, push, or PR). When several valid shapes remain (error handling, abstraction layer, test structure), pick one with explicit tradeoffs in the reply; do not stall waiting on a nested delegate. Surgical edits; re-ground against source for upstream-derived files. Port shared-primitive improvements to all consumers and verify each.

5. **Verify on the matching surface** — Read **principle-prove-it-works** and apply it. The success criteria from step 4 must pass on the surface users touch. When the requirement is pixel-exact UI equivalence to a reference, read **visual-parity.md** and run under **`feature_refactoring`** instead of eyeballing. “Inconclusive” or wrong-surface is not a pass—say so explicitly. **Stop here.** Report proof; leave working tree changes unstaged or staged only if the operator asked—still no commit, push, or PR from this playbook.

Code-coupled work (one feature, one migration) stays with a single owner using the checkpoint inline. That owner may parallelize internally after blocking steps. Parent-level parallel work is for slices that produce independent artifacts (audits, cross-subsystem investigation, competing experiments). Rewrite the checkpoint at phase boundaries; prefer a fresh owner over chained interrupts.

## Reply

State what you built, what you chose and why, the throughput checkpoint, and open decisions. Use tables for design alternatives when you compared options. Remind the operator that landing is out of scope for all current playbooks.