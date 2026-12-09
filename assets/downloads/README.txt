THE LAYERED POSTER — starter pack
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
