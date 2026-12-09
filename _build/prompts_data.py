# -*- coding: utf-8 -*-
"""The prompts used across the site, kept in one place so pages stay consistent."""

# The prompt that produced assets/svg/vibe-poster.svg.
VIBE = {
    "slug": "svg-layered-poster",
    "name": "The layered poster",
    "title": "Fashion cover, as a layered SVG",
    "prompt": """Create a modern minimalist fashion magazine cover design featuring a stylized studio portrait of a model wearing an oversized coat in #1626C7 cobalt blue.
Output as a layered SVG with live editable text and named groups.
Include the main title "VIBE" in bold Didone serif typography at the top, and only these two subtitles with no other text: "WARMTH MEETS WILD: Winter's New Palette" and "BOLD & BEAUTIFUL: The Return of Statement Patterns".
Keep the text layers completely separated from the background and model layers so the copy can be edited without altering the layout.""",
    "params": [
        ("task", "svg_layering"),
        ("thinking_level", "high"),
        ("aspect_ratio", "9:16"),
        ("image_size", "2K"),
    ],
    "why": "The last sentence is the whole trick. Without it the model happily bakes the headline into the "
           "raster and you get a flat picture with extra steps.",
}

# A short T2SVG prompt that is known to be shaped the way the docs ask for.
CLEAN_T2SVG = """Create a layered event poster with an inpainted background, movable foreground object layers,
and live editable text. Headline: "FIELD NOTES 27". Subheadline: "A design conference about things that last".
Add a small date badge reading "MAY 14–16" and a geometric sun illustration.
Name every group. Keep all text as live <text> elements."""

I2SVG = """Convert this poster into an editable layered SVG. Split it into an inpainted background layer,
movable foreground object layers, and live editable text. Keep every line of copy verbatim and
as a separate text element so I can retype it without touching the artwork."""

STICKERS = """A set of six die-cut sticker illustrations on a transparent background: a brass compass,
a glazed ceramic cup, a sun badge, a coffee stamp, a ribbon, and a tiny enamel pin.
Crisp edges, no drop shadow, no backdrop, isolated subject. Product cutout, studio lighting."""
