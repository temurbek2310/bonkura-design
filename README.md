<div align="center">
  <h1>Bonkura Botanical System</h1>
  <p><strong>A warm botanical design system evolving into a futuristic sakura-tech visual language.</strong></p>
  <p>
    <a href="https://github.com/temurbek2310/bonkura-design"><img src="https://img.shields.io/badge/status-design--ready-3F5F45?style=flat-square" alt="Status: design ready" /></a>
    <a href="https://github.com/temurbek2310/bonkura-design/tree/main/assets"><img src="https://img.shields.io/badge/visual%20assets-21-D9849C?style=flat-square" alt="21 visual assets" /></a>
    <a href="https://github.com/temurbek2310/bonkura-design/tree/main/tokens"><img src="https://img.shields.io/badge/tokens-JSON%20%2B%20CSS-8A674C?style=flat-square" alt="JSON and CSS tokens" /></a>
    <a href="https://github.com/temurbek2310/bonkura-design/commits/main"><img src="https://img.shields.io/github/last-commit/temurbek2310/bonkura-design?style=flat-square&color=71815D" alt="Last commit" /></a>
  </p>
</div>

<p align="center">
  <img src="assets/futuristic-tech/hero/bonkura-future-garden-hero.png" alt="Future Garden hero: a neon sakura bonsai inside a holographic botanical orbit" width="100%" />
</p>

> **Bonkura in one line:** preserve the bonsai’s ancient structure, let sakura-pink foliage bloom, then connect it to a quiet futuristic interface.

## The idea

Bonkura is a reusable, design-only foundation derived from `assets/references/bonsai.jpg` and `assets/references/sakura.jpg`. The system starts with paper-cream surfaces, forest-green structure, sakura-pink accents, warm earth details, thick dark outlines and offset hard shadows. The latest `futuristic-tech` layer adds cyan/magenta circuitry without losing the original trunk and branch silhouette.

The repository contains **21 visual assets**, a portable token system, placement documentation and a deterministic derivative build script. There is no app shell, router, authentication or API layer.

## Asset catalog

Every visual asset is listed below with its exact path and intended job.

### 1. Hero imagery

| Asset | Format | Intended use |
| --- | --- | --- |
| [`assets/hero/bonkura-sakura-bonsai-hero.png`](assets/hero/bonkura-sakura-bonsai-hero.png) | PNG, 2816 × 1584 | Editorial hero with generous negative space and sakura bonsai focus. |
| [`assets/futuristic-tech/hero/bonkura-future-garden-hero.png`](assets/futuristic-tech/hero/bonkura-future-garden-hero.png) | PNG, 1600 × 900 | Ready-to-use futuristic hero with holographic orbit, reactive grid and interface traces. |
| [`assets/futuristic-tech/hero/bonkura-future-garden-hero.svg`](assets/futuristic-tech/hero/bonkura-future-garden-hero.svg) | SVG source | Editable hero composition source; references the transparent master branch. |

<p align="center">
  <img src="assets/hero/bonkura-sakura-bonsai-hero.png" alt="Classic sakura bonsai hero" width="49%" />
  <img src="assets/futuristic-tech/hero/bonkura-future-garden-hero.png" alt="Futuristic Future Garden hero" width="49%" />
</p>

### 2. Classic floral overlays

These five RGBA PNGs are lightweight decorative layers for paper surfaces, cards, hero edges and section dividers.

| Asset | Placement |
| --- | --- |
| [`assets/floral/floral-bloom.png`](assets/floral/floral-bloom.png) | Small focal bloom or quiet card detail. |
| [`assets/floral/floral-corner.png`](assets/floral/floral-corner.png) | Large diagonal corner spray for desktop hero/page edges. |
| [`assets/floral/floral-garland.png`](assets/floral/floral-garland.png) | Wide top-of-page garland with an open center. |
| [`assets/floral/floral-side.png`](assets/floral/floral-side.png) | Curved vertical branch along a page edge. |
| [`assets/floral/floral-sprig.png`](assets/floral/floral-sprig.png) | Compact card, section or mobile accent. |

