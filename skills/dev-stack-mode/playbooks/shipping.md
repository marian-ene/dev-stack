# Shipping playbook

**Runtime role:** `feature_refactoring` unless the work used another code role; match the playbook that produced the change.

**You own what lands.** This playbook **may** commit, push, and open or update pull requests. Other playbooks stop before landing; run this one only when the operator explicitly asks to land work.

**Prerequisites:** Finished work on a branch in the target repo, with proof from the prior playbook. Read **`<meta-root>/.dev-stack/git.yaml`**. Resolve the **repo key** and the **kind** (`feature`, `bugfix`, or `hotfix`) for that work.

Copy the numbered steps below into the todo list in order.

1. **Resolve PR targets** — From `git.yaml`, load `repos.<key>.trunk` and `repos.<key>.current_release`. For the work’s **kind**, map each entry in `kinds.<kind>.pr_targets` to a concrete branch name in that repo (`trunk` → that repo’s trunk branch; `current_release` → that repo’s release branch). **Hotfix** opens toward trunk **and** current release; **feature** and **bugfix** toward current release unless the operator overrides.

2. **Prepare commits** — On the work branch, create or tidy commits so each commit is reviewable and messages state why and what changed. Include proof artifacts or scripts the prior playbook produced when they belong in the repo.

3. **Push** — Push the work branch to the remote for that repo (`git push -u origin <branch>`). Retry on transient network errors.

4. **Open or update pull requests** — For **each** resolved target branch, open a new PR or update an existing one: base = target branch, head = work branch (or the branch the operator specifies for stacked work). Write a concise body: why, what changed, verification. Do not merge until step 6 passes.

5. **Verify before merge** — Read the **control** skill where user-visible behavior matters; run CI and the same checks the team expects. Green CI alone is not enough when behavior proof is required. Record verdict per PR (pass, pass with notes, fail, inconclusive).

6. **Merge bottom-up when stacked** — If multiple PRs depend on each other, merge the lowest unmerged PR first, retarget dependents onto the new base, re-push if needed, re-verify, then merge upward. Stop at the first PR without a pass verdict. Use the forge the operator uses (GitHub, Origin, or other); do not assume a specific CLI.

7. **Confirm landed** — Read each merged PR back from the forge and confirm `merged` against the intended base. **Stop here** once the requested scope is on the target branches. Telemetry: the lead writes this run's one file before the final reply, per `../telemetry.md`. This playbook is unfinished while that `run` line is missing.

## Reply

List repo key, kind, each PR target, PR links, verdicts, what merged, and what remains blocked. State which `git.yaml` `pr_targets` you used.