# -*- coding: utf-8 -*-
"""Convert the 1200x630 screenshot of assets/og-card.html into assets/img/og.jpg."""
import os

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = os.path.join(ROOT, "shots", "og.png")
dst = os.path.join(ROOT, "assets", "img", "og.jpg")
if not os.path.exists(src):
    raise SystemExit(f"missing screenshot: {src}")
im = Image.open(src).convert("RGB")
im.save(dst, "JPEG", quality=90, optimize=True)
print(f"{dst}  {im.size[0]}x{im.size[1]}  {os.path.getsize(dst)} bytes")