<p align="center">
  <img src="assets/floral/floral-bloom.png" alt="Floral bloom overlay" width="18%" />
  <img src="assets/floral/floral-corner.png" alt="Floral corner overlay" width="18%" />
  <img src="assets/floral/floral-garland.png" alt="Floral garland overlay" width="28%" />
  <img src="assets/floral/floral-side.png" alt="Floral side overlay" width="18%" />
  <img src="assets/floral/floral-sprig.png" alt="Floral sprig overlay" width="18%" />
</p>

### 3. Futuristic-tech branch PNGs

The branch pack preserves the bonsai trunk and branch anatomy while shifting the foliage toward sakura pink with cyan/magenta neon traces. All six files are transparent RGBA PNGs.

| Asset | Screen position / role |
| --- | --- |
| [`assets/futuristic-tech/branches/branch-master.png`](assets/futuristic-tech/branches/branch-master.png) | Generated master composition used as the source for derivatives. |
| [`assets/futuristic-tech/branches/branch-top-left.png`](assets/futuristic-tech/branches/branch-top-left.png) | Branch entering from the upper-left corner. |
| [`assets/futuristic-tech/branches/branch-top-right.png`](assets/futuristic-tech/branches/branch-top-right.png) | Mirrored upper-right corner placement. |
| [`assets/futuristic-tech/branches/branch-bottom-left.png`](assets/futuristic-tech/branches/branch-bottom-left.png) | Lower-left footer or section-edge placement. |
| [`assets/futuristic-tech/branches/branch-bottom-right.png`](assets/futuristic-tech/branches/branch-bottom-right.png) | Mirrored lower-right footer or section-edge placement. |
| [`assets/futuristic-tech/branches/branch-side-rail.png`](assets/futuristic-tech/branches/branch-side-rail.png) | Tall vertical side rail for desktop or tablet layouts. |

<p align="center">
  <img src="assets/futuristic-tech/branches/branch-top-left.png" alt="Top-left futuristic sakura bonsai branch" width="31%" />
  <img src="assets/futuristic-tech/branches/branch-top-right.png" alt="Top-right futuristic sakura bonsai branch" width="31%" />
  <img src="assets/futuristic-tech/branches/branch-side-rail.png" alt="Vertical futuristic sakura bonsai side rail" width="20%" />
</p>
<p align="center">
  <img src="assets/futuristic-tech/branches/branch-bottom-left.png" alt="Bottom-left futuristic sakura bonsai branch" width="31%" />
  <img src="assets/futuristic-tech/branches/branch-bottom-right.png" alt="Bottom-right futuristic sakura bonsai branch" width="31%" />
</p>

### 4. Futuristic-tech SVG overlays

These five SVGs wrap the matching transparent PNG branch with lightweight vector circuit paths, luminous nodes and scalable placement geometry.

| SVG overlay | Matching PNG |
| --- | --- |
| [`assets/futuristic-tech/svg/branch-top-left.svg`](assets/futuristic-tech/svg/branch-top-left.svg) | [`branch-top-left.png`](assets/futuristic-tech/branches/branch-top-left.png) |
| [`assets/futuristic-tech/svg/branch-top-right.svg`](assets/futuristic-tech/svg/branch-top-right.svg) | [`branch-top-right.png`](assets/futuristic-tech/branches/branch-top-right.png) |
| [`assets/futuristic-tech/svg/branch-bottom-left.svg`](assets/futuristic-tech/svg/branch-bottom-left.svg) | [`branch-bottom-left.png`](assets/futuristic-tech/branches/branch-bottom-left.png) |
| [`assets/futuristic-tech/svg/branch-bottom-right.svg`](assets/futuristic-tech/svg/branch-bottom-right.svg) | [`branch-bottom-right.png`](assets/futuristic-tech/branches/branch-bottom-right.png) |
| [`assets/futuristic-tech/svg/branch-side-rail.svg`](assets/futuristic-tech/svg/branch-side-rail.svg) | [`branch-side-rail.png`](assets/futuristic-tech/branches/branch-side-rail.png) |

