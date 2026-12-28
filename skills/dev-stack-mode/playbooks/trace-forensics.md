# Trace forensics playbook

**Runtime role:** `judgment_prose` from `<meta-root>/.dev-stack/runtime.yaml`

**You own the diagnosis from the artifact.**

Distinct from live runtime instrumentation: here the capture already exists. The artifact is a fixed dataset; read it, don't re-run the workload unless the operator asks. Keep tooling generic: a DevTools or trace parser for cpuprofile and `.json.gz`, a text editor for a spindump, heap tooling for a heapsnapshot.

**No patch.** Do not edit product code, commit, push, or open a pull request. Route follow-up implementation to **bug.md** or **perf.md** after diagnosis.

Copy the numbered steps below into the todo list in order.

1. **Identify the format and load it** — Use the right tool for the artifact. For large artifacts, delegate parsing under **`roles.judgment_prose`** and read **principle-guard-the-context-window**; keep reduced findings in the main thread. Spawn with that non-fast model and fast disabled.

2. **Make it queryable** — Dump trace or heap data into a queryable shape (for example sqlite with one row per sample, frame, or node) before you reason.

3. **Narrow to the cause** — Query frames that hold the most time and walk the call tree. For a leak, follow retainers to a GC root. For a spindump, find the stuck thread and wait reason.

4. **Attribute to source** — Map the hot frame to file, symbol, and line via the artifact's symbols. A frame with no source mapping is not yet a diagnosis.

5. **Confirm when possible** — If you have a paired capture, diff before and after. Otherwise, mark the finding as the strongest hypothesis the artifact supports.

6. **Hand off** — Route to **bug.md** or **perf.md** once the cause is known. Throughput checkpoint: `throughput checkpoint: n/a, read-only forensics`.

Telemetry: the lead writes this run's one file before the final reply, per `../telemetry.md`. This playbook is unfinished while that `run` line is missing.

## Reply

The artifact and format, the reduced finding, the source location, artifact paths, whether a paired capture confirmed it, and the recommended next playbook.