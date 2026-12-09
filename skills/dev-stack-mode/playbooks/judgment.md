# Judgment playbook

**Runtime role:** `judgment_prose` from `<meta-root>/.dev-stack/runtime.yaml`

**You own the recommendation.** List real options, pick one with reasons, and stop before implementation. Apply `roles.judgment_prose` when delegating research. A recommendation is judgment, not validation—agreement is not the default; decline or push back when an option does not earn its place.

**Stop before code.** Do not patch, commit, push, or open a pull request. If the operator wants work done next, hand back so they can route to **feature.md**, **refactor.md**, **bug.md**, or another playbook.

When the operator wants recurring agent mistakes fixed in the repo, read the **correct** skill and apply it alongside any judgment output.

Copy the numbered steps below into the todo list in order.

1. **Frame the decision** — Restate what must be decided, the constraints, and what “good” looks like. If the ask is vague, narrow it with one clarifying question only when you cannot proceed otherwise.

2. **Throughput checkpoint** — One line only: `throughput checkpoint: n/a, judgment only`.

3. **Enumerate options** — List every viable option (including “do nothing” or “defer”) with tradeoffs in a table or short bullets. For product, UX, or scope tradeoffs, read **principle-experience-first** and weigh the consumer’s experience over implementation convenience. If every option shares a hidden premise, read **principle-attack-the-premise**, write the premise down, and test it before recommending a fix-shaped option.

4. **Recommend** — Name one option, with reasons and evidence. State what you would reject and why. If the premise of the question is wrong, say so plainly.

5. **Stop** — Deliver the recommendation. Do not implement until the operator explicitly continues on a code playbook. **Stop here.**

## Reply

Options, tradeoffs, your recommendation, and open risks. Remind the operator that this playbook does not change code or land work.