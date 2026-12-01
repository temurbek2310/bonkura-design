# Bonkura Botanical System

[![Design only](https://img.shields.io/badge/scope-design--only-3F5F45.svg)](./README.md)
[![Asset library](https://img.shields.io/badge/type-asset%20library-D9849C.svg)](./GENERATED-ASSETS.md)
[![Transparent PNGs](https://img.shields.io/badge/transparent%20PNGs-5-F1C5D0.svg)](./GENERATED-ASSETS.md)
[![SVG assets](https://img.shields.io/badge/SVG%20assets-3-8A674C.svg)](./README.md#brand-and-system-svgs)
[![Pull request](https://img.shields.io/badge/PR-%231-24362C.svg)](https://github.com/temurbek2310/bonkura-design/pull/1)

Bonkura is a reusable, design-only botanical direction derived from the two original source photographs in this repository: [`bonsai.jpg`](./bonsai.jpg) and [`sakura.jpg`](./sakura.jpg). The system keeps the bonsai's sculptural trunk and forest-green botanical structure as the anchor, then introduces sakura-pink blossoms as a controlled editorial accent.

The visual language is warm retro-botanical rather than ornamental: cream paper surfaces, forest and moss greens, sakura pink, warm earth details, dark ink outlines, subtle grain, and restrained offset shadows. The generated floral assets are intended to be composited around real content, never used to compete with navigation, forms, or typography.

![Bonkura sakura bonsai hero](./bonkura-sakura-bonsai-hero.png)

## Repository scope

This repository is intentionally **design-only**. It contains source photography, generated visual assets, brand SVGs, palette references, and platform-neutral design tokens. It does not contain an app shell, authentication, router, API, page components, package manager, or build pipeline. Consuming websites can import the assets and tokens without altering the original source photos or logo mark.

## Root asset map

### Original source photography

| File | Format / dimensions | Role |
|---|---|---|
| [`bonsai.jpg`](./bonsai.jpg) | JPEG · 1280 × 853 | Original bonsai reference; provides the twisted trunk, canopy silhouette, forest-green structure, and earth/ceramic warmth. |
| [`sakura.jpg`](./sakura.jpg) | JPEG · 740 × 493 | Original sakura reference; provides blossom shape, pink tonal range, branch rhythm, and floral detail. |

The source photographs are preserved unchanged. They are references and brand-origin assets, not disposable inputs.

### Generated hero and photography-led visuals

| File | Format / dimensions | Role |
|---|---|---|
| [`bonkura-botanical-blend.png`](./bonkura-botanical-blend.png) | RGB PNG · 2496 × 1664 | Earlier hybrid botanical hero direction using both source-photo influences. Useful for editorial sections, moodboards, or alternate hero exploration. |
| [`bonkura-sakura-bonsai-hero.png`](./bonkura-sakura-bonsai-hero.png) | RGB PNG · 2816 × 1584 | Current wide hero direction. Keeps the bonsai's recognizable structure while replacing green foliage with sakura-pink blossoms. Intentionally opaque for hero use. |

### Generated transparent floral overlays

Each overlay is an individual PNG with a real RGBA alpha channel, clean edges, complete subject silhouette, and transparent padding. They are designed for reuse across hero corners, cards, section dividers, public pages, and editorial surfaces.

| File | Format / dimensions | Recommended use |
|---|---|---|
| [`floral-corner.png`](./floral-corner.png) | RGBA PNG · 2048 × 2048 | Large diagonal spray in a desktop hero or upper page corner. Keep the dense floral mass away from text. |
| [`floral-sprig.png`](./floral-sprig.png) | RGBA PNG · 2496 × 1664 | Small, quiet accent near a card, section footer, empty state, or mobile-safe edge. |
| [`floral-side.png`](./floral-side.png) | RGBA PNG · 1664 × 2496 | Curved vertical branch on a page edge or beside a sidebar. Hide or reduce first on narrow screens. |
| [`floral-garland.png`](./floral-garland.png) | RGBA PNG · 3136 × 1344 | Wide top decoration. Its center is intentionally open for a heading or navigation-safe area. |
| [`floral-bloom.png`](./floral-bloom.png) | RGBA PNG · 2048 × 2048 | Individual asymmetric bloom for a section ending, card corner, or low-opacity accent. |

### Brand and system SVGs

| File | Role |
|---|---|
| [`bonkura-mark.svg`](./bonkura-mark.svg) | Scalable Bonkura mark combining a bonsai leaf gesture, warm branch line, and sakura bloom. Use as the identity mark; do not replace it with generated typography. |
| [`bonkura-botanical-pattern.svg`](./bonkura-botanical-pattern.svg) | Reusable transparent botanical pattern for hero corners, cards, section dividers, and low-opacity background decoration. |
| [`bonkura-palette.svg`](./bonkura-palette.svg) | Editable visual palette board showing the primary color roles and source-photo color notes. |

### Design tokens and documentation

| File | Role |
|---|---|
| [`bonkura-tokens.json`](./bonkura-tokens.json) | Source-of-truth token data: color roles, borders, radii, shadows, typography, spacing, and motion. |
| [`bonkura-tokens.css`](./bonkura-tokens.css) | CSS custom properties plus paper-surface, content-layer, focus, decoration, responsive, and reduced-motion utilities. |
| [`GENERATED-ASSETS.md`](./GENERATED-ASSETS.md) | Generated asset inventory, intended placement, alpha/transparency requirements, and source-protection rules. |
| `README.md` | This repository guide and integration reference. |

## Visual direction

### Art direction

- Painterly vintage botanical editorial style.
- Soft analog grain and paper-like warmth, used sparingly.
- Bonsai silhouette and forest green remain the structural anchor.
- Sakura pink is a focal accent for blossoms, actions, and selected states.
- Cream canvas and paper surfaces preserve readability and reduce visual noise.
- Warm earth supports branches, ceramic/trunk references, and secondary details.
- Dark ink and forest tones provide hierarchy, contrast, and outline definition.
- Decorative assets stay behind the content layer and never become interaction targets.

### Color roles

| Token | Value | Role |
|---|---|---|
| `--bonkura-canvas` | `#F3EEE6` | Warm cream page canvas |
| `--bonkura-surface` | `#FFF9F2` | Paper card and form surface |
| `--bonkura-surface-deep` | `#E8DED2` | Secondary surface and subtle section separation |
| `--bonkura-ink` | `#24362C` | Primary text, outlines, and high-contrast hierarchy |
| `--bonkura-forest` | `#3F5F45` | Primary foliage and structural accent |
| `--bonkura-moss` | `#71815D` | Secondary foliage and muted support |
| `--bonkura-sakura` | `#D9849C` | Blossom accent, CTA, active, and selected states |
| `--bonkura-blush` | `#F1C5D0` | Soft floral field and highlight |
| `--bonkura-earth` | `#8A674C` | Branch, trunk, ceramic, and warm detail |
| `--bonkura-shadow` | `#314539` | Offset hard shadow color |

Use forest and ink for primary hierarchy. Use sakura for focal actions and active states, not as a full-page background. Use blush as a supporting field, and ensure all text remains readable against the selected surface.

## Typography, shape, and depth

The token system uses:

- Display: `DM Serif Display`, with `Georgia` fallback.
- Interface: `DM Sans`, with system sans-serif fallback.
- Technical labels: `DM Mono`, with system monospace fallback.
- Card radius: `14px`.
- Button radius: `9px`.
- Pill radius: `999px`.
- Medium and thick borders: `2px` and `3px`.
- Offset shadows: `2px 2px`, `5px 5px`, and `8px 8px` hard shadows in `--bonkura-shadow`.

The combination should feel tactile and editorial without becoming noisy or retro-gimmicky.

## Integration

### CSS tokens

Import the token file from a consuming stylesheet:

```css
@import url("./bonkura-tokens.css");

.page {
  color: var(--bonkura-ink);
  background: var(--bonkura-canvas);
  font-family: var(--bonkura-font-sans);
}

.card {
  color: var(--bonkura-ink);
  background: var(--bonkura-surface);
  border: var(--bonkura-border-medium) solid var(--bonkura-ink);
  border-radius: var(--bonkura-radius-card);
  box-shadow: var(--bonkura-shadow-card);
}
```

The JSON file can be used as a platform-neutral source for a token pipeline. Keep the JSON and CSS values synchronized when adapting the system to another framework.

### Decorative overlay pattern

Use a low visual layer and keep the decoration non-interactive:

```html
<div class="bonkura-surface">
  <img
    class="bonkura-decoration bonkura-decoration-corner"
    src="/assets/floral-corner.png"
    alt=""
    aria-hidden="true"
  />
  <main class="bonkura-content-layer">
    <!-- readable content stays above the decoration -->
  </main>
</div>
```

Recommended rules:

- Add `pointer-events: none`, `user-select: none`, and `aria-hidden="true"` to decorative images.
- Keep decoration below navigation, content, modals, and toast layers.
- Use the corner spray on desktop, then reduce opacity and size on mobile.
- Use the side branch and individual bloom only where they do not compete with text or controls.
- Preserve a clear text-safe area around headings, forms, CTAs, and navigation.
- Never use a transparent floral asset as a replacement for the Bonkura logo mark.

### Responsive behavior

The included responsive utilities hide the side and bloom layers below `768px` and reduce the corner decoration. For narrow layouts, keep only the most useful corner or sprig accent. If the decoration reduces reading contrast, move it away from the content or remove it entirely.

The token file also includes a `prefers-reduced-motion: reduce` rule so consuming interfaces can retain the visual language without unnecessary motion.

## Transparency and QA

Generated overlays were validated as follows:

- `floral-corner.png`: RGBA PNG, 2048 × 2048, alpha range `0–255`.
- `floral-sprig.png`: RGBA PNG, 2496 × 1664, alpha range `0–255`.
- `floral-side.png`: RGBA PNG, 1664 × 2496, alpha range `0–255`.
- `floral-garland.png`: RGBA PNG, 3136 × 1344, alpha range `0–255`.
- `floral-bloom.png`: RGBA PNG, 2048 × 2048, alpha range `0–255`.
- `bonkura-sakura-bonsai-hero.png`: opaque RGB PNG, intentionally used as a hero visual.
- Existing SVG assets parse as valid XML.
- `git diff --check` passed for the design changes.

The repository does not have a production build or lint command because it is an asset and token library rather than an executable web application.

## Source and generation notes

The generated hero and floral overlays were created from the repository's own bonsai and sakura photographs as visual references. The generated set follows the existing Bonkura palette and preserves the original brand mark, source photographs, palette board, and botanical pattern. No external reference repository or copied source files are included.

The experimental `bonkura-botanical-orbit.svg` was intentionally removed during review and is not part of the current system.

## License and usage

No license file is currently included in this repository. Confirm the intended licensing and distribution terms before publishing these assets outside the project or embedding them in a commercial product.
