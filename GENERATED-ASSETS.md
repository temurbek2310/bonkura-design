# Generated Bonkura assets

These assets extend the photo-derived Bonkura botanical system using `bonsai.jpg` and `sakura.jpg` as visual references. The repository keeps the generated hero and transparent floral overlays as the active asset set. The bonsai silhouette remains the structural anchor; sakura pink replaces the original green canopy in the generated hero direction.

| File | Format | Intended use | Transparency |
|---|---|---|---|
| `bonkura-sakura-bonsai-hero.png` | PNG, wide hero image | Opaque hero/editorial visual with sakura blossoms on the bonsai | Opaque by design |
| `floral-corner.png` | PNG, square | Large diagonal corner spray for desktop hero/page edges | True RGBA alpha |
| `floral-sprig.png` | PNG, landscape | Small card, section or mobile accent | True RGBA alpha |
| `floral-side.png` | PNG, portrait | Curved vertical branch along a page edge | True RGBA alpha |
| `floral-garland.png` | PNG, wide | Top-of-page garland with open center | True RGBA alpha |
| `floral-bloom.png` | PNG, square | Individual asymmetric bloom accent | True RGBA alpha |
| `bonkura-botanical-orbit.svg` | SVG | Lightweight scalable decorative orbit/branch overlay | Transparent SVG canvas |

## Placement rules

Use decorative assets behind content with `pointer-events: none`, `aria-hidden="true"`, and a low visual layer. Keep the corner and garland assets on wide screens; hide the side branch and bloom first below 768px. Never use a floral asset as a replacement for the logo or as a content background that reduces text contrast.

## Palette and source protection

The generated assets use the existing Bonkura palette: cream canvas `#F3EEE6`, paper `#FFF9F2`, forest `#3F5F45`, moss `#71815D`, sakura `#D9849C`, blush `#F1C5D0`, earth `#8A674C`, and ink `#24362C`. Original photographs and generated floral assets remain unchanged.
