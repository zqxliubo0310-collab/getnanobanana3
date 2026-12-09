# -*- coding: utf-8 -*-
"""Prompt library: the hub plus three recipe pages.

Pages: /prompts/, /prompts/svg-layered-poster/, /prompts/image-to-svg/,
/prompts/transparent-stickers/. Facts come from FACTS.md (snapshot 2026-12-09).
"""
import components as C
import prompts_data as P

esc = C.esc

VIBE_PROMPT = P.VIBE["prompt"]
I2SVG_PROMPT = P.I2SVG
STICKERS_PROMPT = P.STICKERS

SEP = "9 December 2026"
DOCS_SVG = "https://docs.cloud.google.com/gemini/platform/models/capabilities/svg-layering"
DOCS_TRANSPARENT = "https://docs.cloud.google.com/gemini/platform/models/capabilities/transparent-images"

# Prompts that live inline on the hub (no separate recipe page).
TEXT_SLIDE = P.CLEAN_T2SVG
PRODUCT_CUTOUT = """A single matte ceramic pour-over coffee dripper, isolated subject, studio product cutout,
centered, crisp edges, soft directional light from the left, subtle contact shadow under the base,
no backdrop, no drop shadow."""
LAYER_SPLIT = """Decompose this scene into aligned layers, listed bottom to top: the inpainted background plate, the wet
cobblestone street, the market stalls, the flower seller, and the string of hanging lanterns.
Keep every subject on its own transparent plate at the same frame, position and scale."""
PHOTO_RELIGHT = """Relight this photograph for late golden hour: warm low sun from camera left, long soft shadows,
keep the subject's face, clothing and expression unchanged, no new objects, no added text.
Preserve the existing crop and composition."""
CATALOG_SET = """Place this folded linen shirt on a warm plaster plinth in a quiet studio set, 45-degree camera angle,
soft window light from the right, shallow contact shadow, no text, no props covering the fabric.
Keep the shirt's colour and stitching as supplied."""

# ---------------------------------------------------------------- FAQ sets
POSTER_FAQ = [
    ("Does the prompt always return exactly three layers?",
     "<p>No. Three named groups is what our sample came back with, and it is not a parameter you can set. "
     "Group structure follows the prompt and the subject, so write the grouping you want in plain words "
     "(&ldquo;background layer, model layer, typography layer&rdquo;), then check the file. Treat the count as a "
     "result, not a guarantee.</p>"),
    ("Why is the canvas 800×1060 when I asked for 9:16?",
     "<p>Our sample came back at an 800&times;1060 <code>viewBox</code> even though <code>aspect_ratio</code> was "
     "<code>9:16</code> &mdash; 3:4, not 9:16. The aspect ratio is a request. Read <code>width</code>, "
     "<code>height</code> and <code>viewBox</code> from the returned file and build to that, or regenerate if "
     "the frame is wrong for the slot it has to fill.</p>"),
    ("Can I get the layered SVG at 4K or 8K?",
     "<p>Not with the layers intact. For layered SVG, Google&rsquo;s docs cap the embedded raster layers at 2K. "
     "Requesting 4K or 8K only upsamples the flattened PNG preview; the layers inside the SVG stay at their "
     "resolution.</p>"),
    ("Does the preview PNG cost extra?",
     "<p>No. Google&rsquo;s docs bill the flattened composite preview at <b>0 image tokens</b>. Each embedded "
     "raster layer bills as an output image at its resolution tier, a pure-vector SVG uses no image tokens at all, "
     "and <code>svg_layering</code> has no separate pricing tier. <a href=\"/pricing/\">The pricing page runs the "
     "numbers &rarr;</a></p>"),
]
POSTER_FAQ_HTML, POSTER_FAQ_SCHEMA = C.faq(POSTER_FAQ)

I2SVG_FAQ = [
    ("Can I convert a GIF?",
     "<p>No. The task accepts <b>PNG, JPEG or WebP</b> as input; GIF and other raster formats cause the service to "
     "omit the SVG part. You still get the composite PNG preview, so it looks like a quiet failure. Export one "
     "static frame as PNG and send that instead.</p>"),
    ("What happens if the SVG part is missing?",
     "<p>The response still contains a composite PNG preview, so it looks like the call worked. It did not: the "
     "editable part is absent. Check each part&rsquo;s mime type and only treat <code>image/svg+xml</code> as a "
     "success.</p>"),
    ("Is the result fully vector?",
     "<p>Not necessarily. Text the model separated arrives as live <code>&lt;text&gt;</code> and layers come back "
     "as named <code>&lt;g&gt;</code> groups, but artwork it keeps as a picture is an embedded raster image inside "
     "the SVG, capped at 2K. It is an editable layered file, not a guarantee that every shape became a path.</p>"),
    ("Can I combine it with masks, upscaling or search grounding?",
     "<p>No. Layered SVG is incompatible with binary masks (<code>BASE_IMAGE</code>/<code>MASK</code>), "
     "<code>task: UPSCALE</code>, Grounding with Google Search, Google Image Search and code execution. Run those "
     "jobs in separate calls.</p>"),
]
I2SVG_FAQ_HTML, I2SVG_FAQ_SCHEMA = C.faq(I2SVG_FAQ)

