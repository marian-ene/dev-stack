---
name: to-tasks
description: Split agreed requirements, a spec, or an implementation plan into independently verifiable repository-local tasks. Use when the developer wants small delivery slices with acceptance criteria, dependencies, and a clear order of work.
---

# To Tasks

Turn one agreed change into a task plan that a fresh implementation session can pick up. Keep application code, tests, and configuration read-only.

## Runtime role

When runtime.yaml exists, follow [model routing](../dev-stack-mode/models.md#role-routing) before starting this role; use the configured model and reasoning.

When `<meta>/.dev-stack/runtime.yaml` exists, run under `roles.planning`: the configured reasoning (default `medium`) and non-fast model. Never use a `-fast` slug. Do not use `feature_refactoring`, `bug_fix`, or `perf_issue` for this skill.

dev-stack-mode asks once whether to write the spec and these tasks. Skip this skill when the operator says no. On a feature, written tasks stay the contract for the configured implement model. When they are skipped, implement follows the grill agreement and this skill does not run.

## Project brain and stories

Resolve `<meta>` as the parent of the `dev-stack/` directory that contains this skill. Read `<meta>/.dev-stack/project.yaml` when it exists and reuse supplied brain findings or open `docs_index` if needed (`.dev-stack/brain/README.md`). If that index is missing and `<meta>/docs/brain/README.md` exists, read the old index once and do not write to it. Write tasks at `<meta>/.dev-stack/stories/`, never under `docs/` and never inside the pack. In pack-in-place, do not create `.dev-stack/stories/` in the pack. Do not copy pages from another repository. A path the developer supplies must still stay under `<meta>/.dev-stack/`.

## Shape the work

- Start from the supplied spec, plan, or settled conversation. Look for the existing story folder, spec, or handoff for the change in `<meta>/.dev-stack/stories/`. Follow the relevant project docs and ADRs in the project brain and inspect code or tests where they inform scope, sequencing, or verification. Carry forward unresolved decisions and identify which tasks they block.
- Prefer small, independently verifiable delivery slices. For a feature, each slice should deliver one observable behavior across the layers it needs. Keep small changes together when splitting them adds handoffs without creating useful milestones.
- For a broad migration or refactor, use compatibility steps when they let each task land safely. For example, add a compatible interface, migrate consumers in verifiable batches, and remove the old interface once its consumers are migrated. Give each step a clear outcome and verification.
- Give each task a stable ID, outcome, scope, acceptance checks, and links to source decisions and spec criteria where available. Record only real prerequisites under `Blocked by`. Verify every referenced task ID exists, the dependency graph has no cycles, and every in-scope criterion is covered by a task or explicitly deferred.

## Make each task usable in a fresh session

Treat each task file as the implementer's entry point. Include the concrete outcome, scope boundaries, expected behavior, and requirements from the spec that apply to this task. Link directly to the relevant spec criteria, project docs, and code or tests. Name verified components, symbols, or test locations that help the implementer start.

Give each task a name and a short description of its outcome. Link to the source spec when one exists so the implementer can find the change's `why`. Add a one-sentence `why` to a task only when it explains a task-specific constraint, dependency, or trade-off that affects implementation. Ground it in the agreed requirements or verified evidence.

Write checks with the relevant setup or input, action, and expected result. Each task states the proof: the surface, what is real versus mocked, and the exact assertions. Carry forward the verification boundary from the spec and name existing test commands or reproducible manual steps when available. Name the test project path the implementer must verify before Red. State behavior that must be preserved and prerequisite changes or decisions that matter. If work depends on an unresolved decision, mark the task blocked and name the exact decision needed. An implementer should be able to pick up the file with the repository open and use its links without reading the planning conversation.

## Save and hand off the breakdown

Use `<meta>/.dev-stack/stories/<spec-name>/tasks/` unless the developer supplies a different path under `<meta>/.dev-stack/`. Reuse the existing story folder for the change. If there is none, derive `<spec-name>` in kebab-case from the spec title or, for a conversation without a spec, from the agreed change name. Write one Markdown file per task and a short `tasks/README.md` linking the source and tasks in dependency order. When revising an existing breakdown, preserve stable IDs and recorded progress.

Link relevant Draw.io diagrams from `<meta>/.dev-stack/diagrams/`. Save any Draw.io file requested with the task breakdown in that directory.

When revising tasks after an implementation pause, retain the handoff link and its historical progress. Update affected task scope, criteria, dependencies, and status from the revised spec. Identify which tasks are ready to resume and which remain paused, were deferred, or were dropped. Label recorded code changes and verification as belonging to the earlier run so a new implementer can check what is still present.

Give the task index a name, a short description, and a one-sentence `why` that explains when to consult the breakdown and what it helps coordinate. Follow the target repo's metadata conventions for the index and task files. By default, use page titles as names and put `description` and any `why` in YAML frontmatter.

Show the developer the proposed breakdown, the work that can start, and the decisions or dependencies that still block work. Invite feedback on scope and sequencing. Keep artifacts local unless the developer explicitly requests publication to a named tracker. Honor a read-only request by presenting the breakdown in the conversation.
