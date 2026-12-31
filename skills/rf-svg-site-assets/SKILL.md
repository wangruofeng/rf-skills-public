---
name: rf-svg-site-assets
description: Generate requested favicon, PWA, or Open Graph assets from an editable SVG source. Use when the user explicitly asks for a website asset set or metadata synchronization.
---

# SVG Site Assets

Use this skill to derive web assets from one source SVG without replacing that editable source.

## Workflow

1. Inspect the source SVG and existing public assets, manifest, and HTML metadata. Preserve unrelated assets and existing filenames when they are already referenced.
2. Choose the brand name, tagline, and canonical production URL from project evidence. Ask only if the repository does not establish them.
3. Run the bundled generator once:

   ```bash
   python3 <skill-dir>/scripts/generate_site_assets.py \
     public/favicon.svg \
     --output-dir public \
     --brand "Brand Name" \
     --tagline "Ideas worth keeping" \
     --site-url "https://example.com"
   ```

   Use a separate output directory. Existing derived files are replaced only after validation. The generator rejects source collisions and symlinked output files. It creates or replaces these files:

   - `favicon-16.png`, `favicon-32.png`
   - `apple-touch-icon.png`
   - `icon-192.png`, `icon-512.png`, `icon-maskable-512.png`
   - `og-image.svg`, `og-image.png` (1200 × 630)

4. Update consumers when present:

   - Add 16px and 32px PNG fallbacks after the SVG favicon link in `index.html`.
   - Keep the Apple touch link and manifest icon paths aligned with the generated filenames.
   - Update page title, description, canonical URL, Open Graph, Twitter, JSON-LD `name`/`url`/`logo`, and image URL to the same brand and site URL.
   - Change favicon cache query strings when the source SVG changed.

5. Validate the SVG sources with `xmllint --noout`, confirm PNG dimensions with `file` or `sips`, visually inspect the Open Graph PNG, then run the project build.

## Constraints

- Treat the input SVG as the source of truth; never redraw or rasterize from an old PNG.
- Keep the generated maskable icon on an opaque background and scale the mark to 80% so it stays in the platform safe zone.
- Embed the favicon in `og-image.svg`; do not rely on external SVG references, which social renderers and rasterizers may block.
- Do not claim metadata URLs are live unless they are established by project configuration or the user.

## Resource

`scripts/generate_site_assets.py` requires Python 3.10+ and `rsvg-convert` (librsvg). It exits before writing if that command is unavailable.
