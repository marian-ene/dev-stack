# Refactor playbook

**Runtime role:** `feature_refactoring` from `<meta-root>/.dev-stack/runtime.yaml`

**You own the contract. The structure changes. The behavior does not.** Distinct from **feature** (adds behavior) and **bug fix** (corrects behavior). Apply `roles.feature_refactoring` for **model** and **reasoning** on each delegate. Spawn with that non-fast model and fast disabled.

**Stop before landing.** This playbook ends when behavior is **proven** unchanged (and reader load justified). Do **not** commit, do **not** push, and do **not** open or update a pull request. The orchestrator handles the optional Shipping phase.

If cleanup reveals missing feature work or a real defect, finish the structural refactor against the pin first, then route follow-up work to **feature.md** or **bug.md**—do not mix new behavior or bug fixes into this reshape. Focused-to-medium structural change belongs here; if the work is large or cross-cutting, stop and tell the operator before continuing.

Copy the numbered steps below into the todo list in order.

1. **Pin the behavior contract** — Trace the affected subsystem to learn the contract, then write a characterization test, snapshot, or equivalence harness that captures current behavior before any structure moves. If the area has no coverage, write the pin before touching structure. Type check and lint are not a pin.

2. **Name the missing structure** — Read **principle-model-the-domain** and apply it. Boring code stays when the shape is already clear and local. The reshape must delete branches or invalid states, not add indirection.

3. **Name the target shape** — Reuse known architecture; read architect for unsettled boundaries and apply only selected design phases from ../panels.md. Record the target shape.

4. **Subtract before you add** — Delete dead code, collapse one-caller wrappers, drop redundant validators, and remove orphan references before introducing the new shape. Read **principle-subtract-before-you-add** and **principle-laziness-protocol** and apply them. A speculative cleanup that “might help” gets reverted.

5. **Move in behavior-preserving steps** — When the reshape crosses module boundaries or deletes symbols others might call, read **blast-radius** and apply it before the next slice. Read **principle-sequence-verifiable-units** and apply it: one slice, verify the pin stays green, then the next—in the working tree only (no commit, push, or PR). For API reshapes, read **principle-migrate-callers-then-delete-legacy-apis** and apply it: migrate every caller and delete the old API in the same wave—no compatibility shims, no parallel old-and-new paths. Spot-check every rename against the actual files; renames silently miss usages in strings, prose, and back-references. Delegate or implement mechanical edits with a tight scope (file paths, names being moved, behavior to hold) and `roles.feature_refactoring` from runtime.yaml. Spawn with that non-fast model and fast disabled.

6. **Prove behavior unchanged** — Read **principle-prove-it-works** and apply it on the real artifact, not “it compiles.” For larger reshapes, run an equivalence check: a script that diffs old-vs-new outputs, a recorded baseline replayed against the new code, or a smoke run via the **control** skill on the matching surface users touch.

7. **Review and confirm reader load** — Apply ../panels.md to review the integrated diff and proof, independently for significant risk. Read **principle-minimize-reader-load** and apply it. If the diff does not lower reader load somewhere, revert it.

8. **Brain touch, if needed** — When `.dev-stack/brain/README.md` exists, map touched files and areas against that index and open the owning brain pages to verify whether any observed behavior, file layout, exports, or workflow steps became stale—do not skip by assumption. Invoke `../../project-mapping/SKILL.md` (story touch update) under `roles.brain` only if checked pages are stale; do not remap. **Stop here.** Report proof; leave working tree changes unstaged or staged only if the operator asked—still no commit, push, or PR from this playbook. Telemetry: the lead writes this run's one file before the final reply, per `../telemetry.md`, listing any touched brain pages in `brain_pages_touched`. This playbook is unfinished while that `run` line is missing.

## Reply

State the structure that changed, the pin you held it against, the equivalence proof, the reader-load delta, and what you reverted. Confirm no new behavior was added. Remind the operator that landing is out of scope for all current playbooks.