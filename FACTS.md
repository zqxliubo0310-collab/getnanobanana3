# Nano Banana 3 — verified facts (snapshot 2026-12-09)

Every public claim on this site must be traceable to one of these sources. If a fact is
not here, do not invent it: either fetch the source or write "not documented".

## Primary sources (fetched 2026-12-09)

| # | Source | What it proves |
|---|--------|----------------|
| S1 | https://deepmind.google/models/nano-banana-3/ (model card, published 8 Dec 2026) | name, release date, positioning |
| S2 | https://deepmind.google/models/nano-banana/nano-banana-3/ | tagline: "Our best and most precise image model yet. Bring an idea to life, then edit and transform any piece of it." |
| S3 | https://docs.cloud.google.com/gemini/platform/models/capabilities/svg-layering | editable layered SVG: params, limits, billing, prompting |
| S4 | https://docs.cloud.google.com/gemini/platform/models/capabilities/transparent-images | transparency, raster layer decomposition, limits |
| S5 | https://docs.cloud.google.com/gemini/platform/models/gemini/nano-banana-3 | model reference (linked from S3/S4) |
| S6 | https://ai.google.dev/gemini-api/docs/pricing (redirects to AI Studio pricing) | token prices, per-image prices, feature list, free-tier status |
| S7 | https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/ | launch announcement |
| S8 | https://docs.cloud.google.com/gemini/platform/models/guides/gemini-nano-banana-3 | developer guide |
| S9 | https://apidog.com/blog/nano-banana-3-api/ (third-party, 9 Dec 2026) | Interactions API shape, `Api-Revision: 2026-05-20` header, request examples |

## Product

- Name: **Nano Banana 3** (Google DeepMind), model id **`gemini-nano-banana-3`**, marked Stable.
- Announced/published: **8 December 2026**.
- Positioning (S1/S2): best and most precise image model; generate then edit any part.
- Official feature summary (S6, pricing page):
  "image generation and conversational editing model featuring native alpha transparency,
  layer decomposition, object segmentation, search-grounded generation, and configurable
  thinking across 1K, 2K, 4K, and 8K resolutions."
- Inputs: text, image, video. Input token limit: **131,072**.
- Thinking levels: **`minimal`, `medium` (default), `high`**.
- Resolutions: **1K (default for plain image gen), 2K, 4K, 8K**.
- Free API tier: **not available** (paid tier only). It can still be tried in the Gemini app
  and Google AI Studio UI; do not promise free API quota.
- Launch highlights: transparent PNGs, layer split into 3–6 aligned PNG plates, object
  segmentation, upscale to 2K/4K/8K, editable layered SVG.

## Editable layered SVG (`task: SVG_LAYERING`) — S3

- Param name: `imageConfig.task` = **`"SVG_LAYERING"`** on Vertex REST / Python enum
  `types.ImageTask.SVG_LAYERING`. The Gemini Developer API (Interactions API) uses
  **`svg_layering`** (S6 footnote shows both spellings; S9 uses the lowercase form).
- **Only `gemini-nano-banana-3` supports it.** The docs list exactly one model.
- Runs on `locations/global`; `generateContent` unary; **single-turn only**; set an HTTP
  client timeout of **≥300 s** (generation takes minutes).
- Default resolution **2K** when `imageConfig.imageSize` is omitted (unlike normal image gen,
  which defaults to 1K).
- Supported: `1K`, `2K`, or custom `WIDTHxHEIGHT` up to 2K across the 14 preset aspect ratios.
  Embedded raster layers **cap at 2K**; requesting 4K/8K only upsamples the flattened
  composite PNG preview, not the embedded SVG raster layers.
- Response parts are in strict order: **`[image/svg+xml, image/png]`**. If the SVG part is
  omitted, a composite PNG preview is still returned — always check for the SVG part.
- Input for image-to-SVG (I2SVG): **PNG, JPEG or WebP**. GIF and other raster formats cause
  the service to omit the SVG part.
- Incompatible with: binary masks (`BASE_IMAGE`/`MASK`), `task: "UPSCALE"`, Grounding with
  Google Search, Google Image Search, code execution.
- Billing (S3 + S6): each embedded raster image layer bills as an output image at its
  resolution tier; the flattened composite PNG preview is **free (0 image tokens)**;
  pure-vector SVGs and unchanged input images incur **0 image tokens**; SVG markup and text
  bill as output text/thinking tokens. `svg_layering` has **no separate pricing tier** (S6).
- Prompting (S3): ask explicitly for an inpainted background, movable foreground object
  layers and live editable text; quote every heading/subheading verbatim; name typefaces
  that exist on Google Fonts.
- Result property: text stays as live `<text>`, groups are named `<g>`, so copy can be
  retyped, recolored, translated and layers moved in a browser or Figma **without another
  model call**.
- Limitation worth quoting: "Because text elements remain live inside the SVG, you can edit
  or translate copy, change fonts or colors, and reposition layers in a browser or design
  editor without another model call." (S3)

## Transparency & raster layers — S4