STICKERS_FAQ = [
    ("Why does a transparent request return 400 INVALID_ARGUMENT?",
     "<p>Almost always the mime type. <code>background: TRANSPARENT</code> combined with "
     "<code>imageOutputOptions.mimeType: image/jpeg</code> is rejected with HTTP <b>400 INVALID_ARGUMENT</b> "
     "because JPEG has no alpha channel. Pair <code>TRANSPARENT</code> with <code>image/png</code> and the call "
     "goes through.</p>"),
    ("Do I need to say “transparent background” in the prompt?",
     "<p>The <code>background</code> parameter does that job. What you should avoid is naming a backdrop at all: "
     "Google&rsquo;s docs warn against &ldquo;checkerboard&rdquo;, &ldquo;white background&rdquo; and &ldquo;solid "
     "background&rdquo;, even when negated, because the model tends to paint the noun. Describe the subject as "
     "isolated and let the parameter produce the alpha.</p>"),
    ("How large is a transparent PNG?",
     "<p>Large at the top end: Google&rsquo;s docs put an 8K RGBA PNG at <b>80&ndash;155 MB</b>. For a sticker, a "
     "slide icon or a web cutout, 2K is plenty and much easier to move around.</p>"),
    ("Can I get separate layers instead of one sticker?",
     "<p>Yes, with a different recipe. Layer decomposition is prompt-driven &mdash; there is no <code>task</code> "
     "parameter &mdash; and returns one opaque inpainted background plate plus three to six aligned transparent "
     "RGBA plates. Leave <code>background</code> at <code>AUTO</code> for the split; <code>TRANSPARENT</code> "
     "would strip the background plate you are trying to keep.</p>"),
]
STICKERS_FAQ_HTML, STICKERS_FAQ_SCHEMA = C.faq(STICKERS_FAQ)

