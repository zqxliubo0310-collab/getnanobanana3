# -*- coding: utf-8 -*-
"""Pricing page with a live cost calculator."""
import components as C

FAQ = [
    ("How is an image billed?",
     "<p>By output tokens, not by picture. Nano Banana 3 image output is <b>$30 per million tokens</b> on the "
     "standard tier and <b>$15</b> on batch. A 1K image consumes 1,120 tokens, a 2K image 1,680, a 4K image "
     "3,780 and an 8K image 11,340 &mdash; so the per-image price falls straight out of that.</p>"),
    ("Why is 8K almost ten times the price of 1K?",
     "<p>Because the token count is. 8K (8192&times;8192) is 11,340 tokens against 1,120 for 1K, roughly ten "
     "times the output. If you need one big hero image, that is fine. If you need a hundred thumbnails, 8K is "
     "burning money.</p>"),
    ("How is a layered SVG billed?",
     "<p>Google&rsquo;s pricing page says layered SVG uses the normal text and image rates, with no separate "
     "tier. Each embedded raster layer that comes back bills as an image at its resolution; the flattened "
     "composite preview is free; and a pure-vector SVG &mdash; like the poster on this site &mdash; consumes "
     "no image tokens at all.</p>"),
    ("Does thinking cost anything?",
     "<p>Thinking tokens are billed at the text output rate ($7.50 per million), not the image rate. Raising "
     "the thinking level from medium to high improves layout and text accuracy but adds a small text cost next "
     "to the image price.</p>"),
    ("Is there a free tier?",
     "<p>No. Nano Banana 3 is not available on the free API tier. Nano Banana 2 and 2 Lite are (Nano Banana 2 "
     "can be tested in Google AI Studio), so they are the cheap route for drafts &mdash; but they do not return "
     "editable layered SVG.</p>"),
    ("What is batch billing?",
     "<p>The Batch API processes requests asynchronously for 50% of the standard price. It is the right tier for "
     "overnight runs: generate 200 covers at 2K for about five dollars instead of ten. It is not for a "
     "back-and-forth design session.</p>"),
]

FAQ_HTML, FAQ_SCHEMA = C.faq(FAQ)

CALC = """
<div class="calc" id="cost-calc">
  <div class="calc-form">
    <h3>Inputs</h3>
    <div class="field">
      <label for="res">Output resolution</label>
      <select id="res">
        <option value="1k">1K &mdash; 1024&times;1024</option>
        <option value="2k" selected>2K &mdash; 2048&times;2048</option>
        <option value="4k">4K &mdash; 4096&times;4096</option>
        <option value="8k">8K &mdash; 8192&times;8192</option>
      </select>
    </div>
    <div class="field">
      <label for="count">Images <span class="val" id="count-val">10</span></label>
      <input type="range" id="count" min="1" max="200" step="1" value="10">
    </div>
    <div class="field">
      <label for="mode">Billing tier</label>
      <select id="mode">
        <option value="standard" selected>Standard</option>
        <option value="batch">Batch &mdash; 50% off</option>
      </select>
    </div>
    <div class="field">
      <label for="layers">Raster layers inside each SVG <span class="val" id="layers-val">0</span></label>
      <input type="range" id="layers" min="0" max="6" step="1" value="0">
      <div class="legend">0 for a plain image or a pure-vector SVG; 4 for background + 3 plates.</div>
    </div>
    <div class="field">
      <label for="overhead">SVG markup + thinking tokens</label>
      <select id="overhead">
        <option value="none" selected>Ignore (image-only estimate)</option>
        <option value="light">Light &mdash; about 5,000 tokens</option>
        <option value="heavy">Heavy &mdash; about 20,000 tokens</option>
      </select>
    </div>
    <p class="note" style="margin-top:2px">Prices from Google&rsquo;s Gemini API pricing page, checked
    9 December 2026. Estimates only; your invoice is the authority.</p>
  </div>
  <div class="calc-out">
    <div>
      <div class="big-number" id="total">$0.50</div>
      <small>estimated total for this run</small>
    </div>
    <div class="calc-rows">
      <div class="calc-row"><span>Per image</span><b id="per-image">$0.0504</b></div>
      <div class="calc-row"><span>Images</span><b id="images">10</b></div>
      <div class="calc-row"><span>Output tokens</span><b id="tokens">1,680 img</b></div>
      <div class="calc-row total"><span id="saving-label">Batch would save</span><b id="saving">$0.25</b></div>
    </div>
    <div>
      <div class="panel-head" style="padding:0 0 10px;border:0;background:none">One image, by resolution</div>
      <div class="bars" aria-hidden="false">
        <div class="bar-row" data-bar="1k"><span>1K</span><div class="bar"><i></i></div><span class="v">$0.0336</span></div>
        <div class="bar-row" data-bar="2k"><span>2K</span><div class="bar"><i></i></div><span class="v">$0.0504</span></div>
        <div class="bar-row" data-bar="4k"><span>4K</span><div class="bar"><i></i></div><span class="v">$0.113</span></div>
        <div class="bar-row" data-bar="8k"><span>8K</span><div class="bar"><i></i></div><span class="v">$0.3402</span></div>
      </div>
    </div>
    <p class="note" style="margin-top:4px">The highlighted bar is the resolution above. Batch halves every number
    on this side of the panel.</p>
  </div>
</div>
"""

