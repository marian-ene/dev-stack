---
name: principle-build-the-lever
description: "Apply to any non-trivial work, not just bulk work: edits, migrations, analyses, checks. Build the tool that does it or proves it (codemod, script, generator, or a brief delegates follow) instead of working by hand. The tool is the artifact a reviewer can rerun."
disable-model-invocation: true
---

# Build the Lever

When the work isn't trivial, build the tool that does it (a codemod, script, generator, or rerunnable check) instead of doing it by hand. The bar is triviality, not repetition. Skip the tool only for a couple of obvious edits.

- Do the first unit by hand, then build the tool and prove it by rerunning it on that unit. Make it safe to rerun.
- A deterministic tool beats wide parallel edits. When you parallelize, write the recipe and verification contract in one brief every delegate follows.
- Applying this produces a file. No script, codemod, generator, or repeatable check in the change set means you did not apply it. Leave the tool in the working tree when proof must be repeatable; the operator lands outside playbooks.
- Build the smallest script that does or proves the job, never a framework.
