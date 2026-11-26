---
name: workflow-diagram
description: Create or update Mermaid workflow diagrams (AWX-style controller workflows) with one consistent standard - Start node, compact numbered labels, per-node fitted widths, green/red/blue connector semantics - for READMEs and docs/workflows.md. Run only when the user explicitly invokes /workflow-diagram.
argument-hint: "<workflow name> [source: docs/workflows.md section | reference image path]"
---

# /workflow-diagram - one standard for every workflow diagram

Goal: every workflow diagram in every README and in `docs/workflows.md` looks and behaves the same. The standard below is the single source of truth; the generator script applies the mechanical parts so they are never done by hand.

## Rules

- Facts come from the workflow table, controller export or implementation artifacts. Never infer undocumented edge conditions, approval behavior, failure routes or controller settings. If a fact is missing, ask.
- A reference image is the source of truth for layout and connector colors only when the task is to reproduce it. If image and written definition disagree, keep the documented behavior and report the discrepancy.
- Every artifact is written in English, even if the chat is in another language.
- Do not touch unrelated hand-authored assets (PNG, Draw.io). Do not change Ansible, Python, inventory or controller configuration.
- Commands you may run: the generator script, `npm run docs:render:<name>` or `mmdc` for rendering, `git diff --check`, and image-analysis snippets for color extraction. Nothing else.
- The standard lives only in this skill. `docs/diagrams/` holds diagrams only (`.mmd`): never create a README, template or example there. If the repo already has a `docs/diagrams/README.md`, tell the user it is redundant and ask whether to remove it; do not delete it yourself, and do not treat its content as overriding this skill.

## The standard

**Structure**
- `flowchart LR`. One Mermaid edge per controller edge, in a stable order (`linkStyle` uses zero-based indexes).
- Every workflow begins with a Start node and a first-declared `Start --> <first node>` edge, styled blue (`always`). Start is circular, centered, 80px wide.
- Preserve sequential nodes, forks, joins, parallel lanes and terminal nodes exactly as documented.
- No visible edge labels, link tags, legends or condition text unless the user asks.

**Node labels**
- Only the compact numbered name, centered, single line: `<b>1. Node name</b>`.
- Never put a job-template id, nested-workflow name or playbook/detail line in a label. That detail goes in `docs/workflows.md`.
- Shapes: `[Job]` job template, `[[Nested workflow]]` nested workflow, `{Approval}` approval or human decision, `{{Gate}}` automated condition or group gate. Use a different shape only if a reference image clearly does.

**Widths**
- Each node gets its own label width fitted to its own text (natural unwrapped width read from a render, plus roughly 12-20px). Never copy one shared width across all nodes, and never guess from character counts alone.
- `wrappingWidth` is set once per diagram, equal to the widest fitted node.
- Mermaid adds about 30px of internal padding on the leading edge when the declared width is narrower than the natural text. Confirm the final margin on both edges in the render.

**Colors (AWX convention)**
- green `#5cb85c` = on success, red `#d9534f` = on failure, blue `#337ab7` = always.
- Node style: light-gray fill, blue border, dark text (applied by the generator).
- `linkStyle` takes `stroke:` and `stroke-width:` only. Never `color:` (Mermaid CLI 11 rejects it).
- When reproducing an image, extract each connector color from it and map it to these semantics. If a route cannot be resolved, record it as unresolved and ask; never guess. Procedure in `references/image-color-extraction.md`.

**Files**
- `docs/diagrams/<name>.mmd`: the diagram source and the only file kept there. It carries its own spec in a `%% spec-begin ... %% spec-end` comment block, so it can be regenerated.
- `docs/images/<name>.svg`: rendered output (SVG by default; PNG only if an existing consumer requires it).
- `<name>` is the existing name if the diagram already has one; otherwise the authoritative workflow heading in kebab-case. If the repo already uses a different SVG name for that diagram, keep it.
- One npm script per diagram: `"docs:render:<name>": "mmdc -i docs/diagrams/<name>.mmd -o docs/images/<name>.svg -b transparent"`.
- A spec template and a generated example live in this skill's `references/` (`example-main-workflow.spec.yml`, `example-main-workflow.mmd`). Read them to see the exact format; their widths are illustrative.

## Procedure

1. **Resolve the repo and the workflow.** Ask if either is ambiguous. Read the authoritative source (workflow table, export, implementation) and, if given, the reference image.
2. **Write the spec** in a scratch location (not in `docs/diagrams/`), following `references/example-main-workflow.spec.yml`: `name`, `start`, `nodes[id,label,type,width]`, `edges[from,to,when]`. The edge key is `when`, not `on` (YAML reads a bare `on` as `true`). Put a `width` only if you have a measured one.
3. **Generate the diagram:**
   `python3 ~/.copilot/skills/workflow-diagram/scripts/build_mmd.py <spec file> -o docs/diagrams/<name>.mmd --table`
   The script validates the spec, embeds it in the `.mmd`, inserts Start and its edge, applies shapes and classes, and computes every `linkStyle` index. If it reports ESTIMATED widths, continue to step 5; they are placeholders. To change an existing diagram later, edit the spec block inside its `.mmd` and run `build_mmd.py docs/diagrams/<name>.mmd` (it regenerates in place). Never hand-edit the Mermaid below the spec block.
4. **Render:** `npm run docs:render:<name>` (add the npm script if missing). If `mmdc` or its dependencies are unavailable, keep the valid `.mmd`, say so, and do not fabricate an image.
5. **Fit the widths.** Read each label's natural width from the rendered SVG (or from a throwaway probe `.mmd` with an unconstrained `wrappingWidth`), add 12-20px, write the widths into the spec block of the `.mmd`, regenerate and re-render. Repeat until no label wraps, clips or overlaps.
6. **Validate the SVG, not only the `.mmd`:** it exists and is non-empty; expected labels and connector colors are present; fork/join lanes are separated; every label is centered on one line; no label crosses its node border or another node.
7. **Wire the docs.**
   - Embed or link the rendered SVG from the consuming Markdown (README or `docs/workflows.md`) and verify the link. Never leave a new SVG orphaned.
   - In `docs/workflows.md`, record the per-node detail (job template, nested workflow, playbook) and, for image-backed workflows, every connector's source, target, color and semantic (the script's `--table` output) plus any unresolved route.
8. **Run `git diff --check`** on tracked files and report.

## Completion checklist

- [ ] Facts verified against the authoritative source
- [ ] `.mmd` (with its embedded spec) and SVG present and in sync; nothing else added under `docs/diagrams/`
- [ ] Start node first, circular, centered; its edge first and blue
- [ ] Labels are compact numbered names only, centered, one line
- [ ] Per-node fitted widths; `wrappingWidth` equals the widest node
- [ ] Forks, joins and lanes match the source
- [ ] Connector colors follow green/red/blue; match the image when one exists
- [ ] `docs/workflows.md` updated (node detail, edge table, unresolved routes)
- [ ] Consuming Markdown links the SVG and the link works
- [ ] No edge labels or legends unless requested

## Report back

Files written or updated, facts used, widths measured vs estimated, validation performed, and any unresolved route or rendering limitation.
