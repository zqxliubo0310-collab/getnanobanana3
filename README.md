# getnanobanana3

An independent, unofficial field guide to **Nano Banana 3** (Google DeepMind, released 8 December 2026), built around the one thing most guides skip: the model can return an **editable layered SVG**, and that file is more useful than the flattened picture.

Live site: https://getnanobanana3.com

## What is in here

A plain static site — no framework, no runtime dependencies. HTML is generated from small Python content modules.

```
index.html                   home
what-is-nano-banana-3/       definition, specs, sources
svg-layering/                ★ layered SVG studio (edit text/layers in the browser)
prompts/                     8 working prompts + 3 full recipes
pricing/                     per-image cost calculator
vs/nano-banana-pro/          capability + price matrix
api/                         Vertex request body, Python SDK, parsing traps
templates/                   free starter pack (SVG + prompt + palette sheet)
assets/                      css, js, svg, images, downloads
```

The studio at `/svg-layering/` loads the model's SVG inline and lets you retype live text, drag layers, recolour gradients, restack, undo, and export SVG or PNG — entirely client-side. You can also drop in your own SVG (scripts and external references are stripped).

## Build

```powershell
python _build/build.py      # writes the HTML, sitemap, robots, 404
python _build/make_assets.py   # optional: palette sheet, starter pack zip, OG card
```

`build.py` also checks for broken internal links, missing anchors, nested `<a>` inside cards, and over-long titles/descriptions.

Local preview (absolute asset paths need HTTP):

```powershell
python -m http.server 8765
```

## Deploy

Static; `vercel.json` carries headers, trailing slashes and a few redirects. `.vercelignore` keeps the build tooling out of the deployment.

## Facts

Every number and parameter on the site was checked against Google's model card, capability docs and pricing page on 9 December 2026. Sources are listed per page; the working notes live in `FACTS.md`.

Independent project. Not affiliated with Google, DeepMind or Gemini. Nano Banana is Google's model nickname.
