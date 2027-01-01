---
name: figure-it-out
description: "Design an auditable playbook when no narrower one fits: a large migration, an ambitious multi-part change, or work a human reviews after stepping away. Scales rigor to the task, runs a hypothesis loop, and logs decisions. Use for 'figure it out' when no shipped playbook matches."
disable-model-invocation: true
---

# Figure it out

When the task matches no shipped playbook, design one. The deliverable before bulk code is the workflow itself: a sequence of phases that scales rigor to the task, runs the scientific method, and leaves a decision trail a human can audit after stepping away.

**Stop before landing.** Phases end at proof in the working tree unless the operator explicitly asks to land work outside playbooks.

## Start

Open a todolist whose first item is to read the **Principles** section of **dev-stack-mode**. Then add the phases below as todos.

## Phase A: Frame

Ground first, then commit. Don't start the run until you can state:

- The definition of done as a falsifiable predicate (**principle-prove-it-works**).
- Scope, quantified: rough units and effort, plus the blockers grounding surfaced.
- The rigor level, biased high. One-way doors and high blast radius get more. Reversible low-stakes steps get less. Rigor is gates and artifacts, not "try harder".

Present the framing and tradeoffs before committing to a long run. Reversible work proceeds (**principle-never-block-on-the-human**), but a multi-hour run earns one checkpoint.

## Phase B: Design the workflow

Decompose into atomic, independently verifiable units. Sequence riskiest-unknown-first. Scaffold and verification come before features (**principle-foundational-thinking**).

- Build or wire the verification harness before the work, with the baseline captured from the pre-change state, so checks read as "old value vs new value". When no harness exists, read **create-verification-skill** or use **control** on the matching surface.
- For one-way-door design decisions, read **architect** once the shape is still open. Skip it for mechanical work whose shape is already concrete. A second pass over a settled design is over-engineering (**principle-laziness-protocol**). When blast radius is high, read **blast-radius** before committing to the design.
- Decide what fans out. Parallelize only across seams, with disjoint files or delegates and **principle-separate-before-serializing-shared-state**. Give each delegate **`roles.feature_refactoring`** or **`roles.judgment_prose`** from runtime.yaml as appropriate. Spawn with that non-fast model and fast disabled. Don't over-fan.
- Write the designed phase list down. That list is what the operator reviews.

Then execute the design. Add its steps to the todolist as concrete items between the Phase C and Phase D entries. Run each under the Phase C loop discipline, and weave the Phase D log through them as each step lands.

## Phase C: Run the loop

Each unit is an experiment. State the hypothesis, make the smallest change, measure against the predicate on the real artifact, keep it if it advanced, revert it if it didn't. Apply **principle-sequence-verifiable-units**: verify each unit before starting the next.

- Verify by inspecting the artifact, never a self-report. When something passes too easily, suspect the observation method before the system.
- Pair delegated work with a judge in the coordinator thread. If a worker games the gate, reset and harden the contract. If the gate itself is wrong, fix the gate in its own change rather than routing around it.
- A verdict is VERIFIED, NOT VERIFIED, or INCONCLUSIVE. Inconclusive is not a pass. Don't hide a negative.

## Phase D: Keep the audit trail

Read **show-me-your-work** and keep the canonical TSV decision log; add a scratch note only when the operator also wants prose. Record hypothesis, choice, evidence, and verdict per major step. The trail plus the diff is what lets a human come back and trust the work. This phase does not imply commit, push, or pull request.

## Phase E: Verify and hand back

Check the whole against the Phase A predicate on the real product, not just the harness. Encode any recurring correction as a gate, a lint rule, a check, or a script (**principle-encode-lessons-in-structure**).

When `.dev-stack/brain/README.md` exists, map touched files and areas against that index and open the owning brain pages to verify whether any observed behavior, file layout, exports, or workflow steps became stale—do not skip by assumption. Invoke `../project-mapping/SKILL.md` (story touch update) under `roles.brain` only if checked pages are stale (do not remap), and list touched pages in `brain_pages_touched` on the telemetry `run` line.

**Reply:** the playbook you designed, the rigor level and why, where the decision trail lives, what's verified against the predicate, and what's still open. Before that reply, the lead writes this run's one telemetry file per `../dev-stack-mode/telemetry.md`. The run is unfinished while that `run` line is missing.