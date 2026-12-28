# Multi-phase plan playbook

**Runtime role:** `judgment_prose` from `<meta-root>/.dev-stack/runtime.yaml`. Use the non-fast slug. Never a `-fast` model.

**You own the plan, not the code.** The plan is a checklist an owner runs box by box and the operator audits from the evidence. The plan file is the deliverable. Do **not** implement product changes in this playbook.

**Landing.** This playbook may name PR or phase ids and landing order for the operator's future use. It does **not** commit, push, or open pull requests.

Copy the numbered steps below into the todo list in order.

1. **Size the ask** — When the change is one or two files with an obvious approach, skip the plan. Say so and stop.

2. **Settle open questions** — Read **prototype.md** when a design fork must be cheaply resolved before planning. Ask the operator only about a product or preference call that no run can settle.

3. **Write the plan file** — Open with what changes, phase or PR ids in intended landing order, and the dependency graph (which units are independent, which wait for which, and the files each may touch). Then one section per unit. One unit is one change with its own evidence (**principle-sequence-verifiable-units**). Each section has checkboxes for dependencies, files edited, the one change it builds, the observable result, and verification.

4. **Set the verification bar** — Tests alone are not sufficient verification. A unit is verified only when its unit, live, and perf boxes are all checked when applicable. Each live box drives the real surface with a concrete scenario and a pass predicate. Each perf box names the metric, the probe, the baseline measured first, and the number that fails. A unit that changes an interaction notes when operator review should gate merge.

5. **Hand back and stop** — Read **technical-writing** and apply it to the plan prose. Give the plan path and stop. Execution starts on the operator's explicit go.

Telemetry: the lead writes this run's one file before the final reply, per `../telemetry.md`. This playbook is unfinished while that `run` line is missing.

## Reply

The plan path, the unit ids with their dependencies, the review-gated set, and what stays unproven.