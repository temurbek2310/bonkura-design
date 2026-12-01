from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
BRANCH_DIR = ROOT / "assets" / "futuristic-tech" / "branches"
SVG_DIR = ROOT / "assets" / "futuristic-tech" / "svg"
MASTER = BRANCH_DIR / "branch-master.png"

# Keep every derivative lossless and preserve the generated alpha channel.
master = Image.open(MASTER).convert("RGBA")
variants = {
    "branch-top-left.png": master,
    "branch-top-right.png": master.transpose(Image.Transpose.FLIP_LEFT_RIGHT),
    "branch-bottom-left.png": master.transpose(Image.Transpose.FLIP_TOP_BOTTOM),
    "branch-bottom-right.png": master.transpose(Image.Transpose.ROTATE_180),
}
for name, image in variants.items():
    image.save(BRANCH_DIR / name, "PNG", optimize=True)

# A tall side rail is a rotation of the same master silhouette, fitted without cropping.
rail = master.rotate(90, expand=True)
rail.thumbnail((1400, 2000), Image.Resampling.LANCZOS)
canvas = Image.new("RGBA", (1400, 2000), (0, 0, 0, 0))
canvas.alpha_composite(rail, ((canvas.width - rail.width) // 2, (canvas.height - rail.height) // 2))
canvas.save(BRANCH_DIR / "branch-side-rail.png", "PNG", optimize=True)

SVG_SPECS = {
    "branch-top-left.svg": ("branch-top-left.png", "0 0 1000 1000", "M 58 160 H 190 V 220 H 310", "M 80 280 H 132 V 332 H 244"),
    "branch-top-right.svg": ("branch-top-right.png", "0 0 1000 1000", "M 942 160 H 810 V 220 H 690", "M 920 280 H 868 V 332 H 756"),
    "branch-bottom-left.svg": ("branch-bottom-left.png", "0 0 1000 1000", "M 58 840 H 190 V 780 H 310", "M 80 720 H 132 V 668 H 244"),
    "branch-bottom-right.svg": ("branch-bottom-right.png", "0 0 1000 1000", "M 942 840 H 810 V 780 H 690", "M 920 720 H 868 V 668 H 756"),
    "branch-side-rail.svg": ("branch-side-rail.png", "0 0 700 1000", "M 90 100 V 230 H 150 V 360", "M 610 900 V 770 H 550 V 640"),
}

for svg_name, (png_name, view_box, cyan_path, pink_path) in SVG_SPECS.items():
    width, height = (700, 1000) if "side-rail" in svg_name else (1000, 1000)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="{view_box}" role="img">
  <title>Bonkura futuristic sakura bonsai branch</title>
  <desc>Transparent sakura bonsai branch with neon cyan and pink technology traces for responsive screen-edge placement.</desc>
  <defs>
    <filter id="glow-cyan" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="5" result="blur"/><feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
    <filter id="glow-pink" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="4" result="blur"/><feMerge><feMergeNode in="blur"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
  </defs>
  <image href="../branches/{png_name}" x="0" y="0" width="{width}" height="{height}" preserveAspectRatio="xMidYMid meet" />
  <path d="{cyan_path}" fill="none" stroke="#51F6FF" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" opacity=".88" filter="url(#glow-cyan)" />
  <path d="{pink_path}" fill="none" stroke="#FF4FB8" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" opacity=".82" filter="url(#glow-pink)" />
  <circle cx="{190 if 'right' not in svg_name else 810}" cy="220" r="6" fill="#51F6FF" />
  <circle cx="{132 if 'right' not in svg_name else 868}" cy="{332 if 'top' in svg_name else 668}" r="5" fill="#FF4FB8" />
</svg>
'''
    (SVG_DIR / svg_name).write_text(svg)

print(f"Built {len(variants) + 1} PNG variants and {len(SVG_SPECS)} SVG overlays.")
