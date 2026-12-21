# Brand assets

The approved visual identity of Synthetic Creative AI, supplied by the project owner. These files are final artwork: do not edit, recolor, regenerate or replace them in this repository.

## Identity

- Display name: **SYNTHETIC / CREATIVE AI**
- Tagline: *Where artificial intelligence meets creative engineering.*
- Concept: a code-generated trefoil mesh on a technical registration grid, heavyweight display type and a diagonal-slash mark. All artwork is vector geometry with outlined lettering; no third-party images.
- Palette: charcoal `#101210`, bone white `#F1F0E8`, acid green `#C5FF42`, muted gray `#A2AAA0`, light-background accent `#416300`.
- Typography: Inter Display Black and DejaVu Sans Mono, converted to paths in the SVG exports. No font files are distributed or needed to display the assets.

## Files

| File | Format and size | Purpose | Placement | Light and dark themes |
|---|---|---|---|---|
| `banner.png` | PNG, 1600 × 600, opaque | README hero | Top of `README.md`, centered, full width | Opaque charcoal artwork; reads the same on both themes |
| `banner.svg` | SVG, 1600 × 600 viewBox | Vector master of the hero | Not referenced by the README | — |
| `social-preview.png` | PNG, 1280 × 640 | Link preview card | Uploaded in the repository settings by the owner | — |
| `social-preview.svg` | SVG, 1280 × 640 viewBox | Vector master of the preview card | Not referenced by the README | — |
| `logo.svg` | SVG, 432 × 110 viewBox, transparent | Wordmark | Layouts without the banner | Dark backgrounds only |
| `logo-light.svg` | SVG, 432 × 110 viewBox, transparent | Wordmark | Layouts without the banner | Light backgrounds only |
| `mark.svg` | SVG, 100 × 100 viewBox, dark tile | Standalone mark | Icons and small placements | Self-contained tile; any background |
| `avatar.png` | PNG, 512 × 512, dark tile | Profile or organization avatar | Set by the owner on the account | Self-contained tile; any background |
| `avatar.svg` | SVG, 512 × 512 viewBox | Vector master of the avatar | — | — |
| `section-divider.svg` | SVG, 1200 × 24 viewBox, transparent | Optional editorial separator | Not used; the README relies on headings | Mid-gray rules with a green slash |

## README integration

- The hero is `assets/branding/banner.png` at `width="100%"`, centered, followed by the real `# Synthetic Creative AI` heading so navigation and screen readers keep a proper H1.
- No second logo sits beside the banner, and the tagline is not repeated as text directly under it.
- If a theme-specific wordmark is ever needed, use a `<picture>` element: `logo.svg` for `prefers-color-scheme: dark`, `logo-light.svg` for light.
- All paths are relative to the repository root, so they render on GitHub and in local Markdown previews.

## Alt text

- Hero: `Synthetic Creative AI — Where artificial intelligence meets creative engineering.`
- Wordmark or mark, if used: `Synthetic Creative AI`.
- Purely decorative images, such as the divider, take an empty `alt=""` or are left out.

## Owner actions at publication

- Upload `social-preview.png` under Settings → General → Social preview.
- Optionally set `avatar.png` as the organization or account avatar.

## License

The brand assets are not covered by the repository's CC0 dedication: they remain all rights reserved by the project owner. Use them only to refer to Synthetic Creative AI.

## Rebuilding the artwork (optional)

`source/build_brand.py` is the procedural generator behind the artwork. It needs Python 3, NumPy, Matplotlib, CairoSVG and the two fonts, located through the `BRAND_DISPLAY_FONT` and `BRAND_MONO_FONT` environment variables. Nothing in this repository depends on it and it is never run as part of a build.

It writes its output next to itself, in `source/assets/branding/` (ignored by Git), so it cannot overwrite the approved files. Any change to the identity goes through the owner.
