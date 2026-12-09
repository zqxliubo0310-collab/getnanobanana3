# -*- coding: utf-8 -*-
"""The studio: a layered SVG editor running on the generated poster."""
import components as C

SVG = C.poster_inline().replace("<svg ", '<svg id="poster-svg" ', 1)

STUDIO = f"""
<section class="block tight" style="padding-top:0">
  <div class="wrap">
    <div class="studio" id="studio">
      <div class="studio-bar">
        <span class="dots" aria-hidden="true"><i></i><i></i><i></i></span>
        <span class="file"><b>vibe-poster.svg</b> &middot; 3 layers &middot; 6 live text lines</span>
        <button class="tool-btn" type="button" data-act="undo" disabled>Undo</button>
        <button class="tool-btn" type="button" data-act="redo" disabled>Redo</button>
        <label class="tool-btn" for="upload-svg">Load your SVG</label>
        <input class="sr-only" type="file" id="upload-svg" accept=".svg,image/svg+xml">
        <button class="tool-btn" type="button" data-act="copy-svg">Copy SVG</button>
        <button class="tool-btn" type="button" data-act="download-svg">SVG</button>
        <button class="tool-btn primary" type="button" data-act="download-png">PNG</button>
      </div>
      <div class="studio-body">
        <div class="studio-col">
          <div class="panel-head">Looks</div>
          <div class="panel-scroll">
            <div class="presets" id="looks">
              <button class="preset on" type="button" data-look="editorial">Editorial</button>
              <button class="preset" type="button" data-look="brutalist">Brutalist</button>
              <button class="preset" type="button" data-look="quiet">Quiet</button>
              <button class="preset" type="button" data-look="night">Midnight</button>
            </div>
            <div class="layer-head">Coat colour</div>
            <div class="swatches" id="palette"></div>
            <div class="layer-head">Backdrop</div>
            <div class="presets" id="backdrops">
              <button class="preset on" type="button" data-bg="studio">Studio</button>
              <button class="preset" type="button" data-bg="paper">Paper</button>
              <button class="preset" type="button" data-bg="cobalt">Cobalt</button>
              <button class="preset" type="button" data-bg="night">Night</button>
            </div>
            <div class="layer-head">Layers <span id="layer-count">3</span></div>
            <ul class="layer-list" id="layers"></ul>
            <p class="legend">Click the dot to hide a layer.</p>
          </div>
        </div>
        <div class="studio-canvas" id="canvas">
          <div class="studio-stage" id="stage">
            {SVG}
          </div>
        </div>
        <div class="studio-col">
          <div class="panel-head">Inspector</div>
          <div class="panel-scroll" id="inspector">
            <p class="inspector-empty" id="empty">Click a layer in the poster &mdash; or double-click any
            text and retype it right there.</p>
            <div id="props" hidden>
              <div class="field"><label>Selected</label><div class="mono tiny" id="sel-name">&mdash;</div></div>
              <div id="text-fields" hidden>
                <div class="field"><label for="txt">Text <span class="val">one line per row</span></label>
                <textarea id="txt" rows="3" spellcheck="false"></textarea></div>
                <div class="row-2">
                  <div class="field"><label for="font">Font</label>
                    <select id="font">
                      <option value="0">Didone serif</option>
                      <option value="1">Grotesque sans</option>
                      <option value="2">Serif text</option>
                      <option value="3">Mono</option>
                    </select>
                  </div>
                  <div class="field"><label for="weight">Weight</label>
                    <select id="weight">
                      <option value="400">400</option>
                      <option value="600">600</option>
                      <option value="700">700</option>
                      <option value="900">900</option>
                    </select>
                  </div>
                </div>
                <div class="field"><label for="size">Size <span class="val" id="size-val">100%</span></label>
                <input type="range" id="size" min="40" max="260" step="5" value="100"></div>
                <div class="field"><label for="ls">Tracking <span class="val" id="ls-val">0px</span></label>
                <input type="range" id="ls" min="-10" max="60" step="1" value="0"></div>
                <div class="field"><label for="fill">Colour</label>
                  <div class="row-2" style="grid-template-columns:46px 1fr">
                    <input type="color" id="fill" value="#111114" style="height:34px;width:100%;border:1px solid var(--line-2);background:var(--paper);padding:2px;border-radius:2px">
                    <input type="text" id="fill-hex" value="#111114">
                  </div>
                </div>
                <div class="field"><label>Align</label>
                  <div class="presets" id="align">
                    <button class="preset" type="button" data-align="start">Left</button>
                    <button class="preset" type="button" data-align="middle">Centre</button>
                    <button class="preset" type="button" data-align="end">Right</button>
                  </div>
                </div>
              </div>
              <div id="group-fields" hidden>
                <div class="field"><label>Stacking</label>
                  <div class="presets" id="stack">
                    <button class="preset" type="button" data-stack="up">Bring forward</button>
                    <button class="preset" type="button" data-stack="down">Send back</button>
                  </div>
                </div>
                <p class="legend">Drag to move. Arrow keys nudge, shift+arrow moves ten units.</p>
              </div>
              <div class="field" style="margin-top:14px">
                <button class="tool-btn" type="button" data-act="share" style="width:100%">Copy share link</button>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
    <div class="studio-caption">
      <span>Runs locally</span><span>No API key</span><span>SVG in, SVG out</span>
      <span>Uploads nothing</span>
    </div>
    <p class="note" id="studio-status" role="status">Edits stay in this browser &mdash; nothing is uploaded.</p>
  </div>
</section>
"""

