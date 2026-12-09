# -*- coding: utf-8 -*-
"""Explainer pages: what-is, vs Nano Banana Pro, API guide."""
import components as C


def sec(inner, ident=""):
    """Wrap article content in a block + prose container."""
    id_attr = f' id="{ident}"' if ident else ""
    return f"""<section class="block"{id_attr}>
  <div class="wrap">
    <div class="prose">
{inner}
    </div>
  </div>
</section>"""


# =====================================================================
# 1. /what-is-nano-banana-3/
# =====================================================================

FAQ_WHATIS = [
    ("What is Nano Banana 3?",
     "<p>Nano Banana 3 is Google DeepMind&rsquo;s image generation and conversational editing model, "
     "released on 8 December 2026. Its model id is <code>gemini-nano-banana-3</code>. It accepts text, "
     "image and video input, outputs images from 1K to 8K, and is the only model Google&rsquo;s capability "
     "docs list for editable layered SVG.</p>"),
    ("Is Nano Banana 3 free?",
     "<p>The API is not. Google&rsquo;s pricing page lists Nano Banana 3 as not available on the free tier. "
     "You can still try it in the Gemini app and in the Google AI Studio interface, but API calls need a "
     "paid key. For a free API tier, the same pricing table lists Nano Banana 2 and Nano Banana 2 Lite as "
     "free-tier options.</p>"),
    ("Does it really return editable SVG?",
     "<p>Yes, when you ask for it with <code>imageConfig.task: &quot;SVG_LAYERING&quot;</code>. The response "
     "is a self-contained SVG with live <code>&lt;text&gt;</code> and named <code>&lt;g&gt;</code> groups, "
     "plus a flattened PNG preview. Google&rsquo;s docs say you can edit or translate copy, change fonts "
     "and colours, and reposition layers in a browser or design editor without another model call.</p>"),
    ("What resolution can a layered SVG be?",
     "<p>It defaults to <b>2K</b> when <code>imageSize</code> is omitted, and it supports 1K, 2K, or a "
     "custom <code>WIDTHxHEIGHT</code> up to 2K across the 14 preset aspect ratios. Embedded raster layers "
     "cap at 2K. A request for 4K or 8K only upsamples the flattened composite PNG preview, not the "
     "embedded layers.</p>"),
    ("How is a layered SVG billed?",
     "<p>There is no separate pricing tier for <code>svg_layering</code>. Each embedded raster image layer "
     "bills as an output image at its resolution tier; the flattened composite preview is free at 0 image "
     "tokens; pure-vector SVGs and unchanged input images also incur 0 image tokens. SVG markup and text "
     "bill as output text and thinking tokens.</p>"),
    ("Can I get transparent PNGs from it?",
     "<p>Yes. Set <code>imageConfig.background</code> to <code>TRANSPARENT</code> and ask for "
     "<code>image/png</code>, and the output is a four-channel RGBA PNG. Asking for <code>image/jpeg</code> "
     "with <code>TRANSPARENT</code> fails with HTTP 400 <code>INVALID_ARGUMENT</code> because JPEG has no "
     "alpha channel. Raster layer decomposition is prompt-driven and typically returns one opaque background "
     "plate plus three to six aligned transparent plates; leave <code>background</code> on "
     "<code>AUTO</code> for that.</p>"),
    ("What is SVG layering incompatible with?",
     "<p>Google&rsquo;s docs list binary masks (<code>BASE_IMAGE</code>/<code>MASK</code>), "
     "<code>task: &quot;UPSCALE&quot;</code>, Grounding with Google Search, Google Image Search and code "
     "execution as incompatible with it. The task is single-turn only and can take minutes, so set an HTTP "
     "client timeout of at least 300 seconds.</p>"),
    ("Is getnanobanana3.com affiliated with Google?",
     "<p>No. This is an independent field guide to Nano Banana 3. Nothing here is published by Google, "
     "DeepMind or the Gemini team, and every technical claim links back to a Google source on "
     "<a href=\"/what-is-nano-banana-3/#sources\">the sources list</a>.</p>"),
]

faq_whatis_html, faq_whatis_schema = C.faq(FAQ_WHATIS)

S_INTRO = sec(f"""
<p>Google DeepMind&rsquo;s model card for Nano Banana 3 describes it as its &ldquo;best and most precise image
model yet&rdquo;, with the tagline &ldquo;Bring an idea to life, then edit and transform any piece of it.&rdquo;
The interesting part for anyone who has to ship the output is the file that comes back, not the pitch.</p>
<p>An image model normally returns a rectangle of pixels. Nano Banana 3 can return structure: an SVG whose
text is still <code>&lt;text&gt;</code> and whose artwork sits in named <code>&lt;g&gt;</code> groups, with a
flattened PNG preview next to it. Retype the headline, change the font, recolor the coat or move the product,
then export &mdash; all without another model call. We keep a browser studio for exactly that file:
<a href="/svg-layering/">the layered SVG studio</a>.</p>
<p>It is also a paid model. There is no free API tier, and the SVG task is single-turn, so the useful skill is
planning the request rather than the conversation.</p>
{C.tags(["Stable", "Launched 8 December 2026", "gemini-nano-banana-3", "1K-8K output", "No free API tier"])}
""")

