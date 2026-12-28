# Models

Read this file at run start, once. Every spawn, role, and panel seat follows it.

## Hard rule

Never use a `-fast` model or fast mode. Never pass Auto, default, or an omitted model. Never inherit a parent model that can resolve to a fast variant.

If the requested non-fast model is unavailable, stop and report. Do not fall back to a fast slug, Auto, or another model.

A slug is fast when it contains `fast` (any case), or when a `fast` parameter is true. `fast: false` and `[fast=false]` are the only allowed fast settings.

## Spawn

Resolve `inherit-session` to the current chat model slug first. If that slug is fast, stop and report.

Pass the resolved non-fast slug on every Task, CreateAgent, or other subagent launch. Also pass fast disabled. Where the platform expects a string, use `"false"`. Where it expects bracket params, use `<slug>[fast=false]`. Where it expects `model_options`, set fast or speed off and do not set `"speed": "fast"`.

Do not omit `model`. Do not pass a bare family name that the harness can rewrite to `-fast`.

Built-in `explore` uses a faster model by default. Do not launch it. Explore and recap with a normal delegate on `roles.judgment_prose` and the spawn rule above.

## Computer use

The built-in browser and computer-use subagent pins its own model. The skill cannot set that model from `runtime.yaml`. Do not launch it. Drive the surface in the lead with the **control** skill, Playwright, or the project's verification skill, on the lead's non-fast model. If a harness starts computer-use anyway, record the actual slug it reports and flag a mismatch. Do not treat that seat as configured.

## Check

At run start, after reading `runtime.yaml`, reject the file when any `model` value contains `fast` or any `fast` key is true. Setup uses the same check. Run `../setup-dev-stack/scripts/check-models.sh` on the yaml when that script is present.

## Report

The actual model is the slug the harness reports for that seat, not the configured name. Telemetry, TOON, the close row, and the reply use that actual slug. Flag a mismatch when actual differs from configured, including a fast rewrite of a non-fast slug.
