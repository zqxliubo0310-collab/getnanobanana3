# -*- coding: utf-8 -*-
"""Home page."""
import components as C
import prompts_data as P

FAQ = [
    ("Is Nano Banana 3 free?",
     "<p>No. Google&rsquo;s pricing page lists Nano Banana 3 as <b>not available on the free tier</b> &mdash; every "
     "call is billed. You can still try it inside the Gemini app and Google AI Studio interface, but the API "
     "needs a paid key. For a free API tier you have to drop to Nano Banana 2 or 2 Lite.</p>"),
    ("What is a layered SVG, exactly?",
     "<p>It is an SVG file where the text is still <code>&lt;text&gt;</code> and the artwork is split into named "
     "<code>&lt;g&gt;</code> groups instead of one flattened picture. You can retype the headline, change the "
     "font, move the model and recolor the coat in a browser or in Figma &mdash; no second model call, no "
     "Photoshop session.</p>"),
    ("Does the model really keep the text editable?",
     "<p>Yes, when you ask for it. Google&rsquo;s documentation says the response is a self-contained SVG with "
     "live text elements and named layers, delivered as <code>image/svg+xml</code> with a flattened PNG preview "
     "after it. In practice you get what the prompt asked for: ask for separated layers verbatim and you get "
     "separated layers.</p>"),
    ("What resolutions can I get?",
     "<p>1K, 2K, 4K and 8K for normal image output. Layered SVG is the exception: it defaults to 2K and the "
     "embedded raster layers are capped at 2K. Asking for 4K or 8K only upsamples the flattened preview, not "
     "the layers inside the file.</p>"),
    ("What does one image cost?",
     "<p>Image output is $30 per million tokens: <b>$0.0336</b> for 1K, <b>$0.0504</b> for 2K, <b>$0.113</b> for "
     "4K and <b>$0.3402</b> for 8K, half that on batch. A layered SVG bills its raster layers as images at "
     "their tier, and the composite preview is free.</p>"),
    ("Is this site official?",
     "<p>No. It is an independent guide with no affiliation to Google, DeepMind or Gemini. Everything "
     "technical here is linked back to Google&rsquo;s own documentation on "
     "<a href=\"/what-is-nano-banana-3/#sources\">the sources list</a>, and the studio is a plain static page "
     "that never uploads your file anywhere.</p>"),
]

faq_html, faq_schema = C.faq(FAQ)

