# Page contract

Project mapping and grill-reqs use this contract for every linked Markdown page they create or update. The brain pages stay in the project, under the meta root `.dev-stack/brain/`. They are not part of the dev-stack pack. Do not write them under `docs/`.

## Frontmatter

Follow the target repo's metadata conventions. By default, use the page title as its name and put `description` and `why` in YAML frontmatter.

- **description** — a short account of what the page covers.
- **why** — one concrete sentence that states when to consult the page and what decision it informs or what mistake it helps prevent. Ground it in verified behavior or confirmed intent. Revise it when the page's purpose changes. If the purpose is unclear, flag it as an open question instead of inventing a purpose.

Use `why` to judge whether a linked page is relevant to the current task.

## Three kinds of claim

Keep these distinct on the page:

- **Observed** — behavior verified in code, tests, or configuration. Record it so a reader can understand the code. Observation is not agreement.
- **Confirmed** — an intended direction, business rule, architectural decision, or coding convention the developer has confirmed. Record it as agreed only after that confirmation.
- **Open** — a finding the developer has not decided, or has asked to revisit. Mark it open. Leave implementation for a separate task.

Do not write an observed pattern into accepted architecture, rules, or standards until it is confirmed. A rejected or undecided behavior stays out of those pages. Report it as a discrepancy with evidence, or record it as a known deviation only when the developer asks.