S_SPECS = sec(f"""
<h2>Specs at a glance</h2>
<p>The values below are the ones Google&rsquo;s model reference, capability pages and pricing page state for
<code>gemini-nano-banana-3</code>. They are the numbers to quote when someone asks what the model is.</p>
{C.table(
    ["Spec", "Value"],
    [["Model id", "<code>gemini-nano-banana-3</code>"],
     ["Maker", "Google DeepMind"],
     ["Status", "Stable"],
     ["Released", "8 December 2026"],
     ["Inputs", "Text, image, video"],
     ["Input token limit", "131,072"],
     ["Thinking levels", "<code>minimal</code>, <code>medium</code> (default), <code>high</code>"],
     ["Output resolutions", "1K (default for plain image generation), 2K, 4K, 8K"],
     ["Layered SVG default", "2K when <code>imageSize</code> is omitted"],
     ["Layered SVG raster cap", "2K per embedded raster layer"],
     ["SVG layering region", "<code>locations/global</code>"],
     ["Free API tier", "<b>Not available</b> (paid tier only)"],
     ["Output formats", "PNG, JPEG, and SVG for layered output"],
     ],
)}
<p class="note">Model id and release date: model card. Inputs, token limit and thinking levels: model
reference. Free-tier status: pricing page. Layered SVG defaults and caps: capability doc.</p>
""", "specs")

S_LAUNCHED = sec(f"""
<h2>What launched with it</h2>
<p>The launch added five things, and only one of them is a new task flag. Transparency, raster layer
decomposition and segmentation are driven by the prompt and a few config values; layered SVG needs
<code>task: SVG_LAYERING</code>; upscaling is its own task.</p>

<h3 id="transparency">Native alpha transparency</h3>
<p>Alpha is built into the model rather than added by a background-removal step. Set
<code>imageConfig.background</code> to <code>TRANSPARENT</code> and ask for
<code>imageOutputOptions.mimeType: &quot;image/png&quot;</code>, and the output is a four-channel RGBA PNG.
Ask for <code>image/jpeg</code> instead and the request fails with HTTP <b>400 INVALID_ARGUMENT</b>, because
JPEG has no alpha channel.</p>
<p>The docs pair that with prompting rules: describe an isolated subject or a studio product cutout, and never
write &ldquo;checkerboard&rdquo;, &ldquo;white background&rdquo; or &ldquo;solid background&rdquo; &mdash; not
even as a negation. Transparent output also sees higher <code>IMAGE_SAFETY</code> and
<code>IMAGE_RECITATION</code> block rates, and translucent materials such as glass, smoke, steam and water can
pick up colour spill. The <a href="/prompts/transparent-stickers/">sticker prompt</a> is a working example of
the phrasing.</p>

<h3>Raster layer decomposition, typically 1 + 3&ndash;6</h3>
<p>Layer decomposition returns one opaque, inpainted background plate plus three to six aligned transparent
RGBA plates of the subjects. It is prompt-driven: there is no <code>task</code> parameter for it.</p>
<p>Google&rsquo;s recipe is specific. Leave <code>background</code> unset or on <code>AUTO</code> (setting
<code>TRANSPARENT</code> would strip the background plate), set <code>imageOutputOptions.mimeType</code> to
<code>image/png</code>, and use <code>thinkingLevel: HIGH</code> with <code>imageSize: 2K</code>. List the
subjects bottom-to-top in the prompt. The docs describe the typical 1 + 3&ndash;6 split; they do not promise
an exact layer count, so build for a range rather than a fixed number.</p>
<p>One practical consequence: 8K RGBA PNGs can be 80&ndash;155 MB, which is worth checking before a large
transparent plate goes behind a web page.</p>

<h3>Object segmentation</h3>
<p>Segmentation is what makes the plates useful. Name the object you want isolated, and the model can return
it as its own transparent layer instead of a region of one flat image. Combined with the background plate,
that is the raw material for parallax, print separations or a product cutout you can reposition.</p>

<h3 id="layers">Editable layered SVG with live text</h3>
<p>Set <code>imageConfig.task</code> to <code>SVG_LAYERING</code> and the model returns a self-contained SVG
whose copy stays as live <code>&lt;text&gt;</code> and whose artwork is grouped into named
<code>&lt;g&gt;</code> elements. Google&rsquo;s docs say you can then edit or translate copy, change fonts or
colours, and reposition layers in a browser or design editor without another model call. Of the models in the
capability docs, only <code>gemini-nano-banana-3</code> is listed for this task.</p>
<p>The response format is strict: parts arrive as <code>[image/svg+xml, image/png]</code>, SVG first and
flattened preview second. If the SVG part is omitted you still get the PNG, so test the part MIME type rather
than assuming the first part is the editable file. Input for image-to-SVG can be PNG, JPEG or WebP; a GIF or
another raster format causes the service to omit the SVG part. The
<a href="/prompts/image-to-svg/">image-to-SVG prompt</a> covers the input side.</p>
<p>Prompting matters more here than for plain image generation. Ask explicitly for an inpainted background,
movable foreground object layers and live editable text; quote every heading and subheading verbatim; and
name typefaces that exist on Google Fonts so the text renders consistently elsewhere. The
<a href="/prompts/svg-layered-poster/">layered poster prompt</a> is a full worked example.</p>
<div class="aside">
<h4>Accessibility side effect</h4>
<p>Because the words stay text instead of outlines, they can be selected, searched and translated, and the
file stays smaller than a raster image of the same poster. Google&rsquo;s docs promise editability, not an
accessibility guarantee, so test the exported file in the formats your audience actually opens.</p>
</div>
<p>The task is single-turn and generation can take minutes, so Google&rsquo;s docs tell you to set an HTTP
client timeout of at least 300 seconds. The <a href="/api/">API guide</a> walks through the request body and
the parsing trap.</p>

<h3>Upscaling to 2K, 4K and 8K</h3>
<p>Plain image generation supports 1K, 2K, 4K and 8K output, and upscaling is its own task. For layered SVG
the rule is different: embedded raster layers cap at 2K, and a 4K or 8K request only upsamples the flattened
composite PNG preview. If the deliverable is the SVG, plan around 2K layers and treat the larger preview as a
viewing convenience. <a href="/prompts/">The prompt library</a> keeps the working parameters next to each
recipe.</p>
""", "launched")

