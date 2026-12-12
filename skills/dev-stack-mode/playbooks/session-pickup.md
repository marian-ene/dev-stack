# Session pickup playbook

**Runtime role:** `feature_refactoring` from `<meta-root>/.dev-stack/runtime.yaml` when remaining work touches product repos; otherwise `judgment_prose`

**You own the resume point.** Read the prior trail; don't redo completed work.

**Stop before landing.** This playbook ends when you name the resume point and route the remainder; the routed playbook still stops before landing unless the operator explicitly invokes shipping.

Copy the numbered steps below into the todo list in order.

1. **Locate the prior trail** — A local transcript under the active workspace (path from the environment), a cloud-agent URL the operator gives, or a branch/working tree state. Read metadata and last messages first, then scan back for decision points. For long transcripts, delegate a reduced timeline under **`roles.judgment_prose`** and read **principle-guard-the-context-window**.

2. **Reconstruct operational state** — Branch and worktree, what already changed (`git log`, `git diff` against the base when applicable), open todos, decisions made. The prior trail is authoritative input.

3. **Diff done vs pending** — Compare what is proven against what was planned; name the resume point. Do not re-run completed repro or redo completed work unless evidence contradicts the trail.

4. **Route the remainder** — Open the matching shipped playbook (**bug.md**, **feature.md**, **refactor.md**, **perf.md**, **investigation.md**, **judgment.md**, **prototype.md**, **figure-it-out**, etc.). Session pickup ends here; the routed playbook owns the rest.

5. **Verify inherited claims** — Read **principle-prove-it-works** and check inherited claims against the original goal on the real artifact. A prior self-report is not proof.

Telemetry: the lead writes this run's one file before the final reply, per `../telemetry.md`. This playbook is unfinished while that `run` line is missing.

## Reply

Where the prior agent stopped, what you inherited vs redid (ideally nothing redone), the resume point, routed playbook, and outcome.