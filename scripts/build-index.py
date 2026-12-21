#!/usr/bin/env python3
"""Rebuild index.json, the machine-readable catalog of the plugins in this repo.

    python3 scripts/build-index.py

Every top-level folder with a plugin.json is a plugin, except template/ (the starter, not
a catalog entry). The output is deterministic: entries sorted by id, files sorted by name,
fixed key order, two-space indent, trailing newline. CI rebuilds it and fails if the
committed copy differs.

Exit 1 when a plugin's icon is missing or is not a name in scripts/icons.txt (the list of
the app's line icons), or when a store field (category, quality, ramMb) is missing.
"""
import hashlib
import json
import os
import sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
EXCLUDED = {"template"}
CATEGORIES = ["system", "battery", "network", "developer", "security", "data", "ai"]


def load_icons():
    with open(os.path.join(ROOT, "scripts", "icons.txt"), encoding="utf-8") as fh:
        return {line.strip() for line in fh if line.strip()}


def plugin_dirs():
    for name in sorted(os.listdir(ROOT)):
        path = os.path.join(ROOT, name)
        if name.startswith(".") or name in EXCLUDED or not os.path.isdir(path):
            continue
        if os.path.isfile(os.path.join(path, "plugin.json")):
            yield name, path


def folder_files(path):
    out = {}
    for dirpath, dirnames, filenames in os.walk(path):
        dirnames.sort()
        for name in filenames:
            full = os.path.join(dirpath, name)
            rel = os.path.relpath(full, path).replace(os.sep, "/")
            with open(full, "rb") as fh:
                out[rel] = hashlib.sha256(fh.read()).hexdigest()
    return dict(sorted(out.items()))


def entry_for(folder, path, icons, errors):
    with open(os.path.join(path, "plugin.json"), encoding="utf-8") as fh:
        m = json.load(fh)
    pid = m.get("id", folder)
    icon = m.get("icon")
    if not icon:
        errors.append(f"{folder}: no icon (use one of scripts/icons.txt)")
    elif icon not in icons:
        errors.append(f"{folder}: icon \"{icon}\" is not a line icon in scripts/icons.txt")
    for key in ("category", "quality", "ramMb"):
        if key not in m:
            errors.append(f"{folder}: missing \"{key}\" in plugin.json")
    if "category" in m and m["category"] not in CATEGORIES:
        errors.append(f"{folder}: category \"{m['category']}\" is not one of {', '.join(CATEGORIES)}")
    perms = m.get("permissions") or {}
    return {
        "id": pid,
        "name": m.get("name", ""),
        "description": m.get("description", ""),
        "category": m.get("category"),
        "icon": icon,
        "quality": m.get("quality"),
        "ramMb": m.get("ramMb"),
        "refreshSeconds": m.get("refreshSeconds", 60),
        "permissions": {"network": bool(perms.get("network", False)), "data": bool(perms.get("data", False))},
        "path": folder,
        "files": folder_files(path),
    }


def main():
    icons = load_icons()
    errors = []
    entries = [entry_for(f, p, icons, errors) for f, p in plugin_dirs()]
    if errors:
        for e in errors:
            print(f"FAIL {e}", file=sys.stderr)
        return 1
    entries.sort(key=lambda e: e["id"])
    index = {"schemaVersion": 1, "plugins": entries}
    with open(os.path.join(ROOT, "index.json"), "w", encoding="utf-8") as fh:
        fh.write(json.dumps(index, indent=2, ensure_ascii=False) + "\n")
    print(f"wrote index.json with {len(entries)} plugins")
    return 0


if __name__ == "__main__":
    sys.exit(main())
