#!/usr/bin/env python3
"""Deterministic, read-only inventory of an Ansible repository.

Usage: inventory.py [repo_path]
Prints a JSON document to stdout. It never prints variable values
(only names) and never decrypts or prints vault content.
Requires PyYAML (installed with ansible-core).
"""
import configparser
import json
import os
import subprocess
import sys
from collections import Counter
from pathlib import Path

try:
    import yaml
except ImportError:
    print(json.dumps({"error": "PyYAML is not installed; install it or run inside the ansible virtualenv"}))
    sys.exit(1)

SKIP_DIRS = {".git", ".venv", "venv", "node_modules", ".tox", "__pycache__", ".ansible", ".cache"}
CAP = 60  # max items per listing

TASK_KEYWORDS = {
    "name", "when", "tags", "register", "become", "become_user", "become_method", "loop",
    "with_items", "with_dict", "with_fileglob", "with_first_found", "vars", "block", "rescue",
    "always", "notify", "changed_when", "failed_when", "delegate_to", "delegate_facts",
    "run_once", "ignore_errors", "ignore_unreachable", "environment", "no_log", "check_mode",
    "diff", "args", "listen", "until", "retries", "delay", "loop_control", "any_errors_fatal",
    "throttle", "connection", "module_defaults", "collections", "async", "poll", "timeout",
    "remote_user", "port", "debugger", "tags",
}
SHELLISH = {"shell", "command", "raw", "script", "win_shell", "win_command",
            "ansible.builtin.shell", "ansible.builtin.command", "ansible.builtin.raw",
            "ansible.builtin.script", "ansible.windows.win_shell", "ansible.windows.win_command"}


class Loader(yaml.SafeLoader):
    pass


def _tagged(loader, suffix, node):
    if isinstance(node, yaml.SequenceNode):
        return loader.construct_sequence(node)
    if isinstance(node, yaml.MappingNode):
        return loader.construct_mapping(node)
    return "<tagged-value>"  # never expose vault or unsafe scalars


Loader.add_multi_constructor("!", _tagged)


def is_vault(path):
    try:
        with open(path, "rb") as fh:
            return fh.read(14) == b"$ANSIBLE_VAULT"
    except OSError:
        return False


def load_yaml(path, errors):
    if is_vault(path):
        return None
    try:
        with open(path, encoding="utf-8") as fh:
            return yaml.load(fh, Loader=Loader)
    except Exception as exc:  # noqa: BLE001 - report and continue
        errors.append({"file": str(path), "error": str(exc).splitlines()[0][:200]})
        return None


def walk_files(root):
    for dirpath, dirnames, filenames in os.walk(root):
        dirnames[:] = sorted(d for d in dirnames if d not in SKIP_DIRS)
        for fn in sorted(filenames):
            yield Path(dirpath) / fn


def is_yaml(p):
    return p.suffix.lower() in (".yml", ".yaml")


def iter_tasks(items):
    """Yield every task dict, descending into block/rescue/always."""
    if not isinstance(items, list):
        return
    for t in items:
        if not isinstance(t, dict):
            continue
        yield t
        for key in ("block", "rescue", "always"):
            if key in t:
                yield from iter_tasks(t[key])


def module_of(task):
    if "action" in task and isinstance(task["action"], dict):
        return task["action"].get("module", "action")
    if "local_action" in task:
        return "local_action"
    for key in task:
        if key not in TASK_KEYWORDS:
            return key
    return None


def scan_tasks(tasks):
    mods, includes, roles = Counter(), [], []
    count = 0
    for t in iter_tasks(tasks):
        m = module_of(t)
        if m is None or m in ("block",):
            continue
        count += 1
        mods[m] += 1
        short = m.split(".")[-1]
        if short in ("include_tasks", "import_tasks", "include_role", "import_role",
                     "include_vars", "import_playbook"):
            arg = t.get(m)
            if isinstance(arg, dict):
                arg = arg.get("file") or arg.get("name") or arg.get("_raw_params")
            includes.append({"kind": short, "target": arg if isinstance(arg, str) else None})
            if short in ("include_role", "import_role") and isinstance(arg, str):
                roles.append(arg)
    return count, mods, includes, roles


def role_name(entry):
    if isinstance(entry, str):
        return entry
    if isinstance(entry, dict):
        return entry.get("role") or entry.get("name")
    return None


def git(repo, *args):
    try:
        return subprocess.run(["git", "-C", str(repo), *args], capture_output=True,
                              text=True, timeout=10).stdout.strip()
    except Exception:  # noqa: BLE001
        return ""


