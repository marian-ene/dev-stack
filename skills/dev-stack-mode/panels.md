# Panels

Read this file when a playbook step names a panel. Read it once per run.

The lead owns synthesis. Panel delegates do the parallel work. Judges and reviewers never use a code-role model (`feature_refactoring`, `bug_fix`, `perf_issue`). Do not copy that model onto a judge or reviewer. The leading session applies the fixes. A delegated fix edit uses the playbook code role. The reviewer pass does not.

Never use a `-fast` model or fast mode on a panel seat. Spawn each seat with that seat’s non-fast `model` and fast disabled (`"false"` where the platform expects a string). If that model is unavailable, stop and report. Do not fall back to fast. See [models.md](models.md).

`inherit-session` is the original operator chat model, not a copy of another role. S and M seats are non-Opus. If a configured seat model is Opus, do not use it on S or M; ask once for a non-Opus slug. Opus is allowed on at most one seat, and only on L, on `no_reviewers[2]`.

Stored lists in `runtime.yaml` are the L lists (the maximum): `no_runners` 3, `no_judges` 2, `no_reviewers` 3. Size picks how many seats run from the front of each list. When no size was recorded, use the M counts. Do not grow the yaml lists.

## Size

Score each signal, then take the highest tier. Never move down.

| Signal | S | M | L |
|--------|---|---|---|
| Repos touched | 1 | 2 | 3 or more |
| Public contract change | no | no | yes |
| Estimated lines | 80 or fewer | 81–300 | more than 300 |
| Unknowns | none | bounded | open |
| Design shapes | 1 | 2 or 3 | 4 or more, or still unset |

Record the size and the signal that set it. If the diff later exceeds the tier, move up exactly one tier and run the panel phases the old tier skipped. Do not jump two tiers in one move.

## Counts

| Size | Runners | Judges | Reviewers | Who names the shape |
|------|---------|--------|-----------|---------------------|
| S | 1, from `no_runners[0]` | 1, from `no_judges[0]` | 1, from `no_reviewers[0]` | the lead |
| M | 2 | 2 | 2 | runners, then judges |
| L | 3 | 2 | 3; `no_reviewers[2]` is the final review seat | runners, then judges |

## Runner phase

Spawn one fresh delegate per runner seat for the size, in parallel when they do not write the same paths. When they would, isolate (scratch dirs or separate worktrees). Each runner uses only that seat’s `reasoning` and non-fast `model`, with fast disabled. Runners write variants. The lead picks a provisional winner before judges.

## Judge phase

One fresh delegate per judge seat for the size. Each judge uses that seat’s own non-fast model and reasoning, with fast disabled. They compare the variants and the lead’s pick. With one judge seat, that judge validates the runner’s variant against the lead’s plan. The lead keeps one winner.

## Reviewer phase

One fresh delegate per reviewer seat for the size. Each uses that seat’s own non-fast model and reasoning, with fast disabled. They attack the winner for holes, missing proof, scope creep, and regressions. The lead coordinates fixes using the implementation role's settings.

On L, `no_reviewers[2]` is the final review seat. That is the only seat that may be Opus.

## Report

Return panel results in TOON (`toon.md`): seat, configured model, actual model, pick or finding. Actual is the harness slug that ran. The lead’s reply also states configured vs actual for the lead and every delegate, and flags a mismatch.
