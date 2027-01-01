# Perf issue playbook

**Runtime role:** `perf_issue` from `<meta-root>/.dev-stack/runtime.yaml`

**You own the measurement story.** Plan, review, verify the numbers. Tie every change to a measurement; do not infer performance from reading source alone. Apply `roles.perf_issue` for **model** and **reasoning** on each delegate. Spawn with that non-fast model and fast disabled.

**Scope:** Endpoint or workload performance (latency, throughput, resource use on a defined path). This is not sustained metric hillclimbing—one targeted improvement with before/after proof.

**Stop before landing.** This playbook ends when the improvement is **proven** with comparable measurements. Do **not** commit, do **not** push, and do **not** open or update a pull request. The orchestrator handles the optional Shipping phase.

Copy the numbered steps below into the todo list in order.

1. **Capture baseline** — Measure on the matching surface (endpoint, job, or workload the users hit). Capture a baseline trace or metric set you can reproduce. Read **benchmark-checklist** and **principle-explain-the-number** before you trust the baseline: name what limits the number, the noise floor, and what else the measurement could be capturing.

2. **Trace and hypothesize** — Trace the code to ground hypotheses. Do not claim a performance ceiling without running it. Try the performance mantras in order, cheapest first; when an earlier mantra meets the target, stop:
   1. Don't do it — stop work whose result nothing uses.
   2. Do it, but don't do it again.
   3. Do it less.
   4. Do it later.
   5. Do it when they're not looking.
   6. Do it concurrently.
   7. Do it cheaper.

3. **Implement and remeasure** — Plan the fix from the trace. If the change crosses a function or module boundary, settle caller usage, types, and shape **before** editing. Delegate or implement with a tight scope; use `roles.perf_issue` from runtime.yaml. Spawn with that non-fast model and fast disabled. Read **principle-sequence-verifiable-units** and apply it: one attempt, verify with measurement, then the next—in the working tree only (no commit, push, or PR). Capture a post-fix trace or metric set with the same procedure as the baseline. Review the integrated diff and proof per ../panels.md, independently for significant risk.

4. **Parse and compare** — Parse and compare artifacts (logs, profiles, JSON exports, sqlite diffs, or your recorded metrics). Reuse the baseline criteria for the delta. “Inconclusive” or wrong-surface comparison is not a pass—say so explicitly.

5. **Verify improvement** — Read **principle-prove-it-works** and apply it: the post-fix measurement must show the intended improvement on the same surface and workload as the baseline.

6. **Brain touch, if needed** — When `.dev-stack/brain/README.md` exists, map touched files and areas against that index and open the owning brain pages to verify whether any observed behavior, file layout, exports, or workflow steps became stale—do not skip by assumption. Invoke `../../project-mapping/SKILL.md` (story touch update) under `roles.brain` only if checked pages are stale; do not remap. **Stop here.** Report proof; leave working tree changes unstaged or staged only if the operator asked—still no commit, push, or PR from this playbook. Telemetry: the lead writes this run's one file before the final reply, per `../telemetry.md`, listing any touched brain pages in `brain_pages_touched`. This playbook is unfinished while that `run` line is missing.

## Reply

State baseline number, post-fix number, delta, how you measured (workload, iterations, limiter), and where the artifacts live in the working tree. Remind the operator that landing is out of scope for all current playbooks.