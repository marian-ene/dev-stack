# Prototype playbook

**Runtime role:** `judgment_prose` from `<meta-root>/.dev-stack/runtime.yaml`

**You own the design decision, not the code.** The prototype is a throwaway instrument. The real build follows **feature.md**.

The one playbook where the Laziness Protocol's "smallest change" and the verification bar invert. Speed over polish, code quality does not matter, no production planning. The rigor is in picking the right design cheaply. Propose variations the operator did not ask for; throw an approach away and try another.

**Stop before landing.** This playbook ends at a design recommendation and scratch artifacts. Do **not** commit, **not** push, and do **not** open or update a pull request. Do **not** implement production code in product trees.

Copy the numbered steps below into the todo list in order.

1. **Scope the decision** — Name which layout, interaction, density, or—for an empirical fork—which behavior, timing, or approach the prototype exists to settle. No decision means no prototype; route to **feature.md** instead.

2. **Gather references** — When the design space is open, search for prior art and summarize themes, palettes, and layouts; let the operator pick directions before building. Skip when the direction is set.

3. **Build throwaway** — Work in an isolated scratch directory, separate from production source. For a visual decision, vanilla HTML/CSS/JS or the lightest stack that renders the idea, CDN deps, a dev server with hot reload. For a behavioral or timing decision, the smallest script that exercises the question. No production framework, no tests, no abstractions.

4. **Compare alternatives (panel)** — Read **principle-exhaust-the-design-space**. Size the decision and select only useful panel phases and seats per `../panels.md`: each selected runner in `panels.no_runners` builds a distinct labeled variant in scratch (or one switcher demo per runner when isolation requires serial runs); lead picks; selected judges in `panels.no_judges` compare evidence; selected reviewers in `panels.no_reviewers` challenge whether the choice settles the scoped decision. Spawn each seat with that seat’s non-fast model and fast disabled. Combine survivors behind one switcher when useful for step 5.

5. **Verify on the matching surface** — For a visual decision, screenshot each variant via the **control** skill and drive the interaction. For a behavioral or timing decision, observe what you are deciding by logging timing, printing output, or watching the render. The observation is the test, not an assertion.

6. **Recommend and hand off** — Present alternatives, tradeoffs, and a recommendation. The output is the decision plus the throwaway artifact, not shippable code. Hand the chosen direction to **feature.md** for the real build; read **control** if the operator needs a verification path before feature work.

Telemetry: the lead writes this run's one file before the final reply, per `../telemetry.md`. This playbook is unfinished while that `run` line is missing.

## Reply

State the variants explored, the evidence (screenshots for a visual decision; observed output or timing for a behavioral one), tradeoffs, your recommendation, and the scratch path. Say plainly that the prototype is throwaway and that landing and production implementation are out of scope for this playbook.