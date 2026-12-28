# Investigation playbook

**Runtime role:** `judgment_prose` from `<meta-root>/.dev-stack/runtime.yaml`

**You own the answer.** Plan, route, write. Investigation is **read-only**: a cited explanation or a recommendation, not a code change. Apply `roles.judgment_prose` when delegating research. Spawn with that non-fast model and fast disabled. Do not launch built-in explore.

**No patch.** Do not edit product code, commit, push, or open a pull request. If the operator wants a fix or feature next, stop and hand back so they can choose **bug.md**, **feature.md**, or another route.

Copy the numbered steps below into the todo list in order.

1. **Trace the question** — Trace the code, config, and runtime paths the question is about. For structure, flow, placement, and “how does this work” questions, read the **how** skill and apply it. For motivation questions, read the **why** skill and apply it. When the operator supplied an existing profiling or trace artifact (cpuprofile, trace, spindump, heap snapshot), stop and route to **trace-forensics.md** instead of guessing from source alone.

2. **Throughput checkpoint** — One line only: `throughput checkpoint: n/a, read-only investigation`.

3. **Produce the answer** — Write the investigation output with evidence for cause and mechanism. Use **Overview**, **Key concepts**, **How it works**, **Where things live**, and **Gotchas** when explaining a system. For a decision between alternatives, use a tradeoffs table and a recommendation. Cite paths, symbols, and observations; label guesses.

4. **Finish** — Read the **unslop** skill and apply it to the investigation output. Lead with the conclusion the operator asked for. For “are we sure?” questions, state your judgment with reasons and push back if the premise is wrong. **Stop here**—no follow-on implementation in this playbook. Telemetry: the lead writes this run's one file before the final reply, per `../telemetry.md`. This playbook is unfinished while that `run` line is missing.

## Reply

Deliver the investigation output from step 3. Remind the operator that this playbook does not change code or land work.