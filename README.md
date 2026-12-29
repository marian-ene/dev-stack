# dev-stack

Portable **skills and runtime config** for rigorous agent work in a **meta-workspace**.

## Day 1

1. Create a **meta folder** that contains your project repos (api, ui, docs, etc.).
2. Clone this repository into that folder as **`dev-stack/`**:

   ```bash
   git clone https://github.com/marian-ene/dev-stack.git dev-stack
   ```

3. Open your agent IDE on the **meta root** (the parent of `dev-stack/`), not on a single app repo alone.

4. Run **`setup-dev-stack`** (slash skill or by reading `dev-stack/skills/setup-dev-stack/SKILL.md`).

   The slash menu only lists skills the harness already indexes. The pack stays in `dev-stack/skills/`. From the folder you opened (the meta root, or a single project root that contains `dev-stack/`), link that folder once:

   **Windows (PowerShell)**

   ```powershell
   New-Item -ItemType Directory -Force -Path .agents | Out-Null
   New-Item -ItemType Junction -Path .agents\skills -Target (Resolve-Path .\dev-stack\skills).Path
   ```

   **macOS and Linux**

   ```bash
   mkdir -p .agents
   ln -s dev-stack/skills .agents/skills
   ```

   `.agents/skills` is the shared place Copilot, Codex, Cursor, and Claude Code read. After a new chat, `/setup-dev-stack` (Copilot, Cursor, Claude Code) or `$setup-dev-stack` (Codex). The name is the skill name in the file, not the path. If `.agents/skills` already exists, do not replace it.

   Setup writes three files at the meta root. No IDE-specific paths.

   - **`.dev-stack/runtime.yaml`** — independent model and reasoning settings for planning, brain, code roles, and each L panel seat (3 runners, 2 judges, 3 reviewers; size picks how many run). Judges and reviewers are not the implement model. Model slugs must not contain `fast`.
   - **`.dev-stack/git.yaml`** — per-repo trunk, the release pattern, and the last known sprint. A story confirms that release before the branch is cut.
   - **`.dev-stack/project.yaml`** — points at `.dev-stack/brain/README.md` and the link journal. Setup does not create the brain. Stories, when a run writes them, go in `.dev-stack/stories/`. An existing `docs/brain/` may be read once. New pages are not written under `docs/`.

5. Run **`dev-stack-mode`** for tasks (`dev-stack/skills/dev-stack-mode/SKILL.md`).

   A feature or bug run reads the project brain, grills the change, asks once whether to write a spec and tasks, and sizes the task before any git command. It confirms the current sprint, cuts a branch only in the repos in scope, runs the matching playbook, and updates only the brain pages the change touched. Full-meta mapping is a separate `project-mapping` request.

   [Shipping](skills/dev-stack-mode/playbooks/shipping.md) is opt-in. Once implementation passes verification, the agent asks once whether to commit, push, and open or update PRs. Shipping ends with the PR links. The operator handles merge separately. Say “with Shipping” or “skip Shipping” at kickoff to settle that choice up front. To open PRs for already verified work later, ask `dev-stack-mode` to run Shipping for the repo and branch.

   Disable MCP servers this session does not need. Unused servers add noise and extra tool surface.

   Runs write `.dev-stack/telemetry/`. Nobody reads that folder unless you ask.

**Pack-in-place:** If you open this repository root as the workspace (developing dev-stack itself), do not create `.dev-stack/brain/` or `.dev-stack/stories/` here. Project pages belong at a meta root that contains this pack as `dev-stack/`.

## Runtime file

See `examples/runtime.yaml` and `examples/project.yaml` in this repo.

### Choose the model and reasoning for each role

Edit the relevant entries in `.dev-stack/runtime.yaml` or run `setup-dev-stack` again. For example, to plan with GPT Astra and update the brain with Sol, use the exact model slugs supplied by your harness:

```yaml
roles:
  planning:
    model: gpt-astra # replace with the harness's exact GPT Astra slug
    reasoning: high
  brain:
    model: sol # replace with the harness's exact Sol slug
    reasoning: high
```

Keep the other existing roles and panel entries. Each `feature_refactoring`, `bug_fix`, `perf_issue`, and `judgment_prose` role, and each individual runner, judge and reviewer, has its own `model` and `reasoning` (`low`, `medium`, `high`). Dev Stack delegates or switches to the selected settings when necessary; the harness must support selecting them. See the [model routing rules](skills/dev-stack-mode/models.md#role-routing).

## License

MIT — see [LICENSE](LICENSE).
