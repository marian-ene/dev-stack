# Cursor workspace install (meta root)

Wire **dev-stack** skills into Cursor when the IDE is opened on the **meta-workspace root** (parent of `dev-stack/`). No marketplace plugin required.

## What Cursor needs

| Need | Location |
|------|----------|
| Slash skills | `.cursor/skills/<skill-name>/SKILL.md` |
| Model roles | `.cursor/rules/dev-stack-models.mdc` (written by `/setup-dev-stack`) |
| MCP / settings | Optional: existing `.cursor/mcp.json`, `settings.json` |

## Recommended approach: directory junctions (Windows)

**Why junctions:** Work on Windows without Developer Mode admin symlinks; junctions are directory links that git usually ignores if `.cursor/skills/` is gitignored; teammates re-run install after clone.

From **meta root** (PowerShell):

```powershell
$meta = (Get-Location).Path
$skills = Join-Path $meta ".cursor\skills"
New-Item -ItemType Directory -Force -Path $skills | Out-Null

foreach ($name in @("setup-dev-stack", "dev-stack-mode")) {
  $target = Join-Path $meta "dev-stack\skills\$name"
  $link   = Join-Path $skills $name
  if (-not (Test-Path $target)) { throw "Missing $target — clone dev-stack first." }
  if (Test-Path $link) { Remove-Item $link -Force -Recurse -ErrorAction SilentlyContinue }
  cmd /c mklink /J "$link" "$target"
}
```

Verify:

```powershell
Get-ChildItem .cursor\skills\setup-dev-stack\SKILL.md
```

`/setup-dev-stack` may run these steps for you when Cursor has shell access and `dev-stack/` is present.

## macOS / Linux: symlinks

From meta root:

```bash
mkdir -p .cursor/skills
for name in setup-dev-stack dev-stack-mode; do
  ln -sfn "../../dev-stack/skills/$name" ".cursor/skills/$name"
done
```

## Alternative: copy (offline / policy blocks links)

```powershell
Copy-Item -Recurse -Force dev-stack\skills\setup-dev-stack .cursor\skills\
Copy-Item -Recurse -Force dev-stack\skills\dev-stack-mode   .cursor\skills\
```

Re-copy when you `git pull` dev-stack.

## Alternative: path-only (no junctions)

Add `.cursor/rules/dev-stack-paths.mdc`:

```yaml
---
description: Paths to dev-stack content pack skills
alwaysApply: true
---
# Read skills from dev-stack/skills/<name>/SKILL.md when a slash skill is not registered.
# Mode entry: dev-stack/skills/dev-stack-mode/SKILL.md
```

Slash menu may not list skills until junctions or copies exist — **prefer junctions**.

## Team git policy

- Commit: `.cursor/rules/dev-stack-models.mdc` **or** `dev-stack-models.example.mdc` + gitignore local overrides — team choice.
- Gitignore: `.cursor/skills/` (links) via repo `.gitignore`; document re-run of this file in onboarding.
- Commit: `dev-stack` as **submodule** at `dev-stack/` for pinned version.

## After install

1. New Cursor chat from meta root.
2. Run `/setup-dev-stack`.
3. Use `/dev-stack-mode` for tasks.