# Judgment playbook

**Runtime role:** `judgment_prose` from `<meta-root>/.dev-stack/runtime.yaml`

**You own the recommendation.** List real options, pick one with reasons, and stop before implementation. Apply `roles.judgment_prose` when delegating research. Spawn with that non-fast model and fast disabled. A recommendation is judgment, not validation—agreement is not the default; decline or push back when an option does not earn its place.

**Stop before code.** Do not patch, commit, push, or open a pull request. If the operator wants work done next, hand back so they can route to **feature.md**, **refactor.md**, **bug.md**, or another playbook.

When the operator wants recurring agent mistakes fixed in the repo, read the **correct** skill and apply it alongside any judgment output.

Copy the numbered steps below into the todo list in order.

1. **Frame the decision** — Restate what must be decided, the constraints, and what “good” looks like. If the ask is vague, narrow it with one clarifying question only when you cannot proceed otherwise.

2. **Throughput checkpoint** — One line only: `throughput checkpoint: n/a, judgment only`.

3. **Enumerate options (panel)** — Run **runners → judges → reviewers** per `../panels.md`: each runner in `panels.no_runners` develops a distinct viable option (including “do nothing” or “defer”) with tradeoffs; lead picks a frontrunner with reasons; judges in `panels.no_judges` compare using **only** their panel models; reviewers in `panels.no_reviewers` hunt holes. Spawn each seat with that seat’s non-fast model and fast disabled. Read **principle-experience-first** for product tradeoffs and **principle-attack-the-premise** when every option shares a hidden premise.

4. **Recommend** — Synthesize the panel into one option table and **name one recommendation** with reasons and evidence. State what you would reject and why. If the premise of the question is wrong, say so plainly. Report panel models and reviewer flags per dev-stack-mode Panel reporting.

5. **Stop** — Deliver the recommendation. Do not implement until the operator explicitly continues on a code playbook. **Stop here.** Telemetry: the lead writes this run's one file before the final reply, per `../telemetry.md`. This playbook is unfinished while that `run` line is missing.

## Reply

Options, tradeoffs, your recommendation, and open risks. Remind the operator that this playbook does not change code or land work.