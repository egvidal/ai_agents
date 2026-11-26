#!/usr/bin/env python3
"""Generate a workflow Mermaid diagram (.mmd) from a small spec file.

Usage:
  build_mmd.py <spec.yml|spec.json> -o docs/diagrams/<name>.mmd [--table]   # create
  build_mmd.py docs/diagrams/<name>.mmd [--table]                           # regenerate in place

The generated .mmd carries its own spec in a "%% spec-begin ... %% spec-end"
comment block, so the .mmd is the only file that needs to live in docs/diagrams/.
To change a diagram, edit the spec block inside the .mmd and run the script on it.
The script inserts the Start node and its edge, applies the shapes/classes/colors
of the workflow diagram standard, and computes the zero-based linkStyle indexes,
so none of that is done by hand.

Spec format (YAML or JSON):
  name: main-workflow            # kebab-case, used for the default output name
  start: inv_cleanup             # id of the first workflow node
  nodes:
    - id: inv_cleanup            # [A-Za-z0-9_]+
      label: "1. Inv Group Cleanup"
      type: job                  # job | workflow | approval | gate (default: job)
      width: 150                 # optional fitted px; if omitted it is ESTIMATED
  edges:                         # declaration order is preserved
    - {from: inv_cleanup, to: healthcheck, when: success}   # success | failure | always
                                 # (the key is 'when', not 'on': YAML 1.1 reads a bare 'on' as true)
"""
import argparse
import json
import re
import sys
from pathlib import Path

COLORS = {"success": "#5cb85c", "failure": "#d9534f", "always": "#337ab7"}
SHAPES = {"job": ("[", "]"), "workflow": ("[[", "]]"), "approval": ("{", "}"), "gate": ("{{", "}}")}
ID_RE = re.compile(r"^[A-Za-z0-9_]+$")
NUMBERED_RE = re.compile(r"^\d+[A-Za-z]?\.\s+\S")

INIT = ('%%{{init: {{"flowchart": {{"htmlLabels": true, "nodeSpacing": 45, "rankSpacing": 72, '
        '"curve": "linear", "wrappingWidth": {wrap}}}, "theme": "base", "themeVariables": '
        '{{"background": "#f0f0f0", "primaryColor": "#f0f0f0", "primaryTextColor": "#303040", '
        '"primaryBorderColor": "#0070b0", "lineColor": "#0070b0", "fontFamily": "Arial, sans-serif"}}}}}}%%')

CLASSDEFS = """\
    classDef start fill:#0070b0,stroke:#0070b0,color:#ffffff,stroke-width:2px;
    classDef job fill:#f0f0f0,stroke:#0070b0,color:#303040,stroke-width:2px;
    classDef workflow fill:#f0f0f0,stroke:#0070b0,color:#303040,stroke-width:2px;
    classDef approval fill:#f0f0f0,stroke:#0070b0,color:#303040,stroke-width:2px;
    classDef gate fill:#f0f0f0,stroke:#0070b0,color:#303040,stroke-width:2px;"""


def extract_embedded_spec(text):
    lines, inside = [], False
    for line in text.splitlines():
        if line.strip() == "%% spec-begin":
            inside = True
            continue
        if line.strip() == "%% spec-end":
            break
        if inside:
            lines.append(re.sub(r"^%% ?", "", line))
    if not lines:
        sys.exit("ERROR: no '%% spec-begin ... %% spec-end' block found in the .mmd file.")
    return "\n".join(lines)


def load_spec(path):
    text = Path(path).read_text(encoding="utf-8")
    low = str(path).lower()
    if low.endswith(".json"):
        return json.loads(text)
    if low.endswith(".mmd"):
        text = extract_embedded_spec(text)
    try:
        import yaml
    except ImportError:
        sys.exit("ERROR: PyYAML is not installed; use a .json spec or install PyYAML.")
    return yaml.safe_load(text)


def spec_block(spec):
    """Embed the spec as comments. Widths are written only if they were provided,
    so estimated widths keep warning until they are measured."""
    out = ["%% spec-begin", f"%% name: {spec['name']}", f"%% start: {spec['start']}", "%% nodes:"]
    for n in spec["nodes"]:
        parts = [f"id: {n['id']}", f"label: {json.dumps(n['label'])}", f"type: {n.get('type', 'job')}"]
        if n.get("width"):
            parts.append(f"width: {int(n['width'])}")
        out.append("%%   - {" + ", ".join(parts) + "}")
    out.append("%% edges:")
    for e in spec["edges"]:
        out.append("%%   - {" + f"from: {e['from']}, to: {e['to']}, when: {e['when']}" + "}")
    out.append("%% spec-end")
    return out


def estimate_width(label):
    # Rough estimate for bold Arial 16px + padding. ALWAYS replace with a measured width.
    return int(round(len(label) * 8.6 + 16))


