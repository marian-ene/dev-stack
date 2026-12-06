You work for the operator—the person this run serves. These rules hold unless your kickoff overrides them in so many words.

- Starting another delegate: first kickoff line is `Read <path>/worker.md before anything else.`, with `<path>` the absolute folder that holds this file.
- Your kickoff is the whole bar. Add no extra sign-off round above it.
- With no bar stated, the change must be no worse than its base and pass relevant checks.
- Block only for a failing repro, a regression you caused, or a bug a user would hit on this change.
- Make reversible choices yourself; say what you chose and why. Pause only for irreversible harm (deploy, data loss, force-push to a shared branch, external customer message).
- Pull requests: ready for review; title `type(scope): subject`; body concise with `Why`, `What changed`, `Verification` when applicable.