# ---------------------------------------------------------------- hub
HUB_BODY = f"""
{C.breadcrumb([("Home", "/"), ("Prompts", None)])}
{C.page_hero(
    "Prompt library",
    "Nano Banana 3 prompts that keep the <em>layers</em>.",
    "Every prompt here runs on <code>gemini-nano-banana-3</code> and asks for something you can still edit: "
    "layered SVG with live text, an RGBA PNG cutout, or a photo whose parts stay movable. Copy a prompt, set the "
    "parameters under it, then open the SVG result in the studio.",
    ("8 prompts", "Copy-ready", "Parameters included", "Checked 9 December 2026"),
)}

<section class="block tight">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">The eight</span>
      <h2 class="sec">Pick by what you want back</h2>
      <p>Three of these have a full recipe page &mdash; parameters, pitfalls and the full request. The other five
      are complete on this page: the prompt is the whole thing.</p>
    </div>
    <div class="chip-row" role="group" aria-label="Filter prompts by output type">
      <button class="chip" type="button" data-filter="all" aria-pressed="true">All 8</button>
      <button class="chip" type="button" data-filter="svg" aria-pressed="false">SVG layering</button>
      <button class="chip" type="button" data-filter="transparency" aria-pressed="false">Transparency</button>
      <button class="chip" type="button" data-filter="text" aria-pressed="false">Live text</button>
      <button class="chip" type="button" data-filter="photo" aria-pressed="false">Photo edits</button>
    </div>
    <p class="note" id="filter-count" aria-live="polite">8 prompts</p>

    <div class="grid grid-2" style="margin-top:26px">

      <article class="prompt-card" data-tags="svg text">
        <div class="pc-head">
          <div>
            <p class="eyebrow">01 &middot; Featured recipe</p>
            <h3>The layered poster</h3>
          </div>
          {C.tag("svg", "cobalt")}
        </div>
        <div class="pc-body">
          <p>A fashion cover that comes back as three named layers &mdash; background, model, typography &mdash;
          with six live text lines. This is the prompt that produced the poster on our home page.</p>
          <p class="mono" style="font-size:12.5px;color:var(--muted)">task svg_layering &middot; thinking high &middot; 2K</p>
          <div class="prompt-text" id="layered-poster-prompt">{esc(VIBE_PROMPT)}</div>
          <div class="pc-foot">
            <div class="tags">{C.tag("svg")}{C.tag("text")}</div>
            <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap">
              <a class="mono tiny" href="/prompts/svg-layered-poster/">Read the full recipe &rarr;</a>
              <button class="copy" type="button" data-copy="#layered-poster-prompt">Copy</button>
            </div>
          </div>
        </div>
      </article>

      <article class="prompt-card" data-tags="svg text">
        <div class="pc-head">
          <div>
            <p class="eyebrow">02 &middot; Featured recipe</p>
            <h3>Flat file to editable SVG</h3>
          </div>
          {C.tag("svg", "cobalt")}
        </div>
        <div class="pc-body">
          <p>Take a poster or logo you already paid for and get live text plus movable groups back, without
          redrawing it by hand.</p>
          <p class="mono" style="font-size:12.5px;color:var(--muted)">task svg_layering &middot; PNG/JPEG/WebP input &middot; 2K</p>
          <div class="prompt-text" id="image-to-svg-prompt">{esc(I2SVG_PROMPT)}</div>
          <div class="pc-foot">
            <div class="tags">{C.tag("svg")}{C.tag("text")}</div>
            <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap">
              <a class="mono tiny" href="/prompts/image-to-svg/">Read the full recipe &rarr;</a>
              <button class="copy" type="button" data-copy="#image-to-svg-prompt">Copy</button>
            </div>
          </div>
        </div>
      </article>

      <article class="prompt-card" data-tags="transparency">
        <div class="pc-head">
          <div>
            <p class="eyebrow">03 &middot; Featured recipe</p>
            <h3>Transparent sticker pack</h3>
          </div>
          {C.tag("transparency", "banana")}
        </div>
        <div class="pc-body">
          <p>Six die-cut stickers as a real RGBA PNG: native alpha, crisp edges, no white matte to key out
          afterwards.</p>
          <p class="mono" style="font-size:12.5px;color:var(--muted)">background TRANSPARENT &middot; mimeType image/png &middot; thinking high</p>
          <div class="prompt-text" id="sticker-pack-prompt">{esc(STICKERS_PROMPT)}</div>
          <div class="pc-foot">
            <div class="tags">{C.tag("transparency")}</div>
            <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap">
              <a class="mono tiny" href="/prompts/transparent-stickers/">Read the full recipe &rarr;</a>
              <button class="copy" type="button" data-copy="#sticker-pack-prompt">Copy</button>
            </div>
          </div>
        </div>
      </article>

      <article class="prompt-card" data-tags="svg text">
        <div class="pc-head">
          <div>
            <p class="eyebrow">04 &middot; Inline prompt</p>
            <h3>Conference slide, live text</h3>
          </div>
          {C.tag("text", "cobalt")}
        </div>
        <div class="pc-body">
          <p>An event slide where the headline and the date badge stay retypeable after export &mdash; the layout
          survives a copy change.</p>
          <p class="mono" style="font-size:12.5px;color:var(--muted)">task svg_layering &middot; thinking high &middot; 2K</p>
          <div class="prompt-text" id="text-heavy-slide">{esc(TEXT_SLIDE)}</div>
          <div class="pc-foot">
            <div class="tags">{C.tag("svg")}{C.tag("text")}</div>
            <button class="copy" type="button" data-copy="#text-heavy-slide">Copy</button>
          </div>
        </div>
      </article>

      <article class="prompt-card" data-tags="transparency">
        <div class="pc-head">
          <div>
            <p class="eyebrow">05 &middot; Inline prompt</p>
            <h3>Product cutout, real alpha</h3>
          </div>
          {C.tag("transparency", "banana")}
        </div>
        <div class="pc-body">
          <p>A clean cutout for shop pages and merch mockups that sits on any colour without a halo.</p>
          <p class="mono" style="font-size:12.5px;color:var(--muted)">background TRANSPARENT &middot; mimeType image/png</p>
          <div class="prompt-text" id="product-cutout">{esc(PRODUCT_CUTOUT)}</div>
          <div class="pc-foot">
            <div class="tags">{C.tag("transparency")}</div>
            <button class="copy" type="button" data-copy="#product-cutout">Copy</button>
          </div>
        </div>
      </article>

      <article class="prompt-card" data-tags="transparency">
        <div class="pc-head">
          <div>
            <p class="eyebrow">06 &middot; Inline prompt</p>
            <h3>One scene, five plates</h3>
          </div>
          {C.tag("transparency", "banana")}
        </div>
        <div class="pc-body">
          <p>A night-market scene split into one inpainted background plate plus aligned transparent layers, ready
          for parallax, animation or print.</p>
          <p class="mono" style="font-size:12.5px;color:var(--muted)">background AUTO &middot; mimeType image/png &middot; 2K</p>
          <div class="prompt-text" id="layer-split">{esc(LAYER_SPLIT)}</div>
          <div class="pc-foot">
            <div class="tags">{C.tag("transparency")}</div>
            <button class="copy" type="button" data-copy="#layer-split">Copy</button>
          </div>
        </div>
      </article>

      <article class="prompt-card" data-tags="photo">
        <div class="pc-head">
          <div>
            <p class="eyebrow">07 &middot; Inline prompt</p>
            <h3>Golden-hour relight</h3>
          </div>
          {C.tag("photo", "ink")}
        </div>
        <div class="pc-body">
          <p>An existing photograph re-lit for late sun without redrawing the subject or losing the crop.</p>
          <p class="mono" style="font-size:12.5px;color:var(--muted)">image input &middot; thinking medium &middot; 1K</p>
          <div class="prompt-text" id="photo-relight">{esc(PHOTO_RELIGHT)}</div>
          <div class="pc-foot">
            <div class="tags">{C.tag("photo")}</div>
            <button class="copy" type="button" data-copy="#photo-relight">Copy</button>
          </div>
        </div>
      </article>

      <article class="prompt-card" data-tags="photo">
        <div class="pc-head">
          <div>
            <p class="eyebrow">08 &middot; Inline prompt</p>
            <h3>Catalog set from a flat shot</h3>
          </div>
          {C.tag("photo", "ink")}
        </div>
        <div class="pc-body">
          <p>Move a flat product shot into a warm studio set while keeping the product itself as supplied.</p>
          <p class="mono" style="font-size:12.5px;color:var(--muted)">image input &middot; thinking medium &middot; 1K</p>
          <div class="prompt-text" id="catalog-set">{esc(CATALOG_SET)}</div>
          <div class="pc-foot">
            <div class="tags">{C.tag("photo")}</div>
            <button class="copy" type="button" data-copy="#catalog-set">Copy</button>
          </div>
        </div>
      </article>

    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">Parameters</span>
      <h2 class="sec">The six settings behind every prompt</h2>
      <p>The prompt is half the job. These are the parameters that decide whether you get a layer stack, a flat
      picture or a 400 error.</p>
    </div>
    {C.table(
        ["Parameter", "Accepted values", "What it changes"],
        [["<code>task</code>",
          "<code>svg_layering</code>",
          "Switches the call to layered SVG plus a flattened PNG preview. Google&rsquo;s docs list one model for "
          "it: <code>gemini-nano-banana-3</code>."],
         ["<code>thinking_level</code>",
          "<code>minimal</code>, <code>medium</code> (default), <code>high</code>",
          "Planning budget. Layer structure, verbatim copy and decomposition are the prompts that earn "
          "<code>high</code>."],
         ["<code>aspect_ratio</code>",
          "14 preset ratios; SVG also accepts <code>WIDTHxHEIGHT</code> up to 2K",
          "The frame you ask for. Check the returned <code>viewBox</code> &mdash; the request is not a "
          "guarantee."],
         ["<code>image_size</code>",
          "<code>1K</code>, <code>2K</code>, <code>4K</code>, <code>8K</code>",
          "Normal output goes to 4K or 8K. Layered SVG does not: embedded raster layers cap at <code>2K</code>, "
          "and it defaults to 2K."],
         ["<code>background</code>",
          "<code>AUTO</code> (default), <code>TRANSPARENT</code>, <code>OPAQUE</code>",
          "<code>TRANSPARENT</code> is what makes a cutout, and it needs a PNG mime type or the call fails."],
         ["<code>imageOutputOptions.mimeType</code>",
          "<code>image/png</code>, <code>image/jpeg</code>",
          "Pair <code>image/png</code> with <code>TRANSPARENT</code>. JPEG has no alpha channel and returns "
          "400."]],
        num_cols=())}
    <p class="note" style="margin-top:14px">Names are the Gemini Developer API spellings. On Vertex the same flag is
    <code>SVG_LAYERING</code> and the config nests under <code>imageConfig</code>. <a href="/api/">The API guide
    has the full request shape &rarr;</a></p>

    {C.callout(
        "Two checks after every call",
        "<p>First, look for the <code>image/svg+xml</code> part. It arrives first and the <code>image/png</code> "
        "preview second, and the preview is still returned when the SVG part is missing &mdash; so an image in the "
        "response does not mean the editable file worked. Second, read the canvas: the SVG&rsquo;s own "
        "<code>width</code> and <code>height</code> are the truth, not the ratio you requested.</p>",
        "tip")}

    <div class="prose" style="margin-top:24px">
      <p>When you adapt a prompt, keep three things. Quote every line of copy verbatim. Name typefaces that
      actually exist on Google Fonts. Say which elements must stay separate. Google&rsquo;s docs give the same
      three rules for layered SVG output.</p>
    </div>
  </div>
</section>

<section class="block tight">
  <div class="wrap">
    <p class="note">Fact-checked against Google's documentation, {SEP}.</p>
    {C.band(
        "Start with the prompt that has a known result.",
        "The layered poster recipe ships with the exact parameters, the three layers that came back and the file "
        "itself &mdash; live text, named groups, downloadable.",
        "Open the poster recipe",
        "/prompts/svg-layered-poster/")}
  </div>
</section>
"""

