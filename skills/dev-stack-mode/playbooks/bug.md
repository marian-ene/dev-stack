# Bug fix playbook

**Runtime role:** `bug_fix` from `<meta-root>/.dev-stack/runtime.yaml`

Use when behavior is wrong, regressed, or fails where it used to pass. Apply `roles.bug_fix` for model and reasoning when delegating.

## Steps

Copy these into the todo list in order. Do not skip ahead without evidence.

1. **Reproduce** — Show the defect on demand with the smallest steps or test. Capture actual vs expected. If you cannot reproduce, stop and report what is missing (data, environment, steps).

2. **Find cause** — Trace to the first place the system goes wrong (not only the symptom). Prefer runtime evidence and reading code over guesses.

3. **Smallest fix** — Change the minimum needed at that root cause. Avoid drive-by refactors.

4. **Prove the bug is gone** — Re-run the reproduction path or test; show it passes. Mention blast radius only if the fix could affect adjacent behavior.

## Hand back

What was broken, root cause in one sentence, what changed, and proof the reproduction no longer fails.