BODY = C.breadcrumb([("Home", "/"), ("Layered SVG studio", None)]) + C.page_hero(
    "The studio",
    "A layered SVG you can<br><em>actually edit</em>.",
    "This is a real Nano Banana 3 output: three named layers, six lines of live text. Click a word and "
    "retype it, drag the model, swap the coat colour, then take the file. Everything happens in the page.",
    ("Runs offline in the tab", "3 layers \u00b7 6 text lines", "SVG or PNG export"),
) + STUDIO + f"""
<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">How it gets made</span>
      <h2 class="sec">One request returns two files</h2>
      <p>The same call returns a self-contained <code>image/svg+xml</code> document and a flattened
      <code>image/png</code> preview, always in that order. The SVG is the deliverable; the PNG is the proof.</p>
    </div>
    <div class="split">
      <div>
        {C.code("Vertex AI REST — request body", '''{
  "contents": [
    {
      "role": "user",
      "parts": [{ "text": "Create a layered fashion cover ... keep the text layers separated ..." }]
    }
  ],
  "generationConfig": {
    "responseModalities": ["TEXT", "IMAGE"],
    "imageConfig": {
      "task": "SVG_LAYERING",
      "aspectRatio": "3:4",
      "imageSize": "2K"
    }
  },
  "outputConfig": { "outputUriPrefix": "gs://YOUR_BUCKET/svg-outputs/" }
}''', "json")}
        <p class="note">Endpoint: <code>POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-nano-banana-3:generateContent</code>.
        Note the uppercase enum in this API; the Interactions API spells the same task <code>svg_layering</code>.
        Full walkthrough on the <a href="/api/">API page</a>.</p>
      </div>
      <div>
        <div class="callout tip">
          <h4>Why the SVG matters more than the preview</h4>
          <p>The preview is a picture of the poster. The SVG <em>is</em> the poster: text stays text, groups stay
          groups. Open it in Figma and the layers are named; open it in a text editor and the headline is a
          <code>&lt;text&gt;</code> element you can retype.</p>
        </div>
        <div class="callout" style="margin-top:16px">
          <h4>What this file contains</h4>
          <p><code>layer-background</code> &mdash; the studio wall and floor gradient.<br>
          <code>layer-model</code> &mdash; the portrait, coat, lapels and hair.<br>
          <code>layer-typography</code> &mdash; the title and both subtitles, each in its own group.</p>
        </div>
        <p class="note" style="margin-top:16px">Our sample came back 800&times;1060 (a 3:4 canvas) even though the
        request asked for 9:16. Aspect ratios are a request, not a contract.</p>
      </div>
    </div>
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">What this tool does</span>
      <h2 class="sec">Click, retype, drag, export</h2>
    </div>
    {C.cards([
        ("01", "Select anything",
         "Click a layer to select it. Text, the model, the whole typography block &mdash; the inspector shows "
         "what you picked and what can be changed about it.", "/svg-layering/", "Try it above"),
        ("02", "Retype without a second call",
         "Edit the headline or either subtitle. The text stays a <code>&lt;text&gt;</code> element in the "
         "exported file, so the edit survives the download.", "/svg-layering/", "Try it above"),
        ("03", "Move the pieces",
         "Drag a layer to reposition it, or nudge with the arrow keys. Nothing is rasterised: the exported SVG "
         "keeps the same coordinates.", "/svg-layering/", "Try it above"),
        ("04", "Recolour the coat",
         "Six palettes rewrite every gradient stop instead of flattening them, so the fabric keeps its shading. "
         "Backdrops include a night version that flips the text to paper.", "/svg-layering/", "Try it above"),
        ("05", "Bring your own file",
         "Load any SVG you generated (up to 4 MB). Scripts and external links are stripped before it is rendered, "
         "and nothing touches a server.", "/svg-layering/", "Load a file"),
        ("06", "Export what you need",
         "SVG for Figma, print or a developer. PNG at 2&times; for the feed. Copy the markup or share a link "
         "that carries your new headline.", "/svg-layering/", "Use the toolbar"),
    ], cls="card static")}
  </div>
</section>

<section class="block">
  <div class="wrap">
    <div class="split">
      <div>
        <span class="eyebrow">Reality check</span>
        <h2 class="sec" style="margin:12px 0 16px">What it will not do</h2>
        <ul class="ticks">
          <li><b>It does not re-render the artwork.</b> Editing is editing: the portrait stays exactly as
          generated. To change the picture, spend another call.</li>
          <li><b>Long text overflows.</b> Retyping "VIBE" as a sentence will run past the canvas. Shorten the copy
          or drop the size; the model's layout is a layout, not a text engine.</li>
          <li><b>Fonts must exist where the file opens.</b> This poster asks for Didot with Bodoni and Playfair
          fallbacks. A viewer without those gets a generic serif &mdash; which is exactly why Google recommends
          naming Google Fonts in the prompt.</li>
          <li><b>Embedded raster layers are still raster.</b> In a layered SVG, the <code>&lt;text&gt;</code> and
          vector shapes scale forever; the image plates are capped at 2K.</li>
          <li><b>It is not Figma.</b> No multi-select, no boolean ops, no undo tree. It is the 90 seconds between
          "generate" and "send to the designer".</li>
        </ul>
      </div>
      <div>
        <div class="aside">
          <h4>Where to take the file next</h4>
          <p><b>Figma.</b> File &rarr; Place image, or drag the .svg in. Named groups arrive as named layers;
          text arrives as text.</p>
          <p><b>Code.</b> The exported SVG is plain markup. <code>document.querySelector("#magazine-title")</code>
          finds the headline for A/B tests or translation.</p>
          <p><b>Print.</b> Vector text and shapes scale to any DPI. Raster plates cap at 2K, so check those at
          your output size.</p>
          <p style="margin-top:14px"><a class="btn small" href="/assets/svg/vibe-poster.svg" download>Download the raw SVG</a></p>
        </div>
      </div>
    </div>
  </div>
</section>
"""

