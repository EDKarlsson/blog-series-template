#!/usr/bin/env python3
"""
Build Medium-ready HTML files from markdown posts.

Usage:
    uv run scripts/build_medium.py                      # build all posts
    uv run scripts/build_medium.py posts/05-*.md        # build one post
    uv run scripts/build_medium.py --images             # render tables + diagrams to PNG
    uv run scripts/build_medium.py --images posts/01-*  # single post with images

Output:
    dist/medium/<post-filename>.html
    dist/medium/images/<post-name>-table-N.png       (with --images)
    dist/medium/images/<post-name>-diagram-N.png     (with --images)

Workflow:
    1. Run this script (add --images to auto-render tables and mermaid diagrams)
    2. Open the HTML file in a browser
    3. Ctrl+A, Ctrl+C
    4. Paste into Medium editor (rich text paste, not plain text)
    5. Upload screenshots manually at the placeholder markers

Configuration:
    Update the constants below before publishing.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _build_shared import preprocess, to_html, render_page

# ── config — update these before publishing ────────────────────────────────────
REPO_URL     = "https://github.com/YOUR-USERNAME/YOUR-REPO"
SUBSTACK_URL = "https://YOUR-SUBSTACK-URL"

POSTS_DIR = Path(__file__).parent.parent / "posts"
DIST_DIR  = Path(__file__).parent.parent / "dist" / "medium"

EXCLUDE = {"substack-launch.md"}

# ── styles ─────────────────────────────────────────────────────────────────────
CSS = """<style>
  body {
    font-family: Georgia, serif;
    font-size: 21px;
    line-height: 1.58;
    color: #292929;
    max-width: 740px;
    margin: 60px auto;
    padding: 0 20px;
  }
  h1 { font-size: 40px; font-weight: 700; margin: 0 0 8px; }
  h2 { font-size: 28px; font-weight: 700; margin: 48px 0 8px; }
  h3 { font-size: 22px; font-weight: 700; margin: 32px 0 8px; }
  p  { margin: 0 0 28px; }
  a  { color: #292929; }
  code {
    font-family: Menlo, Monaco, monospace;
    font-size: 15px;
    background: #f2f2f2;
    padding: 2px 6px;
    border-radius: 3px;
  }
  pre {
    background: #f2f2f2;
    padding: 20px;
    border-radius: 4px;
    overflow-x: auto;
    font-size: 15px;
    line-height: 1.5;
  }
  pre code { background: none; padding: 0; }
  blockquote {
    border-left: 3px solid #292929;
    margin: 0 0 28px 0;
    padding: 0 0 0 20px;
    font-style: italic;
  }
  table {
    border-collapse: collapse;
    width: 100%;
    margin: 0 0 28px;
    font-size: 17px;
  }
  th, td { border: 1px solid #ddd; padding: 10px 14px; text-align: left; }
  th { background: #f7f7f7; font-weight: 700; }
  ul, ol { margin: 0 0 28px; padding-left: 28px; }
  li { margin-bottom: 8px; }
  hr { border: none; border-top: 1px solid #e0e0e0; margin: 40px 0; }
  img { max-width: 100%; height: auto; display: block; margin: 32px auto; }
  .caption {
    text-align: center;
    font-size: 15px;
    color: #757575;
    margin: -16px 0 32px;
  }
  .image-placeholder {
    background: #f7f7f7;
    border: 1px dashed #ccc;
    border-radius: 4px;
    padding: 20px;
    margin: 32px 0;
    text-align: center;
    font-family: Menlo, Monaco, monospace;
    font-size: 14px;
    color: #666;
  }
  .mermaid-notice {
    background: #fff8e1;
    border: 1px solid #f0c040;
    border-radius: 4px;
    padding: 16px 20px;
    margin: 32px 0;
    font-size: 16px;
    color: #555;
  }
  .post-footer {
    margin-top: 60px;
    padding-top: 24px;
    border-top: 1px solid #e0e0e0;
    font-size: 17px;
    color: #555;
  }
</style>"""

FOOTER = f"""<div class="post-footer">
  <p>
    The full reference code is at
    <a href="{REPO_URL}">GitHub</a>.
    For the higher-level methodology newsletter,
    <a href="{SUBSTACK_URL}">subscribe on Substack</a>.
  </p>
</div>"""


# ── build ──────────────────────────────────────────────────────────────────────

def build(post_path: Path, render_images: bool = False) -> Path:
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    images_dir = DIST_DIR / "images"
    stem   = post_path.stem
    source = post_path.read_text(encoding="utf-8")

    cleaned = preprocess(source, REPO_URL,
                         render_images=render_images,
                         images_dir=images_dir,
                         post_stem=stem)
    body = to_html(cleaned)

    if render_images:
        from render_elements import render_tables_in_html
        from _build_shared import _get_page
        body = render_tables_in_html(body, images_dir, stem, _get_page())

    html = render_page(stem, body, CSS, FOOTER)
    out  = DIST_DIR / post_path.with_suffix(".html").name
    out.write_text(html, encoding="utf-8")
    return out


def main():
    render_images = "--images" in sys.argv
    raw_args = [a for a in sys.argv[1:] if a != "--images"]

    if raw_args:
        paths = [Path(p) for p in raw_args]
    else:
        paths = sorted(POSTS_DIR.glob("*.md"))
        paths = [p for p in paths if p.name not in EXCLUDE]

    built = []
    for path in paths:
        if not path.exists():
            print(f"  skip  {path} (not found)")
            continue
        if render_images:
            print(f"  rendering {path.name}...")
        out = build(path, render_images=render_images)
        built.append(out)
        print(f"  built {out.relative_to(Path.cwd())}")

    flag = " (with rendered images)" if render_images else " (use --images to render tables/diagrams)"
    print(f"\n{len(built)} file(s) written to dist/medium/{flag}")
    print("\nWorkflow:")
    print("  1. Open any .html file in your browser")
    print("  2. Ctrl+A  →  Ctrl+C")
    print("  3. Paste into Medium editor")
    print("  4. Upload screenshots at the placeholder markers")


if __name__ == "__main__":
    main()
