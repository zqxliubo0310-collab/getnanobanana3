# -*- coding: utf-8 -*-
"""Shared HTML components + document shell for getnanobanana3.com.

Content modules live in _build/content_*.py and expose PAGES = [page, ...].
Every page dict carries: path, title, desc, body, and optionally active,
schema (dict or list), head_extra, og, priority, changefreq, updated.
"""
import html
import json
import os

DOMAIN = "https://getnanobanana3.com"
BUILD_DIR = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(BUILD_DIR)

NAV = [
    ("/what-is-nano-banana-3/", "What it is"),
    ("/svg-layering/", "SVG studio"),
    ("/prompts/", "Prompts"),
    ("/pricing/", "Pricing"),
    ("/api/", "API"),
]

TODAY = "9 December 2026"
LASTMOD = "2026-12-09"


def esc(text):
    return html.escape(str(text), quote=True)


# ---------------------------------------------------------------- shell
def head(title, desc, canon, head_extra="", og="assets/img/og.jpg"):
    og_url = og if og.startswith("http") else f"{DOMAIN}/{og.lstrip('/')}"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canon}">
<meta name="robots" content="index,follow,max-image-preview:large">
<meta name="theme-color" content="#F7F4ED">
<meta property="og:type" content="website">
<meta property="og:site_name" content="getnanobanana3">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og_url}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{og_url}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="preload" as="style" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;0,9..144,900;1,9..144,400&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,600;0,9..144,900;1,9..144,400&family=Inter:wght@400;500;600&display=swap">
<link rel="stylesheet" href="/assets/style.css">
{head_extra}
<script>window.va = window.va || function () {{ (window.vaq = window.vaq || []).push(arguments); }};</script>
<script defer src="/_vercel/insights/script.js"></script>
</head>
<body>
<a class="sr-only" href="#main">Skip to content</a>
"""


def header(active="/"):
    links = []
    for href, label in NAV:
        on = " on" if href == active else ""
        aria = ' aria-current="page"' if href == active else ""
        links.append(f'<li class="nav-item"><a class="nav-link{on}" href="{href}"{aria}>{esc(label)}</a></li>')
    return f"""<header class="site-head">
  <div class="wrap nav">
    <a class="brand" href="/" aria-label="getnanobanana3 home"><span><b>nano</b><i>banana</i><b>3</b></span><span class="dot" aria-hidden="true"></span></a>
    <button class="nav-toggle" type="button" aria-expanded="false" aria-controls="nav-list" aria-label="Menu"><span></span><span></span><span></span></button>
    <ul class="nav-list" id="nav-list">
      {''.join(links)}
      <li class="nav-item"><a class="nav-cta" href="/svg-layering/">Open the studio</a></li>
    </ul>
  </div>
</header>"""


def footer():
    return f"""</main>
<footer class="site-foot">
  <div class="wrap">
    <div class="foot-grid">
      <div>
        <div class="foot-brand"><b>nano</b>banana<b>3</b></div>
        <p class="foot-note">An independent field guide to Nano Banana 3 &mdash; what it does, what it costs,
        and how to keep the layers instead of the flat picture.</p>
        <p class="foot-note">Not affiliated with Google, DeepMind or Gemini. Some outbound links may be
        affiliate links; they never change what we recommend.</p>
      </div>
      <div>
        <h4>Start here</h4>
        <ul>
          <li><a href="/what-is-nano-banana-3/">What Nano Banana 3 is</a></li>
          <li><a href="/svg-layering/">The layered SVG studio</a></li>
          <li><a href="/prompts/">Prompt library</a></li>
          <li><a href="/templates/">Free poster template</a></li>
        </ul>
      </div>
      <div>
        <h4>Reference</h4>
        <ul>
          <li><a href="/api/">API guide</a></li>
          <li><a href="/pricing/">Pricing calculator</a></li>
          <li><a href="/vs/nano-banana-pro/">vs Nano Banana Pro</a></li>
          <li><a href="/what-is-nano-banana-3/#sources">Sources &amp; updates</a></li>
        </ul>
      </div>
      <div>
        <h4>Do this first</h4>
        <ul>
          <li><a href="/prompts/svg-layered-poster/">The poster prompt</a></li>
          <li><a href="/assets/svg/vibe-poster.svg" download>Download the SVG</a></li>
          <li><a href="/prompts/image-to-svg/">Turn a flat image into SVG</a></li>
          <li><a href="/#faq">FAQ</a></li>
        </ul>
      </div>
    </div>
    <div class="foot-fine">
      <span>&copy; 2026 getnanobanana3.com &middot; Updated {TODAY}</span>
      <span>Made for people who would rather edit the text than regenerate the poster.</span>
    </div>
  </div>
