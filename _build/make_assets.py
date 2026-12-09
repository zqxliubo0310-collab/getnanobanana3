# -*- coding: utf-8 -*-
"""Generate the static assets that are not hand-written:
   - assets/downloads/nanobanana3-starter-pack.zip  (poster + prompt + palette sheet + readme)
   - assets/svg/palette-sheet.svg
   - assets/img/og.jpg        (typographic fallback; a screenshot can replace it later)
   - assets/og-card.html      (1200x630 card for screenshot rendering)
Run:  python _build/make_assets.py
"""
import os
import zipfile

import prompts_data as P
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
ASSETS = os.path.join(ROOT, "assets")
DOWNLOADS = os.path.join(ASSETS, "downloads")
SVGDIR = os.path.join(ASSETS, "svg")
IMGDIR = os.path.join(ASSETS, "img")

PALETTES = [
    ("Cobalt", "#1626C7", ["#2234DE", "#1626C7", "#111EA6", "#0B1478"]),
    ("Ink", "#13130E", ["#2C2C25", "#13130E", "#0C0C08", "#050504"]),
    ("Oxblood", "#6E1223", ["#8C1B31", "#6E1223", "#4F0C19", "#33070F"]),
    ("Forest", "#1F4B3A", ["#2C644E", "#1F4B3A", "#153529", "#0B2019"]),
    ("Bone", "#D9CFBB", ["#E8E0CF", "#D9CFBB", "#BEB29A", "#A1967F"]),
    ("Signal", "#E2551E", ["#F2712F", "#E2551E", "#B33F14", "#7F2B0C"]),
]

BACKDROPS = [
    ("Studio", ["#FFFFFF", "#F5F3EE", "#E3DFD6"]),
    ("Paper", ["#FDFBF4", "#F6F0E1", "#E9E0CC"]),
    ("Night", ["#2A2A32", "#17171C", "#0B0B0E"]),
    ("Cobalt", ["#5966F2", "#2B3AE0", "#0E1995"]),
]