BODY = C.breadcrumb([("Home", "/"), ("Pricing", None)]) + C.page_hero(
    "Pricing",
    "What a picture costs,<br>before you build the feature.",
    "Image output is $30 per million tokens. Everything else &mdash; resolution, batch, layers, thinking &mdash; "
    "is a multiplier on that one number. This page turns it into dollars.",
    ("Official prices, 9 Dec 2026", "No free API tier", "Batch is half price"),
) + f"""
<section class="block tight">
  <div class="wrap">
    {CALC}
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">The table</span>
      <h2 class="sec">Nano Banana 3, per image</h2>
      <p>Tokens per image are fixed by the output tier; the dollar figure is those tokens at $30 per million.</p>
    </div>
    {C.table(
        ["Output", "Pixels", "Tokens", "Standard", "Batch", "100 images (std)"],
        [["1K", "1024&times;1024", "1,120", "$0.0336", "$0.0168", "$3.36"],
         ["2K", "2048&times;2048", "1,680", "$0.0504", "$0.0252", "$5.04"],
         ["4K", "4096&times;4096", "3,780", "$0.113", "$0.0567", "$11.30"],
         ["8K", "8192&times;8192", "11,340", "$0.3402", "$0.1701", "$34.02"]],
        num_cols=(2, 3, 4, 5))}
    <p class="note" style="margin-top:14px">Text and thinking output bills separately at $7.50 per million
    tokens. Input is $1.50 per million (text, image, video). Layered SVG has no separate tier.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">The other models</span>
      <h2 class="sec">Cheaper, until you need the layers</h2>
      <p>Nano Banana 2 is the budget option and it has a free tier. It also cannot return an editable layered
      SVG &mdash; for that you need Nano Banana 3.</p>
    </div>
    {C.table(
        ["Model", "Input /1M", "Images /1M", "1K image", "2K image", "4K image", "Free tier"],
        [["Nano Banana 3", "$1.50", "$30", "$0.0336", "$0.0504", "$0.113", '<span class="no">No</span>'],
         ["Nano Banana 2.1", "$1.50", "$30", "$0.0336", "$0.0504", "$0.113", '<span class="no">No</span>'],
         ["Nano Banana 2", "$0.50", "$60", "$0.067", "$0.101", "$0.151", '<span class="yes">Yes</span>'],
         ["Nano Banana 2 Lite", "$0.25", "$30", "$0.0336", "&mdash;", "&mdash;", '<span class="yes">Yes</span>'],
         ["Nano Banana Pro", "$2.00", "$120", "$0.134", "$0.134", "$0.24", '<span class="no">No</span>']],
        num_cols=(1, 2, 3, 4, 5))}
    <p class="note" style="margin-top:14px">Resolutions differ: 2.1 stops at 4K, 2 Lite is 1K only, Pro is 1K&ndash;4K.
    The full capability matrix is on <a href="/vs/nano-banana-pro/">Nano Banana 3 vs Nano Banana Pro</a>.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">Where the money goes</span>
      <h2 class="sec">Five things that change the bill</h2>
    </div>
    {C.cards([
        ("01", "Resolution", "1K to 8K is a tenfold jump in tokens. Pick the smallest tier that survives the "
         "largest place the image will appear.", "/pricing/", "Back to the calculator"),
        ("02", "Batch", "Half price for asynchronous runs. Perfect for a hundred variants overnight, useless "
         "for a live design session.", "/pricing/", "Half price"),
        ("03", "Raster layers", "A layered SVG bills every embedded raster plate as an image. Four plates at 2K "
         "is five image charges, not one.", "/svg-layering/", "See the layers"),
        ("04", "Thinking level", "High thinking improves text placement and layout accuracy; it adds text-rate "
         "tokens, which are cheap next to image tokens.", "/api/", "Set thinking_level"),
        ("05", "Regenerating", "Every retry is a full charge. Editing the layered SVG afterwards is free, which "
         "is the whole argument for asking for layers in the first place.", "/svg-layering/", "Edit instead"),
    ], cls="card static")}
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">Worked examples</span>
      <h2 class="sec">Three real jobs</h2>
    </div>
    <div class="grid grid-3">
      <div class="card static">
        <span class="num">Job A</span>
        <h3>Ten cover drafts</h3>
        <p style="color:var(--ink-2)">2K, standard, then pick one and edit its layers for free.</p>
        <p class="mono" style="font-size:13px;margin-top:auto">10 &times; $0.0504 = <b>$0.50</b></p>
      </div>
      <div class="card static">
        <span class="num">Job B</span>
        <h3>Two hundred social crops</h3>
        <p style="color:var(--ink-2)">1K, batch, generated overnight from a template prompt.</p>
        <p class="mono" style="font-size:13px;margin-top:auto">200 &times; $0.0168 = <b>$3.36</b></p>
      </div>
      <div class="card static">
        <span class="num">Job C</span>
        <h3>One print hero</h3>
        <p style="color:var(--ink-2)">8K, standard, with a 2K upscale step if the source is small.</p>
        <p class="mono" style="font-size:13px;margin-top:auto">1 &times; $0.3402 + upscale = <b>$0.45+</b></p>
      </div>
    </div>
  </div>
</section>

<section class="block" id="faq">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">Questions</span>
      <h2 class="sec">Money questions, answered</h2>
    </div>
    <div class="wrap-narrow" style="padding:0">{FAQ_HTML}</div>
    <p class="note" style="margin-top:26px">Sources: Google&rsquo;s Gemini API pricing page and the layered-SVG
    billing note, both retrieved 9 December 2026. <a href="/what-is-nano-banana-3/#sources">Full source list</a>.</p>
  </div>
</section>

<section class="block tight">
  <div class="wrap">
    {C.band("Cheapest image is the one you don&rsquo;t regenerate.",
            "Ask for layers, edit the text yourself. The studio is free and it never calls the API.",
            "Open the studio", "/svg-layering/")}
  </div>
</section>
"""

PAGES = [{
    "path": "/pricing/",
    "title": "Nano Banana 3 pricing — cost per image at 1K, 2K, 4K and 8K",
    "desc": "Nano Banana 3 image pricing: $0.0336 at 1K, $0.0504 at 2K, $0.113 at 4K, $0.3402 at 8K, half in "
            "batch. A calculator for real jobs, plus how layered SVG is billed.",
    "body": BODY,
    "active": "/pricing/",
    "priority": "0.9",
    "schema": [
        C.article_schema("Nano Banana 3 pricing", "Per-image costs for Nano Banana 3 with a calculator.", "/pricing/"),
        FAQ_SCHEMA,
    ],
}]
