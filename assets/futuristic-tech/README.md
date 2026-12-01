# Futuristic-tech branch pack

A responsive decorative asset set built from the Bonkura botanical language: the bonsai trunk and branch silhouette stay intact, while the canopy shifts into sakura-pink blossoms with restrained cyan/magenta technology traces.

## Hero composition

`hero/bonkura-future-garden-hero.svg` and its rendered PNG combine the generated master branch with a holographic botanical orbit, reactive grid, cyan/magenta interface traces and a calm left-side safe area for hero copy. The SVG is the editable source; the PNG is the ready-to-use 1600 × 900 export.

## Position map

| Asset | Best placement | Orientation |
| --- | --- | --- |
| `branches/branch-top-left.png` | Desktop hero, top-left corner | Trunk enters from top-left |
| `branches/branch-top-right.png` | Desktop hero, top-right corner | Mirrored top-left composition |
| `branches/branch-bottom-left.png` | Footer, lower-left section edge | Trunk rises from bottom-left |
| `branches/branch-bottom-right.png` | Footer, lower-right section edge | Mirrored lower-left composition |
| `branches/branch-side-rail.png` | Tall side rail or tablet edge | Vertical branch rail |
| `branches/branch-master.png` | Source master for future variants | Original generated composition |
| `hero/bonkura-future-garden-hero.svg` | Hero background / landing page | Editable composition source |
| `hero/bonkura-future-garden-hero.png` | Hero background / social preview | 1600 × 900 rendered export |

Each PNG is RGBA with a transparent background. The SVG files in `svg/` wrap the corresponding PNG with lightweight vector circuit traces and luminous nodes, making them convenient as scalable placement overlays.

## CSS placement example

```html
<img
  class="bonkura-tech-branch bonkura-tech-branch--top-left"
  src="assets/futuristic-tech/svg/branch-top-left.svg"
  alt=""
  aria-hidden="true"
/>
```

```css
.bonkura-tech-branch {
  position: absolute;
  z-index: 0;
  width: clamp(15rem, 34vw, 34rem);
  pointer-events: none;
  user-select: none;
  opacity: .88;
}

.bonkura-tech-branch--top-left { top: -4rem; left: -5rem; }
.bonkura-tech-branch--top-right { top: -4rem; right: -5rem; }
.bonkura-tech-branch--bottom-left { bottom: -5rem; left: -5rem; }
.bonkura-tech-branch--bottom-right { right: -5rem; bottom: -5rem; }

@media (max-width: 767px) {
  .bonkura-tech-branch--top-right,
  .bonkura-tech-branch--bottom-left { display: none; }
  .bonkura-tech-branch--top-left { width: 19rem; opacity: .62; }
}
```

## Build

The corner derivatives are deterministic transforms of `branches/branch-master.png`; this keeps the asset family visually coherent and preserves alpha. Rebuild them with:

```bash
python3 scripts/build-futuristic-tech-assets.py
```
