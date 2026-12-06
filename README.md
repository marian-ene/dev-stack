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

   Setup writes **`.dev-stack/runtime.yaml`** at the meta root: per-role reasoning and model choices. No IDE-specific paths.

5. Run **`dev-stack-mode`** for tasks (`dev-stack/skills/dev-stack-mode/SKILL.md`).

**Pack-in-place:** If you open this repository root as the workspace (developing dev-stack itself), setup writes `.dev-stack/runtime.yaml` here.

## Runtime file

See [docs/runtime roles schema](https://github.com/marian-ene/dev-stack) in Project Context, or `examples/runtime.yaml` in this repo.

## License

MIT — see [LICENSE](LICENSE).