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

   Setup writes three files at the meta root. No IDE-specific paths.

   - **`.dev-stack/runtime.yaml`** — `planning` (reasoning high, stronger model) and the code roles (default reasoning medium), plus panels: 3 runners, 2 judges, 3 reviewers.
   - **`.dev-stack/git.yaml`** — per-repo trunk, release, and branch kinds.
   - **`.dev-stack/project.yaml`** — points at `.dev-stack/brain/README.md` and the link journal. Setup does not create the brain. Stories, when a run writes them, go in `.dev-stack/stories/`. An existing `docs/brain/` may be read once. New pages are not written under `docs/`.

5. Run **`dev-stack-mode`** for tasks (`dev-stack/skills/dev-stack-mode/SKILL.md`).

   A feature or bug run reads the project brain, grills the change, and asks once whether to write a spec and tasks. It then runs the matching playbook and updates only the brain pages the change touched. It does not map the whole meta folder. Full-meta mapping is a separate request: the operator starts `project-mapping` on purpose. The run stops before commit, push, and pull request.

**Pack-in-place:** If you open this repository root as the workspace (developing dev-stack itself), do not create `.dev-stack/brain/` or `.dev-stack/stories/` here. Project pages belong at a meta root that contains this pack as `dev-stack/`.

## Runtime file

See `examples/runtime.yaml` and `examples/project.yaml` in this repo.

## License

MIT — see [LICENSE](LICENSE).