FAQ = [
    ("Is this the real Nano Banana 3 output, or a mock-up?",
     "<p>It is the real thing: a single prompt with <code>task: svg_layering</code> and "
     "<code>thinking_level: high</code>. The groups in the layer panel (<code>layer-background</code>, "
     "<code>layer-model</code>, <code>layer-typography</code>) are the groups the model named, and the text is "
     "the model's <code>&lt;text&gt;</code> output &mdash; not HTML typed over a picture.</p>"),
    ("Does editing here cost anything?",
     "<p>No. The studio is a static page: it loads an SVG into the DOM, edits it in the browser and exports it. "
     "No model call, no API key, no upload. Only generating a new SVG costs money.</p>"),
    ("Will the text I change still be editable in Figma?",
     "<p>Yes. The export keeps <code>&lt;text&gt;</code> elements and their tspans, so the file you download is "
     "still a layered SVG. If you retype a line, that line is a text node with your words in it.</p>"),
    ("Why does my own SVG show no layers?",
     "<p>The studio lists top-level <code>&lt;g&gt;</code> groups and their text. Flat SVGs exported from design "
     "tools sometimes wrap everything in one group, or convert text to paths &mdash; those show as a single layer "
     "and no editable text. You can still drag and recolour them.</p>"),
    ("Is my uploaded file sent anywhere?",
     "<p>No. The file is read with the browser&rsquo;s <code>FileReader</code>, sanitised in the page (scripts, "
     "event handlers and external references are stripped) and rendered inline. There is no server-side code on "
     "this site.</p>"),
]

FAQ_HTML, FAQ_SCHEMA = C.faq(FAQ)

BODY += f"""
<section class="block" id="faq">
  <div class="wrap">
    <div class="block-head">
      <span class="eyebrow">Questions</span>
      <h2 class="sec">About the studio</h2>
    </div>
    <div class="wrap-narrow" style="padding:0">{FAQ_HTML}</div>
    <p class="note" style="margin-top:26px">Technical facts checked against Google&rsquo;s documentation on
    {C.TODAY}. <a href="/what-is-nano-banana-3/#sources">Sources</a>.</p>
  </div>
</section>

<section class="block tight">
  <div class="wrap">
    {C.band("Now do it with your own poster.",
            "Same prompt, your subject, your headline. The recipe is on one page &mdash; then bring the SVG back here.",
            "Get the prompt", "/prompts/svg-layered-poster/")}
  </div>
</section>
"""

PAGES = [{
    "path": "/svg-layering/",
    "title": "Nano Banana 3 SVG layering — edit the layers in your browser",
    "desc": "A free studio for Nano Banana 3 layered SVGs: click any text and retype it, drag layers, recolour "
            "the artwork, export SVG or PNG. No API key, nothing uploaded.",
    "body": BODY,
    "active": "/svg-layering/",
    "priority": "0.95",
    "body_script": '<script src="/assets/editor.js" defer></script>',
    "schema": [
        C.software_schema(
            "Nano Banana 3 Layered SVG Studio",
            "Browser editor for layered SVGs generated by Nano Banana 3: edit live text, move layers, recolour, "
            "export SVG or PNG.",
            "/svg-layering/"),
        FAQ_SCHEMA,
    ],
}]