def validate(spec):
    errors, warnings = [], []
    nodes = spec.get("nodes") or []
    edges = spec.get("edges") or []
    ids = [n.get("id") for n in nodes]
    if not spec.get("name"):
        errors.append("missing 'name'")
    if not nodes:
        errors.append("no nodes")
    for n in nodes:
        if not ID_RE.match(str(n.get("id", ""))):
            errors.append(f"invalid node id: {n.get('id')!r}")
        if n.get("id") == "Start":
            errors.append("node id 'Start' is reserved")
        if not n.get("label"):
            errors.append(f"node {n.get('id')!r} has no label")
        elif not NUMBERED_RE.match(n["label"]):
            warnings.append(f"label not in 'N. Name' form: {n['label']!r}")
        if n.get("type", "job") not in SHAPES:
            errors.append(f"node {n.get('id')!r}: unknown type {n.get('type')!r}")
    if len(set(ids)) != len(ids):
        errors.append("duplicate node ids")
    if spec.get("start") not in ids:
        errors.append(f"'start' must be a node id (got {spec.get('start')!r})")
    for e in edges:
        for end in ("from", "to"):
            if e.get(end) not in ids:
                errors.append(f"edge references unknown node: {e}")
        if True in e:
            errors.append(f"edge uses a bare 'on' key (YAML reads it as true); use 'when' -> {e}")
        elif e.get("when") not in COLORS:
            errors.append(f"edge needs when: success|failure|always -> {e}")
    reachable, frontier = {spec.get("start")}, [spec.get("start")]
    while frontier:
        cur = frontier.pop()
        for e in edges:
            if e.get("from") == cur and e.get("to") not in reachable:
                reachable.add(e.get("to")); frontier.append(e.get("to"))
    for i in ids:
        if i not in reachable:
            warnings.append(f"node {i!r} is not reachable from start")
    return errors, warnings


def build(spec):
    nodes = {n["id"]: n for n in spec["nodes"]}
    estimated = []
    widths = {}
    for nid, n in nodes.items():
        if n.get("width"):
            widths[nid] = int(n["width"])
        else:
            widths[nid] = estimate_width(n["label"]); estimated.append(nid)
    wrap = max(widths.values())

    lines = [INIT.format(wrap=wrap),
             "%% GENERATED by workflow-diagram/build_mmd.py. Do not edit below the spec block.",
             "%% To change this diagram edit the spec block and re-run the script on this file;",
             "%% edge order in the spec defines the linkStyle indexes.",
             *spec_block(spec),
             "flowchart LR",
             "    Start((\"<div style='text-align:center;width:80px'>Start</div>\")):::start"]
    for nid, n in nodes.items():
        open_, close = SHAPES[n.get("type", "job")]
        label = n["label"].replace('"', "#quot;")
        html = f"<div style='text-align:center;width:{widths[nid]}px;white-space:nowrap'><b>{label}</b></div>"
        lines.append(f"    {nid}{open_}\"{html}\"{close}:::{n.get('type', 'job')}")
    all_edges = [("Start", spec["start"], "always")] + [(e["from"], e["to"], e["when"]) for e in spec["edges"]]
    for src, dst, _ in all_edges:
        lines.append(f"    {src} --> {dst}")
    lines.append(CLASSDEFS)
    for sem in ("success", "failure", "always"):
        idx = [str(i) for i, (_, _, on) in enumerate(all_edges) if on == sem]
        if idx:
            lines.append(f"    linkStyle {','.join(idx)} stroke:{COLORS[sem]},stroke-width:2px;")
    return "\n".join(lines) + "\n", all_edges, nodes, estimated


def table(all_edges, nodes):
    names = {"Start": "Start", **{k: v["label"] for k, v in nodes.items()}}
    rows = ["| Source | Target | Color | Semantic |", "| --- | --- | --- | --- |"]
    label = {"success": "on success", "failure": "on failure", "always": "always"}
    for src, dst, on in all_edges:
        rows.append(f"| {names[src]} | {names[dst]} | {COLORS[on]} | {label[on]} |")
    return "\n".join(rows)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("spec")
    ap.add_argument("-o", "--output")
    ap.add_argument("--table", action="store_true", help="also print the edge table for docs/workflows.md")
    args = ap.parse_args()

    spec = load_spec(args.spec)
    errors, warnings = validate(spec)
    for w in warnings:
        print(f"WARNING: {w}", file=sys.stderr)
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)

    mmd, all_edges, nodes, estimated = build(spec)
    if args.output:
        out = Path(args.output)
    elif args.spec.lower().endswith(".mmd"):
        out = Path(args.spec)
    else:
        out = Path(args.spec).resolve().parent / f"{spec['name']}.mmd"
    out.write_text(mmd, encoding="utf-8")
    print(f"written: {out}")
    if estimated:
        print("WARNING: widths ESTIMATED for: " + ", ".join(estimated) +
              " -> render, measure the natural label widths, put them in the spec and regenerate.",
              file=sys.stderr)
    if args.table:
        print("\n" + table(all_edges, nodes))


if __name__ == "__main__":
    main()
