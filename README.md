# Bonkura Botanical System

A reusable design system derived from the two source photographs in this repository: `bonsai.jpg` and `sakura.jpg`. The system keeps the bonsai silhouette and forest-green foliage as the structural anchor, then introduces sakura pink blossoms as a controlled accent rather than treating the two images as a collage.

## Files

- `bonkura-botanical-blend.png` — AI-generated hybrid botanical hero asset using both source photos.
- `bonkura-mark.svg` — scalable logo mark combining a green bonsai leaf gesture and a sakura bloom.
- `bonkura-botanical-pattern.svg` — reusable transparent decorative pattern for hero corners, cards and section dividers.
- `bonkura-palette.svg` — editable visual color palette board.
- `bonkura-tokens.json` — source-of-truth design tokens.
- `bonkura-tokens.css` — CSS custom properties and responsive decoration utilities.

## Visual direction

The reference-only direction is a warm editorial botanical system: paper cream surfaces, forest green structure, sakura pink accents, warm earth details, thick dark outlines and offset hard shadows. The original reference repository is not imported and no source files are copied from it.

## Reuse rules

Use `--bonkura-forest` and `--bonkura-ink` for primary hierarchy, keep `--bonkura-sakura` for focal accents and actions, and use `--bonkura-blush` as a soft field rather than a full-page background. Decorative SVGs should sit behind content at 0.38–0.76 opacity. On mobile, keep the corner decoration and hide the side/bloom layers.
