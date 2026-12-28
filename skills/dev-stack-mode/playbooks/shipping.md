# Shipping playbook

**Runtime role:** `feature_refactoring` unless the work used another code role; match the playbook that produced the change. Use the non-fast slug. Never a `-fast` model.

**Scope.** Run this playbook after the operator requests Shipping or accepts the [Shipping prompt](../SKILL.md#shipping). That approval covers committing, pushing, and opening or updating PRs for the verified work in scope. The operator owns merge. Never merge a PR, enable auto-merge, or ask for merge approval during Shipping.

**Prerequisites.** Find the finished work on its target repo branch and confirm the proof covers the changes being shipped. Read **`<meta-root>/.dev-stack/git.yaml`**. Resolve the **repo key** and the **kind** (`feature`, `bugfix`, or `hotfix`) for that work. If proof is missing or inconclusive, stop before committing or pushing.

Copy the numbered steps below into the todo list in order.

1. **Resolve PR targets** — From `git.yaml`, load `repos.<key>.trunk` and `repos.<key>.current_release`. For the work’s **kind**, map each entry in `kinds.<kind>.pr_targets` to a concrete branch name in that repo (`trunk` → that repo’s trunk branch; `current_release` → that repo’s release branch). **Hotfix** opens toward trunk **and** current release; **feature** and **bugfix** toward current release unless the operator overrides.

2. **Prepare commits** — On the work branch, create or tidy commits for the approved changes so each commit is reviewable and messages state why and what changed. Include proof artifacts or scripts the prior playbook produced when they belong in the repo.

3. **Push** — Push the work branch to the remote for that repo (`git push -u origin <branch>`). Retry on transient network errors.

4. **Open or update pull requests** — For **each** resolved target branch, open a draft PR unless the operator asks otherwise, or update the existing PR. Set its base to the target branch and its head to the work branch or the branch the operator specifies for stacked work. Use the title format `type(scope): subject` and cover why, what changed, and verification in the body.

## Reply

List the repo key, kind, PR links and target branches, and any blockers encountered. State which `git.yaml` `pr_targets` you used. Append the run's telemetry `run` line before the final reply, per [telemetry.md](../telemetry.md).
