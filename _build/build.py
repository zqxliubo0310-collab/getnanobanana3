# -*- coding: utf-8 -*-
"""Static site builder for getnanobanana3.com.

Run from the project root:  python _build/build.py
No dependencies, no framework — writes plain HTML next to this project's assets.
"""
import glob
import importlib.util
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import components as C  # noqa: E402

PAGES = []


def load_content_modules():
    mods = []
    for path in sorted(glob.glob(os.path.join(HERE, "content_*.py"))):
        name = "content_" + os.path.basename(path)[len("content_"):-3]
        spec = importlib.util.spec_from_file_location(name, path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        mods.append((name, mod))
        if not hasattr(mod, "PAGES"):
            print(f"  ! {name} has no PAGES")
    return mods


def write_page(p):
    path = p["path"]
    if path == "/":
        out = os.path.join(ROOT, "index.html")
    elif path.endswith("/"):
        out = os.path.join(ROOT, path.strip("/").replace("/", os.sep), "index.html")
    else:
        out = os.path.join(ROOT, path.lstrip("/").replace("/", os.sep))
    os.makedirs(os.path.dirname(out), exist_ok=True)
    html_doc = C.page(
        path=p["path"],
        title=p["title"],
        desc=p["desc"],
        body=p["body"],
        active=p.get("active", p["path"]),
        schema=p.get("schema"),
        head_extra=p.get("head_extra", ""),
        og=p.get("og", "assets/img/og.jpg"),
        body_script=p.get("body_script", ""),
    )
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(html_doc)
    return out


def output_path(path):
    if path == "/":
        return os.path.join(ROOT, "index.html")
    if path.endswith("/"):
        return os.path.join(ROOT, path.strip("/").replace("/", os.sep), "index.html")
    return os.path.join(ROOT, path.lstrip("/").replace("/", os.sep))


def build_sitemap(pages):
    urls = []
    for p in pages:
        loc = C.DOMAIN + p["path"]
        urls.append(
            f"  <url><loc>{loc}</loc><lastmod>{p.get('lastmod', C.LASTMOD)}</lastmod>"
            f"<changefreq>{p.get('changefreq', 'weekly')}</changefreq>"
            f"<priority>{p.get('priority', '0.7')}</priority></url>")
    xml = ('<?xml version="1.0" encoding="UTF-8"?>\n'
           '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
           + "\n".join(urls) + "\n</urlset>\n")
    with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(xml)
    return len(urls)


def build_robots():
    txt = ("User-agent: *\nAllow: /\n\n"
           f"Sitemap: {C.DOMAIN}/sitemap.xml\n")
    with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(txt)


def build_404():
    body = """<section class="err">
  <div>
    <p class="code">404</p>
    <h1>Flattened.</h1>
    <p>This page doesn't exist &mdash; which is exactly the problem this site is about.
    Take a layer back to the studio.</p>
    <p style="margin-top:26px"><a class="btn" href="/svg-layering/">Open the studio</a>
    <a class="btn ghost" href="/" style="margin-left:8px">Home</a></p>
  </div>
</section>"""
    html_doc = C.page(
        path="/404.html", title="Page not found — getnanobanana3",
        desc="Page not found.",
        body=body,
        head_extra='<meta name="robots" content="noindex">')
    with open(os.path.join(ROOT, "404.html"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(html_doc)


def _html_files():
    out = []
    for dirpath, _dirs, files in os.walk(ROOT):
        if "_build" in dirpath or "_preview" in dirpath or ".chrome" in dirpath or "_test" in dirpath:
            continue
        for f in files:
            if f.endswith(".html"):
                out.append(os.path.join(dirpath, f))
    return out


def _resolve_link(hf, href):
    target = href.split("?")[0]
    if target.startswith("/"):
        full = os.path.join(ROOT, target.lstrip("/").replace("/", os.sep))
    else:
        full = os.path.join(os.path.dirname(hf), target.replace("/", os.sep))
    if os.path.isdir(full):
        full = os.path.join(full, "index.html")
    return full


def check_links():
    """Verify every internal href resolves to a generated file or an asset."""
    problems = []
    for hf in _html_files():
        with open(hf, encoding="utf-8") as fh:
            doc = fh.read()
        for href in re.findall(r'href="([^"]+)"', doc):
            if href.startswith(("http://", "https://", "mailto:", "tel:", "#", "data:")):
                continue
            if "#" in href:
                continue  # fragment targets are verified by check_anchors()
            full = _resolve_link(hf, href)
            if not os.path.exists(full) and not os.path.exists(full + ".html"):
                problems.append(f"{os.path.relpath(hf, ROOT)} -> {href}")
    return problems


def check_anchors():
    """Every #fragment must exist as an id in the target page."""
    problems = []
    for hf in _html_files():
        with open(hf, encoding="utf-8") as fh:
            doc = fh.read()
        for href in re.findall(r'href="([^"#]+#[^"]+)"', doc):
            if href.startswith(("http://", "https://")):
                continue
            base, frag = href.split("#", 1)
            if base:
                target = _resolve_link(hf, base)
            else:
                target = hf
            if not os.path.exists(target):
                continue
            with open(target, encoding="utf-8") as fh:
                content = fh.read()
            if f'id="{frag}"' not in content:
                problems.append(f"{os.path.relpath(hf, ROOT)} -> {href} (no id=\"{frag}\")")
    return problems


def check_nested_anchors():
    """A card is an <a>; an <a> inside it silently breaks the card layout."""
    problems = []
    for hf in _html_files():
        with open(hf, encoding="utf-8") as fh:
            doc = fh.read()
        for m in re.finditer(r'<a class="card[^"]*"[^>]*>', doc):
            rest = doc[m.end():]
            end = rest.find("</a>")
            if end == -1:
                continue
            inner = rest[:end]
            if re.search(r"<a\s", inner):
                problems.append(f"{os.path.relpath(hf, ROOT)}: nested <a> inside a card near offset {m.start()}")
    return problems


def meta_warnings(pages):
    issues = []
    for p in pages:
        if len(p["title"]) > 68:
            issues.append(f"title {len(p['title'])} chars: {p['path']}")
        if not (50 <= len(p["desc"]) <= 165):
            issues.append(f"desc {len(p['desc'])} chars: {p['path']}")
    return issues


def main():
    print("building getnanobanana3")
    pages = []
    for name, mod in load_content_modules():
        for p in mod.PAGES:
            pages.append(p)
        print(f"  + {name}: {len(mod.PAGES)} page(s)")
    pages.sort(key=lambda p: (p["path"].count("/"), p["path"]))
    # duplicate path guard
    seen = set()
    for p in pages:
        assert p["path"] not in seen, f"duplicate path {p['path']}"
        seen.add(p["path"])
    for p in pages:
        out = write_page(p)
        print(f"  wrote {os.path.relpath(out, ROOT)}")
    n = build_sitemap(pages)
    build_robots()
    build_404()
    print(f"  sitemap: {n} urls; robots; 404")

    problems = check_links()
    if problems:
        print("\n  BROKEN INTERNAL LINKS:")
        for pr in problems:
            print("   -", pr)
    else:
        print("  internal links: ok")

    anchors = check_anchors()
    if anchors:
        print("\n  BROKEN ANCHORS:")
        for pr in anchors:
            print("   -", pr)
    else:
        print("  anchors: ok")

    nested = check_nested_anchors()
    if nested:
        print("\n  NESTED ANCHORS:")
        for pr in nested:
            print("   -", pr)
    else:
        print("  nested anchors: ok")
    warns = meta_warnings(pages)
    if warns:
        print("\n  META WARNINGS:")
        for w in warns:
            print("   -", w)
    print("done.")


if __name__ == "__main__":
    main()