S_PRICING = sec(f"""
<h2>What it costs</h2>
<p>Nano Banana 3 image output is billed at <b>$30 per million image tokens</b> on the standard tier and half
that on batch. The verified per-image prices are below; the token counts per image are Google&rsquo;s
figures.</p>
{C.table(
    ["Resolution", "Pixels", "Tokens per image", "Standard", "Batch"],
    [["1K", "1024&times;1024", "1,120", "$0.0336", "$0.0168"],
     ["2K", "2048&times;2048", "1,680", "$0.0504", "$0.0252"],
     ["4K", "4096&times;4096", "3,780", "$0.113", "$0.0567"],
     ["8K", "8192&times;8192", "11,340", "$0.3402", "$0.1701"]],
    num_cols=(2, 3, 4),
)}
<p class="note">Prices are USD from Google&rsquo;s pricing page, retrieved 9 December 2026. Batch is half the
standard rate.</p>
<p>Layered SVG is not a separate price tier. Each embedded raster image layer bills as an output image at its
resolution tier, the flattened composite PNG preview is free at <b>0 image tokens</b>, and pure-vector SVGs
and unchanged input images also incur 0 image tokens. SVG markup and text bill as output text and thinking
tokens. A layered SVG that embeds four 2K raster layers therefore bills about <b>$0.2016</b>
(4 &times; $0.0504), not one image. The <a href="/pricing/">pricing calculator</a> turns that into the cost of
a whole run, and the <a href="/vs/nano-banana-pro/">comparison with Nano Banana Pro</a> shows the same run on
both models.</p>
""", "pricing")

S_LIMITS = sec(f"""
<h2>What it will not do</h2>
<p>These are the boundaries Google&rsquo;s docs state. They matter more than the feature list when you are
planning a run.</p>
<ul class="ticks">
<li><b>Multi-turn SVG editing.</b> The SVG task is single-turn only. Plan one request, then edit the file
yourself or in the <a href="/svg-layering/">studio</a>.</li>
<li><b>4K or 8K editable layers.</b> Embedded raster layers cap at 2K. Larger requests only upscale the
composite preview.</li>
<li><b>Masks, a bundled upscale, or search grounding.</b> SVG layering is incompatible with binary masks
(<code>BASE_IMAGE</code>/<code>MASK</code>), <code>task: &quot;UPSCALE&quot;</code>, Grounding with Google
Search, Google Image Search and code execution.</li>
<li><b>Transparent JPEG.</b> <code>TRANSPARENT</code> plus <code>image/jpeg</code> returns HTTP 400
<code>INVALID_ARGUMENT</code>.</li>
<li><b>A fixed layer count.</b> Layer decomposition typically returns one background plate plus three to six
foreground plates. The docs do not guarantee an exact number.</li>
<li><b>GIF input for image-to-SVG.</b> PNG, JPEG and WebP are accepted; GIF and other raster formats cause
the SVG part to be omitted.</li>
<li><b>Free API quota.</b> Nano Banana 3 is paid-tier only.</li>
<li><b>A short client timeout.</b> Generation can take minutes, and the docs recommend an HTTP timeout of at
least 300 seconds rather than the client default.</li>
<li><b>Clean translucent materials.</b> Glass, smoke, steam and water can show colour spill, and transparent
outputs see higher safety and recitation block rates.</li>
<li><b>Small 8K transparent files.</b> An 8K RGBA PNG can be 80&ndash;155 MB.</li>
</ul>
""", "limits")

S_TRY = sec(f"""
<h2>How to try it</h2>
<p>There are three practical routes, and none of them includes free API quota for Nano Banana 3.</p>
<ul class="ticks">
<li><b>The Gemini app.</b> The model is available to try in Google&rsquo;s consumer app, which is the
quickest way to see output without setting up a cloud project.</li>
<li><b>Google AI Studio interface.</b> You can run prompts in the browser UI to evaluate output before wiring
up a key. The pricing page still lists Nano Banana 3 as not free-tier.</li>
<li><b>A paid API key.</b> Use the Vertex endpoint with an OAuth bearer token and
<code>locations/global</code>. The full request body and Python snippet are in the
<a href="/api/">API guide</a>.</li>
</ul>
{C.callout("No free API quota",
           "<p>Google&rsquo;s pricing page lists Nano Banana 3 as not available on the free tier, and there "
           "is no separate free tier for <code>SVG_LAYERING</code>. The same table lists Nano Banana 2 and "
           "Nano Banana 2 Lite with free-tier access if you need a free API for exploration.</p>",
           "warn")}
""", "try")

S_SOURCES = sec(f"""
<h2>Sources</h2>
<p>Every technical claim on this page traces to one of these pages, retrieved 9 December 2026. The model id,
release date, specs, capability limits and prices all come from this list.</p>
<ol>
<li><a href="https://deepmind.google/models/nano-banana-3/">deepmind.google/models/nano-banana-3/</a> &mdash;
model card, published 8 December 2026: name, release date and positioning.</li>
<li><a href="https://deepmind.google/models/nano-banana/nano-banana-3/">deepmind.google/models/nano-banana/nano-banana-3/</a>
&mdash; tagline used on this page: &ldquo;Our best and most precise image model yet.&rdquo;</li>
<li><a href="https://docs.cloud.google.com/gemini/platform/models/capabilities/svg-layering">docs.cloud.google.com/gemini/platform/models/capabilities/svg-layering</a>
&mdash; editable layered SVG: parameters, limits, billing and prompting rules.</li>
<li><a href="https://docs.cloud.google.com/gemini/platform/models/capabilities/transparent-images">docs.cloud.google.com/gemini/platform/models/capabilities/transparent-images</a>
&mdash; transparency, raster layer decomposition and their limits.</li>
<li><a href="https://docs.cloud.google.com/gemini/platform/models/gemini/nano-banana-3">docs.cloud.google.com/gemini/platform/models/gemini/nano-banana-3</a>
&mdash; model reference: id, inputs, 131,072-token limit, thinking levels.</li>
<li><a href="https://ai.google.dev/gemini-api/docs/pricing">ai.google.dev/gemini-api/docs/pricing</a> &mdash;
token prices, per-image prices, feature list and free-tier status.</li>
<li><a href="https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/">blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/</a>
&mdash; launch announcement.</li>
<li><a href="https://docs.cloud.google.com/gemini/platform/models/guides/gemini-nano-banana-3">docs.cloud.google.com/gemini/platform/models/guides/gemini-nano-banana-3</a>
&mdash; developer guide: endpoint, authentication and request shape.</li>
</ol>
<p class="note">The <a href="/api/">API guide</a> also uses one third-party source (an API overview published
9 December 2026). It is labelled there as third-party and is not used for any claim on this page.</p>
""", "sources")