</footer>
<script src="/assets/app.js" defer></script>
{{body_script}}
</body>
</html>"""


def page(path, title, desc, body, *, active=None, schema=None, head_extra="",
         og="assets/img/og.jpg", body_script=""):
    canon = DOMAIN + path
    schemas = []
    if schema:
        schemas = schema if isinstance(schema, list) else [schema]
    schema_html = ""
    for s in schemas:
        schema_html += ('\n<script type="application/ld+json">' +
                        json.dumps(s, ensure_ascii=False, separators=(",", ":")) + "</script>")
    shell = head(title, desc, canon, head_extra + schema_html, og=og)
    active = active or path
    foot = footer().replace("{body_script}", body_script)
    return shell + header(active) + '\n<main id="main">\n' + body + foot


# ---------------------------------------------------------------- bits
def tag(text, cls=""):
    c = "tag" + ((" " + cls) if cls else "")
    return f'<span class="{c}">{esc(text)}</span>'


def tags(items, cls=""):
    return '<div class="tags">' + "".join(tag(t, cls) for t in items) + "</div>"


def callout(title, body, kind=""):
    c = "callout" + ((" " + kind) if kind else "")
    return f'<div class="{c}"><h4>{esc(title)}</h4>{body}</div>'


def card(num, title, desc, href, more, cls="card link-card"):
    return f"""<a class="{cls}" href="{href}">
      <span class="num">{esc(num)}</span>
      <h3>{esc(title)}</h3>
      <p>{desc}</p>
      <span class="more">{esc(more)} &rarr;</span>
    </a>"""


def cards(items, cols=3, cls="card link-card"):
    inner = "".join(card(i[0], i[1], i[2], i[3], i[4], cls) for i in items)
    return f'<div class="grid grid-{cols}">{inner}</div>'


def table(headers, rows, num_cols=()):
    head = "".join(
        f'<th class="num">{esc(h)}</th>' if i in num_cols else f"<th>{h}</th>"
        for i, h in enumerate(headers))
    body = ""
    for row in rows:
        cells = "".join(
            f'<td class="num">{c}</td>' if i in num_cols else f"<td>{c}</td>"
            for i, c in enumerate(row))
        body += f"<tr>{cells}</tr>"
    return f'<div class="table-wrap"><table><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'


_code_seq = [0]


def code(title, source, lang="", copy=True):
    _code_seq[0] += 1
    cid = f"code-{_code_seq[0]}"
    label = f'<span class="f"><b>{esc(lang)}</b> {esc(title)}</span>' if lang else f'<span class="f">{esc(title)}</span>'
    btn = f'<button class="copy" type="button" data-copy="#{cid}">Copy</button>' if copy else ""
    body = html.escape(source.strip("\n"))
    return (f'<div class="code"><div class="code-top">{label}{btn}</div>'
            f'<pre><code id="{cid}">{body}</code></pre></div>')


def faq(items, with_schema=True):
    inner = ""
    for q, a in items:
        inner += f"<details><summary>{esc(q)}</summary><div class=\"a\">{a}</div></details>"
    markup = f'<div class="faq">{inner}</div>'
    if with_schema:
        schema = {
            "@context": "https://schema.org",
            "@type": "FAQPage",
            "mainEntity": [{"@type": "Question", "name": q,
                            "acceptedAnswer": {"@type": "Answer", "text": _strip(a)}}
                           for q, a in items],
        }
        return markup, schema
    return markup, None


def band(title, text, label, href, note=""):
    return f"""<div class="band">
      <div>
        <h2>{title}</h2>
        <p>{text}</p>
        {note}
      </div>
      <a class="btn" href="{href}">{esc(label)}</a>
    </div>"""


def poster_inline(cls="poster", aria="Layered SVG poster generated by Nano Banana 3, with live editable text"):
    path = os.path.join(ROOT, "assets", "svg", "vibe-poster.svg")
    with open(path, encoding="utf-8") as fh:
        svg = fh.read()
    svg = svg.replace("<svg ", f'<svg class="{cls}" role="img" aria-label="{esc(aria)}" ', 1)
    return svg


def page_hero(kicker, title_html, lede, meta=()):
    meta_html = "".join(f"<span>{esc(m)}</span>" for m in meta)
    return f"""<section class="page-hero">
  <div class="wrap">
    <p class="kicker">{esc(kicker)}</p>
    <h1 class="display">{title_html}</h1>
    <p class="lede">{lede}</p>
    {"<div class=\"meta\">" + meta_html + "</div>" if meta else ""}
  </div>
</section>"""


def breadcrumb(trail):
    parts = []
    for i, (label, href) in enumerate(trail):
        if i:
            parts.append("<span>/</span>")
        parts.append(f'<a href="{href}">{esc(label)}</a>' if href else f"<b>{esc(label)}</b>")
    return f'<nav class="crumb" aria-label="Breadcrumb"><div class="wrap">{"".join(parts)}</div></nav>'


def _strip(text):
    """Very small HTML stripper for JSON-LD answers."""
    import re
    text = re.sub(r"<[^>]+>", " ", text)
    text = html.unescape(text)
    return re.sub(r"\s+", " ", text).strip()


def article_schema(headline, desc, path):
    return {
        "@context": "https://schema.org",
        "@type": "Article",
        "headline": headline,
        "description": desc,
        "datePublished": LASTMOD,
        "dateModified": LASTMOD,
        "author": {"@type": "Organization", "name": "getnanobanana3"},
        "publisher": {"@type": "Organization", "name": "getnanobanana3"},
        "mainEntityOfPage": DOMAIN + path,
    }


def software_schema(name, desc, path):
    return {
        "@context": "https://schema.org",
        "@type": "SoftwareApplication",
        "name": name,
        "applicationCategory": "DesignApplication",
        "operatingSystem": "Any (browser)",
        "description": desc,
        "url": DOMAIN + path,
        "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
    }


def breadcrumb_schema(trail):
    items = []
    for i, (label, href) in enumerate(trail, start=1):
        item = {"@type": "ListItem", "position": i, "name": label}
        if href:
            item["item"] = DOMAIN + href
        items.append(item)
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": items}


def review_date():
    return (f'<p class="note">Technical facts checked against Google&rsquo;s documentation on {TODAY}. '
            'Numbers change &mdash; the linked source beats this page.</p>')
