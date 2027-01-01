# Models

Read this file at run start, once. Every spawn, role, and panel seat follows it.

## Role routing

Every entry in `roles` and every individual seat in `panels` supplies its own `model` and `reasoning`. Existing version 1 files remain valid. The values in the runtime file are the baseline and override defaults. Fresh configurations use medium. Escalate a medium baseline to high for a concrete architectural decision, difficult investigation or security review; record the reason, resolved setting and actual setting. Keep explicit operator reasoning constraints and never silently downgrade. Return to baseline for routine work.

| Work | Runtime role |
|---|---|
| Grill, spec, tasks, delegated TDD planning | `planning` |
| Full-meta mapping and every brain page write or edit | `brain` |
| `feature`, `refactor`, `visual_parity`, `figure_it_out` | `feature_refactoring` |
| `bug` | `bug_fix` |
| `perf` | `perf_issue` |
| `investigation`, `judgment`, `prototype`, `trace_forensics`, `multi_phase_plan`, `code_review` (standalone) | `judgment_prose` |
| `session_pickup` | `feature_refactoring` for product edits, otherwise `judgment_prose` |
| `verification`, `shipping` | the current playbook's role |
| Panel runners, judges and independent reviewers | their individual indexed seat in `panels` |

Before each role's work, resolve its model and reasoning, including `inherit-session` against the original operator chat (never against a delegate). Announce the role and resolved settings when they change. Reuse an existing compatible delegate for related phases when appropriate. Apply this route to direct skill invocations with a runtime file too. Nested work follows its own role; for example, brain page edits during planning use `roles.brain`. Apply implementation fixes with the code role's settings; reviewers supply findings.

Execute substantive phase work locally only if the current session's actual model and reasoning match the resolved settings. Otherwise run the phase in a dedicated delegate using those settings, or switch the session using a harness-supported mechanism and verify the resulting settings. Loading a skill or instructing the current model to behave like another model does not switch models. For a different model, delegation is required when the session cannot switch models, even for small tasks. Preserve the lead's orchestration, approval, and handoff responsibilities.

For interactive grill or mapping, have the configured delegate formulate questions and evaluate answers; the lead relays those questions to the operator and returns the answers to the same phase. Do not have the lead independently settle decisions or rewrite phase artifacts with a different model. Pass the agreed context and artifact paths to the next phase. Before accepting work, check the actual model reported by the harness and the actual reasoning when exposed. If the harness cannot select the required model or reasoning, or reports a mismatch, report the limitation and stop that role's work; ask for an explicit configuration change before continuing. If actual reasoning is unreported, record it as unverified, never as the configured value.

Use the resolved implementation model for the existing brain/judge/reviewer independence checks, including after resolving `inherit-session`. Review seats keep their panel restrictions. A low-risk mode self-review uses the current implementation role; it is not an independent review. tdd-plan invoked inline to name a test uses the code role; standalone or delegated planning uses planning. Standalone review uses `roles.judgment_prose`.

## Hard rule

Never use a `-fast` model or fast mode. Never pass Auto, default, or an omitted model. Never inherit a parent model that can resolve to a fast variant.

If the requested non-fast model is unavailable, stop and report. Do not fall back to a fast slug, Auto, or another model.

A slug is fast when it contains `fast` (any case), or when a `fast` parameter is true. `fast: false` and `[fast=false]` are the only allowed fast settings.

## Spawn

Resolve `inherit-session` to the original operator chat model slug first. If that slug is fast, stop and report.

Pass a scoped brief and the resolved non-fast slug and reasoning on every Task, CreateAgent, or other subagent launch. Also pass fast disabled. Where the platform expects a string, use `"false"`. Where it expects bracket params, use `<slug>[fast=false]`. Where it expects `model_options`, set fast or speed off and do not set `"speed": "fast"`.

Do not omit `model`. Do not pass a bare family name that the harness can rewrite to `-fast`.

Built-in `explore` uses a faster model by default. Do not launch it. Explore and recap with a normal delegate on `roles.judgment_prose` and the spawn rule above.

## Computer use

The built-in browser and computer-use subagent pins its own model. The skill cannot set that model from `runtime.yaml`. Do not launch it. Drive the surface in the lead with the **control** skill, Playwright, or the project's verification skill, on the lead's non-fast model. If a harness starts computer-use anyway, record the actual slug it reports and flag a mismatch. Do not treat that seat as configured.

## Check

At run start, after reading `runtime.yaml`, reject the file when any `model` value contains `fast` or any `fast` key is true. Setup uses the same check. Run `../setup-dev-stack/scripts/check-models.sh` on the yaml when that script is present.

## Report

The actual model is the slug the harness reports for that seat, not the configured name. Telemetry, TOON, the close row, and the reply use that actual slug. Report the configured reasoning and actual reasoning when the harness exposes it. Flag a mismatch when actual differs from configured, including a fast rewrite of a non-fast slug.
