#!/usr/bin/env python3
"""Generate items/<slug>.md pages from items.json (the source of truth).

Run after editing items.json:  python3 tools/generate-pages.py
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def slug(name):
    s = name.lower().replace("—", "-").replace("+", "plus").replace("!", "")
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")


def main():
    with open(os.path.join(ROOT, "items.json"), encoding="utf-8") as f:
        catalog = json.load(f)

    items_dir = os.path.join(ROOT, "items")
    os.makedirs(items_dir, exist_ok=True)

    for item in catalog["items"]:
        page = os.path.join(items_dir, slug(item["name"]) + ".md")
        lines = [
            f"# {item['name']}",
            "",
            f"- **Type:** {item['type']}",
            f"- **Author:** {item['author']}",
            f"- **Added:** {item['date_added']}",
        ]
        if item.get("group"):
            lines.append(f"- **Group:** {item['group']}")
        lines += [
            "",
            item["description"],
            "",
        ]
        if item.get("note"):
            lines += [f"> **Note:** {item['note']}", ""]
        if item.get("screenshot"):
            lines += [f"![{item['name']}](../{item['screenshot']})", ""]
        lines += [
            "## Code",
            "",
            "```",
            item["code"],
            "```",
            "",
            "Paste this code into [TJ Ritz's Borderlands 2 Save Editor]"
            "(https://github.com/TJRitz/Gibbed.Borderlands2) (Paste Code, "
            "Ctrl+V), or pick the item from the editor's Custom Items "
            "category — this catalog loads there automatically.",
            "",
        ]
        with open(page, "w", encoding="utf-8") as f:
            f.write("\n".join(lines))

    print(f"generated {len(catalog['items'])} pages")


if __name__ == "__main__":
    main()
