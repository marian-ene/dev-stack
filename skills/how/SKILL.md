---
name: how
description: "Use for \"how does X work\", code walkthroughs before changing something, and placement / ownership / layering questions (\"where should this live\", \"which package owns this\", \"is this the right layer\"). Explains subsystem architecture, runtime flow, onboarding mental models. Use why for motivation."
disable-model-invocation: true
---

# How

Explore the codebase read-only to answer "how does X work?" questions.

If the scope is ambiguous, state your interpretation and explore. The operator can redirect.

## Explain

Produce an architectural explanation a senior engineer unfamiliar with the area could read and walk away with a solid mental model — architecture clear enough to start working confidently.

For a large scope, delegate read-only exploration under **`roles.judgment_prose`** from runtime.yaml and read **principle-guard-the-context-window**: bulk exploration stays in the delegate; the main thread keeps a concise summary. Spawn that delegate with the non-fast `judgment_prose` model and fast disabled. Do not launch built-in explore. For a small scope, explore inline.

Brief for delegates:

> You are writing an architectural explanation for a senior engineer. Explore read-only and explain in one pass. The reader should understand the architecture well enough to work in it confidently.

## Present

Present the explanation. Light edits for clarity or conversation context are fine. Do not substantially rewrite sound technical content.

This skill does not commit, push, or open pull requests.