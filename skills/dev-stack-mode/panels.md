# Panels

Read this file when sizing or choosing a review; read it for standalone panel playbooks too. Read it once per run.

The lead owns synthesis. Delegates do distinct scoped work. Judges and reviewers never use a code-role model (`feature_refactoring`, `bug_fix`, `perf_issue`). Do not copy that model onto a judge or reviewer. The leading session applies the fixes. A delegated fix edit uses the playbook code role. The reviewer pass does not.

Never use a `-fast` model or fast mode on a panel seat. Spawn each seat with that seat’s non-fast `model` and fast disabled (`"false"` where the platform expects a string). If that model is unavailable, stop and report. Do not fall back to fast. See [models.md](models.md).

`inherit-session` is the original operator chat model, not a copy of another role. S and M seats are non-Opus. If a configured seat model is Opus, do not use it on S or M; ask once for a non-Opus slug. Opus is allowed on at most one seat, and only on L, on `no_reviewers[2]`.

Stored lists in runtime.yaml are maximums: 3 runners, 2 judges, 3 reviewers. Keep version 1 configurations. Size sets ceilings; select configured seats within those ceilings. For S and M select from the front of each list. No runner or judge is needed if the lead can settle the design from evidence.

## Size and phase selection

Assess design uncertainty, impact (boundaries, callers, data, security, rollout), regression risk, and whether architecture is agreed. Record the evidence, selected size, phases and reason for omissions in the story decision row. Estimated lines and repo count inform impact but never determine size on their own.

| Size | Typical evidence | Runners (max) | Judges (max) | Reviewers (max) |
|------|------------------|---------------|--------------|-----------------|
| S | Local, low-risk, known design | 0 | 0 | 0 |
| M | Bounded uncertainty or meaningful impact | 2 | 1 | 1 |
| L | Open architectural decisions, broad impact or significant risk | 3 | 2 | 3 |

- A complete issue with settled design, or a confirmed design, skips runners and judges at any size. Reuse the decision and trace the affected boundaries.
- Unsettled design uses only distinct runners needed to resolve it. Use a judge when alternatives need independent comparison. Record the winning shape.
- Significant-risk implementation requires at least one independent reviewer of the implemented diff and proof, regardless of design certainty. For judgment/prototype use review only when an independent challenge adds value to the recommendation or experiment. Security, breaking contracts, consequential data changes and broad regression exposure are risk signals. Increase seats only for distinct review questions. Low-risk work gets focused self-review.
- On L with significant risk, select no_reviewers[2] for the final independent review; it is the only seat that may be Opus. Design review cannot replace review of implementation.
- Reassess on new risk or uncertainty; change size or remaining seats based on evidence, not diff length. Reuse valid findings.

## Capacity and execution

Check available delegate slots before launch. Reserve a slot for required final review or finish and release earlier delegates before review. With limited capacity, run necessary distinct seats sequentially. If independent review is required but unavailable, report the blocker and do not ship.

Give each delegate a compact brief (goal, scoped paths, constraints, verified findings, output and proof); do not inherit the entire conversation when a brief suffices. Reuse a compatible delegate for related follow-up work when it reduces cost, but never reuse an implementer as its independent reviewer. Parallelize only independent work with concrete benefit; isolate conflicting writes. The lead synthesizes and applies fixes with the code role.

Runners propose distinct shapes; build experiments only to discriminate. Judges compare relevant evidence. Reviewers apply code-review to the implemented diff, concentrating on assigned risks and missing proof. Reuse completed review findings and recheck affected areas after fixes.

## Report

Return panel results in TOON (`toon.md`): seat, configured model, actual model, pick or finding. Actual is the harness slug that ran. The lead’s reply also states configured vs actual for the lead and every delegate, and flags a mismatch.
