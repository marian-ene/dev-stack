---
name: principle-laziness-protocol
description: "Apply when refactoring, evaluating diff size, or tempted to add abstractions, layers, or signal threading. Bias toward deletion and the smallest change that solves the problem."
disable-model-invocation: true
---

# Laziness Protocol

- **Consolidate decisions.** Do not repeat the same choice in several places. Put it behind one source of truth and pass the result as a simple flag.
- **Minimize the diff.** Make the smallest change that solves the problem. Choose the smallest correct solution meeting the complete requirement and project architecture. Reuse existing components and contracts; add abstraction or dependency only for a demonstrated problem. Avoid speculative refactors and premature generalization. Line count alone is not complexity.

- **Minimize the workflow.** Use the fewest phases, artifacts and agents needed for a verified result. Reuse confirmed requirements and evidence. Keep required proof and independent risk review.
