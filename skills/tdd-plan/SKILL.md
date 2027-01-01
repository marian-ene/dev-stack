---
name: tdd-plan
description: Plan Red–Green verification for a feature, regression, spec, or task. Use to identify test boundaries, scenarios, expected failures, and verification steps for an implementer. Plans only. Does not edit tests or production code. Distinct from the bug-test skill tdd, which writes a failing regression test.
---

# Test-Driven Development Planning

Keep application code, test files, and configuration read-only. This skill only plans. The bug-test skill `tdd` (`../tdd/SKILL.md`) writes a failing regression test. Do not merge the two procedures. Feature implement loads this skill. The bug playbook loads `tdd` instead.

## Runtime role

When runtime.yaml exists, follow [model routing](../dev-stack-mode/models.md#role-routing) before starting this role; use the configured model and reasoning.

Inline test selection uses the code role; standalone or delegated planning uses `roles.planning`: the configured reasoning (default `medium`) and non-fast model, with fast disabled. The later Red and Green edits belong to implement, which uses the code role (`feature_refactoring` or `bug_fix`), default reasoning `medium`. Do not use the code role's model for a judge or reviewer.

## Project brain and stories

Resolve `<meta>` as the parent of the `dev-stack/` directory that contains this skill. Read `<meta>/.dev-stack/project.yaml` when it exists and reuse supplied brain findings or open `docs_index` if needed (`.dev-stack/brain/README.md`). If that index is missing and `<meta>/docs/brain/README.md` exists, read the old index once and do not write to it. Write a standalone plan under `<meta>/.dev-stack/stories/`, never under `docs/` and never inside the pack.

Read the acceptance criteria in the relevant `<meta>/.dev-stack/stories/` spec or task, or use the supplied bug report. Read applicable project instructions, verification guidance in the project brain, and nearby code and tests. Prepare one Red–Green cycle per observable behavior for the implementer.

## Choose a test boundary

- Use the boundary documented in the spec or task when it can demonstrate the criterion. A boundary is a supported interface where a caller can observe behavior, such as an API, command, service interface, event, or user flow.
- Otherwise, choose the smallest established boundary that can catch the actual regression. Use a broader test where integration is part of the behavior. Clarify consequential changes to public contracts or testing strategy when the project has left the decision open.
- Describe observable assertions grounded in the requirement, a worked example, or a known input and output. Identify the project's test harness and any existing fixtures worth reusing. Prefer real in-process collaborators and suggest substitutes at external or nondeterministic boundaries where they help control the test. Keep assertions independent of private implementation and duplicated production logic.

## Specify Red and Green

1. **Red.** Describe a focused test with its setup, action, expected assertion, and the failure that would demonstrate the missing behavior or regression. Name the focused test command if known.
2. **Green.** Describe the observable result that should pass after the smallest change through the normal entry point. Name any surrounding tests that should be rerun.

The plan does not end the code pass. Implement still writes the failing test and runs it before production code. Do not hand off a validation note in place of that test.

## Hand off the test plan

When invoked by Implement, return the focused plan to the caller. For a standalone request, use the requested documentation path or add it to the relevant spec or task's verification section. When there is no existing spec or task, use `<meta>/.dev-stack/stories/<spec-name>/test-plan.md`. Reuse an existing story folder or derive the folder name from the change name in kebab-case. Honor a no-write request by returning the plan in the conversation.
