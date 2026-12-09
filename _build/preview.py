# -*- coding: utf-8 -*-
"""Render one or more content modules to _preview/*.html without touching the real site.

Usage:  python _build/preview.py content_prompts content_explainers
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import components as C  # noqa: E402


def load(name):
    path = os.path.join(HERE, name + ".py")
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    outdir = os.path.join(ROOT, "_preview")
    os.makedirs(outdir, exist_ok=True)
    names = sys.argv[1:] or ["content_home"]
    for name in names:
        mod = load(name)
        for p in mod.PAGES:
            slug = p["path"].strip("/").replace("/", "_") or "home"
            doc = C.page(
                path=p["path"], title=p["title"], desc=p["desc"], body=p["body"],
                active=p.get("active"), schema=p.get("schema"),
                head_extra=p.get("head_extra", ""), body_script=p.get("body_script", ""))
            out = os.path.join(outdir, slug + ".html")
            with open(out, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(doc)
            print(f"preview: {slug}.html  ({len(doc)} bytes)")
            assert len(p["title"]) <= 68, f"title too long ({len(p['title'])}): {p['path']}"
            assert 50 <= len(p["desc"]) <= 165, f"desc length {len(p['desc'])}: {p['path']}"


if __name__ == "__main__":
    main()
