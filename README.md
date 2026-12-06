# dev-stack

Open-source **agent engineering suite**: skills, principles, and playbooks for rigorous work on any language and any harness. Inspired by [pstack](https://github.com/cursor/plugins/tree/main/pstack) (MIT); dev-stack is a **content pack** you place in a **meta-workspace**, not a marketplace plugin.

## Quick start (day 1)

### 1. Meta workspace

Create one folder that holds every repo for your project, for example:

```text
C:\AzDo\my-product\
  bb-api\
  bb-ui\
  docs\
  dev-stack\          ← clone this repo here
```

Open your IDE **on the meta root** (`my-product/`), not on a single child repo.

### 2. Add dev-stack

```bash
cd C:\AzDo\my-product
git clone https://github.com/marian-ene/dev-stack.git dev-stack
```

### 3. First command in agent chat

With cwd = meta root, run:

```text
/setup-dev-stack
```

That skill checks layout, wires Cursor skill discovery (see below), picks model roles and budget, and writes **`.cursor/rules/dev-stack-models.mdc`** in the meta root.

### 4. Wire Cursor skills (once per meta workspace)

Follow [adapters/cursor/workspace-install.md](adapters/cursor/workspace-install.md) — junctions from `.cursor/skills/` to `dev-stack/skills/*` on Windows, or symlinks on macOS/Linux. Re-run `/setup-dev-stack` if you change harness or models; it is idempotent.

### 5. Rigorous tasks

After setup:

```text
/dev-stack-mode <your goal and how to verify>
```

## Expected meta layout

```text
<meta-root>/
  dev-stack/                 # This repository (clone or submodule)
    skills/
      setup-dev-stack/
      dev-stack-mode/
    adapters/
  .cursor/
    rules/
      dev-stack-models.mdc   # Written by /setup-dev-stack
    skills/                  # Junctions → dev-stack/skills/<name>
      setup-dev-stack/       # Created by workspace-install or setup
      dev-stack-mode/
  AGENTS.md                  # Optional: point teammates here
  <app-repos>/               # bb-api, services, UI, etc.
```

## Attribution

Methodology and setup flow are **inspired by pstack** (Lauren Tan, MIT). dev-stack is maintained separately by Marian Ene; ported content will cite upstream where applicable.

## License

MIT — see [LICENSE](LICENSE).