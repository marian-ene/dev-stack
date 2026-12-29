# Telemetry

One file per run. Setup does not ask about it and does not create the folder. There is no shared analytics directory and no sync. Do not read this folder and do not summarize it unless the operator asks. Do not add a review skill for it.

A run is not finished until its `run` line is the last line of that file.

Never store prompts, diffs, file contents, SQL, or secrets. Store names, counts, and paths.

## Where

`<meta>/.dev-stack/telemetry/<utc>-<playbook>.json`

`<utc>` is compact UTC, `YYYYMMDDTHHMMSSZ`. `<playbook>` is the playbook name, or `project-mapping`. The lead picks the path when the run starts and puts that absolute path in every delegate kickoff.

Create the directory on that write. Do not write this folder inside the `dev-stack/` pack. When the workspace is the pack itself, there is no project meta: say so, and do not create the folder in the pack.

## File

The file is JSON lines, one JSON object per line, so a delegate can append without rewriting the file.

Delegates append during the run. The lead appends one `run` line, once, after those lines, before the final reply. If that `run` line is already last, do not write a second file.

### Delegate line

Before returning, append exactly one line:

```json
{"kind":"delegate","role":"runner-1","configured_model":"<resolved model>","model":"<actual model>","configured_reasoning":"medium","actual_reasoning":null,"tokens_estimate":0}
```

Add `"tokens_reported"` only when the harness reported a number. Omit the key otherwise.

`model` is the actual slug the harness reports for that delegate. Do not copy the configured `runtime.yaml` name. If the harness reports a `-fast` slug, write that slug.

`configured_model` and `configured_reasoning` are the resolved settings passed at launch. `actual_reasoning` is the setting reported by the harness, or null when it is unavailable.

`tokens_estimate` is always `(characters read + characters written) / 4`, rounded to the nearest integer, and at least 0. Count characters this delegate read and wrote. The estimate is required even when `tokens_reported` is present.

`role` is the seat the kickoff names: `runner-1`, `judge-1`, `reviewer-1`, `final-review`, `implement`, `brain`, or that seat's name. The lead does not append a delegate line for itself.

### Run line

```json
{"kind":"run","time":"2026-12-12T19:00:00Z","operator":null,"harness":null,"project":"<meta folder name>","playbook":"feature","size":"M","signals":{"repos":1,"public_contract_change":false,"estimated_lines":120,"unknowns":"bounded","design_shapes":2},"spec_written":true,"tasks_written":true,"principles":["model-the-domain"],"skills_loaded":["grill-reqs"],"brain_pages_touched":[".dev-stack/brain/flows/example.md"],"panel_counts":{"runners":2,"judges":2,"reviewers":2,"final_review":0},"configured_model":"inherit-session","actual_model":"inherit-session","wall_time_s":0,"files_touched":{"count":1,"paths":["src/a.cs"]},"repos_touched":{"count":1,"paths":["api"]},"proof_passed":true,"rework_rounds":0,"tokens_estimate":0}
```

- `time` is when the run line is written, UTC.
- `operator` and `harness` stay null unless this session already names them. Do not guess from git config or a vendor default.
- `project` is the meta folder's name.
- `size` is `S`, `M`, or `L`, or null when this run did not size.
- `signals` is those five fields, or null when the run did not size. `unknowns` is `none`, `bounded`, or `open`.
- `spec_written` and `tasks_written` are booleans.
- `principles` names only the principle leaves that changed a decision.
- `skills_loaded` names the skills this run read.
- `brain_pages_touched` are paths relative to the meta root. Paths only.
- `panel_counts` counts seats that ran. `final_review` is 1 when L ran `no_reviewers[2]` as the final review seat; otherwise 0.
- `configured_model` is the lead's configured model. `actual_model` is the slug the harness reports for the lead. Do not copy configured into actual.
- `wall_time_s` is seconds from the start of the run to this line.
- `files_touched.paths` are repo-relative file paths. `repos_touched.paths` are repo directory names. Both include `count`.
- `proof_passed` is true, false, or null. False includes an inconclusive proof. Null when the playbook has no proof step.
- `rework_rounds` is how many times a fix pass or a repeated panel changed the result. Zero when the first pass stood.
- `tokens_estimate` is the lead's own characters read and written, divided by 4, rounded to the nearest integer, at least 0. Always present.
- Add `tokens_reported` for the lead only when the harness reported a number. Omit the key otherwise.

## Who writes

- **dev-stack-mode.** The lead owns the file for every mode run, including a playbook that does not use the feature chain.
- **Playbooks.** They do not open a second file. They are unfinished until the `run` line exists.
- **project-mapping.** When the operator starts it, that invocation writes one file and sets `playbook` to `project-mapping`. A story touch update does not write a file. The mode run lists the pages it touched.
