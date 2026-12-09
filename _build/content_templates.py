# -*- coding: utf-8 -*-
"""Free starter pack page."""
import components as C
import prompts_data as P

FAQ = [
    ("What do I need to open the files?",
     "<p>A browser and a text editor. The SVG is a normal file: double-click it and it renders in the "
     "browser; open it in a code editor and every layer is a named group. Figma, Illustrator and Inkscape all "
     "read it too.</p>"),
    ("Can I use it commercially?",
     "<p>Yes. The pack is free to use, including in client work and products. Attribution is welcome but not "
     "required. It is not a Google asset and this site is not affiliated with Google.</p>"),
    ("Why does the poster look different on my machine?",
     "<p>Typography. The cover asks for Didot with Bodoni and Playfair fallbacks, then a generic serif. A "
     "machine without those fonts substitutes one, which changes the width of the headline. Google&rsquo;s own "
     "guidance is to name Google Fonts in the prompt if you need identical rendering everywhere.</p>"),
    ("Is there a catch?",
     "<p>No email, no account, no watermark. The zip is about 8 KB because the poster is pure vector. The only "
     "thing we ask is that you do not flatten it and call it a day.</p>"),
]

FAQ_HTML, FAQ_SCHEMA = C.faq(FAQ)

BODY = C.breadcrumb([("Home", "/"), ("Starter pack", None)]) + C.page_hero(
    "Free download",
    "Take the poster,<br>keep the layers.",
    "The SVG from the studio, the prompt that made it, a palette sheet and a one-page layering cheat sheet. "
    "No email, no signup. It is the same file the studio runs on.",
    ("8 KB zip", "SVG + prompt + palette sheet", "Free to use commercially"),
) + f"""
<section class="block tight">
  <div class="wrap">
    <div class="pack">
      <div>
        <h2 class="sec" style="margin-bottom:10px">What is in the zip</h2>
        <p style="color:var(--ink-2);max-width:60ch;margin-bottom:8px">Four files, all of them text formats.
        Nothing here needs an API key to be useful.</p>
        <ul class="pack-list">
          <li><span class="idx">01</span><div><div class="nm">vibe-poster.svg</div><div class="ds">The layered
          poster: three named groups, six lines of live text, zero embedded raster plates.</div></div></li>
          <li><span class="idx">02</span><div><div class="nm">poster-prompt.txt</div><div class="ds">The exact
          prompt and parameters, why the last sentence matters, and five variations to try.</div></div></li>
          <li><span class="idx">03</span><div><div class="nm">palette-sheet.svg</div><div class="ds">Six coat
          palettes and four backdrops with hex values, as a vector sheet you can colour-pick from.</div></div></li>
          <li><span class="idx">04</span><div><div class="nm">README.txt</div><div class="ds">Layer anatomy,
          how to edit in a browser, Figma or code, and the caveats worth knowing before print.</div></div></li>
        </ul>
        <p class="note" style="margin-top:22px">Generated 9 December 2026. If Google changes the model, the prompt
        may need a small edit; the SVG does not.</p>
      </div>
      <div class="pack-card">
        <p class="eyebrow" style="margin-bottom:10px">The starter pack</p>
        <div class="price">Free</div>
        <p class="note" style="margin-bottom:2px">No email. No account.</p>
        <ul>
          <li>vibe-poster.svg &mdash; 800&times;1060, 15 KB</li>
          <li>poster-prompt.txt &mdash; prompt + parameters</li>
          <li>palette-sheet.svg &mdash; 6 palettes, 4 backdrops</li>
          <li>README.txt &mdash; layer anatomy and caveats</li>
        </ul>
        <a class="btn banana" style="width:100%" href="/assets/downloads/nanobanana3-starter-pack.zip" download>
          Download the zip
        </a>
        <p class="note" style="margin-top:14px">Or grab the SVG on its own:
        <a href="/assets/svg/vibe-poster.svg" download>vibe-poster.svg</a>.</p>
      </div>
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">What to do with it</span>
      <h2 class="sec">Three ways people use this file</h2>
    </div>
    {C.cards([
        ("01", "Edit it in the studio",
         "Open it in the layered SVG studio, retype the headline, drag the model, pick a palette and export. "
         "Nothing to install.", "/svg-layering/", "Open the studio"),
        ("02", "Take it into Figma",
         "Drag the .svg onto a Figma canvas. The three groups arrive as named layers and the text arrives as "
         "text, so a designer can restyle it without touching the artwork.", "/svg-layering/", "How the layers work"),
        ("03", "Use it as a layout for your own prompt",
         "Keep the structure: a background layer, one subject layer, a typography layer. Ask Nano Banana 3 for "
         "the same shape with your subject and your copy.", "/prompts/svg-layered-poster/", "Get the prompt"),
    ])}
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="split">
      <div>
        <span class="eyebrow">Make your own</span>
        <h2 class="sec" style="margin:12px 0 16px">The prompt is the important part</h2>
        <p style="color:var(--ink-2);margin-bottom:8px">The file is nice to have. The reusable asset is the
        sentence that tells the model to <em>keep the text layers separated</em> &mdash; without it you get a flat
        picture and a headline you cannot retype.</p>
        <p style="color:var(--ink-2)">Change the subject, keep the structure, quote your copy verbatim, and name a
        font that exists on Google Fonts.</p>
        <p class="cta-row"><a class="btn" href="/prompts/svg-layered-poster/">Read the full recipe</a></p>
      </div>
      <div>
        {C.code("The one sentence that matters", P.VIBE["prompt"], "prompt")}
      </div>
    </div>
  </div>
</section>

<section class="block" id="faq">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">Questions</span>
      <h2 class="sec">About the pack</h2>
    </div>
    <div class="wrap-narrow" style="padding:0">{FAQ_HTML}</div>
  </div>
</section>

<section class="block tight">
  <div class="wrap">
    {C.band("The layers are the point.",
            "Download it, open it, change one word. That is the whole idea of Nano Banana 3 that most guides skip.",
            "Open the studio", "/svg-layering/")}
  </div>
</section>
"""

PAGES = [{
    "path": "/templates/",
    "title": "Free Nano Banana 3 poster template — layered SVG, no email",
    "desc": "Download the layered SVG poster plus the prompt, a palette sheet and a layering cheat sheet. "
            "Free, no signup, editable in a browser, Figma or code.",
    "body": BODY,
    "active": "/svg-layering/",
    "priority": "0.8",
    "schema": [
        C.article_schema("Free layered SVG poster pack", "A free Nano Banana 3 layered SVG starter pack.", "/templates/"),
        FAQ_SCHEMA,
    ],
}]
