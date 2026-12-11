# Panels

Read this file when a playbook step names a panel. Read it once per run.

The lead owns synthesis. Panel delegates do the parallel work. Judges and reviewers never use a code-role model (`feature_refactoring`, `bug_fix`, `perf_issue`). Do not copy that model onto a judge or reviewer. The leading session applies the fixes. A delegated fix edit uses the playbook code role. The reviewer pass does not.

`inherit-session` is the current chat model, not a copy of another role. S and M seats are non-Opus. If a configured seat model is Opus, do not use it on S or M; ask once for a non-Opus slug. Opus is allowed on at most one seat, and only on L, on the final review.

Stored lists in `runtime.yaml` are the M lists: `no_runners` 3, `no_judges` 2, `no_reviewers` 3. Size picks how many seats run. When no size was recorded, use the M counts. Extra L seats reuse the last non-Opus model in that list. Do not grow the yaml lists.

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
| S | none | none | 1, from `no_reviewers[0]` | the lead |
| M | 3 | 2 | 3 | runners, then judges |
| L | 5 | 3 | 4, then 1 final review | runners, then judges |

## Runner phase

Skip on S. Otherwise spawn one fresh delegate per runner seat, in parallel when they do not write the same paths. When they would, isolate (scratch dirs or separate worktrees). Each runner uses only that seat’s `reasoning` and `model`. Runners write variants. The lead picks a provisional winner before judges.

## Judge phase

Skip on S. Otherwise one fresh delegate per judge seat. Each judge uses only that seat’s model. They compare the variants and the lead’s pick. The lead keeps one winner.

## Reviewer phase

One fresh delegate per reviewer seat. Each uses only that seat’s model. They attack the winner for holes, missing proof, scope creep, and regressions. The leading session applies the fixes.

On L, after those reviewers, one final review seat. That is the only seat that may be Opus.

## Report

Return panel results in TOON (`toon.md`): seat, configured model, actual model, pick or finding. The lead’s reply also states configured vs actual for the lead and every delegate, and flags a mismatch.
