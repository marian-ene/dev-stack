---
name: tdd
description: "Bug playbook test. Write the cheap failing regression test, run it, then make the change that makes it pass. Required on every bug implementation. Not tdd-plan. Do not skip the failing test."
disable-model-invocation: true
---

# TDD Bug Fix

**Red then Green.** Every implementation, feature or bug, writes a failing test, runs it, then makes the change that makes it pass. A feature loads `tdd-plan` and does not stop there. A bug loads `tdd`, and that cheap failing test is required. `tdd-plan` and `tdd` stay separate.

This skill writes the cheap failing regression test for a bug. It is not `tdd-plan`. `tdd-plan` only plans a cycle and does not edit tests. Feature implement loads `tdd-plan`, then writes its own failing test. Do not merge the two procedures.

The failing test is required. Make the broken behavior executable before changing production code. Use the cheapest focused test that fails for this bug. Do not skip Red because the path is unclear, and do not reach for a broad harness, brittle mocks, slow end-to-end infrastructure, or large unrelated fixture churn.

When `<meta>/.dev-stack/runtime.yaml` exists, use the configured model and reasoning for `roles.bug_fix`, or the assigned runner seat when executing a panel variant. Follow [model routing](../dev-stack-mode/models.md#role-routing).

## Workflow

1. **Understand the bug.** Identify the intended behavior, current behavior, affected path, and smallest observable reproduction.
2. **Choose the narrowest executable check.** Prefer the closest unit, component, integration, or regression test already used for that codepath. The cheap failing test is required. Write it on the narrowest boundary that can fail for this bug.
3. **Write the failing test first.** Add the smallest focused test that would have caught the bug. The test should encode intended behavior, not mirror the current implementation.
4. **Run the new test before fixing.** Confirm it fails for the intended reason. If it passes or fails for an unrelated reason, correct the test or reproduction before editing the implementation.
5. **Fix the bug.** Make the smallest production change that satisfies the intended behavior while preserving nearby contracts.
6. **Rerun the regression test.** Confirm the test now passes.

## Keep the test cheap

The failing test stays the cheapest check that fails for this bug. A bad test mostly tests mocks, encodes current implementation details, depends on timing or unrelated global state, or needs expensive infrastructure. Replace a bad test with a cheaper focused one. Do not skip the failing test.

## Guardrails

- Do not change tests merely to match a wrong implementation.
- Do not weaken existing assertions unless the expected behavior has genuinely changed and the reason is clear.
- Keep the regression test focused on the bug. Avoid broad fixture churn or unrelated coverage expansion.
- If the bug is flaky, make the test deterministic where possible and document the signal being locked down.
- If the bug exposes a broader class of failures, first land the focused regression path, then consider additional sibling coverage.

## Final Response

Report the evidence, not just the outcome:

- Name the failing-before test and the failure it produced.
- Name the passing-after test run and any nearby validation performed.

This skill does not commit, push, or open pull requests.