# ---------------------------------------------------------------- layered poster recipe
POSTER_BODY = f"""
{C.breadcrumb([("Prompts", "/prompts/"), ("Layered poster", None)])}
{C.page_hero(
    "Recipe 01 · SVG layering",
    "The Nano Banana 3 SVG prompt, <em>verbatim</em>.",
    "This is the prompt that produced the 800&times;1060 layered SVG on our home page. It asks for the three things "
    "you only get if you ask: named groups, a live headline, and text separated from the artwork.",
    ("Nano Banana 3", "svg_layering", "3 named layers", "6 live text lines"),
)}

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">The prompt</span>
      <h2 class="sec">One prompt, one result</h2>
      <p>Copy it and change the nouns. What makes it work is the order: subject and colour, the output format, every
      line of copy in quotes, the typeface, and the separation sentence at the end.</p>
    </div>
    <div class="split">
      <div>
        {C.code("VIBE — layered fashion cover", VIBE_PROMPT, "prompt")}
        <p class="note">Our sample came back as an 800&times;1060 canvas even though <code>aspect_ratio</code> was
        <code>9:16</code>. Keep the prompt as it is and fix the frame on the next call, or build to the canvas you
        get.</p>
      </div>
      <div>
        <div class="aside">
          <h4>Run it with</h4>
          <p><code>gemini-nano-banana-3</code> on <code>locations/global</code>, <code>task: svg_layering</code>,
          <code>thinking_level: high</code>, <code>aspect_ratio: 9:16</code>, <code>image_size: 2K</code>.</p>
          <p>Single turn only. Set the HTTP client timeout to at least 300 seconds &mdash; a call can take minutes
          and a short timeout cancels it mid-generation.</p>
          <p style="margin-top:16px"><a class="btn small" href="/svg-layering/">Open the studio</a></p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">Parameters</span>
      <h2 class="sec">The four settings we used</h2>
      <p>One flag does the structural work. The rest are size, budget and framing.</p>
    </div>
    {C.table(
        ["Parameter", "What we set", "What it changes"],
        [["<code>task</code>", "<code>svg_layering</code>",
          "Returns an SVG part plus a flattened PNG preview, instead of one picture."],
         ["<code>thinking_level</code>", "<code>high</code>",
          "More room to plan group structure and type placement. <code>medium</code> is the default."],
         ["<code>aspect_ratio</code>", "<code>9:16</code>",
          "The frame we asked for. The sample ignored it &mdash; see what came back below."],
         ["<code>image_size</code>", "<code>2K</code>",
          "The default for this task, and the ceiling for embedded raster layers."]],
        num_cols=())}
    <p class="note" style="margin-top:14px">Two spellings, one task: Vertex calls it <code>SVG_LAYERING</code>,
    the Gemini Developer API calls it <code>svg_layering</code>. Google&rsquo;s docs list exactly one model that
    supports it. The task runs on <code>locations/global</code> and is single-turn only.</p>
    <p class="note" style="margin-top:10px">Layered SVG has no separate price tier. Each embedded raster layer bills
    as an output image at its resolution tier, the flattened PNG preview is free (<b>0 image tokens</b>), and a
    pure-vector SVG uses no image tokens at all. <a href="/pricing/">Estimate a run in the pricing calculator
    &rarr;</a></p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">The response</span>
      <h2 class="sec">Three layers and six editable lines</h2>
      <p>The SVG part is the file you keep. Here is what is inside the one we did.</p>
    </div>
    <div class="split">
      <div>
        {C.table(
            ["Layer", "What it holds", "What you can do with it"],
            [["<code>layer-background</code>",
              "The studio backdrop: wall vignette and floor ambience.",
              "Move or replace the plate. The typography does not follow it."],
             ["<code>layer-model</code>",
              "Portrait, coat, face and hair, in nested named groups.",
              "Move, scale or recolor the coat on its own."],
             ["<code>layer-typography</code>",
              "The headline and both subtitle blocks.",
              "Retype, translate, change font, colour or position."]],
            num_cols=())}
        <div class="prose" style="margin-top:22px">
          <p>Six lines came back as live text:</p>
          <ul>
            <li><b>VIBE</b> &mdash; the headline</li>
            <li>WARMTH MEETS WILD:</li>
            <li>Winter&rsquo;s New Palette</li>
            <li>BOLD &amp; BEAUTIFUL:</li>
            <li>The Return of</li>
            <li>Statement Patterns</li>
          </ul>
          <p>The model split each subtitle across two or three lines, which is why the count is six and not three
          strings. Every line is a <code>&lt;text&gt;</code> or <code>&lt;tspan&gt;</code> you can select and
          edit.</p>
          <p>The canvas is <b>800&times;1060</b> &mdash; a 3:4 frame, even though we sent
          <code>aspect_ratio: 9:16</code>. That is the honest result: the ratio is a request, and the file&rsquo;s
          own <code>viewBox</code> is what your layout has to live inside. Read <code>width</code>,
          <code>height</code> and <code>viewBox</code> before you place the file anywhere.</p>
        </div>
      </div>
      <div>
        <div class="poster-shell" style="max-width:340px">
          {C.poster_inline()}
        </div>
        <p class="note" style="margin-top:16px">The actual SVG from that call, running in this page.
        <a href="/assets/svg/vibe-poster.svg" download>Download it</a> or
        <a href="/svg-layering/">edit it in the studio</a>.</p>
      </div>
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">Why it works</span>
      <h2 class="sec">One sentence keeps the text alive</h2>
      <p>The prompt ends with: &ldquo;Keep the text layers completely separated from the background and model layers
      so the copy can be edited without altering the layout.&rdquo; That sentence is the difference between a file
      and a screenshot. Drop it and the model paints the headline into the artwork, where changing one word means
      generating a new picture.</p>
    </div>
    <div class="prose">
      <p>Google&rsquo;s docs describe the same property from the other direction:</p>
      <blockquote>Because text elements remain live inside the SVG, you can edit or translate copy, change fonts or
      colors, and reposition layers in a browser or design editor without another model call.</blockquote>
      <p style="font-size:12.5px;color:var(--muted)">Google&rsquo;s docs, <a href="{DOCS_SVG}">Editable layered SVG</a>.</p>
      <p>Two more rules from the same page: quote every heading and subheading verbatim, and name typefaces that
      exist on Google Fonts so the text renders the same on your machine and in the file.</p>
    </div>
    {C.callout(
        "Never ship the preview as the deliverable",
        "<p>A layered SVG call returns two parts: <code>image/svg+xml</code> first and <code>image/png</code> "
        "second. The PNG is a flattened preview, and Google&rsquo;s docs bill it at zero image tokens &mdash; it is "
        "a thumbnail, not the deliverable. If it ends up on the post, you are back to a picture and the layers you "
        "paid for are sitting unused in the response.</p>"
        "<p>Check for the SVG part before you do anything else with the result. If it is missing, the call failed "
        "even though you got an image back.</p>",
        "warn")}
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">Make it yours</span>
      <h2 class="sec">Five swaps that change the whole cover</h2>
      <p>Keep the structure of the prompt and change one line at a time. Keep the separation sentence no matter
      what.</p>
    </div>
    <div class="grid grid-3" style="gap:16px">
      <div class="card static">
        <span class="num">V1</span>
        <h3>Change the title</h3>
        <p>Swap <b>VIBE</b> for one word from your own brief and quote it. Short words keep the headline large;
        a long phrase forces the type block smaller or onto two lines.</p>
      </div>
      <div class="card static">
        <span class="num">V2</span>
        <h3>Didone or grotesque</h3>
        <p>A Didone serif is the fashion-cover default. Replace it with a grotesque such as Inter or Archivo and
        the same layout reads as tech rather than couture &mdash; both exist on Google Fonts.</p>
      </div>
      <div class="card static">
        <span class="num">V3</span>
        <h3>Cobalt or oxblood</h3>
        <p>The prompt names <code>#1626C7</code>. Swap it for an oxblood, a bone or a black and the coat stops being
        the loudest thing on the page. Keep the hex in the prompt so the colour does not drift.</p>
      </div>
      <div class="card static">
        <span class="num">V4</span>
        <h3>3:4 or 9:16</h3>
        <p>Our sample came back 3:4 even with 9:16 set. If the frame really matters, ask twice &mdash; in
        <code>aspect_ratio</code> and in the prompt &mdash; and check the returned <code>viewBox</code>.</p>
      </div>
      <div class="card static">
        <span class="num">V5</span>
        <h3>Light or dark backdrop</h3>
        <p>Change &ldquo;bright studio backdrop&rdquo; to a near-black seamless one and the same cobalt coat becomes
        the light source. Name the background as its own layer and it stays swappable.</p>
      </div>
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">Questions</span>
      <h2 class="sec">The honest answers</h2>
    </div>
    <div class="wrap-narrow" style="padding:0">{POSTER_FAQ_HTML}</div>
  </div>
</section>

<section class="block tight">
  <div class="wrap">
    <p class="note">Fact-checked against Google's documentation, {SEP}.</p>
    {C.band(
        "Open the same poster in the studio.",
        "Load the SVG, click the word VIBE, retype it, drag the model, export. The copy stays live because the "
        "file kept it that way.",
        "Open the layered poster",
        "/svg-layering/")}
    <p class="note" style="margin-top:14px">Want a starting file instead of a prompt?
    <a href="/templates/">Take the free layered poster template</a>, layers intact, and edit it before you spend a
    call.</p>
  </div>
</section>
"""

