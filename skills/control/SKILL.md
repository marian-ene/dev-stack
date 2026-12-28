---
name: control
description: Drive the real product surface (app, API, CLI, job) for reproduction and verification using the project's documented verification path when one exists.
disable-model-invocation: true
---

# Control

Reproduce and verify on the surface users touch, not a proxy.

- Prefer a project verification skill documented in the meta workspace when one exists (`skills/verify-*/` in the target repo). When none exists, read **create-verification-skill** to add one, or **maintain-verification-skill** to audit an existing map.
- Otherwise follow documented launch and drive steps: HTTP for APIs, CLI commands, UI flows, or scheduled jobs the project already uses to prove behavior.
- Capture evidence the operator can inspect: command output, logs, screenshots, traces, or recordings.
- Run it yourself before asking the operator to reproduce. Ask the operator only when you state a specific reason the surface cannot be driven yet, and only after you exhaust what you can run locally.
- Do not launch the built-in browser or computer-use subagent. That seat pins its own model, and the skill cannot set it from `runtime.yaml`. Drive the surface in this session. See `../dev-stack-mode/models.md`.

This skill does not commit, push, or open pull requests; it defines how to drive and observe.