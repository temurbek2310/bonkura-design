<div align="center">
  <h1>Bonkura Botanical System</h1>
  <p><strong>A warm, photo-derived design system where bonsai structure meets sakura softness.</strong></p>
  <p>
    <a href="https://github.com/temurbek2310/bonkura-design"><img src="https://img.shields.io/badge/status-design--ready-3F5F45?style=flat-square" alt="Status: design ready" /></a>
    <a href="https://github.com/temurbek2310/bonkura-design/tree/futuristic-tech/assets/futuristic-tech"><img src="https://img.shields.io/badge/assets-19-D9849C?style=flat-square" alt="19 visual assets" /></a>
    <a href="https://github.com/temurbek2310/bonkura-design/blob/main/tokens/bonkura-tokens.json"><img src="https://img.shields.io/badge/tokens-JSON%20%2B%20CSS-8A674C?style=flat-square" alt="JSON and CSS tokens" /></a>
    <a href="https://github.com/temurbek2310/bonkura-design/commits/main"><img src="https://img.shields.io/github/last-commit/temurbek2310/bonkura-design?style=flat-square&color=71815D" alt="Last commit" /></a>
  </p>
</div>

<p align="center">
  <img src="assets/hero/bonkura-sakura-bonsai-hero.png" alt="Sakura bonsai hero artwork" width="100%" />
</p>

> **Bonkura in one line:** keep the green canopy as the anchor, then let pink blossoms punctuate the rhythm.

## The idea

Bonkura is a reusable, design-only foundation derived from two source photographs — `assets/references/bonsai.jpg` and `assets/references/sakura.jpg`. It turns that visual contrast into a compact system: paper-cream surfaces, forest-green structure, sakura-pink accents, warm earth details, thick dark outlines and offset hard shadows.

The result is intentionally editorial rather than ornamental: decorative assets frame the content, tokens keep the system consistent, and the hero imagery carries the emotional weight.

## A quick visual tour

<table>
  <tr>
    <td width="50%" align="center">
      <img src="assets/hero/bonkura-sakura-bonsai-hero.png" alt="Sakura bonsai hero artwork" width="100%" />
      <br /><sub><strong>Sakura bonsai hero</strong><br />The open editorial direction.</sub>
    </td>
    <td width="50%" align="center">
      <img src="assets/floral/floral-garland.png" alt="Transparent floral garland asset" width="100%" />
      <br /><sub><strong>Floral overlays</strong><br />Transparent accents for framing content.</sub>
    </td>
  </tr>
</table>

## What is inside

| Layer | Files | Why it exists |
| --- | --- | --- |
| **Hero imagery** | `assets/hero/bonkura-sakura-bonsai-hero.png` | Open editorial artwork with generous negative space. |
| **Decorative flora** | `assets/floral/*.png` | Transparent overlays for corners, edges, cards and section breaks. |
| **Futuristic tech flora** | `assets/futuristic-tech/` | Sakura-pink bonsai branches with cyan/magenta circuit traces for responsive screen-edge placement. |
| **System tokens** | `tokens/bonkura-tokens.json`, `tokens/bonkura-tokens.css` | Portable source-of-truth values for color, type, spacing, radius, shadow and motion. |
| **Documentation** | `docs/GENERATED-ASSETS.md` | Transparency checks, intended use and placement rules for generated assets. |

## Palette, distilled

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
<link rel="stylesheet" href="tokens/bonkura-tokens.css" />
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

For a JSON-first pipeline, read `tokens/bonkura-tokens.json` and map the values into your framework’s theme object. The JSON and CSS files are designed to stay in sync.

## Decoration rules

The floral files are transparent layers, not content backgrounds. Place them behind a readable content layer with `pointer-events: none` and `aria-hidden="true"`:

```html
<section class="bonkura-paper-surface">
  <img class="bonkura-decoration bonkura-decoration-corner"
       src="assets/floral/floral-corner.png"
       alt=""
       aria-hidden="true" />
  <div class="bonkura-content-layer">
    <!-- content stays above the decoration -->
  </div>
</section>
```

- Keep `assets/floral/floral-corner.png` and `assets/floral/floral-garland.png` for wide hero compositions.
- Use `assets/floral/floral-sprig.png` for cards, callouts and compact section accents.
- Reserve `assets/floral/floral-side.png` for page edges; hide it first on small screens.
- Use `assets/floral/floral-bloom.png` as a quiet focal detail, never as a logo replacement.
- Preserve contrast: decorations should sit behind content at roughly `0.38–0.76` opacity.

## Futuristic-tech branch pack

The `assets/futuristic-tech/` module keeps the bonsai trunk and branch language, then shifts the canopy toward sakura pink with restrained neon circuitry. It includes a creative `Future Garden` hero composition plus top-left, top-right, bottom-left, bottom-right and vertical side-rail placements in both transparent PNG and SVG-overlay formats.

<p align="center">
  <img src="assets/futuristic-tech/hero/bonkura-future-garden-hero.png" alt="Futuristic Bonkura hero with neon sakura bonsai and holographic orbit" width="100%" />
</p>

See [`assets/futuristic-tech/README.md`](assets/futuristic-tech/README.md) for the position map, responsive CSS example and deterministic rebuild command.

## Source direction

The original photographs remain in the repository as visual references. The generated directions reinterpret them rather than replacing the source material:

<p align="center">
  <img src="assets/references/bonsai.jpg" alt="Original bonsai reference photograph" width="48%" />
  <img src="assets/references/sakura.jpg" alt="Original sakura reference photograph" width="48%" />
</p>

## Repository map

```text
bonkura-design/
├── assets/
│   ├── hero/                        # editorial hero artwork
│   ├── floral/                      # transparent decorative overlays
│   ├── futuristic-tech/             # responsive neon sakura branch pack
│   └── references/                  # source photography
├── tokens/
│   ├── bonkura-tokens.json          # design-token source of truth
│   └── bonkura-tokens.css           # ready-to-import CSS variables
└── docs/
    └── GENERATED-ASSETS.md          # asset inventory and placement rules
```

## Notes

This repository is intentionally design-only. It contains no app shell, authentication, router or API layer. Import the tokens and assets into the consuming product without changing the original source photos.

See [`docs/GENERATED-ASSETS.md`](docs/GENERATED-ASSETS.md) for transparency checks and detailed placement guidance.

<div align="center">
  <sub>Made with restraint: green first, blossom second.</sub>
</div>