def main():
    repo = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    top = git(repo, "rev-parse", "--show-toplevel")
    root = Path(top) if top else repo
    errors = []
    files = list(walk_files(root))
    yaml_files = [p for p in files if is_yaml(p)]

    out = {
        "repo": {"path": str(root), "name": root.name,
                 "commit": git(root, "rev-parse", "--short", "HEAD"),
                 "branch": git(root, "rev-parse", "--abbrev-ref", "HEAD"),
                 "dirty": bool(git(root, "status", "--porcelain"))},
        "layout": sorted((e.name + ("/" if e.is_dir() else ""))
                         for e in root.iterdir() if e.name != ".git"),
        "stats": {"yaml_files": len(yaml_files),
                  "vault_files": sum(1 for p in files if is_vault(p))},
    }

    # ansible.cfg
    cfg = {}
    cfg_path = root / "ansible.cfg"
    if cfg_path.exists():
        parser = configparser.ConfigParser(interpolation=None, strict=False)
        try:
            parser.read(cfg_path)
            for sec in parser.sections():
                cfg[sec] = {k: v for k, v in parser.items(sec)
                            if k in ("inventory", "roles_path", "collections_path",
                                     "collections_paths", "library", "filter_plugins",
                                     "interpreter_python", "forks", "strategy")}
        except configparser.Error as exc:
            errors.append({"file": "ansible.cfg", "error": str(exc)[:200]})
    out["ansible_cfg"] = cfg or None

    # requirements
    reqs = {}
    for rel in ("requirements.yml", "requirements.yaml", "collections/requirements.yml",
                "roles/requirements.yml"):
        p = root / rel
        if p.exists():
            data = load_yaml(p, errors)
            if isinstance(data, dict):
                reqs[rel] = {"collections": [c.get("name") if isinstance(c, dict) else c
                                             for c in data.get("collections", []) or []],
                             "roles": [r.get("name") or r.get("src") if isinstance(r, dict) else r
                                       for r in data.get("roles", []) or []]}
            elif isinstance(data, list):
                reqs[rel] = {"roles": [r.get("name") or r.get("src") if isinstance(r, dict) else r
                                       for r in data]}
    out["requirements"] = reqs

    # roles
    roles = {}
    role_dirs = []
    for d in sorted(p for p in root.rglob("roles") if p.is_dir()):
        if any(part in SKIP_DIRS for part in d.relative_to(root).parts) or \
                len(d.relative_to(root).parts) > 3:
            continue
        role_dirs += [c for c in sorted(d.iterdir()) if c.is_dir()
                      and any((c / sub).exists() for sub in ("tasks", "meta", "defaults"))]
    if (root / "tasks").is_dir() and (root / "meta").exists():
        role_dirs.append(root)  # the repo itself is a role
    for rd in role_dirs:
        rel = str(rd.relative_to(root)) or "."
        info = {"path": rel, "dirs": {}}
        for sub in ("tasks", "handlers", "defaults", "vars", "templates", "files",
                    "meta", "molecule", "tests", "library", "module_utils"):
            sp = rd / sub
            if sp.is_dir():
                info["dirs"][sub] = sum(1 for _ in sp.rglob("*") if _.is_file())
        mods, includes, used_roles, ntasks, lines = Counter(), [], [], 0, 0
        task_files = []
        for tf in sorted((rd / "tasks").rglob("*")) if (rd / "tasks").is_dir() else []:
            if tf.is_file() and is_yaml(tf):
                task_files.append(str(tf.relative_to(rd)))
                try:
                    lines += sum(1 for _ in open(tf, encoding="utf-8", errors="ignore"))
                except OSError:
                    pass
                n, m, inc, ur = scan_tasks(load_yaml(tf, errors))
                ntasks += n; mods.update(m); includes += inc; used_roles += ur
        info.update({"task_files": task_files[:CAP], "task_count": ntasks, "task_lines": lines,
                     "top_modules": dict(mods.most_common(8)),
                     "shellish_tasks": sum(v for k, v in mods.items() if k in SHELLISH),
                     "includes": includes[:CAP], "uses_roles": sorted(set(used_roles))})
        for sub in ("defaults", "vars"):
            names = []
            for vf in sorted((rd / sub).rglob("*")) if (rd / sub).is_dir() else []:
                if vf.is_file() and is_yaml(vf):
                    data = load_yaml(vf, errors)
                    if isinstance(data, dict):
                        names += list(data.keys())
            info[f"{sub}_names"] = names[:200]
        meta = load_yaml(rd / "meta" / "main.yml", errors) if (rd / "meta" / "main.yml").exists() else None
        if isinstance(meta, dict):
            info["meta_dependencies"] = [role_name(d) for d in (meta.get("dependencies") or [])]
            gi = meta.get("galaxy_info") or {}
            info["meta_platforms"] = [f"{p.get('name')}" for p in (gi.get("platforms") or [])
                                      if isinstance(p, dict)]
            info["meta_description"] = gi.get("description")
        hdir = rd / "handlers"
        info["handler_files"] = [str(h.relative_to(rd)) for h in sorted(hdir.rglob("*"))
                                 if h.is_file()][:CAP] if hdir.is_dir() else []
        tdir = rd / "templates"
        info["templates"] = [str(t.relative_to(rd)) for t in sorted(tdir.rglob("*"))
                             if t.is_file()][:CAP] if tdir.is_dir() else []
        roles[rel] = info
    out["roles"] = roles

    # playbooks
    role_paths = {str((Path(r["path"]) / "x").parent) for r in roles.values()}
    playbooks = []
    for p in yaml_files:
        rel = p.relative_to(root)
        if any(part in ("roles", "molecule", "tasks", "handlers", "defaults", "vars",
                        "group_vars", "host_vars", "meta") for part in rel.parts[:-1]):
            continue
        data = load_yaml(p, errors)
        if not (isinstance(data, list) and data and isinstance(data[0], dict)
                and any(k in data[0] for k in ("hosts", "import_playbook", "ansible.builtin.import_playbook"))):
            continue
        plays = []
        for play in data:
            if not isinstance(play, dict):
                continue
            if "import_playbook" in play or "ansible.builtin.import_playbook" in play:
                plays.append({"import_playbook": play.get("import_playbook")
                              or play.get("ansible.builtin.import_playbook")})
                continue
            n_total, inc_roles = 0, []
            for section in ("pre_tasks", "tasks", "post_tasks"):
                n, _m, _i, ur = scan_tasks(play.get(section))
                n_total += n; inc_roles += ur
            plays.append({"name": play.get("name"), "hosts": play.get("hosts"),
                          "roles": [role_name(r) for r in (play.get("roles") or [])],
                          "roles_via_tasks": sorted(set(inc_roles)),
                          "task_count": n_total,
                          "vars_files": len(play.get("vars_files") or []),
                          "become": play.get("become"), "gather_facts": play.get("gather_facts"),
                          "tags": play.get("tags")})
        playbooks.append({"path": str(rel), "plays": plays})
    out["playbooks"] = playbooks

    # inventories, plugins, tests, CI, docs
    inv = {}
    for d in ("inventory", "inventories"):
        if (root / d).is_dir():
            inv[d] = [str(f.relative_to(root)) for f in walk_files(root / d)][:CAP]
    out["inventory_files"] = inv
    out["group_vars"] = sorted({str(f.relative_to(root)) for f in files
                                if {"group_vars", "host_vars"} & set(f.relative_to(root).parts[:-1])})[:CAP]
    plug = {}
    for d in ("library", "module_utils", "plugins", "filter_plugins", "lookup_plugins", "action_plugins"):
        if (root / d).is_dir():
            plug[d] = [str(f.relative_to(root)) for f in walk_files(root / d)][:CAP]
    out["custom_plugins"] = plug
    names = {f.name for f in files}
    out["quality_and_ci"] = {
        "ansible_lint_config": [n for n in (".ansible-lint", ".ansible-lint.yml", ".config/ansible-lint.yml") if (root / n).exists()],
        "yamllint_config": [n for n in (".yamllint", ".yamllint.yml") if (root / n).exists()],
        "molecule_dirs": sorted({str(f.relative_to(root).parent) for f in files if f.name == "molecule.yml"})[:CAP],
        "ci_files": [n for n in (".gitlab-ci.yml", "Jenkinsfile", "azure-pipelines.yml", "Makefile") if n in names or (root / n).exists()]
                    + [str(f.relative_to(root)) for f in files if ".github/workflows" in str(f)][:CAP],
        "pytest_files": [str(f.relative_to(root)) for f in files if f.name.startswith("test_") and f.suffix == ".py"][:CAP],
    }
    out["existing_docs"] = [str(f.relative_to(root)) for f in files
                            if f.name.lower().startswith("readme")
                            or (f.relative_to(root).parts[0] == "docs")][:CAP]
    out["parse_errors"] = errors[:CAP]
    print(json.dumps(out, indent=2, ensure_ascii=False, default=str))


if __name__ == "__main__":
    main()