### 5. Source reference photographs

| Asset | Role |
| --- | --- |
| [`assets/references/bonsai.jpg`](assets/references/bonsai.jpg) | Original bonsai structure, trunk and foliage reference. |
| [`assets/references/sakura.jpg`](assets/references/sakura.jpg) | Original sakura blossom and pink color reference. |

<p align="center">
  <img src="assets/references/bonsai.jpg" alt="Original bonsai reference photograph" width="49%" />
  <img src="assets/references/sakura.jpg" alt="Original sakura reference photograph" width="49%" />
</p>

## Tokens and system files

| File | Purpose |
| --- | --- |
| [`tokens/bonkura-tokens.css`](tokens/bonkura-tokens.css) | Ready-to-import CSS custom properties and responsive decoration utilities. |
| [`tokens/bonkura-tokens.json`](tokens/bonkura-tokens.json) | Framework-agnostic source of truth for color, type, spacing, radius, shadow and motion. |
| [`docs/GENERATED-ASSETS.md`](docs/GENERATED-ASSETS.md) | Asset inventory, transparency checks, placement rules and palette protection notes. |
| [`assets/futuristic-tech/README.md`](assets/futuristic-tech/README.md) | Futuristic branch position map, CSS usage and pack-specific guidance. |
| [`scripts/build-futuristic-tech-assets.py`](scripts/build-futuristic-tech-assets.py) | Deterministically rebuilds the futuristic PNG derivatives and SVG overlays from the master branch. |

### Import the tokens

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

For a JSON-first pipeline, read `tokens/bonkura-tokens.json` and map the values into your framework’s theme object. The JSON and CSS token files are designed to stay in sync.

## Placement rules

Use decorative assets behind content with `pointer-events: none`, `aria-hidden="true"` and a low visual layer. Never use a floral asset as a content background that reduces text contrast.

```html
<section class="bonkura-paper-surface">
  <img class="bonkura-decoration bonkura-decoration-corner"
       src="assets/futuristic-tech/svg/branch-top-left.svg"
       alt=""
       aria-hidden="true" />
  <div class="bonkura-content-layer">
    <!-- content stays above the decoration -->
  </div>
</section>
```

```css
.bonkura-decoration {
  position: absolute;
  z-index: 0;
  pointer-events: none;
  user-select: none;
}

.bonkura-content-layer {
  position: relative;
  z-index: 1;
}
```

- Use classic floral overlays for soft editorial compositions and the futuristic branch pack for technology-forward screens.
- Keep corner and garland assets on wide screens; hide side branches and bloom layers first below `768px`.
- Use the top-left/top-right variants for hero corners and bottom variants for footers or section edges.
- Use the side-rail variant for tall side framing; keep the central content area open.
- Preserve contrast and keep decorative layers around `0.38–0.76` opacity.

## Repository map

```text
bonkura-design/
├── assets/
│   ├── hero/                        # classic hero PNG
│   ├── floral/                      # 5 transparent botanical overlays
│   ├── futuristic-tech/
│   │   ├── branches/                # 6 transparent branch PNGs
│   │   ├── hero/                    # Future Garden SVG + PNG
│   │   ├── svg/                     # 5 scalable branch overlays
│   │   └── README.md                # pack-specific usage guide
│   └── references/                  # bonsai.jpg + sakura.jpg
├── tokens/                          # JSON + CSS design tokens
├── docs/                            # generated asset documentation
├── scripts/                         # deterministic asset build script
└── README.md                        # complete asset catalog
```

## Validation

The repository’s current asset set has been checked for transparent RGBA PNG output, valid SVG/XML structure, resolving SVG-to-PNG references, valid token JSON and working README-local links. Run the derivative builder after changing `branch-master.png`:

```bash
python3 scripts/build-futuristic-tech-assets.py
```

<div align="center">
  <sub>Made with restraint: green first, blossom second; technology second, structure first.</sub>
</div>
