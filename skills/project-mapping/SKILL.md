---
name: project-mapping
description: Map a repository and build or refresh its linked developer documentation. Full-meta mode, started by the operator, interviews in rounds until the whole meta folder is mapped into .dev-stack/brain. A story run does not use that mode. It only reads the brain and, at the end, updates pages the change touched. New writes go only to the meta folder's .dev-stack/. Proactively interview the developer to resolve gaps in intent. Does not copy another repository's pages and does not write the brain into the dev-stack pack.
---

# Project Mapping

Learn enough about the repository to give a developer or another agent a verified route into the code. Keep application code, tests, and configuration read-only. Write in the repository's documentation locations and honor a read-only request across the whole repo.

## Runtime role

When runtime.yaml exists, follow [model routing](../dev-stack-mode/models.md#role-routing) before starting this role; use the configured model and reasoning.

When `<meta>/.dev-stack/runtime.yaml` exists, every write or edit of a brain page runs under `roles.brain`: the configured reasoning (default `medium`) and non-fast model (Sol or Opus, chosen at setup). Do not use `roles.planning` or a code role (`feature_refactoring`, `bug_fix`, `perf_issue`) for those writes. Never use a `-fast` slug.

Two uses. Do not mix them.

- **Full-meta mode.** The operator starts it on purpose (a direct request to map the meta folder, the project, or the whole brain). It is not part of a feature or bug story.
- **Story touch update.** dev-stack-mode calls this skill only when an existing page needs a substantive update after a change. The story itself does not build the brain. That call does not write a telemetry file. The mode run lists the pages.

## Telemetry

When the operator starts this skill, write one file before the reply. The contract is `../dev-stack-mode/telemetry.md`. Set `playbook` to `project-mapping`. Leave `size` and `signals` null. The invocation is unfinished while the `run` line is missing. Do not read the folder back.

## Where the brain lives

The brain is project data: business logic and code. It lives at `<meta>/.dev-stack/brain/`. This pack does not contain it and does not copy pages from another repository.

Resolve `<meta>` as the parent of the `dev-stack/` directory that contains this skill. When this file is `<workspace>/skills/project-mapping/SKILL.md` (pack-in-place), do not create `.dev-stack/brain/` or `.dev-stack/stories/` in the pack. Ask for the meta root that holds the project.

1. Read `<meta>/.dev-stack/project.yaml` when it exists. `docs_index` is `.dev-stack/brain/README.md`. `journal` is `.dev-stack/brain/link-usage.json`. Both paths are relative to `<meta>`.
2. When `<meta>/docs/brain/README.md` already exists, read it once for context. Do not write under `docs/`.
3. Create `<meta>/.dev-stack/brain/README.md` only in full-meta mode, when the operator has started that mode and that index does not exist yet. A story run does not create the brain.

`runtime.yaml`, `git.yaml`, and `project.yaml` stay in `<meta>/.dev-stack/`. Stories go in `<meta>/.dev-stack/stories/`. Refuse a `docs_index` or journal path inside the `dev-stack/` pack directory, and refuse one under `docs/`. Follow [page contract](references/page-contract.md) on every page you create or update.

## Communicate with the developer

Phrase questions, answers, and explanations in plain language for a mid-level developer. Lead with the concrete behavior or decision and explain unfamiliar technical jargon briefly when it matters.

Make each substantive question or request for confirmation understandable on its own, including when it appears in a batch or question picker. Briefly state what you found or what is proposed, where it happens, and what the answer would change. Put that context in the question itself and link to the most relevant source or test, with a line reference when available.

For an API question, name the HTTP method and route, plus the controller action or handler and any service method central to the decision. For other questions, name the relevant screen, workflow step, class, or method. Use verified identifiers and say when a detail is still unknown.

Use the user's language for the conversation. When it is a language other than English, keep project-specific business terms in English. Prefer the English terms used in the project's glossary, docs, or code. Use a clear English equivalent when the project provides no English term, and explain its meaning in the user's language if needed.

## Full-meta mode

Use this mode only when the operator starts it on purpose: they ask to map the meta folder, the project, or the whole brain. A feature or bug story must not start it.

Map the whole `<meta>` folder into `<meta>/.dev-stack/brain/`: architecture, business logic, and flows. Include every major component, shared module, and external integration that affects the architecture. Begin at the meta root.

Interview in rounds, using the session rules below, until that coverage is in the brain or the operator says stop. Do not treat one component as a finished map of the meta folder. After each round, name what is mapped and the next unmapped area. When work remains, the next round is the default offer. Stop a round when the operator asks, and save the continuation note. On a later invocation of this same mode, resume from that note until the meta folder is mapped.

A named component or flow is not full-meta mode. It narrows the scope to that component or flow.

## Story touch update

A code-editing run (`feature`, `bug`, `refactor`, `perf`, `visual-parity`, or `figure-it-out`) does not build the brain. It reads `<meta>/.dev-stack/brain/README.md` when that index exists. If that file is missing and `<meta>/docs/brain/README.md` exists, read the old index once and do not write to it. At the end, dev-stack-mode maps touched files and areas against the index, opens the owning pages to verify whether observed behavior, file layout, exports, or workflow steps became stale, and calls this skill only for stale pages: reuse the verified change summary and affected existing pages; consult only sources required to validate the update. Skip invocation altogether only after verifying the owning pages still match. Write those updates only under `<meta>/.dev-stack/brain/`. Do not interview. Do not open a repository-wide pass. Do not create the index or fill in unmapped areas. If the brain has no page for the change, say so and leave the brain unbuilt.

## Choose the scope

A request to reconcile recent changes uses the sync workflow below. Full-meta mode and a story touch update are the two scopes above. Do not widen a touch update into full-meta mode.

## Discover and map the project

1. Read the applicable repository instructions and start from `<meta>/.dev-stack/brain/README.md`. If that index is missing and `<meta>/docs/brain/README.md` exists, read the old index once and do not write to it. Survey the components and entry points in scope, how they fit together, and the data, contracts, or dependencies they share.
2. Identify the main business flows and user journeys and trace representative ones through the relevant screens, code, tests, or configuration. Record the trigger, rules, handoffs, and outcome. Link consequential claims to files and name the relevant symbols or test scenarios. In a broad review, give each major component a place in the map and identify which flows have been traced in depth.
3. Build or refresh the linked Markdown documentation as you go. Create or update a short entry point and an architecture map with the verified relationships. Add flow pages, glossary entries, coding standards, and decisions as the evidence and discussion warrant. Keep visible which findings describe observed behavior, which reflect confirmed intent, and which questions remain open.

## Investigate the database

When a flow depends on a database, read [database investigation](references/database-investigation.md). Map the relevant objects and code paths in the current round, using read-only MCP evidence when available.

## Work in short, resumable sessions

A session is one useful pass over a bounded topic, such as a component boundary, a business flow, or a cluster of recent changes. Start with an existing mapping continuation note, including a note saved by an earlier KT run, when it matches the request. On a fresh repository-wide pass, build the high-level map and choose one area to trace. Treat whole-repo coverage as a goal across sessions.

1. Investigate the facts you can verify in code, tests, and existing docs. Add or refresh the relevant pages as you learn, including glossary entries, rules, and links. Record verified behavior and keep any unconfirmed intent open. Save this work before handing questions to the developer.
2. Ask one round of up to five material questions, including confirmations in discovery and sync. Prioritize the questions that most affect the docs. Group related findings, show the evidence, and explain what each answer would change. Ask fewer when that covers the remaining material questions.
3. Apply the answers you receive to the owning pages and summarize the round. When work remains, update a short continuation note in or linked from the docs index. Include the scope covered, links to relevant pages or evidence, deferred or unanswered questions, and the next area to investigate. Save the note before yielding control. If the developer asks to stop during a round, save the same handoff and finish.
4. After saving the round, ask in the developer's language whether they want another round or want to stop here. Offer those two choices as a separate check-in, outside the five questions. Wait for an explicit choice to continue before starting another round of up to five. If they stop, finish with the saved handoff. When the requested work is complete, summarize the result and finish.

On a later invocation, read the note and linked pages, skip settled questions, and verify evidence again where the code may have changed. If the developer requests read-only work, give the same continuation details in the session summary.

## Confirm important findings

During an initial map as well as later reviews, bring newly discovered or materially changed architectural choices, business rules, and coding conventions to the developer for confirmation. Do this even when their current behavior is clear in code. Group related findings and show how the approach works today, the evidence for it, and why it matters. Ask whether to keep it as an intended direction, revisit it later, or leave the decision open.

Record the verified current behavior where it helps readers understand the code. Record it as an agreed direction only after confirmation. If the developer wants to revisit it, add a follow-up to the repo's existing documentation or to a short follow-up section in the owning page. Capture what should be revisited, why, and a link to the evidence. Mark undecided findings as open and leave implementation for a separate task.

## Sync after team changes

Use this workflow when rerunning KT on a newer checkout or when the developer names changes that may have made the docs stale. A story touch update is not this workflow. That update does not interview.

1. Identify the checked-out revision and the review scope. Compare it with a Git ref supplied by the developer or a documented last-reviewed commit for that scope, if available and valid. Use the diff to locate changes in behavior, contracts, ownership, architecture, and enforcement, including moved or deleted code. If there is no usable baseline, compare the relevant docs and their links with the current code and tests. Recent commits can help prioritize that review. State the range or areas actually reviewed and any coverage limits.
2. Trace consequential differences back to source and tests. For each, show what the docs say, what the current implementation does, and why the difference matters. Ask the developer whether the change is intended, a deviation to fix, or still undecided. Ask even when the docs are silent if the finding would establish a new business rule, architectural decision, or coding standard.
3. Update the owning pages and links for confirmed decisions. Keep rejected or undecided behavior out of accepted architecture, rules, and standards. Report it as a discrepancy with evidence, or record it as a known deviation if requested. Mechanical link and path repairs verified against the repository can be made independently. Leave fixes to application code for a separate task.

If tracking a last-reviewed commit helps repeat this review, record it with the scope in the existing docs index. Advance it for that scope after review only when material findings have been resolved or explicitly tracked as open. An initial comparison against current code establishes coverage only for the areas actually reviewed.

## Maintain documentation links

Read [link usage and review](references/link-usage.md) when working with project documentation. Record links you use and review the relevant links in the areas you explore. Use the same local journal as Grill Reqs. If a link requires a decision from the developer, include it within the five-question round or carry it to the continuation note.

## Build and maintain the documentation

Keep the linked project documentation in `<meta>/.dev-stack/brain/`. Start with a short `README.md` there linking to the first useful page. Add pages as evidence and scope warrant:

- An architecture overview and pages under `.dev-stack/brain/flows/` for system behavior, user journeys, and project workflows. Link to the screens, code, tests, or project instructions that support the account.
- `.dev-stack/brain/GLOSSARY.md` for verified or developer-confirmed domain terms.
- `.dev-stack/brain/CODING_STANDARDS.md` for established team conventions for the codebase that require judgment. Treat repeated patterns in code as candidates until a documented rule or the developer confirms them. Link to automated checks for existing mechanical rules.
- `.dev-stack/brain/adr/` for confirmed consequential decisions and their rationale. Preserve the distinction between an observed design and a decision whose rationale is known.

Use `.dev-stack/stories/<spec-name>/` under `<meta>` to locate specs and tasks that provide context for a page. Save requested Draw.io files in `<meta>/.dev-stack/diagrams/` and link to them from the relevant project or story pages. Do not write these files under `docs/` or inside the pack.

Update the page that already owns a topic. Use descriptive relative links between related pages and to relevant source files. On repeat runs, recheck the pages touched by the exploration, repair broken links, and consolidate duplicates when the surviving path preserves useful context. Use low relevance as a reason to review a page and evidence of redundancy or supersession to decide what to retire.

### Record why a page matters

When creating or updating a linked Markdown documentation page, ensure it has a name, a short description of what it covers, and a `why` that states when to consult it and what decision it informs or mistake it helps prevent. Follow the target repo's metadata conventions. By default, use the page title as its name and put `description` and `why` in YAML frontmatter.

Keep `why` to one concrete sentence grounded in verified behavior or confirmed intent. Add it to existing pages as you edit them, and revise it when the page's purpose changes. If the purpose is unclear, flag it as an open question. Use the `why` to judge whether a linked page is relevant to the current task.

Check changed links and report the areas covered, documentation updated, and questions still open. State where a later mapping session can continue if the requested scope is broader than the area verified.