S_FAQ_WHATIS = sec(f"""
<h2>Questions, answered</h2>
{faq_whatis_html}
""", "faq")

S_NOTE_WHATIS = f"""
<section class="block tight">
  <div class="wrap">
    <p class="note">Technical facts checked against Google's documentation, 9 December 2026. Prices can change.</p>
  </div>
</section>
<section class="block tight">
  <div class="wrap">
    {C.band("The explainer is the easy part. Keeping the layers is the point.",
            "Open the studio, load the generated poster, retype the headline and export an SVG your designer "
            "will accept.",
            "Open the studio", "/svg-layering/")}
  </div>
</section>
"""

BODY_WHATIS = "".join([
    C.breadcrumb([("Home", "/"), ("What is Nano Banana 3", None)]),
    C.page_hero(
        "The definition &middot; gemini-nano-banana-3",
        "What is <em>Nano Banana 3</em>?",
        "Nano Banana 3 is Google DeepMind&rsquo;s image generation and editing model, released on 8 December "
        "2026 as <code>gemini-nano-banana-3</code>. It generates and edits images, returns native alpha "
        "transparency, splits a scene into aligned raster plates, and adds an editable layered SVG with live "
        "text and named groups instead of one flattened picture.",
        ("Launched 8 December 2026", "Google DeepMind", "Model id gemini-nano-banana-3"),
    ),
    S_INTRO, S_SPECS, S_LAUNCHED, S_PRICING, S_LIMITS, S_TRY, S_SOURCES,
    S_FAQ_WHATIS, S_NOTE_WHATIS,
])


# =====================================================================
# 2. /vs/nano-banana-pro/
# =====================================================================

FAQ_VS = [
    ("Is Nano Banana 3 better than Nano Banana Pro?",
     "<p>It depends on the job. On the verified pricing table Nano Banana 3 is cheaper on every tier: $30 "
     "versus $120 per 1M image tokens, and $0.0336 versus $0.134 for a 1K image. Google&rsquo;s capability "
     "docs also list native transparency, layer decomposition and editable layered SVG for Nano Banana 3 "
     "only. If the deliverable is an editable file, it is the only documented option. If you need Pro&rsquo;s "
     "renderer and a flat picture, Pro is still the right call.</p>"),
    ("Is Nano Banana Pro more expensive?",
     "<p>Yes, on every listed rate. Input is $2.00 vs $1.50 per 1M tokens; image output is $120.00 vs $30.00 "
     "per 1M image tokens. Per image that works out to $0.134 vs $0.0336 at 1K, $0.134 vs $0.0504 at 2K and "
     "$0.24 vs $0.113 at 4K.</p>"),
    ("Can Nano Banana Pro return editable layered SVG?",
     "<p>Google&rsquo;s capability docs list editable layered SVG for <code>gemini-nano-banana-3</code> only, "
     "so it is not documented for Nano Banana Pro. That is not the same as saying Pro cannot produce one: the "
     "docs simply list the capability for one model. Test it if the answer matters to your pipeline.</p>"),
    ("Does Nano Banana Pro support 8K output?",
     "<p>The pricing table lists 1K, 2K and 4K image tiers for Nano Banana Pro; no 8K tier is listed. Nano "
     "Banana 3 lists an 8K tier at 11,340 tokens per image, or $0.3402 standard and $0.1701 batch.</p>"),
]

faq_vs_html, faq_vs_schema = C.faq(FAQ_VS)

S_VS_INTRO = sec(f"""
<h2>The short answer</h2>
<p>For a new pipeline that needs an editable file, transparency or an 8K still, Nano Banana 3 is the cheaper
documented choice on every tier: $0.0336 versus $0.134 at 1K, $0.0504 versus $0.134 at 2K, and $0.113 versus
$0.24 at 4K. It also lists an 8K tier that Nano Banana Pro&rsquo;s row does not.</p>
<p>Pro remains the premium-priced renderer. If existing work is already built around Pro and the deliverable
is a flat picture, nothing in the pricing table forces a switch. The rest of this page is the evidence for
both statements.</p>
""")

