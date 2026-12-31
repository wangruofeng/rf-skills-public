#!/usr/bin/env python3
"""Generate website image assets from a source SVG favicon."""

from __future__ import annotations

import argparse
import base64
import html
import shutil
import subprocess
import sys
from pathlib import Path


ASSETS = {
    "favicon-16.png": 16,
    "favicon-32.png": 32,
    "apple-touch-icon.png": 180,
    "icon-192.png": 192,
    "icon-512.png": 512,
}


def render_svg(source: Path, target: Path, width: int, height: int) -> None:
    subprocess.run(
        ["rsvg-convert", "--width", str(width), "--height", str(height), str(source), "--output", str(target)],
        check=True,
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path, help="Editable SVG favicon source")
    parser.add_argument("--output-dir", type=Path, default=Path("public"), help="Directory for generated assets")
    parser.add_argument("--brand", required=True, help="Brand name shown on the social card")
    parser.add_argument("--tagline", default="Free Online SVG Editor in Your Browser", help="Social-card tagline")
    parser.add_argument("--site-url", default="", help="Canonical public URL for the generated metadata summary")
    args = parser.parse_args()

    if shutil.which("rsvg-convert") is None:
        parser.error("rsvg-convert is required; install librsvg and retry")
    if not args.source.is_file() or args.source.suffix.lower() != ".svg":
        parser.error(f"source must be an existing SVG file: {args.source}")

    output_dir = args.output_dir
    output_dir.mkdir(parents=True, exist_ok=True)
    source_bytes = args.source.read_bytes()
    data_uri = "data:image/svg+xml;base64," + base64.b64encode(source_bytes).decode("ascii")

    for filename, size in ASSETS.items():
        render_svg(args.source, output_dir / filename, size, size)

    maskable_svg = output_dir / ".maskable-icon.svg"
    maskable_svg.write_text(
        f'<svg xmlns="http://www.w3.org/2000/svg" width="512" height="512" viewBox="0 0 512 512">'
        f'<rect width="512" height="512" fill="#FFFFFF"/>'
        f'<image href="{data_uri}" x="51" y="51" width="410" height="410"/>'
        f"</svg>",
        encoding="utf-8",
    )
    try:
        render_svg(maskable_svg, output_dir / "icon-maskable-512.png", 512, 512)
    finally:
        maskable_svg.unlink(missing_ok=True)

    brand = html.escape(args.brand)
    tagline = html.escape(args.tagline)
    og_svg = output_dir / "og-image.svg"
    og_svg.write_text(
        f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630" viewBox="0 0 1200 630" role="img" aria-labelledby="title desc">
  <title id="title">{brand}</title>
  <desc id="desc">{brand} website social preview</desc>
  <rect width="1200" height="630" fill="#0A0A0C"/>
  <rect x="29" y="29" width="1142" height="572" rx="20" fill="none" stroke="#28252A"/>
  <image href="{data_uri}" x="546" y="104" width="108" height="108"/>
  <text x="600" y="310" fill="#F8F6F2" font-family="Arial, Helvetica, sans-serif" font-size="62" font-weight="700" letter-spacing="4" text-anchor="middle">{brand.upper()}</text>
  <text x="600" y="379" fill="#B9B5AF" font-family="Arial, Helvetica, sans-serif" font-size="27" text-anchor="middle">{tagline}</text>
  <text x="600" y="558" fill="#F6A03A" font-family="Arial, Helvetica, sans-serif" font-size="16" font-weight="700" letter-spacing="2" text-anchor="middle">CREATE | EDIT | EXPORT</text>
</svg>
''',
        encoding="utf-8",
    )
    render_svg(og_svg, output_dir / "og-image.png", 1200, 630)

    print(f"Generated assets in {output_dir}")
    for filename in (*ASSETS, "icon-maskable-512.png", "og-image.svg", "og-image.png"):
        print(f"- {output_dir / filename}")
    if args.site_url:
        url = args.site_url.rstrip("/")
        print("\nUpdate metadata to use:")
        print(f"title: {args.brand} — {args.tagline}")
        print(f"canonical/og:url: {url}/")
        print(f"og:image/twitter:image: {url}/og-image.png")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
