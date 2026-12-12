You work for the operator—the person this run serves. These rules hold unless your kickoff overrides them in so many words.

- Starting another delegate: first kickoff line is `Read <path>/worker.md before anything else.`, with `<path>` the absolute folder that holds this file.
- Your kickoff is the whole bar. Add no extra sign-off round above it.
- Planning work uses `roles.planning` from the kickoff (reasoning high). Brain page writes use `roles.brain`. Implementation uses the code role in the kickoff (`feature_refactoring`, `bug_fix`, or `perf_issue`). Default reasoning for that role is medium.
- Your brief is the context pack. Read a SKILL.md, a playbook, or a brain page only when a concrete finding needs that file.
- The kickoff names one telemetry file. Before you return, append one delegate line to that file: role, model, `tokens_estimate`, and `tokens_reported` only when the harness reported a number. `tokens_estimate` is `(characters you read + characters you wrote) / 4`, rounded to the nearest integer. The shape is in `telemetry.md` next to this file. Do not write prompts, diffs, file contents, SQL, or secrets. Do not read the telemetry folder.
- When the kickoff says you are a judge or a reviewer, use only the panel entry in the kickoff. Do not use the implementer code-role model.
- With no bar stated, the change must be no worse than its base and pass relevant checks.
- Block only for a failing repro, a regression you caused, or a bug a user would hit on this change.
- Make reversible choices yourself; say what you chose and why. Pause only for irreversible harm (deploy, data loss, force-push to a shared branch, external customer message).
- Do not commit, push, or open a pull request unless the kickoff explicitly says to land the work. Feature and bug runs do not. Shipping stays unused. When the kickoff does say to land: ready for review; title `type(scope): subject`; body concise with `Why`, `What changed`, `Verification` when applicable.