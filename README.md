# Awesome AI Video Prompts

33 English shot briefs for product ads, short films and campaign photography. Pick a shot below, copy the blockquote into a studio, or send the accompanying JSON with your own ClipRelay AI API key. No reference assets are required.

[Explore showcases](https://cliprelayai.com/showcases) · [Estimate a budget](https://cliprelayai.com/calculator) · [Open the video studio](https://cliprelayai.com/video) · [Open the image studio](https://cliprelayai.com/image)

## Try a shot

Start with [Perfume orbit](prompts/480p-draft-to-1080p-recipes.md#perfume-orbit). A five-second Wan 3.0 draft costs an estimated **$0.115**. Look for a level cap and a clean reflection before spending **$0.55** on a fresh 1080p take.

For API use, save **one** JSON block as `shot.json` in a scratch folder. Set `CLIPRELAY_API_KEY` in your shell environment. Run the following in Bash with curl. Each POST starts a billable generation.

```bash
route=video   # use images for stills
curl -sS --fail-with-body "https://cliprelayai.com/v1/${route}/generations" \
  -H "Authorization: Bearer ${CLIPRELAY_API_KEY:?Set CLIPRELAY_API_KEY}" \
  -H "Content-Type: application/json" \
  --data-binary @shot.json
```

Video jobs are asynchronous. Set `TASK_ID` to the returned task identifier and repeat this GET until the job finishes. Keep the ID to avoid submitting another paid POST.

```bash
curl -sS --fail-with-body "https://cliprelayai.com/v1/video/generations/${TASK_ID:?Set TASK_ID}" \
  -H "Authorization: Bearer ${CLIPRELAY_API_KEY:?Set CLIPRELAY_API_KEY}"
```

## Pricing and scope

Estimates use [public retail rates](https://cliprelayai.com/v1/cliprelay-pricing) checked on **2026-12-07**. Video USD = seconds × rate at the chosen resolution. Stills use the price of one image. Extra takes and reference inputs can change the bill. Check the calculator before submitting. See the [API schema](https://cliprelayai.com/openapi.json) for optional fields.

These are text-only creative briefs. Showcases link to the general gallery. The examples were checked for request structure and pricing without paid renders. Verify product geometry, likeness, claims and usage rights before publishing. Add final logos and type in your editor.

## Shot index

### [Vertical product videos](prompts/ecommerce-product-videos.md)

Shot | Model | Format | Estimated USD
--- | --- | --- | ---:
[Sole compression](prompts/ecommerce-product-videos.md#sole-compression) | Kling 4.0 | 9:16 · 1080p · 5 s | $0.94
[Iced tea pour](prompts/ecommerce-product-videos.md#iced-tea-pour) | Seedance 2.5 | 9:16 · 720p · 5 s | $0.9
[Lamp dimmer demo](prompts/ecommerce-product-videos.md#lamp-dimmer-demo) | Wan 3.0 | 9:16 · 1080p · 5 s | $0.55
[Magnetic bag clasp](prompts/ecommerce-product-videos.md#magnetic-bag-clasp) | Kling 4.0 | 9:16 · 720p · 5 s | $0.628
[Serum texture test](prompts/ecommerce-product-videos.md#serum-texture-test) | Seedance 2.5 | 9:16 · 1080p · 5 s | $2.35
[Packing cube reveal](prompts/ecommerce-product-videos.md#packing-cube-reveal) | Wan 3.0 | 9:16 · 720p · 5 s | $0.26
[Pepper mill in use](prompts/ecommerce-product-videos.md#pepper-mill-in-use) | Kling 4.0 | 9:16 · 1080p · 5 s | $0.94
[Glaze reveal](prompts/ecommerce-product-videos.md#glaze-reveal) | Wan 3.0 | 9:16 · 720p · 5 s | $0.26
[Scarf styling demo](prompts/ecommerce-product-videos.md#scarf-styling-demo) | Seedance 2.5 | 9:16 · 1080p · 5 s | $2.35
[Spice bottle shadow](prompts/ecommerce-product-videos.md#spice-bottle-shadow) | Wan 3.0 | 9:16 · 720p · 5 s | $0.26

### [Cinematic short films](prompts/cinematic-short-films.md)

Shot | Model | Format | Estimated USD
--- | --- | --- | ---:
[Forest threshold](prompts/cinematic-short-films.md#forest-threshold) | Seedance 2.5 | 16:9 · 1080p · 8 s | $3.76
[The second set of footsteps](prompts/cinematic-short-films.md#the-second-set-of-footsteps) | Kling 4.0 | 16:9 · 1080p · 8 s | $1.504
[Canyon wreck](prompts/cinematic-short-films.md#canyon-wreck) | Wan 3.0 | 16:9 · 1080p · 8 s | $0.88
[River crossing](prompts/cinematic-short-films.md#river-crossing) | Wan 3.0 | 16:9 · 1080p · 8 s | $0.88
[Basalt coast](prompts/cinematic-short-films.md#basalt-coast) | Kling 4.0 | 16:9 · 1080p · 8 s | $1.504
[Fjord breach](prompts/cinematic-short-films.md#fjord-breach) | Seedance 2.5 | 16:9 · 1080p · 8 s | $3.76
[Last train home](prompts/cinematic-short-films.md#last-train-home) | Wan 3.0 | 16:9 · 1080p · 8 s | $0.88
[Backstage cue](prompts/cinematic-short-films.md#backstage-cue) | Kling 4.0 | 16:9 · 1080p · 8 s | $1.504
[The empty seat](prompts/cinematic-short-films.md#the-empty-seat) | Seedance 2.5 | 16:9 · 1080p · 8 s | $3.76

### [Commercial photography](prompts/commercial-photography.md)

Shot | Model | Format | Estimated USD
--- | --- | --- | ---:
[Amber serum campaign](prompts/commercial-photography.md#amber-serum-campaign) | Seedream 5.5 | 3:4 · 2K | $0.017
[Walnut apartment listing](prompts/commercial-photography.md#walnut-apartment-listing) | Nano Banana Pro | 16:9 · 4K | $0.034
[Embroidered collar portrait](prompts/commercial-photography.md#embroidered-collar-portrait) | Seedream 5.5 | 3:4 · 2K | $0.017
[Detective pitch board](prompts/commercial-photography.md#detective-pitch-board) | Nano Banana Pro | 1:1 · 2K | $0.03
[Coastal resort banner](prompts/commercial-photography.md#coastal-resort-banner) | Seedream 5.5 | 16:9 · 2K | $0.017
[Machined watch detail](prompts/commercial-photography.md#machined-watch-detail) | Nano Banana Pro | 1:1 · 4K | $0.034
[Pear harvest poster](prompts/commercial-photography.md#pear-harvest-poster) | Seedream 5.5 | 9:16 · 2K | $0.017
[Founder profile](prompts/commercial-photography.md#founder-profile) | Nano Banana Pro | 3:4 · 2K | $0.03
[Coffee subscription flat lay](prompts/commercial-photography.md#coffee-subscription-flat-lay) | Seedream 5.5 | 1:1 · 2K | $0.017
[Night race key art](prompts/commercial-photography.md#night-race-key-art) | Nano Banana Pro | 9:16 · 4K | $0.034

### [480p drafts to 1080p finals](prompts/480p-draft-to-1080p-recipes.md)

Shot | Model | Format | Estimated USD
--- | --- | --- | ---:
[Perfume orbit](prompts/480p-draft-to-1080p-recipes.md#perfume-orbit) | Wan 3.0 | 9:16 · 480p → 1080p · 5 s | $0.665 pair
[Bakery pull-apart](prompts/480p-draft-to-1080p-recipes.md#bakery-pull-apart) | Seedance 2.5 | 9:16 · 480p → 1080p · 5 s | $2.78 pair
[Station reveal](prompts/480p-draft-to-1080p-recipes.md#station-reveal) | Wan 3.0 | 16:9 · 480p → 1080p · 5 s | $0.665 pair
[Curtain sunrise](prompts/480p-draft-to-1080p-recipes.md#curtain-sunrise) | Seedance 2.5 | 16:9 · 480p → 1080p · 5 s | $2.78 pair

## Contribute

Fork the library and add a shot under the closest category. Match the existing heading, blockquote, metadata and JSON format. Link the shot in the index. Include a visible criterion for choosing a draft. For a price refresh, update the dated rates in the validator and all affected estimates together.

Run **python scripts/validate.py** from a clean checkout with Python 3.9+ (standard library only). The offline check enforces the collection's parameter subset, compares per-shot prices and recipe totals, and scans text files for common credential patterns. Review changes manually for sensitive data too. Never commit credentials, private reference URLs or generated customer assets.

## License

[MIT](LICENSE) covers the prompts and code. Generated media is subject to the applicable service terms and third-party rights.