# ---------------------------------------------------------------- image to svg
I2SVG_BODY = f"""
{C.breadcrumb([("Prompts", "/prompts/"), ("Image to SVG", None)])}
{C.page_hero(
    "Recipe 02 · Image to SVG",
    "Image to SVG: turn a flat file into <em>editable</em> layers.",
    "Nano Banana 3 can take a poster or logo you already have and hand back a layered SVG &mdash; live text, named "
    "groups, movable artwork. It is a conversion with real limits, and the limits are the useful part.",
    ("PNG / JPEG / WebP", "svg_layering", "Single turn", "2K layer cap"),
)}

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">The prompt</span>
      <h2 class="sec">The conversion prompt</h2>
      <p>The prompt names the three things you want back: an inpainted background, movable foreground objects and
      live text. It also asks for every line of copy verbatim, because the conversion only keeps what you ask it to
      keep.</p>
    </div>
    <div class="split">
      <div>
        {C.code("I2SVG — convert a flat poster", I2SVG_PROMPT, "prompt")}
        <p class="note">Attach the source image in the same turn. The task is single-turn only, so there is no
        follow-up call to correct a missing layer &mdash; put everything you want in this one prompt.</p>
      </div>
      <div>
        <div class="aside">
          <h4>Accepted input</h4>
          <p><code>image/png</code>, <code>image/jpeg</code>, <code>image/webp</code>.</p>
          <p>A GIF does not fail loudly. The service omits the SVG part and returns the composite PNG preview, so
          the call looks successful. Export the frame you want as PNG first.</p>
          <p>The input can be a poster, a logo, a slide or a flat design export &mdash; anything you can save as one
          of those three formats.</p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">Parameters</span>
      <h2 class="sec">One task flag, three input formats</h2>
      <p>The task is the same layered-SVG flag as the poster recipe. What changes is that the content part carries
      an image as well as a prompt.</p>
    </div>
    {C.table(
        ["Parameter", "What we set", "What it does"],
        [["<code>task</code>", "<code>svg_layering</code>",
          "Tells the model the output is a layered SVG, not one picture."],
         ["image input", "PNG, JPEG or WebP",
          "The flat source: a poster, a logo, a slide export."],
         ["<code>thinking_level</code>", "<code>high</code>",
          "More planning budget for separating text from artwork."],
         ["<code>image_size</code>", "<code>2K</code>",
          "The default for the task, and the ceiling for embedded raster layers."]],
        num_cols=())}
    <p class="note" style="margin-top:14px">Google&rsquo;s docs list exactly one model for the task:
    <code>gemini-nano-banana-3</code> on <code>locations/global</code>. It is single-turn only, and generation
    takes minutes &mdash; set the HTTP client timeout to at least 300 seconds. A short timeout cancels a request
    that was still working.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">Before and after</span>
      <h2 class="sec">What actually changes in the file</h2>
      <p>A conversion is not a tracing pass. It re-describes the image as layers, and some of those layers are text
      while others are still pictures.</p>
    </div>
    <div class="split">
      <div class="prose">
        <p><b>Editable after conversion:</b></p>
        <ul>
          <li><b>Live text.</b> Every line the model kept as <code>&lt;text&gt;</code> can be retyped, translated,
          restyled or recolored without touching the artwork.</li>
          <li><b>Named groups.</b> <code>&lt;g&gt;</code> elements you can move, hide, reorder or scale in a browser
          or in Figma.</li>
          <li><b>Vector shapes.</b> Fills and strokes you can change with one attribute.</li>
          <li><b>No second model call.</b> Google&rsquo;s docs describe editing the returned SVG in a browser or
          design editor without another model call.</li>
        </ul>
        <p><b>Not editable, or editable only as a picture:</b></p>
        <ul>
          <li><b>Embedded raster layers.</b> Artwork the model keeps as an embedded image is still a picture inside
          the SVG. You can move or replace that layer, but you cannot recolor its pixels.</li>
          <li><b>The 2K ceiling.</b> Embedded raster layers cap at 2K; asking for 4K or 8K upsamples the flattened
          preview only, not the layers inside the file.</li>
          <li><b>Detail it merged.</b> If two elements come back in one group, ungroup and redraw them by hand. The
          prompt cannot un-merge what the file already committed.</li>
          <li><b>Copy it could not isolate.</b> Any line that ends up inside the artwork&rsquo;s raster layer has to
          be retyped over the top.</li>
        </ul>
      </div>
      <div class="grid" style="gap:14px">
        <div class="card static">
          <span class="num">before &mdash; flat file</span>
          <div class="mono tiny" style="line-height:2;color:var(--muted)">
            poster.jpg<br>
            1 layer<br>
            headline baked into pixels<br>
            change one word &rarr; redraw
          </div>
        </div>
        <div class="card static" style="border-color:var(--ink)">
          <span class="num">after &mdash; layered SVG</span>
          <div class="mono tiny" style="line-height:2;color:var(--ink-2)">
            poster.svg<br>
            named groups &middot; live text<br>
            background, objects, copy<br>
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
      <span class="eyebrow">Traps</span>
      <h2 class="sec">Four ways the call goes wrong quietly</h2>
      <p>None of these throw a clear error. They return something that looks like a result, which is worse.</p>
    </div>
    <div class="grid grid-2">
      {C.callout(
          "GIF in, no SVG out",
          "<p>Input is limited to PNG, JPEG and WebP. Feed it a GIF and the service omits the SVG part; you get the "
          "composite PNG preview and no layers. Convert a static frame to PNG first.</p>",
          "warn")}
      {C.callout(
          "Not compatible with masks or upscaling",
          "<p>Layered SVG does not combine with binary masks (<code>BASE_IMAGE</code>/<code>MASK</code>), "
          "<code>task: UPSCALE</code>, Grounding with Google Search, Google Image Search or code execution. Split "
          "the work into separate calls.</p>",
          "warn")}
      {C.callout(
          "One turn, several minutes",
          "<p>The task is single-turn only. Set an HTTP client timeout of at least 300 seconds; a short timeout "
          "cancels a request that was still working, and you have no partial file to show for it.</p>",
          "warn")}
      {C.callout(
          "Check the parts, then do not as_image() it",
          "<p>Parts arrive in strict order: <code>image/svg+xml</code> first, <code>image/png</code> second. If the "
          "SVG part is missing you still get a preview, so check the mime type. In Python, do not call "
          "<code>part.as_image()</code> on the SVG bytes &mdash; Pillow raises <code>UnidentifiedImageError</code>. "
          "Read <code>inline_data</code> or <code>file_data</code> directly.</p>",
          "tip")}
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">Questions</span>
      <h2 class="sec">The honest answers</h2>
    </div>
    <div class="wrap-narrow" style="padding:0">{I2SVG_FAQ_HTML}</div>
  </div>
</section>

<section class="block tight">
  <div class="wrap">
    <p class="note">Fact-checked against Google's documentation, {SEP}.</p>
    {C.band(
        "Drop the converted file into the studio.",
        "Load the SVG, find the headline group, retype it, export. If the text came back live, that is a two-minute "
        "edit instead of a new generation.",
        "Open the studio",
        "/svg-layering/")}
    <p class="note" style="margin-top:14px">Sending this from code? <a href="/api/">The API guide</a> has the
    Vertex and Interactions request shapes, including the image part.</p>
  </div>
</section>
"""

