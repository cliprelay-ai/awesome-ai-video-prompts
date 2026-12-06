# 480p drafts to 1080p finals

[Shot index and API instructions](../README.md) · Estimated retail USD, 2026-12-07

Run the first body and judge the action at playback speed. Change one cue per draft. Copy any winning edits into the second body before submitting. The final is a fresh generation and can differ in framing, timing and identity. Budget = draft count × draft price + final price.

## Perfume orbit

> Arc slowly from straight ahead to a three-quarter view of a square clear perfume bottle on slate. Keep the bottle centered and the cap level. A narrow reflection slides across one bevel while the front stays transparent. Settle before the far edge disappears.

### Draft

[Wan 3.0](https://cliprelayai.com/models/wan-3.0) · 9:16 · 480p · 5 s · **$0.115** · [Showcases](https://cliprelayai.com/showcases)

`POST /v1/video/generations`

```json
{
  "model": "wan-3.0",
  "aspect_ratio": "9:16",
  "resolution": "480p",
  "duration": 5,
  "prompt": "Arc slowly from straight ahead to a three-quarter view of a square clear perfume bottle on slate. Keep the bottle centered and the cap level. A narrow reflection slides across one bevel while the front stays transparent. Settle before the far edge disappears."
}
```

**Review** · Reject takes where the cap drifts or the reflection hides the front. Shorten the arc if needed. At 1080p inspect the glass edges for doubled outlines.

### Final

[Wan 3.0](https://cliprelayai.com/models/wan-3.0) · 9:16 · 1080p · 5 s · **$0.55** · [Showcases](https://cliprelayai.com/showcases)

`POST /v1/video/generations`

```json
{
  "model": "wan-3.0",
  "aspect_ratio": "9:16",
  "resolution": "1080p",
  "duration": 5,
  "prompt": "Arc slowly from straight ahead to a three-quarter view of a square clear perfume bottle on slate. Keep the bottle centered and the cap level. A narrow reflection slides across one bevel while the front stays transparent. Settle before the far edge disappears."
}
```

One draft + one final = **$0.665**

## Bakery pull-apart

> Frame two hands holding a warm brioche above a bakery counter. Pull the halves slowly apart until fine strands stretch across the gap. Keep the camera locked and the torn center in focus. Backlight the steam against the dark oven and pause with both halves visible.

### Draft

[Seedance 2.5](https://cliprelayai.com/models/seedance-2.5) · 9:16 · 480p · 5 s · **$0.43** · [Showcases](https://cliprelayai.com/showcases)

`POST /v1/video/generations`

```json
{
  "model": "seedance-2.5",
  "aspect_ratio": "9:16",
  "resolution": "480p",
  "duration": 5,
  "prompt": "Frame two hands holding a warm brioche above a bakery counter. Pull the halves slowly apart until fine strands stretch across the gap. Keep the camera locked and the torn center in focus. Backlight the steam against the dark oven and pause with both halves visible."
}
```

**Review** · Choose a pull that opens at the center and stays inside the crop. Check finger continuity and crumb texture on the final render.

### Final

[Seedance 2.5](https://cliprelayai.com/models/seedance-2.5) · 9:16 · 1080p · 5 s · **$2.35** · [Showcases](https://cliprelayai.com/showcases)

`POST /v1/video/generations`

```json
{
  "model": "seedance-2.5",
  "aspect_ratio": "9:16",
  "resolution": "1080p",
  "duration": 5,
  "prompt": "Frame two hands holding a warm brioche above a bakery counter. Pull the halves slowly apart until fine strands stretch across the gap. Keep the camera locked and the torn center in focus. Backlight the steam against the dark oven and pause with both halves visible."
}
```

One draft + one final = **$2.78**

## Station reveal

> Slide right from behind a tiled column to reveal a traveler standing alone under a station clock. Keep the camera level and the traveler still. A departing train blurs behind the figure. Stop with the column just outside the frame and the traveler on the left third.

### Draft

[Wan 3.0](https://cliprelayai.com/models/wan-3.0) · 16:9 · 480p · 5 s · **$0.115** · [Showcases](https://cliprelayai.com/showcases)

`POST /v1/video/generations`

```json
{
  "model": "wan-3.0",
  "aspect_ratio": "16:9",
  "resolution": "480p",
  "duration": 5,
  "prompt": "Slide right from behind a tiled column to reveal a traveler standing alone under a station clock. Keep the camera level and the traveler still. A departing train blurs behind the figure. Stop with the column just outside the frame and the traveler on the left third."
}
```

**Review** · Check when the column clears the face. Adjust the starting position if the reveal comes too late. Inspect tile lines and the silhouette at full size.

### Final

[Wan 3.0](https://cliprelayai.com/models/wan-3.0) · 16:9 · 1080p · 5 s · **$0.55** · [Showcases](https://cliprelayai.com/showcases)

`POST /v1/video/generations`

```json
{
  "model": "wan-3.0",
  "aspect_ratio": "16:9",
  "resolution": "1080p",
  "duration": 5,
  "prompt": "Slide right from behind a tiled column to reveal a traveler standing alone under a station clock. Keep the camera level and the traveler still. A departing train blurs behind the figure. Stop with the column just outside the frame and the traveler on the left third."
}
```

One draft + one final = **$0.665**

## Curtain sunrise

> From inside a coastal hotel room, push gently toward a gap in two linen curtains. A breeze widens the gap to reveal a strip of sunlit sea. Keep the window frame vertical and retain detail in the bright water. End before the camera reaches the sill.

### Draft

[Seedance 2.5](https://cliprelayai.com/models/seedance-2.5) · 16:9 · 480p · 5 s · **$0.43** · [Showcases](https://cliprelayai.com/showcases)

`POST /v1/video/generations`

```json
{
  "model": "seedance-2.5",
  "aspect_ratio": "16:9",
  "resolution": "480p",
  "duration": 5,
  "prompt": "From inside a coastal hotel room, push gently toward a gap in two linen curtains. A breeze widens the gap to reveal a strip of sunlit sea. Keep the window frame vertical and retain detail in the bright water. End before the camera reaches the sill."
}
```

**Review** · Pick a reveal with a level horizon and visible water at the end. Check the final take for clipped highlights and flicker along the curtain hems.

### Final

[Seedance 2.5](https://cliprelayai.com/models/seedance-2.5) · 16:9 · 1080p · 5 s · **$2.35** · [Showcases](https://cliprelayai.com/showcases)

`POST /v1/video/generations`

```json
{
  "model": "seedance-2.5",
  "aspect_ratio": "16:9",
  "resolution": "1080p",
  "duration": 5,
  "prompt": "From inside a coastal hotel room, push gently toward a gap in two linen curtains. A breeze widens the gap to reveal a strip of sunlit sea. Keep the window frame vertical and retain detail in the bright water. End before the camera reaches the sill."
}
```

One draft + one final = **$2.78**
