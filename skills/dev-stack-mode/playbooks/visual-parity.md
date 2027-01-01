# Visual parity playbook

**Runtime role:** `feature_refactoring` from `<meta-root>/.dev-stack/runtime.yaml`. Use the non-fast slug. Drive the surface with **control**. Do not launch computer-use.

**You own pixel-exact equivalence.** The baseline is the spec. You do not tamper with it. Equivalence is verified by image diff, not by eye.

**Stop before landing.** This playbook ends when each in-scope component passes image diff. Do **not** commit, **not** push, and do **not** open or update a pull request.

Copy the numbered steps below into the todo list in order.

1. **Establish the baseline first** — Before any migration, capture a visual regression harness that screenshots the current component across its states, plus the target when matching two implementations. No baseline, no parity claim.

2. **Hold anti-shortcut clauses** — No harness modifications to hide diffs, no baseline tampering, no component restructuring solely to make a diff pass. If the baseline looks wrong, stop and ask; don't edit it unilaterally.

3. **Migrate one component at a time** — Parallelize only across disjoint components and files (**principle-separate-before-serializing-shared-state**). Shared primitives migrate first as a blocking phase.

4. **Verify each component** — Image diff on the matching surface via the **control** skill. A nonzero diff is a fail; investigate the pixel delta and iterate in the working tree until zero or you report a blocker.

5. **Confirm diff is zero** — Read **principle-prove-it-works** on the visual predicate.

6. **Brain touch, if needed** — When `.dev-stack/brain/README.md` exists, map touched files and areas against that index and open the owning brain pages to verify whether any observed behavior, file layout, exports, or workflow steps became stale—do not skip by assumption. Invoke `../../project-mapping/SKILL.md` (story touch update) under `roles.brain` only if checked pages are stale; do not remap. **Stop here.** Report per-component results and baseline harness location. Telemetry: the lead writes this run's one file before the final reply, per `../telemetry.md`, listing any touched brain pages in `brain_pages_touched`. This playbook is unfinished while that `run` line is missing.

## Reply

Components migrated, the diff result for each, the baseline harness location, and what's left.