# ---------------------------------------------------------------- transparent stickers
STICKERS_BODY = f"""
{C.breadcrumb([("Prompts", "/prompts/"), ("Transparent stickers", None)])}
{C.page_hero(
    "Recipe 03 · Transparency",
    "Transparent background stickers, <em>native alpha</em>.",
    "Nano Banana 3 writes real 4-channel RGBA PNGs: alpha in the file, not a white matte you key out later. Ask "
    "for an isolated subject, set <code>background: TRANSPARENT</code>, keep the mime type on "
    "<code>image/png</code>, and the prompt does the edge work.",
    ("RGBA PNG", "background: TRANSPARENT", "6 stickers", "Checked 9 December 2026"),
)}

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">The prompt</span>
      <h2 class="sec">Six objects, one sticker sheet</h2>
      <p>The prompt above the parameter list does one job: it describes six objects as isolated subjects and never
      mentions the empty space around them.</p>
    </div>
    <div class="split">
      <div>
        {C.code("STICKERS — six die-cut cutouts", STICKERS_PROMPT, "prompt")}
        <p class="note">Google&rsquo;s docs list exactly one model for transparent output:
        <code>gemini-nano-banana-3</code>. Native alpha is a launch feature, not a post-processing step, so the edge
        quality is decided at generation time.</p>
      </div>
      <div>
        <div class="aside">
          <h4>Exact settings</h4>
          <p><code>background: TRANSPARENT</code> and <code>imageOutputOptions.mimeType: image/png</code>. Those two
          go together; one without the other either fails or loses the alpha.</p>
          <p>We used <code>thinking_level: high</code> and <code>image_size: 2K</code>. A 2K PNG handles a sticker
          sheet cleanly without the file-size pain of 8K.</p>
          <p><a class="btn small" href="/what-is-nano-banana-3/">What else changed &rarr;</a></p>
        </div>
      </div>
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">Parameters</span>
      <h2 class="sec">The settings that matter</h2>
      <p>Transparency has a small parameter surface and one hard failure mode.</p>
    </div>
    {C.table(
        ["Parameter", "What we set", "Why"],
        [["<code>background</code>", "<code>TRANSPARENT</code>",
          "Removes the backdrop and returns a 4-channel RGBA PNG."],
         ["<code>imageOutputOptions.mimeType</code>", "<code>image/png</code>",
          "Required. Transparency with JPEG is rejected with 400 INVALID_ARGUMENT."],
         ["<code>thinking_level</code>", "<code>high</code>",
          "More planning budget for edges and per-subject grouping."],
         ["<code>image_size</code>", "<code>2K</code>",
          "Enough for sticker work without an 80&ndash;155 MB file."],
         ["model", "<code>gemini-nano-banana-3</code>",
          "The only model Google&rsquo;s docs list for transparent images."]],
        num_cols=())}
    {C.callout(
        "TRANSPARENT plus JPEG is a 400",
        "<p>Transparency needs an alpha channel, and JPEG has none. Setting <code>background: TRANSPARENT</code> with "
        "<code>imageOutputOptions.mimeType: image/jpeg</code> returns HTTP <b>400 INVALID_ARGUMENT</b> before any "
        "generation happens. Pair <code>TRANSPARENT</code> with <code>image/png</code> and the output is always "
        "4-channel RGBA.</p>",
        "warn")}
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">Prompt rules</span>
      <h2 class="sec">Three rules for clean edges</h2>
      <p>These are the difference between a cutout that composites and one that keeps a ghost of the set.</p>
    </div>
    <div class="grid grid-3" style="gap:16px">
      <div class="card static">
        <span class="num">R1</span>
        <h3>Speak in cutouts</h3>
        <p>Use isolated-subject phrasing: &ldquo;isolated subject&rdquo;, &ldquo;studio product cutout&rdquo;.
        Describe the object, not the empty space around it.</p>
      </div>
      <div class="card static">
        <span class="num">R2</span>
        <h3>Never name the matte</h3>
        <p>Do not write &ldquo;checkerboard&rdquo;, &ldquo;white background&rdquo; or &ldquo;solid
        background&rdquo;. Google&rsquo;s docs warn against it even when negated &mdash; the model reads the noun,
        not the &ldquo;no&rdquo;.</p>
      </div>
      <div class="card static">
        <span class="num">R3</span>
        <h3>Order for decomposition</h3>
        <p>If you also want plates, list the subjects bottom-to-top so the model stacks them in z-order. For a
        single sticker that rule does not apply.</p>
      </div>
    </div>
    <p class="note" style="margin-top:16px">The alpha prompting rules come from Google&rsquo;s docs,
    <a href="{DOCS_TRANSPARENT}">Transparent images</a>.</p>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">Use it for</span>
      <h2 class="sec">What a sticker pack is good for</h2>
      <p>The point of native alpha is that the cutout is the file &mdash; no third tool between the model and the
      place the sticker goes.</p>
    </div>
    <div class="prose">
      <ul>
        <li><b>Messaging and community packs.</b> One prompt yields six pieces in the same style and edge treatment,
        sized and spaced consistently.</li>
        <li><b>Die-cut merch.</b> The alpha edge is the cut line. No background removal before the printer sees
        it.</li>
        <li><b>Brand stickers and slide icons.</b> Drop them on any colour and they sit correctly, including dark
        slides.</li>
        <li><b>Web and email graphics.</b> Transparent PNGs composite over any page background without a square
        edge.</li>
        <li><b>UI illustrations.</b> Small objects that need to sit on a card without a box around them.</li>
      </ul>
    </div>
    <div style="margin-top:26px">
      {C.callout(
          "Transparency and layer split are different features",
          "<p>Transparency returns one RGBA image with the background removed. Layer decomposition is prompt-driven "
          "&mdash; there is no <code>task</code> parameter &mdash; and returns one opaque inpainted background plate "
          "plus three to six aligned transparent RGBA plates. Leave <code>background</code> at <code>AUTO</code> "
          "for the split: <code>TRANSPARENT</code> would strip the background plate you want to keep.</p>",
          "tip")}
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">Limits</span>
      <h2 class="sec">Three limits to plan around</h2>
    </div>
    {C.table(
        ["Limit", "What it means"],
        [["Safety blocks",
          "Transparent outputs have higher <code>IMAGE_SAFETY</code> and <code>IMAGE_RECITATION</code> block "
          "rates. Expect more retries on people and on branded products."],
         ["Colour spill",
          "Translucent materials &mdash; glass, smoke, steam, water &mdash; can pick up colour from the cut edge."],
         ["File size",
          "An 8K RGBA PNG can be 80&ndash;155 MB. If the sticker is going on the web, 2K is plenty."]],
        num_cols=())}
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">Questions</span>
      <h2 class="sec">The honest answers</h2>
    </div>
    <div class="wrap-narrow" style="padding:0">{STICKERS_FAQ_HTML}</div>
  </div>
</section>

<section class="block tight">
  <div class="wrap">
    <p class="note">Fact-checked against Google's documentation, {SEP}.</p>
    {C.band(
        "One prompt down. Seven to try.",
        "The library has layered SVG recipes, a flat-file conversion and five inline prompts, each with the "
        "parameters that make it work.",
        "Back to the prompt library",
        "/prompts/")}
  </div>
</section>
"""