def build_palette_sheet():
    W, H = 1400, 1000
    parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">',
        '<rect width="100%" height="100%" fill="#F7F4ED"/>',
        '<text x="70" y="104" font-family="Georgia, \'Times New Roman\', serif" font-size="54" '
        'fill="#13130E" letter-spacing="-1">Coat palettes for the layered poster</text>',
        '<text x="70" y="148" font-family="ui-monospace, Consolas, monospace" font-size="16" '
        'fill="#6F6C60" letter-spacing="3">GETNANOBANANA3.COM  ·  SIX COAT COLOURS, FOUR BACKDROPS  ·  2026-12-09</text>',
        '<line x1="70" y1="182" x2="1330" y2="182" stroke="#DCD6C7"/>',
    ]
    col_w = (1330 - 70) / 3
    for i, (name, base, stops) in enumerate(PALETTES):
        col = i % 3
        row = i // 3
        x = 70 + col * col_w
        y = 230 + row * 300
        grad_id = f"g{i}"
        parts.append(f'<defs><linearGradient id="{grad_id}" x1="0" y1="0" x2="1" y2="1">'
                     + "".join(f'<stop offset="{j*33}%" stop-color="{c}"/>' for j, c in enumerate(stops))
                     + "</linearGradient></defs>")
        parts.append(f'<rect x="{x}" y="{y}" width="{col_w-36}" height="150" rx="2" fill="url(#{grad_id})"/>')
        parts.append(f'<text x="{x}" y="{y+196}" font-family="Georgia, serif" font-size="26" fill="#13130E">{name}</text>')
        parts.append(f'<text x="{x}" y="{y+228}" font-family="ui-monospace, Consolas, monospace" font-size="15" '
                     f'fill="#6F6C60" letter-spacing="1">{base.upper()}</text>')
    # backdrops
    by = 880
    parts.append('<text x="70" y="866" font-family="ui-monospace, Consolas, monospace" font-size="13" '
                 'fill="#6F6C60" letter-spacing="3">BACKDROPS</text>')
    bx = 70
    for j, (name, stops) in enumerate(BACKDROPS):
        gid = f"bg{j}"
        parts.append(f'<defs><linearGradient id="{gid}" x1="0" y1="0" x2="0" y2="1">'
                     + "".join(f'<stop offset="{k*50}%" stop-color="{c}"/>' for k, c in enumerate(stops))
                     + "</linearGradient></defs>")
        parts.append(f'<rect x="{bx}" y="{by}" width="120" height="52" rx="2" fill="url(#{gid})" stroke="#DCD6C7"/>')
        parts.append(f'<text x="{bx+132}" y="{by+22}" font-family="ui-monospace, Consolas, monospace" '
                     f'font-size="12" fill="#3D3C34">{name}</text>')
        parts.append(f'<text x="{bx+132}" y="{by+40}" font-family="ui-monospace, Consolas, monospace" '
                     f'font-size="10" fill="#6F6C60">{stops[0]} → {stops[-1]}</text>')
        bx += 320
    parts.append("</svg>")
    os.makedirs(SVGDIR, exist_ok=True)
    with open(os.path.join(SVGDIR, "palette-sheet.svg"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(parts))
    return os.path.join(SVGDIR, "palette-sheet.svg")


PROMPT_TXT = f"""NANO BANANA 3 — THE LAYERED POSTER PROMPT
getnanobanana3.com · 9 December 2026

PROMPT
------
{P.VIBE["prompt"]}

PARAMETERS
----------
task           = svg_layering          (Vertex REST enum: SVG_LAYERING)
thinking_level = high
aspect_ratio   = 9:16                  (the sample came back 3:4 at 800x1060)
image_size     = 2K                    (default for SVG layering; embedded raster layers cap at 2K)

WHY IT WORKS
------------
{P.VIBE["why"]}

From Google's guidance: ask explicitly for an inpainted background, movable foreground
object layers and live editable text; quote every line of copy verbatim; name typefaces
that exist on Google Fonts so they render the same everywhere.

VARIATIONS
----------
1. Change the subject:      "a stylized studio portrait of a dancer mid-turn in a #6E1223 oxblood
                             trench" — everything else stays.
2. Change the type:         "in a heavy grotesque sans, all caps" instead of Didone.
3. Change the canvas:       aspect_ratio 3:4 for a cover, 9:16 for a story.
4. Change the copy:         keep the two-subtitle rule; rewrite both lines verbatim.
5. Dark version:            "on a deep night backdrop with the model rim-lit in cold light".

OUTPUT
------
A self-contained image/svg+xml file with named groups and live <text> elements,
followed by a flattened image/png preview. Edit the SVG without another model call.

LICENCE
-------
Free to use, including commercially. Attribution is nice, not required.
Not affiliated with Google or DeepMind.
"""

README_TXT = """THE LAYERED POSTER — starter pack
getnanobanana3.com · 9 December 2026

WHAT IS IN THE ZIP
------------------
1. vibe-poster.svg        The layered SVG generated with one prompt. Edit it, don't flatten it.
2. poster-prompt.txt      The exact prompt, parameters, variations and the reasoning.
3. palette-sheet.svg      Six coat palettes and four backdrops, as a vector reference sheet.
4. README.txt             This file.

THE LAYERS
----------
The SVG ships with three top-level groups and six lines of live text:

  layer-background   studio wall + floor gradient (rects and gradients, no raster)
  layer-model        portrait: coat, lapels, turtleneck, head, hair, earrings
  layer-typography
    layer-title        #magazine-title     "VIBE" (one line, Didone serif)
    layer-subtitles    #subtitle-warmth    "WARMTH MEETS WILD:" / "Winter's New Palette"
                       #subtitle-bold      "BOLD & BEAUTIFUL:" / "The Return of" / "Statement Patterns"

Because the typography is separate from the artwork, retyping a line does not move the
portrait, and moving the portrait does not move the text.

HOW TO EDIT IT
--------------
Browser   Open the file in a browser, or use the studio at getnanobanana3.com/svg-layering/
          Click a text element, retype, drag layers, export.
Figma     Drag the .svg onto the canvas. Named groups arrive as named layers; text arrives
          as editable text.
Code      The file is plain XML. document.querySelector("#magazine-title") finds the headline,
          which makes A/B tests and translation straightforward.

Caveats: fonts must exist on the machine that opens the file (Didot with Bodoni/Playfair
fallbacks); very long replacement copy can overflow the canvas; embedded raster plates cap
at 2K.

LICENCE
-------
Free to use, including commercially. Attribution is nice, not required.
Independent project — not affiliated with Google, DeepMind or Gemini.
"""


def build_pack(sheet_path):
    os.makedirs(DOWNLOADS, exist_ok=True)
    prompt_path = os.path.join(DOWNLOADS, "poster-prompt.txt")
    readme_path = os.path.join(DOWNLOADS, "README.txt")
    with open(prompt_path, "w", encoding="utf-8", newline="\r\n") as fh:
        fh.write(PROMPT_TXT)
    with open(readme_path, "w", encoding="utf-8", newline="\r\n") as fh:
        fh.write(README_TXT)
    zip_path = os.path.join(DOWNLOADS, "nanobanana3-starter-pack.zip")
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(os.path.join(SVGDIR, "vibe-poster.svg"), "vibe-poster.svg")
        z.write(prompt_path, "poster-prompt.txt")
        z.write(sheet_path, "palette-sheet.svg")
        z.write(readme_path, "README.txt")
        z.writestr("LICENCE.txt", "Free to use, including commercially. No affiliation with Google.")
    return zip_path


def font(name, size, bold=False):
    base = "C:\\Windows\\Fonts\\"
    candidates = []
    if bold:
        candidates += [base + name + "bd.ttf", base + name + "b.ttf", base + "arialbd.ttf"]
    candidates += [base + name + ".ttf", base + "arial.ttf"]
    for c in candidates:
        if os.path.exists(c):
            try:
                return ImageFont.truetype(c, size)
            except Exception:
                continue
    return ImageFont.load_default()


def build_og():
    W, H = 1200, 630
    img = Image.new("RGB", (W, H), "#F7F4ED")
    d = ImageDraw.Draw(img)
    # frame
    d.rectangle([28, 28, W - 28, H - 28], outline="#DCD6C7")
    # left text
    d.text((70, 74), "GETNANOBANANA3.COM", font=font("consola", 16), fill="#1626C7")
    headline = font("georgia", 62, bold=True)
    d.text((66, 120), "The picture", font=headline, fill="#13130E")
    d.text((66, 190), "is the export.", font=headline, fill="#13130E")
    d.text((66, 260), "The layers", font=headline, fill="#13130E")
    d.text((66, 330), "are the file.", font=headline, fill="#13130E")
    d.line([(70, 430), (470, 430)], fill="#13130E", width=2)
    body = font("segoeui", 23)
    d.text((70, 456), "Nano Banana 3 keeps text live and layers", font=body, fill="#3D3C34")
    d.text((70, 490), "named. This site shows you how to", font=body, fill="#3D3C34")
    d.text((70, 524), "keep them \u2014 and edit them here.", font=body, fill="#3D3C34")
    d.text((70, 566), "SVG studio  \u00b7  prompt library  \u00b7  real pricing", font=font("consola", 15), fill="#6F6C60")
    # poster on the right
    px, py, pw, ph = 640, 70, 400, 490
    d.rectangle([px, py, px + pw, py + ph], fill="#FFFFFF", outline="#13130E")
    d.rectangle([px, py, px + pw, py + ph], outline="#E3DFD6")
    d.text((px + 34, py + 26), "VIBE", font=font("georgia", 84, bold=True), fill="#111114")
    d.text((px + 40, py + 132), "WARMTH MEETS WILD:", font=font("segoeui", 12, bold=True), fill="#111114")
    d.text((px + 40, py + 152), "Winter's New Palette", font=font("georgia", 18), fill="#111114")
    # coat shape
    d.ellipse([px + 120, py + 210, px + 280, py + 300], fill="#C88E6E")          # face
    d.polygon([(px + 118, py + 288), (px + 282, py + 288), (px + 340, py + ph), (px + 60, py + ph)],
              fill="#1626C7")                                                    # coat
    d.polygon([(px + 190, py + 288), (px + 210, py + 288), (px + 200, py + 360)], fill="#0B136B")
    d.text((px + 40, py + 424), "BOLD & BEAUTIFUL:", font=font("segoeui", 12, bold=True), fill="#111111")
    d.text((px + 40, py + 444), "The Return of Statement Patterns", font=font("georgia", 15), fill="#111111")
    d.text((px + 40, py + 466), "3 named layers  \u00b7  6 live text lines", font=font("consola", 12), fill="#6F6C60")
    os.makedirs(IMGDIR, exist_ok=True)
    out = os.path.join(IMGDIR, "og.jpg")
    img.save(out, "JPEG", quality=88, optimize=True)
    return out


OG_CARD = """<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="robots" content="noindex,nofollow">
<title>OG card</title>
<style>
  @import url('https://fonts.googleapis.com/css2?family=Fraunces:wght@600;900&family=Inter:wght@400;500&family=JetBrains+Mono:wght@500&display=swap');
  *{box-sizing:border-box;margin:0;padding:0}
  html,body{width:1200px;height:630px;overflow:hidden;background:#F7F4ED;color:#13130E;
    font-family:Inter,-apple-system,'Segoe UI',sans-serif}
  .card{position:relative;width:1200px;height:630px;padding:56px 62px;display:grid;grid-template-columns:1fr 400px;gap:44px}
  .card:after{content:"";position:absolute;inset:22px;border:1px solid #DCD6C7}
  .k{font-family:'JetBrains Mono',ui-monospace,monospace;font-size:13px;letter-spacing:.24em;color:#1626C7}
  h1{font-family:Fraunces,Georgia,serif;font-weight:600;font-size:52px;line-height:1.02;letter-spacing:-.04em;margin-top:22px}
  h1 em{font-weight:400;font-style:italic}
  .rule{width:210px;height:2px;background:#13130E;margin:24px 0 18px}
  p{font-size:19px;line-height:1.5;color:#3D3C34;max-width:40ch}
  .foot{position:absolute;left:62px;bottom:56px;font-family:'JetBrains Mono',monospace;font-size:12px;
    letter-spacing:.16em;color:#6F6C60;text-transform:uppercase}
  .poster{position:relative;background:#fff;border:1px solid #13130E;box-shadow:0 22px 50px -26px rgba(19,19,14,.55)}
  .poster svg{display:block;width:100%;height:auto}
  .tag{position:absolute;left:-14px;bottom:34px;background:#13130E;color:#F7F4ED;font-family:'JetBrains Mono',monospace;
    font-size:10px;letter-spacing:.18em;padding:9px 12px;text-transform:uppercase}
</style></head>
<body>
  <div class="card">
    <div>
      <div class="k">NANO BANANA 3 &middot; LAYERED SVG</div>
      <h1>The picture is the export.<br>The <em>layers</em> are the file.</h1>
      <div class="rule"></div>
      <p>Nano Banana 3 hands back editable text and named groups. Keep them &mdash; and edit them in the browser.</p>
      <div class="foot">SVG studio &middot; prompts &middot; real pricing</div>
    </div>
    <div class="poster">
      __POSTER__
      <span class="tag">live text &middot; 3 layers</span>
    </div>
  </div>
</body></html>"""


def build_og_card():
    with open(os.path.join(SVGDIR, "vibe-poster.svg"), encoding="utf-8") as fh:
        svg = fh.read()
    svg = svg.replace("<svg ", '<svg preserveAspectRatio="xMidYMid meet" ', 1)
    html = OG_CARD.replace("__POSTER__", svg)
    out = os.path.join(ASSETS, "og-card.html")
    with open(out, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(html)
    return out


def main():
    os.makedirs(DOWNLOADS, exist_ok=True)
    os.makedirs(SVGDIR, exist_ok=True)
    sheet = build_palette_sheet()
    print("palette sheet:", sheet)
    pack = build_pack(sheet)
    print("pack:", pack, f"({os.path.getsize(pack)} bytes)")
    og = build_og()
    print("og.jpg:", og, f"({os.path.getsize(og)} bytes)")
    card = build_og_card()
    print("og-card.html:", card)


if __name__ == "__main__":
    main()