BODY = f"""
<section class="hero">
  <div class="wrap">
    <div class="hero-grid">
      <div>
        <p class="kicker">Nano Banana 3 &middot; launched 8 December 2026</p>
        <h1 class="display">The picture is<br>the export.<br>The <em>layers</em> are the file.</h1>
        <p class="lede" style="margin-top:24px">Nano Banana 3 is the first Google image model that hands back
        something you can keep editing: live text, named groups, a real SVG. Most guides teach you to prompt it.
        This one is about not throwing the layers away when you flatten it into a PNG.</p>
        <p class="cta-row">
          <a class="btn" href="/svg-layering/">Edit a real one now</a>
          <a class="btn ghost" href="/what-is-nano-banana-3/">What actually changed</a>
        </p>
        <p class="hero-note"><span><b>No API key.</b></span><span>The studio runs on a generated SVG, in your browser.</span></p>
      </div>
      <div class="poster-shell">
        {C.poster_inline()}
        <span class="poster-tag"><i class="live"></i> live text &middot; try it</span>
      </div>
    </div>
    <div class="prio">
      <div><div class="v">8 Dec 2026</div><div class="k">launch</div></div>
      <div><div class="v">$0.0336</div><div class="k">per 1K image</div></div>
      <div><div class="v">2K</div><div class="k">SVG layer cap</div></div>
      <div><div class="v">3&ndash;6</div><div class="k">raster plates per split</div></div>
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">What changed</span>
      <h2 class="sec">Three things you can finally keep</h2>
      <p>Every image model before this one handed you a rectangle of pixels. Nano Banana 3 hands back structure
      &mdash; and that changes what the file is for.</p>
    </div>
    {C.cards([
        ("01", "Keep the copy",
         "The headline stays a <code>&lt;text&gt;</code> element in a named group. Double-click it in a browser, "
         "retype it in Figma, swap the font &mdash; the artwork underneath does not move.",
         "/svg-layering/", "Open the studio"),
        ("02", "Keep the cutout",
         "Native alpha transparency is built into the model, not bolted on. Ask for an isolated subject and you "
         "get an RGBA PNG with real edges, no white matte to key out.",
         "/prompts/transparent-stickers/", "Copy the sticker prompt"),
        ("03", "Keep the plates",
         "Layer decomposition splits a scene into one inpainted background plate plus three to six aligned "
         "transparent foreground layers &mdash; the same positions, ready for parallax or print.",
         "/what-is-nano-banana-3/#transparency", "How layer split works"),
    ])}
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="split">
      <div>
        <span class="eyebrow">The demo</span>
        <h2 class="sec" style="margin:12px 0 16px">The poster at the top of this page is not an image.</h2>
        <p style="color:var(--ink-2);margin-bottom:18px">It is the actual SVG that came back from one prompt, running
        in the page. Click the word <b>VIBE</b>, retype it, drag the model, change the coat colour, then export
        &mdash; as SVG or PNG. No upload, no account, nothing leaves your browser.</p>
        <ul class="ticks" style="margin-bottom:26px">
          <li><b>Click a layer, type.</b> Title and both subtitles are live text, each in its own group.</li>
          <li><b>Drag anything.</b> Text, model, or the whole typography block &mdash; the layout is yours.</li>
          <li><b>Load your own SVG.</b> Generated a cover yourself? Drop it in and edit the same way.</li>
          <li><b>Take the file.</b> Export clean SVG for Figma, or a PNG for the feed.</li>
        </ul>
        <p class="cta-row" style="margin-top:0">
          <a class="btn" href="/svg-layering/">Open the studio</a>
          <a class="btn ghost" href="/assets/svg/vibe-poster.svg" download>Download the raw SVG</a>
        </p>
      </div>
      <div class="grid" style="gap:14px">
        <div class="card static">
          <span class="num">before &mdash; everything else</span>
          <div class="mono tiny" style="line-height:2;color:var(--muted)">
            cover.png<br>
            1024&times;1536 &middot; 1 layer<br>
            headline baked into pixels<br>
            change one word &rarr; regenerate
          </div>
        </div>
        <div class="card static" style="border-color:var(--ink)">
          <span class="num">now &mdash; Nano Banana 3</span>
          <div class="mono tiny" style="line-height:2;color:var(--ink-2)">
            cover.svg<br>
            3 named layers &middot; 6 live text lines<br>
            background &middot; model &middot; typography<br>
            change one word &rarr; change one word
          </div>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">The prompt</span>
      <h2 class="sec">This is the whole prompt</h2>
      <p>One paragraph, one sentence of which does all the work: <em>keep the text layers separated from the
      background and model layers</em>. Everything else is taste.</p>
    </div>
    <div class="split">
      <div>
        {C.code("The prompt behind the poster", P.VIBE["prompt"], "prompt")}
        <p class="note">API parameters we used with it: <code>task</code> = <code>svg_layering</code>,
        <code>thinking_level</code> = <code>high</code>, <code>aspect_ratio</code> = <code>9:16</code>.
        Our sample came back as an 800&times;1060 canvas &mdash; a 3:4 frame, not 9:16.</p>
      </div>
      <div>
        <div class="aside">
          <h4>Why it works</h4>
          <p>{P.VIBE["why"]}</p>
          <p>Two more rules from Google&rsquo;s own guidance: quote every line of copy verbatim, and name fonts that
          exist on Google Fonts so the text renders the same everywhere.</p>
          <p style="margin-top:16px"><a class="btn small" href="/prompts/svg-layered-poster/">Open the full recipe</a></p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">Where to go next</span>
      <h2 class="sec">Start where you are</h2>
    </div>
    {C.cards([
        ("A", "What Nano Banana 3 is",
         "What it does, what it costs, what it refuses to do &mdash; checked against Google&rsquo;s docs on launch day.",
         "/what-is-nano-banana-3/", "The explainer", 3),
        ("B", "The prompt library",
         "Eight working prompts for the three things this model is actually good at, with the exact parameters.",
         "/prompts/", "Browse prompts", 3),
        ("C", "Pricing, per image",
         "A calculator that turns 1K, 2K, 4K and 8K into dollars, including batch and layered-SVG billing.",
         "/pricing/", "Run the numbers", 3),
        ("D", "The API, without the fog",
         "The one endpoint, the task flag that returns SVG, and the three settings that silently change the output.",
         "/api/", "Read the API guide", 3),
        ("E", "vs Nano Banana Pro",
         "Pro is still the better renderer for some jobs. Layers are not one of them &mdash; here is the matrix.",
         "/vs/nano-banana-pro/", "Compare the two", 3),
        ("F", "The free template",
         "Take the poster from this page, its layers intact, and use it as a starting point.",
         "/templates/", "Get the SVG pack", 3),
    ])}
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">Cost, before you build</span>
      <h2 class="sec">What a picture actually costs</h2>
      <p>Image output is $30 per million tokens. That is the only number you need, and it turns into this.</p>
    </div>
    {C.table(
        ["Output", "Pixels", "Tokens", "Standard", "Batch"],
        [["1K", "1024&times;1024", "1,120", "$0.0336", "$0.0168"],
         ["2K", "2048&times;2048", "1,680", "$0.0504", "$0.0252"],
         ["4K", "4096&times;4096", "3,780", "$0.113", "$0.0567"],
         ["8K", "8192&times;8192", "11,340", "$0.3402", "$0.1701"]],
        num_cols=(2, 3, 4))}
    <p class="note" style="margin-top:14px">Layered SVG is not a separate price tier: each embedded raster layer
    bills as an image at its resolution, the flattened preview is free, and a pure-vector SVG uses no image
    tokens at all. <a href="/pricing/">Estimate a whole run in the calculator &rarr;</a></p>
  </div>
</section>

<section class="block" id="faq">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">Questions</span>
      <h2 class="sec">Answered plainly</h2>
    </div>
    <div class="wrap-narrow" style="padding:0">{faq_html}</div>
  </div>
</section>

<section class="block tight">
  <div class="wrap">
    {C.band("You already have the prompt. Now keep the layers.",
            "Open the studio, load the poster, retype the headline and export a file your designer will "
            "actually accept.",
            "Open the studio", "/svg-layering/")}
  </div>
</section>
"""

PAGES = [{
    "path": "/",
    "title": "Nano Banana 3 — keep the layers, not just the picture",
    "desc": "Nano Banana 3 without the fog: editable layered SVG, native transparency, layer split, per-image "
            "pricing, and a browser studio where the layers stay yours.",
    "body": BODY,
    "active": "/",
    "priority": "1.0",
    "schema": [
        {"@context": "https://schema.org", "@type": "WebSite",
         "name": "getnanobanana3", "url": C.DOMAIN + "/",
         "description": "Independent field guide to Nano Banana 3 and editable layered SVG."},
        faq_schema,
    ],
}]
