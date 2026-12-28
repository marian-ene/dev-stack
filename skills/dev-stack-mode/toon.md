# TOON

Token-oriented notation for agent-to-agent handoffs only: context packs, decision rows passed between agents, and panel results. Brain pages and specs stay prose. Do not rewrite them into TOON.

A block is a name, a count, a field list, then one row per item. Fields are comma-separated. Quote a value that contains a comma.

```
panel[2]{seat,configured,actual,result}:
  judge-1,inherit-session,inherit-session,shape-b
  reviewer-1,inherit-session,inherit-session,missing-proof
```

`configured` is the runtime.yaml model. `actual` is the harness slug that ran, not the configured name. When they differ, set `result` to `mismatch` on that row. A `-fast` actual is a mismatch.

The context pack is `<meta>/.dev-stack/stories/<id>/context.md`, written once, under 150 lines. Open with a short prose goal, then TOON blocks for scope, decisions, and proof. Delegates receive that file. They receive a SKILL.md, a playbook, or a brain page only when a concrete finding needs that file.
