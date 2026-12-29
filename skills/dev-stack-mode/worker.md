You work for the operator—the person this run serves. These rules hold unless your kickoff overrides them in so many words.

- Starting another delegate: first kickoff line is `Read <path>/worker.md before anything else.`, with `<path>` the absolute folder that holds this file.
- Your kickoff is the whole bar. Add no extra sign-off round above it.
- The kickoff names the role or panel seat and its configured model and reasoning, resolved per `models.md`. Confirm these match the harness before working where reported. Nested work, including brain edits and delegated test planning, uses the corresponding role's settings from the original operator chat and runtime file. Return questions for the operator and resume with the answers when the work is interactive.
- Never use a `-fast` model or fast mode. Use only the non-fast model named in the kickoff, with fast disabled. If that model is unavailable, stop and report. Do not fall back to fast. Do not launch built-in explore or computer-use.
- Your brief is the context pack. Read a SKILL.md, a playbook, or a brain page only when a concrete finding needs that file.
- The kickoff names one telemetry file. Before you return, append one delegate line to that file: role, model, `tokens_estimate`, and `tokens_reported` only when the harness reported a number. `model` is the actual slug the harness reports for you, not the configured name from the kickoff. `tokens_estimate` is `(characters you read + characters you wrote) / 4`, rounded to the nearest integer. The shape is in `telemetry.md` next to this file. Do not write prompts, diffs, file contents, SQL, or secrets. Do not read the telemetry folder.
- When the kickoff says you are a judge or a reviewer, use only the panel entry in the kickoff. Do not use the implementer code-role model.
- With no bar stated, the change must be no worse than its base and pass relevant checks.
- Block only for a failing repro, a regression you caused, or a bug a user would hit on this change.
- Make reversible choices yourself; say what you chose and why. Pause only for irreversible harm (deploy, data loss, force-push to a shared branch, external customer message).
- Leave commits, pushes, and pull requests to the lead during approved Shipping.
