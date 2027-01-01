---
name: to-spec
description: Turn agreed requirements, a Grill Reqs handoff, or a decision record into a repository-local specification for one change. Use when the developer wants to capture the scope, acceptance criteria, decisions, and verification before splitting or implementing the work.
---

# To Spec

Synthesize the decisions already made into a spec another developer or agent can use in a fresh session. Keep application code, tests, and configuration read-only.

## Runtime role

When runtime.yaml exists, follow [model routing](../dev-stack-mode/models.md#role-routing) before starting this role; use the configured model and reasoning.

When `<meta>/.dev-stack/runtime.yaml` exists, run under `roles.planning`: the configured reasoning (default `medium`) and non-fast model. Never use a `-fast` slug. Do not use `feature_refactoring`, `bug_fix`, or `perf_issue` for this skill.

dev-stack-mode asks once whether to write this spec and the tasks. Skip this skill when the operator says no. On a feature, a written spec stays the contract for the configured implement model. When it is skipped, implement follows the grill agreement and this skill does not run.

## Project brain and stories

Resolve `<meta>` as the parent of the `dev-stack/` directory that contains this skill. Read `<meta>/.dev-stack/project.yaml` when it exists and reuse supplied brain findings or open `docs_index` if needed (`.dev-stack/brain/README.md`). If that index is missing and `<meta>/docs/brain/README.md` exists, read the old index once and do not write to it. Write the spec at `<meta>/.dev-stack/stories/<spec-name>/spec.md`, never under `docs/` and never inside the pack. In pack-in-place, do not create `.dev-stack/stories/` in the pack. Do not copy pages from another repository. A path the developer supplies must still stay under `<meta>/.dev-stack/`.

## Gather the decisions

- Use the supplied requirements, conversation, Grill Reqs handoff, or linked artifact. Use `<meta>/.dev-stack/brain/` to find the relevant project docs, glossary, and ADRs. Verify current behavior and constraints against code and tests.
- Preserve the project's business terms and the developer's confirmed choices. Keep current behavior, intended behavior, and proposed options distinct. Capture unresolved decisions as open questions and say which work they block. If essential source material is unavailable, ask for that input and label any partial spec as a draft.
- When revising a spec after an implementation pause, link the handoff and capture the confirmed scope decision and rationale. Update affected criteria and preserve IDs for unchanged behaviors. Mark a deferral or cancellation explicitly and carry forward any unresolved decision.
- Reuse an existing verification point where it can demonstrate the outcome, such as an API contract, service boundary, or user flow. Cite the evidence and mark new verification ideas as proposed.

## Write the spec

Use `<meta>/.dev-stack/stories/<spec-name>/spec.md` unless the developer supplies a different path under `<meta>/.dev-stack/`. When creating a story folder, derive `<spec-name>` from the spec title in kebab-case. Reuse the story folder identified by the handoff or existing artifacts for the same change, even if the title is revised. Update the existing spec when rerunning in that folder.

Link relevant Draw.io diagrams from `<meta>/.dev-stack/diagrams/`. Save any Draw.io file requested with the spec in that directory.

Write for a developer or model that has the repository and this document, with no access to the conversation. Replace conversational references such as "as discussed" with the actual decision and its source.

- Give the spec a name, a short description of the change, and a one-sentence `why` that states why the change matters. Base it on the agreed problem, outcome, or risk. Link to the relevant project page or ADR when it records the rationale. Follow the target repo's metadata conventions. By default, use the spec title as its name and put `description` and `why` in YAML frontmatter.
- State the problem, desired outcome, scope, exclusions, and behavior that must be preserved. Identify the affected components, code entry points, and related project decisions with repository links.
- Describe the required behavior in concrete terms. Where relevant, specify actors, triggers, preconditions, inputs, outputs, permissions, state transitions, failure handling, and edge cases. For contract, schema, or rollout changes, identify affected consumers and compatibility requirements.
- Give each acceptance criterion a stable ID such as `AC-01`. Describe the setup or input, action, and expected observable result at the relevant verification boundary. Link existing tests and name verified test commands or manual verification steps when available.
- Mark confirmed decisions, proposals, and open questions explicitly. Where a decision is missing, state exactly what needs confirmation and which criteria or areas it blocks. Leave affected work marked as blocked. State any decisions the developer explicitly delegated to the implementer.

Before handing off, read the spec as if you had just opened the repository. Resolve vague references and check that each required behavior has a verification path. A reader should be able to tell what to build, how to check it, and when to stop for a decision.

Report the spec path and any questions that still block planning. Keep the spec local unless the developer explicitly requests publication to a named destination. Honor a read-only request by drafting in the conversation.
