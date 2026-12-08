---
name: principle-sequence-verifiable-units
description: "Apply to multi-step work (sweeps, migrations, runs of similar edits). Break work into small units that each end in a verifiable state, check each before the next, and order proof so each step shows what it fixed."
disable-model-invocation: true
---

# Sequence work into verifiable units

Order work as small units that each end in a state you can check, and do not advance until the current one is green.

In a sweep, migration, or run of similar edits, each unit is a bracket: known-good state, one change, run the check, proceed. Run the per-unit check even when a tool does the edits.

Deliver in the order that proves the work: the failing test first, then the fix in the working tree. The subtraction before the reshape. The baseline before the treatment. Stop at proof; the operator lands outside playbooks.