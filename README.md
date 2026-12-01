<div align="center">
  <img src="bonkura-mark.svg" alt="Bonkura botanical mark" width="112" />
  <h1>Bonkura Botanical System</h1>
  <p><strong>A warm, photo-derived design system where bonsai structure meets sakura softness.</strong></p>
  <p>
    <a href="https://github.com/temurbek2310/bonkura-design"><img src="https://img.shields.io/badge/status-design--ready-3F5F45?style=flat-square" alt="Status: design ready" /></a>
    <a href="https://github.com/temurbek2310/bonkura-design/tree/main"><img src="https://img.shields.io/badge/assets-15-D9849C?style=flat-square" alt="15 assets" /></a>
    <a href="https://github.com/temurbek2310/bonkura-design/blob/main/bonkura-tokens.json"><img src="https://img.shields.io/badge/tokens-JSON%20%2B%20CSS-8A674C?style=flat-square" alt="JSON and CSS tokens" /></a>
    <a href="https://github.com/temurbek2310/bonkura-design/commits/main"><img src="https://img.shields.io/github/last-commit/temurbek2310/bonkura-design?style=flat-square&color=71815D" alt="Last commit" /></a>
  </p>
</div>

<p align="center">
  <img src="bonkura-sakura-bonsai-hero.png" alt="Sakura bonsai hero artwork" width="100%" />
</p>

> **Bonkura in one line:** keep the green canopy as the anchor, then let pink blossoms punctuate the rhythm.

## The idea

Bonkura is a reusable, design-only foundation derived from two source photographs — `bonsai.jpg` and `sakura.jpg`. It turns that visual contrast into a compact system: paper-cream surfaces, forest-green structure, sakura-pink accents, warm earth details, thick dark outlines and offset hard shadows.

The result is intentionally editorial rather than ornamental: decorative assets frame the content, tokens keep the system consistent, and the hero imagery carries the emotional weight.

## A quick visual tour

<table>
  <tr>
    <td width="50%" align="center">
      <img src="bonkura-botanical-blend.png" alt="Botanical blend showing a bonsai with pink blossoms" width="100%" />
      <br /><sub><strong>Botanical blend</strong><br />The balanced, photographic direction.</sub>
    </td>
    <td width="50%" align="center">
      <img src="bonkura-palette.svg" alt="Bonkura botanical color palette" width="100%" />
      <br /><sub><strong>Palette board</strong><br />The visual source of truth for color.</sub>
    </td>
  </tr>
</table>

## What is inside

| Layer | Files | Why it exists |
| --- | --- | --- |
| **Identity** | `bonkura-mark.svg` | A scalable mark combining a leaf gesture with a sakura bloom. |
| **Hero imagery** | `bonkura-sakura-bonsai-hero.png`, `bonkura-botanical-blend.png` | Two expressive directions: open editorial space and centered botanical focus. |
| **Decorative flora** | `floral-corner.png`, `floral-garland.png`, `floral-side.png`, `floral-sprig.png`, `floral-bloom.png` | Transparent overlays for corners, edges, cards and section breaks. |
| **Pattern** | `bonkura-botanical-pattern.svg` | A lightweight repeatable texture for backgrounds and dividers. |
| **System tokens** | `bonkura-tokens.json`, `bonkura-tokens.css` | Portable source-of-truth values for color, type, spacing, radius, shadow and motion. |
| **Documentation** | `GENERATED-ASSETS.md` | Transparency checks, intended use and placement rules for generated assets. |

## Palette, distilled

<p align="center">
  <img src="bonkura-palette.svg" alt="Bonkura palette board with ink, forest, sakura, blush and earth swatches" width="92%" />
</p>

| Role | Token | Value |
| --- | --- | --- |
| Primary ink | `--bonkura-ink` | `#24362C` |
| Structural green | `--bonkura-forest` | `#3F5F45` |
| Botanical support | `--bonkura-moss` | `#71815D` |
| Focal accent | `--bonkura-sakura` | `#D9849C` |
| Soft highlight | `--bonkura-blush` | `#F1C5D0` |
| Warm detail | `--bonkura-earth` | `#8A674C` |

## Use the tokens

Drop the CSS file into a consuming site and build on the variables instead of copying raw values into components:

```html
<link rel="stylesheet" href="bonkura-tokens.css" />
```

```css
.card {
  background: var(--bonkura-surface);
  border: var(--bonkura-border-medium) solid var(--bonkura-ink);
  border-radius: var(--bonkura-radius-card);
  box-shadow: var(--bonkura-shadow-card);
  color: var(--bonkura-ink);
}

.card__action {
  background: var(--bonkura-sakura);
  color: var(--bonkura-ink);
}
```

For a JSON-first pipeline, read `bonkura-tokens.json` and map the values into your framework’s theme object. The JSON and CSS files are designed to stay in sync.

## Decoration rules

The floral files are transparent layers, not content backgrounds. Place them behind a readable content layer with `pointer-events: none` and `aria-hidden="true"`:

```html
<section class="bonkura-paper-surface">
  <img class="bonkura-decoration bonkura-decoration-corner"
       src="floral-corner.png"
       alt=""
       aria-hidden="true" />
  <div class="bonkura-content-layer">
    <!-- content stays above the decoration -->
  </div>
</section>
```

- Keep `floral-corner.png` and `floral-garland.png` for wide hero compositions.
- Use `floral-sprig.png` for cards, callouts and compact section accents.
- Reserve `floral-side.png` for page edges; hide it first on small screens.
- Use `floral-bloom.png` as a quiet focal detail, never as a logo replacement.
- Preserve contrast: decorations should sit behind content at roughly `0.38–0.76` opacity.

## Source direction

The original photographs remain in the repository as visual references. The generated directions reinterpret them rather than replacing the source material:

<p align="center">
  <img src="bonsai.jpg" alt="Original bonsai reference photograph" width="48%" />
  <img src="sakura.jpg" alt="Original sakura reference photograph" width="48%" />
</p>

## Repository map

```text
bonkura-design/
├── bonkura-mark.svg                 # identity mark
├── bonkura-botanical-pattern.svg    # repeatable botanical texture
├── bonkura-palette.svg              # editable palette board
├── bonkura-*-hero.png               # hero directions
├── floral-*.png                     # transparent decorative overlays
├── bonkura-tokens.json              # design-token source of truth
├── bonkura-tokens.css               # ready-to-import CSS variables
└── GENERATED-ASSETS.md               # asset inventory and placement rules
```

## Notes

This repository is intentionally design-only. It contains no app shell, authentication, router or API layer. Import the tokens and assets into the consuming product without changing the original source photos or logo mark.

See [`GENERATED-ASSETS.md`](GENERATED-ASSETS.md) for transparency checks and detailed placement guidance.

<div align="center">
  <sub>Made with restraint: green first, blossom second.</sub>
</div>