- `imageConfig.background`: `AUTO` (default) / `TRANSPARENT` / `OPAQUE`, combined with
  `imageOutputOptions.mimeType`.
  - `TRANSPARENT` + `image/jpeg` → HTTP **400 INVALID_ARGUMENT** (JPEG has no alpha).
  - `TRANSPARENT` + `image/png` → always 4-channel RGBA PNG.
- Only `gemini-nano-banana-3` supports transparent images / layer decomposition (docs list
  exactly one model).
- Raster layer decomposition is **prompt-driven, no `task` param**; leave `background`
  unset/`AUTO` (TRANSPARENT would strip the background plate); set
  `imageOutputOptions.mimeType: "image/png"`; recommended `thinkingLevel: HIGH`, `imageSize: 2K`.
  Returns 1 opaque inpainted background plate + 3–6 aligned transparent RGBA plates.
- Limits: higher `IMAGE_SAFETY` / `IMAGE_RECITATION` block rates for transparent outputs;
  translucent materials (glass, smoke, steam, water) can show color spill; 8K RGBA PNGs can
  be 80–155 MB.
- Alpha prompting rules: use isolated-subject phrasing ("isolated subject", "studio product
  cutout"); never write "checkerboard", "white background" or "solid background", even
  negated; for decomposition list subjects bottom-to-top.

## Pricing — S6 (official, per 1M tokens USD)

| Tier | Input | Output text + thinking | Output images | Free tier |
|------|-------|------------------------|---------------|-----------|
| Nano Banana 3 (`gemini-nano-banana-3`) | $1.50 | $7.50 | $30.00 standard / $15.00 batch | No |
| Nano Banana 2.1 | $1.50 | $7.50 | $30.00 | No |
| Nano Banana 2 (Gemini 3.1 Flash Image) | $0.50 | $3.00 | $60.00 | Yes (testable in AI Studio) |
| Nano Banana 2 Lite | $0.25 | $1.50 | $30.00 | Yes |
| Nano Banana Pro (Gemini 3 Pro Image) | $2.00 | $12.00 | $120.00 | No |

Per-image cost, Nano Banana 3 (tokens per image → standard / batch):

| Resolution | Tokens | Standard | Batch |
|---|---|---|---|
| 1K (1024×1024) | 1,120 | $0.0336 | $0.0168 |
| 2K (2048×2048) | 1,680 | $0.0504 | $0.0252 |
| 4K (4096×4096) | 3,780 | $0.113 | $0.0567 |
| 8K (8192×8192) | 11,340 | $0.3402 | $0.1701 |

Other models, per image: NB 2.1 — 1K $0.0336 / 2K $0.0504 / 4K $0.113 (1K–4K only).
NB 2 — 0.5K $0.045 / 1K $0.067 / 2K $0.101 / 4K $0.151. NB 2 Lite — 1K $0.0336.
NB Pro — 1K/2K $0.134, 4K $0.24.

Grounding with Google Search: 5,000 free search requests/month across Gemini 3+ models,
then $14 per 1,000; developer API daily cap 1,500 RPD. Retrieved grounding context is not
billed as input tokens.

## API shapes

Vertex (Gemini Enterprise Agent Platform) REST:

```
POST https://aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/global/publishers/google/models/gemini-nano-banana-3:generateContent
Authorization: Bearer <access token>

{
  "contents": [{"role":"user","parts":[{"text":"<prompt>"}]}],
  "generationConfig": {
    "responseModalities": ["TEXT","IMAGE"],
    "imageConfig": {"task":"SVG_LAYERING","aspectRatio":"3:4","imageSize":"2K"}
  },
  "outputConfig": {"outputUriPrefix":"gs://BUCKET/svg-outputs/"}
}
```

Python (Google Gen AI SDK):

```python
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
            output_uri_prefix=f"gs://{bucket}/svg-outputs/")))
```
Then read `part.inline_data.mime_type` / `part.file_data.mime_type`; do **not** call
`part.as_image()` on SVG bytes (Pillow raises `UnidentifiedImageError`).

Gemini Developer API (Interactions API, third-party documented shape S9):

```
POST https://generativelanguage.googleapis.com/v1beta/interactions
headers: x-goog-api-key, Api-Revision: 2026-05-20

{"model":"gemini-nano-banana-3",
 "input":[{"type":"text","text":"<prompt>"}],
 "generation_config":{"image_config":{"task":"svg_layering"}},
 "response_modalities":["text","image"],
 "response_format":{"type":"image","aspect_ratio":"9:16","image_size":"2K"}}
```
Response holds a `steps[]` array; images arrive as content blocks of type `image` with
base64 `data`. This shape is third-party documented (S9) — verify against the official
image-generation guide before publishing exact field nesting.

## Do-not-say list

- Do not say Nano Banana 3 is free (no free API tier).
- Do not say it is "Gemini 4" or name a parent Gemini version — not stated.
- Do not claim layer decomposition guarantees an exact layer count (it is typically 1 + 3–6).
- Do not claim 4K/8K editable layered SVG (raster layers cap at 2K; only the preview upscales).
- Do not promise a specific latency.
- Do not imply this site is official or affiliated with Google.