S_VS_MATRIX = sec(f"""
<h2>The verified matrix</h2>
<p>Prices are USD from Google&rsquo;s pricing page, retrieved 9 December 2026. Per-image figures are the
listed rates for that model at that resolution.</p>
{C.table(
    ["Row", "Nano Banana 3", "Nano Banana Pro"],
    [["Input price", "$1.50 / 1M tokens", "$2.00 / 1M tokens"],
     ["Image output price", "$30.00 / 1M image tokens (batch $15.00)", "$120.00 / 1M image tokens"],
     ["Cost per 1K image", "$0.0336 (batch $0.0168)", "$0.134"],
     ["Cost per 2K image", "$0.0504 (batch $0.0252)", "$0.134"],
     ["Cost per 4K image", "$0.113 (batch $0.0567)", "$0.24"],
     ["Max resolution", "8K (8192&times;8192)", "4K &mdash; no 8K tier listed"],
     ["Native transparency", "Listed", "Listed for Nano Banana 3 only"],
     ["Layer decomposition", "Listed (1 background + 3&ndash;6 plates)", "Listed for Nano Banana 3 only"],
     ["Editable layered SVG", "Listed &mdash; <code>task: SVG_LAYERING</code>", "Listed for Nano Banana 3 only"],
     ["Free API tier", "No", "No"],
     ["Best for", "Editable layered files, transparency, 8K stills", "Existing Pro pipelines where layers are not needed"],
     ],
)}
<p class="note">Where the capability docs list a feature for one model, the other cell says &ldquo;listed for
Nano Banana 3 only&rdquo;. That is not a claim that the feature is impossible elsewhere &mdash; only that
Google&rsquo;s docs do not list it. Model-level details are on
<a href="/what-is-nano-banana-3/">the explainer page</a>.</p>
""", "matrix")

S_VS_WHEN = sec(f"""
<h2>When Pro is still the right call</h2>
<p>Nano Banana Pro is the most expensive model in the verified table: $120 per 1M image tokens, four times
Nano Banana 3&rsquo;s $30. That premium does not include layered SVG &mdash; the capability docs list that for
Nano Banana 3 only &mdash; so the case for Pro is about the renderer you already use, not the file structure
it returns.</p>
<ul class="ticks">
<li><b>Your pipeline is already tuned to Pro.</b> Prompts, evaluation sets and review habits built around
one model are a real switching cost. If you do not need layers, keep them.</li>
<li><b>The deliverable is a flat picture.</b> If nothing downstream opens the file, the price difference is
the main practical difference, and Pro&rsquo;s higher token price has to be budgeted for.</li>
<li><b>You are quoting per project.</b> At four times the image rate, the model choice belongs in the line
item. Run the numbers on the <a href="/pricing/">pricing calculator</a> before you commit to a quote.</li>
</ul>
<p>Avoid the tempting shortcut: a capability listed for one model is not proof another model cannot do it. If
you need a definitive answer about Pro and transparency, test it rather than trusting a comparison table
&mdash; including this one.</p>
""")

S_VS_COST = sec(f"""
<h2>Worked example: 20 covers at 2K</h2>
<p>Twenty 2K image generations on the standard tier, at the listed per-image rates:</p>
{C.table(
    ["Model", "Per 2K image", "20 images, standard", "20 images, batch"],
    [["Nano Banana 3", "$0.0504", "$1.008", "$0.504"],
     ["Nano Banana Pro", "$0.134", "$2.68", "Not listed"]],
    num_cols=(1, 2, 3),
)}
<p>The Pro run costs <b>$2.68</b>. The Nano Banana 3 run costs <b>$1.008</b> at the same resolution, a
difference of $1.672 for the batch of 20. On the batch tier the Nano Banana 3 run is <b>$0.504</b>; 20 Pro
images still come to $2.68 because no batch rate is listed for Pro.</p>
<p>If those covers are layered SVGs instead of flat images, the arithmetic changes again: each embedded raster
layer bills as an image at its tier while the composite preview is free. Four 2K raster layers in a file is
4 &times; $0.0504 = <b>$0.2016</b> per cover, about <b>$4.03</b> for 20. That is not a discount &mdash; it is
the price of the extra layers, and it is usually cheaper than rebuilding them by hand afterwards.</p>
<p>The rates and token counts behind these numbers are on <a href="/pricing/">the pricing page</a>; the
request shape that produces the layers is in <a href="/api/">the API guide</a>.</p>
""")

S_VS_FAQ = sec(f"""
<h2>Questions, answered</h2>
{faq_vs_html}
""", "faq")

S_NOTE_VS = f"""
<section class="block tight">
  <div class="wrap">
    <p class="note">Technical facts checked against Google's documentation, 9 December 2026. Prices can change.</p>
  </div>
</section>
<section class="block tight">
  <div class="wrap">
    {C.band("Cheaper per image and the only documented layered option.",
            "If the deliverable needs editable layers, the decision is simpler than the matrix suggests.",
            "Read the API guide", "/api/")}
  </div>
</section>
"""

BODY_VS = "".join([
    C.breadcrumb([("Home", "/"), ("Nano Banana 3 vs Nano Banana Pro", None)]),
    C.page_hero(
        "Comparison &middot; verified 9 December 2026",
        "Nano Banana 3 vs <em>Nano Banana Pro</em>",
        "Nano Banana 3 costs $30 per million image tokens; Nano Banana Pro costs $120. Nano Banana 3 is also "
        "the only model Google&rsquo;s capability docs list for editable layered SVG. Here is the verified "
        "matrix, a worked cost example, and the cases where Pro is still the right call.",
        ("$0.0336 vs $0.134 per 1K image", "$30 vs $120 per 1M image tokens", "Layered SVG: Nano Banana 3 only"),
    ),
    S_VS_INTRO, S_VS_MATRIX, S_VS_WHEN, S_VS_COST, S_VS_FAQ, S_NOTE_VS,
])


# =====================================================================
# 3. /api/
# =====================================================================

ENDPOINT_CODE = """POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-nano-banana-3:generateContent
Authorization: Bearer <access token>
Content-Type: application/json"""

REQUEST_BODY_CODE = """{
  "contents": [
    {"role": "user", "parts": [{"text": "<prompt>"}]}
  ],
  "generationConfig": {
    "responseModalities": ["TEXT", "IMAGE"],
    "imageConfig": {
      "task": "SVG_LAYERING",
      "aspectRatio": "3:4",
      "imageSize": "2K"
    }
  },
  "outputConfig": {"outputUriPrefix": "gs://BUCKET/svg-outputs/"}
}"""

