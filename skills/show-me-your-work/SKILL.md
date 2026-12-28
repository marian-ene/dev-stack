---
name: show-me-your-work
description: "Keep a reviewable decision trail for long-running or unattended work: a TSV log with one row per decision (what, why, evidence, result). Local by default; hand the path to the operator. Use for long runs, figure-it-out, or work a human reviews after stepping away."
disable-model-invocation: true
---

# Show me your work

Keep one canonical log.

## The format

A single TSV file, one row per decision. Cells stay single-line. Evidence is a pointer, not prose.

Copy `references/decision-log-template.tsv` (the header row) to start a clean log. Columns:

- **ts.** ISO8601 timestamp.
- **phase.** The phase or workstream.
- **decision.** What was chosen or done, one line.
- **why.** The reason in plain words. If a principle drove it, say it plainly, not as a jargon tag.
- **evidence.** A link or path that proves it: `file:line`, artifact, trace, screenshot path, or diff summary. Never a paragraph.
- **result.** The outcome or predicate state: `tests green`, `reverted`, `pixel-diff 0`, `INCONCLUSIVE`, `open`.

Use the helper at `scripts/log.sh` in this skill's directory: `log.sh <logfile> <phase> <decision> <why> <evidence> <result>`. It stamps `ts`, writes the header on first use, and sanitizes cells for spreadsheets.

Log decision points and checkpoints, not every action: a fork chosen, a unit completed with its verification result, a pivot or revert with its trigger, a blocker surfaced, a gate fixed. Skip the trivial and self-evident.

A run is one agent conversation. When a run adds to a log that already has rows, its first row uses phase `start` and names this run in evidence. Use phase `start` for nothing else.

## Where it lives

By default the log is a working artifact, not committed. On a feature or bug story, keep it at `<meta>/.dev-stack/stories/<id>/decisions.tsv`. Otherwise keep it at `decisions.tsv` in the work dir, or `.audit/<task-slug>.tsv` when several efforts run at once. Leave it out of git unless the operator asks to land the trail. A story log includes a `sizing` row (`phase` sizing, `decision` S, M, or L, `why` the signal that set the tier, `evidence` the five signals) and a `close` row (`phase` close, `decision` the Shipping outcome, `evidence` configured vs actual model for the lead and each delegate, `result` match or mismatch). Actual is the harness slug that ran, not the configured name.

## Rules

- Append-only. A wrong call gets a new row that supersedes it. Never edit or delete history.
- Prefer evidence produced by repeatable scripts over hand-made one-offs (**principle-encode-lessons-in-structure**).

## Audit the log against the transcript

Before handing back, walk this run's rows against what actually happened in the conversation:

- Every row maps to a real decision or action.
- Each row's evidence resolves and shows what the row claims.
- Gaps get a new superseding row; never delete history.

## Optional second read

When the run is high-stakes, a fresh delegate may read the log and transcript and list flags for the operator (weak evidence, skipped verification, risky scope). Spawn that delegate with a non-fast model and fast disabled. End with an **Attention** section: `reviewed by <delegate role>` and flags, or `No flags`.

## Composing

Other skills route their audit trail here instead of inventing one. Reference it by name and let it own the format.

This skill does not commit, push, or open pull requests unless the operator explicitly asks to land the trail.