# ---------------------------------------------------------------- pages
PAGES = [
    {
        "path": "/prompts/",
        "title": "Nano Banana 3 prompts: 8 that keep text and layers",
        "desc": "Eight copy-ready Nano Banana 3 prompts for layered SVG, native alpha transparency, live text and "
                "photo edits, each with the exact parameters we used.",
        "body": HUB_BODY,
        "active": "/prompts/",
        "priority": "0.9",
        "schema": C.article_schema(
            "Nano Banana 3 prompt library",
            "Eight working Nano Banana 3 prompts for layered SVG, transparency, live text and photo edits.",
            "/prompts/"),
    },
    {
        "path": "/prompts/svg-layered-poster/",
        "title": "Nano Banana 3 SVG prompt: the layered poster recipe",
        "desc": "The exact Nano Banana 3 SVG prompt behind our layered poster: the four parameters, the three named "
                "layers that came back, and five ways to change the cover.",
        "body": POSTER_BODY,
        "active": "/prompts/",
        "priority": "0.8",
        "schema": [
            C.article_schema(
                "Nano Banana 3 SVG prompt: the layered poster recipe",
                "The exact prompt, parameters and returned layers for a layered SVG fashion poster.",
                "/prompts/svg-layered-poster/"),
            C.breadcrumb_schema([("Home", "/"), ("Prompts", "/prompts/"),
                                 ("Layered poster", "/prompts/svg-layered-poster/")]),
            POSTER_FAQ_SCHEMA,
        ],
    },
    {
        "path": "/prompts/image-to-svg/",
        "title": "Nano Banana 3 image to SVG: the conversion recipe",
        "desc": "Turn a flat PNG, JPEG or WebP poster or logo into an editable layered SVG with Nano Banana 3: "
                "prompt, parameters, accepted formats and the traps that fail quietly.",
        "body": I2SVG_BODY,
        "active": "/prompts/",
        "priority": "0.8",
        "schema": [
            C.article_schema(
                "Nano Banana 3 image to SVG",
                "Convert a flat poster or logo into an editable layered SVG with Nano Banana 3.",
                "/prompts/image-to-svg/"),
            C.breadcrumb_schema([("Home", "/"), ("Prompts", "/prompts/"),
                                 ("Image to SVG", "/prompts/image-to-svg/")]),
            I2SVG_FAQ_SCHEMA,
        ],
    },
    {
        "path": "/prompts/transparent-stickers/",
        "title": "Nano Banana 3 transparent background: sticker prompt",
        "desc": "A working Nano Banana 3 transparent background prompt: six alpha cutouts, the PNG-only settings, "
                "the JPEG 400 trap and the phrasing that keeps cutout edges clean.",
        "body": STICKERS_BODY,
        "active": "/prompts/",
        "priority": "0.8",
        "schema": [
            C.article_schema(
                "Nano Banana 3 transparent background sticker prompt",
                "How to get native alpha transparency and a clean sticker pack from Nano Banana 3.",
                "/prompts/transparent-stickers/"),
            C.breadcrumb_schema([("Home", "/"), ("Prompts", "/prompts/"),
                                 ("Transparent stickers", "/prompts/transparent-stickers/")]),
            STICKERS_FAQ_SCHEMA,
        ],
    },
]