PYTHON_CODE = """from google import genai
from google.genai import types

client = genai.Client(enterprise=True, project=PID, location="global",
                      http_options=types.HttpOptions(timeout=300_000))
resp = client.models.generate_content(
    model="gemini-nano-banana-3",
    contents="...prompt...",
    config=types.GenerateContentConfig(
        response_modalities=["TEXT", "IMAGE"],
        image_config=types.ImageConfig(
            task=types.ImageTask.SVG_LAYERING,
            aspect_ratio="3:4", image_size="2K"),
        generation_output_config=types.GenerationOutputConfig(
            output_uri_prefix=f"gs://{bucket}/svg-outputs/")))"""

PARSE_CODE = """# Parts arrive in the order [image/svg+xml, image/png].
mime = part.inline_data.mime_type or part.file_data.mime_type

# "image/svg+xml" -> keep the bytes and parse the XML.
# "image/png"     -> the flattened preview; part.as_image() is safe here only."""

INTERACTIONS_CODE = """POST https://generativelanguage.googleapis.com/v1beta/interactions
headers: x-goog-api-key, Api-Revision: 2026-05-20

{"model": "gemini-nano-banana-3",
 "input": [{"type": "text", "text": "<prompt>"}],
 "generation_config": {"image_config": {"task": "svg_layering"}},
 "response_modalities": ["text", "image"],
 "response_format": {"type": "image", "aspect_ratio": "9:16", "image_size": "2K"}}"""

FAQ_API = [
    ("What is the Nano Banana 3 API endpoint?",
     "<p>The Vertex endpoint is <code>POST "
     "https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/"
     "gemini-nano-banana-3:generateContent</code>, authenticated with an OAuth 2.0 bearer token. The SVG task "
     "runs on <code>locations/global</code>. The call is a unary <code>generateContent</code>, not a stream, "
     "and it is single-turn.</p>"),
    ("Why did my request return only a PNG?",
     "<p>Parts arrive as <code>[image/svg+xml, image/png]</code>, and the SVG part can be omitted while a "
     "composite PNG preview is still returned. Check the part MIME type before you use it. A common cause is "
     "the input format: image-to-SVG accepts PNG, JPEG and WebP, and a GIF or other raster format causes the "
     "service to omit the SVG part.</p>"),
    ("Why does part.as_image() raise UnidentifiedImageError?",
     "<p>An SVG part is XML, not a raster image. Passing those bytes to <code>part.as_image()</code> raises "
     "<code>UnidentifiedImageError</code> because Pillow cannot identify the format. Keep the SVG bytes and "
     "parse the XML; restrict <code>as_image()</code> to the <code>image/png</code> preview part.</p>"),
    ("What timeout should I set?",
     "<p>At least 300 seconds for SVG layering. In the Python SDK that is "
     "<code>types.HttpOptions(timeout=300_000)</code>, in milliseconds. Google&rsquo;s docs say generation "
     "takes minutes, so a short default can end the request before the SVG arrives.</p>"),
    ("Is there a free API tier for Nano Banana 3?",
     "<p>No. Google&rsquo;s pricing page lists it as paid-tier only. There is also no separate pricing tier "
     "for <code>svg_layering</code>: each embedded raster layer bills as an output image at its resolution "
     "tier, the composite preview is free at 0 image tokens, and SVG markup and text bill as output text and "
     "thinking tokens.</p>"),
]

faq_api_html, faq_api_schema = C.faq(FAQ_API)

S_API_START = sec(f"""
<h2>The endpoint, at a glance</h2>
<p>Everything below is the Vertex path documented in Google&rsquo;s developer guide. The Gemini Developer API
uses a different shape, and that one is third-party documented; it is separated into its own section further
down.</p>
<dl class="kv">
<dt>Method</dt><dd><code>POST</code> &mdash; unary <code>generateContent</code></dd>
<dt>Host</dt><dd><code>aiplatform.googleapis.com</code></dd>
<dt>Path</dt><dd><code>/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-nano-banana-3:generateContent</code></dd>
<dt>Auth</dt><dd>OAuth 2.0 bearer token in the <code>Authorization</code> header</dd>
<dt>Region</dt><dd><code>locations/global</code></dd>
<dt>Timeout</dt><dd>at least 300 seconds for SVG layering</dd>
<dt>Billing</dt><dd>paid tier only; no free API quota</dd>
</dl>
{C.code("The whole call, in three lines", ENDPOINT_CODE, "http")}
<p>The request is unary: one prompt in, one response with parts out. It is also single-turn, so there is no
conversation to continue inside the call. Generation can take minutes, which is why the timeout belongs in
the client configuration rather than in a retry loop.</p>
<p>For the model-level facts behind the endpoint &mdash; id, inputs, token limit, thinking levels &mdash; see
<a href="/what-is-nano-banana-3/#specs">the specs table</a>.</p>
""")

S_API_BODY = sec(f"""
<h2>The request body that returns a layered SVG</h2>
<p>Three parts of this body do the work. <code>responseModalities</code> asks for both text and image,
<code>imageConfig.task</code> selects SVG layering, and <code>outputConfig.outputUriPrefix</code> points at
the Cloud Storage prefix where generated files are written.</p>
{C.code("SVG layering request", REQUEST_BODY_CODE, "json")}
<p><code>imageConfig.imageSize</code> is optional. When it is omitted for SVG layering, the request defaults
to <b>2K</b> &mdash; unlike plain image generation, which defaults to 1K. <code>aspectRatio</code> can be any
of the 14 preset ratios, and you can pass a custom <code>WIDTHxHEIGHT</code> up to 2K instead.</p>
<p>To get transparent raster output, set <code>imageConfig.background</code> to <code>TRANSPARENT</code> and
ask for <code>image/png</code>. The same flag with <code>image/jpeg</code> returns HTTP 400
<code>INVALID_ARGUMENT</code>.</p>
""")

