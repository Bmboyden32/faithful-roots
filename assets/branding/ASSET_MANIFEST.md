# Faithful Roots — Production branding asset manifest

Version: 0.1.0 (in development). These derivatives are ready for visual review; not yet integrated or browser-tested.

## Source preservation

Source: `reference/approved-baseline.webp`, the approved artwork supplied by the project owner. The local source is byte-identical to the earlier chat attachment. No reference file is included or replaced by this package.

- Source dimensions: 1292 × 1218 pixels
- Source SHA-256: `30f50acdf75d812dfe431f05ffe402794675a1c53a4d592578beffc05252ff65`
- Derivative canvas: 967 × 1200 pixels (outer blank margin trimmed, entire mark retained).

## Logos

All logos are one-ink derivatives: the light paper, cross and other negative space are transparent, allowing the page background to show through. Fine edge coverage is reconstructed from the source luminance; the original artwork is not redrawn. The SVGs contain actual traced vector paths, not embedded raster images. Tracing approximates fine detail; raster PNGs retain antialiased coverage.

| Base filename in `logos/` | Ink | Intended use |
|---|---|---|
| faithful-roots-primary | #281C10 | Primary full-detail artwork |
| faithful-roots-light | #281C10 | Light themes (same ink as primary) |
| faithful-roots-dark | #F4ECD9 | Dark themes |
| faithful-roots-monochrome | #000000 | Black ink / CSS mask |
| faithful-roots-high-contrast | #000000 | High Contrast on white |

Each base filename has a transparent PNG and a genuine SVG version. Use the monochrome SVG as a CSS mask with a theme text token if desired. High Contrast should use black ink on white, with an accessible text wordmark.

## Icons

`icons/faithful-roots-icon-{size}.png` contains sizes 16, 32, 48, 64, 128, 180, 192 and 512. All use the original complete engraving fitted to an opaque Ancient Scripture surface (#F7EFDE). `apple-touch-icon.png` is 180 × 180; `favicon.ico` contains 16, 32 and 48 pixel versions; `faithful-roots-maskable-512.png` uses additional padding to place the mark inside the central maskable safe circle.

Icons are mechanically reduced derivatives, not a hand-redesigned simplified mark. The smallest sizes lose fine engraving details; a dedicated simplified icon remains an optional future design task requiring approval. PWA manifests/service workers and HTML integration are not included.

## Verification

Local checks: reference bytes match prior attachment; PNG files decode; ICO sizes verified; SVG primary renders; traced silhouette intersection-over-union 98.56% against thresholded derivative alpha. Actual GitHub upload checksum, browser rendering, small-size legibility and accessibility are still to be reviewed.

Upload this manifest and the `logos/` and `icons/` directories into `assets/branding/`. Do not replace `README.md` or `reference/`.