S_API_PYTHON = sec(f"""
<h2>The Python SDK call</h2>
<p><code>enterprise=True</code> with <code>location="global"</code> puts the client on Vertex.
<code>types.ImageTask.SVG_LAYERING</code> is the enum form of the task flag, and
<code>types.HttpOptions(timeout=300_000)</code> sets the timeout in milliseconds &mdash; 300 seconds, the
minimum Google&rsquo;s docs recommend because generation takes minutes.</p>
{C.code("Python, Google Gen AI SDK", PYTHON_CODE, "python")}
<p>The output prefix is where the generated files land, so use a bucket your service account can write to.
The layered SVG itself is a self-contained file; the raster preview comes back beside it.</p>
""")

S_API_PARSE = sec(f"""
<h2>Reading the response</h2>
<p>Parts come back in a strict order: <code>[image/svg+xml, image/png]</code>. The first part is the editable
file, the second is a flattened preview. If the SVG part is missing you still get the preview, so test the
MIME type rather than trusting position.</p>
{C.code("Checking the part type (outline)", PARSE_CODE, "python")}
<p>Read <code>part.inline_data.mime_type</code> or <code>part.file_data.mime_type</code>, and keep the SVG
bytes as-is. Do not call <code>part.as_image()</code> on them: that path decodes with Pillow, and an SVG is
not a raster format, so it raises <code>UnidentifiedImageError</code>.</p>
{C.callout("The trap: calling as_image() on SVG bytes",
           "<p>An SVG part is XML, not a raster image. Passing those bytes to <code>part.as_image()</code> "
           "raises <code>UnidentifiedImageError</code> because Pillow cannot identify the format. Keep the "
           "SVG bytes and parse the XML; restrict <code>as_image()</code> to the <code>image/png</code> "
           "preview part.</p>",
           "warn")}
<p>The editable file is the one you keep. <a href="/svg-layering/">The studio</a> opens it directly in a
browser, so you can check the layers without another model call.</p>
""")

S_API_FLAGS = sec(f"""
<h2>Task flags and configuration</h2>
<p>Three settings do most of the work. The task value is spelled differently by API surface: uppercase
<code>SVG_LAYERING</code> on Vertex REST and in the Python enum, lowercase <code>svg_layering</code> in the
Gemini Developer API shape.</p>
{C.table(
    ["Setting", "Values", "What it does", "Caveat"],
    [["<code>imageConfig.task</code>",
      "<code>SVG_LAYERING</code> (Vertex, Python <code>types.ImageTask.SVG_LAYERING</code>) or <code>svg_layering</code> (Gemini Developer API)",
      "Returns an editable layered SVG plus a flattened PNG preview",
      "Listed for <code>gemini-nano-banana-3</code> only; single-turn"],
     ["<code>imageConfig.task</code>",
      "<code>UPSCALE</code>",
      "Runs the upscale task",
      "Incompatible with SVG layering"],
     ["<code>imageConfig.background</code>",
      "<code>AUTO</code> (default), <code>TRANSPARENT</code>, <code>OPAQUE</code>",
      "Controls alpha in raster output",
      "<code>TRANSPARENT</code> needs <code>image/png</code>; with <code>image/jpeg</code> it returns HTTP 400 <code>INVALID_ARGUMENT</code>. For layer decomposition, leave it <code>AUTO</code>."],
     ],
)}
""", "flags")

S_API_SILENT = sec(f"""
<h2>Three settings that silently change the output</h2>

<h3>1. Leaving out <code>imageSize</code> gives you 2K</h3>
<p>For SVG layering, omitting <code>imageSize</code> does not fall back to 1K. It defaults to <b>2K</b>. If
you are comparing runs by eye and wondering why one request produces a larger file than another, check
whether the size was ever set.</p>

<h3>2. Embedded raster layers are capped at 2K</h3>
<p>You can ask for 1K, 2K, or a custom <code>WIDTHxHEIGHT</code> up to 2K across the 14 preset aspect ratios,
but the raster layers embedded in the SVG do not go above 2K. Setting a larger <code>imageSize</code> does
not buy larger editable layers.</p>

<h3>3. 4K and 8K only upscale the composite preview</h3>
<p>Requesting 4K or 8K with SVG layering upsamples the flattened composite PNG preview. The embedded SVG
raster layers stay at their 2K cap. If the deliverable is the SVG, that bigger preview is a viewing
convenience, not a resolution upgrade.</p>
""", "silent")

S_API_WONT = sec(f"""
<h2>What the endpoint will not do</h2>
<ul class="ticks">
<li><b>Masks in the same call.</b> SVG layering is incompatible with binary masks
(<code>BASE_IMAGE</code>/<code>MASK</code>).</li>
<li><b>A bundled upscale.</b> It is incompatible with <code>task: &quot;UPSCALE&quot;</code>.</li>
<li><b>Search grounding or code execution.</b> It is incompatible with Grounding with Google Search, Google
Image Search and code execution.</li>
<li><b>Multi-turn SVG editing.</b> The task is single-turn; there is no follow-up turn inside the same
request.</li>
<li><b>Fast responses.</b> Generation can take minutes. Set a client timeout of at least 300 seconds.</li>
<li><b>Free API quota.</b> Nano Banana 3 is paid-tier only.</li>
<li><b>GIF input for image-to-SVG.</b> PNG, JPEG and WebP are accepted; GIF and other raster formats cause the
SVG part to be omitted.</li>
<li><b>A fixed layer count.</b> Layer decomposition typically returns one background plus three to six plates;
no exact count is guaranteed.</li>
<li><b>Transparent JPEG.</b> <code>TRANSPARENT</code> plus <code>image/jpeg</code> returns HTTP 400
<code>INVALID_ARGUMENT</code>.</li>
</ul>
""", "limits")

S_API_INTERACTIONS = sec(f"""
<h2>Gemini Developer API Interactions shape (third-party documented)</h2>
{C.callout("Third-party documentation — verify before shipping",
           "<p>The shape below comes from a third-party API overview published 9 December 2026 (source S9). "
           "It is not from Google&rsquo;s own documentation, so verify the exact field nesting against "
           "Google&rsquo;s image-generation guide before you build on it. Everything else on this page is "
           "from Google&rsquo;s developer guide and capability docs.</p>",
           "warn")}
<p>The Gemini Developer API path is different from Vertex: a <code>/v1beta/interactions</code> endpoint, an
<code>x-goog-api-key</code> header, a lower-case <code>svg_layering</code> task value, and an
<code>Api-Revision: 2026-05-20</code> header.</p>
{C.code("Interactions API request (third-party documented)", INTERACTIONS_CODE, "json")}
<p>The response is reported as a <code>steps[]</code> array, with images arriving as content blocks of type
<code>image</code> carrying base64 <code>data</code>. Treat all of that as a lead rather than a contract until
you have checked it against Google&rsquo;s current docs.</p>
""", "interactions")

S_API_COST = sec(f"""
<h2>What a call costs</h2>
<p>There is no separate pricing tier for SVG layering. Each embedded raster layer bills as an output image at
its resolution tier, the flattened composite preview is free at 0 image tokens, and pure-vector SVGs and
unchanged input images also incur 0 image tokens. SVG markup and text bill as output text and thinking
tokens. The per-image rates and a calculator are on <a href="/pricing/">the pricing page</a>; the request
side is covered in the <a href="/prompts/svg-layered-poster/">poster recipe</a>.</p>
""")

S_API_FAQ = sec(f"""
<h2>Questions, answered</h2>
{faq_api_html}
""", "faq")

S_NOTE_API = f"""
<section class="block tight">
  <div class="wrap">
    <p class="note">Technical facts checked against Google's documentation, 9 December 2026. Prices can change.</p>
  </div>
</section>
<section class="block tight">
  <div class="wrap">
    {C.band("You have the file. Now make it yours.",
            "Load the SVG the endpoint returns and edit the text, colours and layer positions in a browser.",
            "Open the studio", "/svg-layering/")}
  </div>
</section>
"""

BODY_API = "".join([
    C.breadcrumb([("Home", "/"), ("API", None)]),
    C.page_hero(
        "Developer guide &middot; updated 9 December 2026",
        "The Nano Banana 3 <em>API</em>",
        "One Vertex endpoint, one task flag that changes the response from a picture into a file, and three "
        "defaults that quietly change what comes back. This guide covers the request body, the Python SDK call "
        "with a 300-second timeout, response parsing, and the limits that break runs.",
        ("Vertex generateContent", "gemini-nano-banana-3", "locations/global", "300 s timeout"),
    ),
    S_API_START, S_API_BODY, S_API_PYTHON, S_API_PARSE, S_API_FLAGS,
    S_API_SILENT, S_API_WONT, S_API_INTERACTIONS, S_API_COST, S_API_FAQ, S_NOTE_API,
])


# =====================================================================
# PAGES
# =====================================================================

PAGES = [
    {
        "path": "/what-is-nano-banana-3/",
        "title": "What Is Nano Banana 3? Editable Layered SVG Explained",
        "desc": "Nano Banana 3 explained: model id, 131,072-token input limit, thinking levels, 1K–8K output, "
                "editable layered SVG with live text, real prices and hard limits.",
        "body": BODY_WHATIS,
        "active": "/what-is-nano-banana-3/",
        "priority": "0.9",
        "schema": [
            faq_whatis_schema,
            C.article_schema(
                "What Is Nano Banana 3? Editable Layered SVG Explained",
                "Definition, verified specs, five launch capabilities, pricing, limitations and sources for "
                "Google's Nano Banana 3 image model.",
                "/what-is-nano-banana-3/"),
        ],
    },
    {
        "path": "/vs/nano-banana-pro/",
        "title": "Nano Banana 3 vs Nano Banana Pro: Layers vs Rendering",
        "desc": "Nano Banana 3 vs Nano Banana Pro on verified prices: input and image costs, per-1K/2K/4K "
                "rates, resolution tiers, and the layered-SVG gap.",
        "body": BODY_VS,
        "active": "/vs/nano-banana-pro/",
        "priority": "0.8",
        "schema": [
            faq_vs_schema,
            C.article_schema(
                "Nano Banana 3 vs Nano Banana Pro: Layers vs Rendering",
                "A verified price and capability comparison of Nano Banana 3 and Nano Banana Pro, including "
                "a worked 20-cover cost example.",
                "/vs/nano-banana-pro/"),
        ],
    },
    {
        "path": "/api/",
        "title": "Nano Banana 3 API Guide: SVG_LAYERING, Timeouts, Parsing",
        "desc": "Nano Banana 3 API guide: the Vertex endpoint, SVG_LAYERING request body, Python SDK snippet "
                "with a 300 s timeout, response parsing, and the as_image trap.",
        "body": BODY_API,
        "active": "/api/",
        "priority": "0.9",
        "schema": [
            faq_api_schema,
            C.article_schema(
                "Nano Banana 3 API Guide: SVG_LAYERING, Timeouts, Parsing",
                "Endpoint, request body, Python SDK call, response parsing and hard limits for Nano Banana 3 "
                "SVG layering.",
                "/api/"),
        ],
    },
]
