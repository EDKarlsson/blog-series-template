#!/usr/bin/env python3
"""
Build Substack-ready HTML from the Substack launch post (or any post).

Usage:
    uv run scripts/build_substack.py                       # build substack-launch.md
    uv run scripts/build_substack.py posts/any-post.md     # build any post
    uv run scripts/build_substack.py --images              # render tables + diagrams

Output:
    dist/substack/<post-filename>.html

Workflow:
    1. Run this script
    2. Open the HTML file in a browser
    3. Ctrl+A, Ctrl+C
    4. Paste into Substack editor
    5. Set Title and Subtitle in Substack's own fields (not from pasted content)

Configuration:
    Update the constants below before publishing.
"""

import sys
import re
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from _build_shared import preprocess, to_html, render_page

# ── config — update these before publishing ────────────────────────────────────
REPO_URL          = "https://github.com/YOUR-USERNAME/YOUR-REPO"
MEDIUM_SERIES_URL = "https://YOUR-MEDIUM-SERIES-URL"

POSTS_DIR = Path(__file__).parent.parent / "posts"
DIST_DIR  = Path(__file__).parent.parent / "dist" / "substack"

DEFAULT_POSTS = ["substack-launch.md"]

# ── styles ─────────────────────────────────────────────────────────────────────
CSS = """<style>
  body {
    font-family: Georgia, serif;
    font-size: 18px;
    line-height: 1.6;
    color: #1a1a1a;
    max-width: 680px;
    margin: 60px auto;
    padding: 0 20px;
  }
  h1 { font-size: 34px; font-weight: 700; margin: 0 0 8px; }
  h2 { font-size: 24px; font-weight: 700; margin: 40px 0 8px; }
  h3 { font-size: 20px; font-weight: 700; margin: 28px 0 8px; }
  p  { margin: 0 0 24px; }
  a  { color: #1a1a1a; }
  code {
    font-family: Menlo, Monaco, monospace;
    font-size: 14px;
    background: #f5f5f5;
    padding: 2px 5px;
    border-radius: 3px;
  }
  pre {
    background: #f5f5f5;
    padding: 18px;
    border-radius: 4px;
    overflow-x: auto;
    font-size: 14px;
    line-height: 1.5;
  }
  pre code { background: none; padding: 0; }
  blockquote {
    border-left: 3px solid #1a1a1a;
    margin: 0 0 24px 0;
    padding: 0 0 0 18px;
    font-style: italic;
    color: #444;
  }
  table {
    border-collapse: collapse;
    width: 100%;
    margin: 0 0 24px;
    font-size: 15px;
  }
  th, td { border: 1px solid #ddd; padding: 9px 13px; text-align: left; }
  th { background: #f5f5f5; font-weight: 700; }
  ul, ol { margin: 0 0 24px; padding-left: 26px; }
  li { margin-bottom: 7px; }
  hr { border: none; border-top: 1px solid #e5e5e5; margin: 36px 0; }
  img { max-width: 100%; height: auto; display: block; margin: 28px auto; }
  .caption {
    text-align: center;
    font-size: 14px;
    color: #888;
    margin: -14px 0 28px;
  }
  .image-placeholder {
    background: #f7f7f7;
    border: 1px dashed #ccc;
    border-radius: 4px;
    padding: 18px;
    margin: 28px 0;
    text-align: center;
    font-family: Menlo, Monaco, monospace;
    font-size: 13px;
    color: #666;
  }
  .table-notice {
    background: #f0f4ff;
    border: 1px solid #b0c4f0;
    border-radius: 4px;
    padding: 12px 16px;
    margin: -16px 0 28px;
    font-size: 14px;
    color: #445;
  }
  .post-footer {
    margin-top: 48px;
    padding-top: 20px;
    border-top: 1px solid #e5e5e5;
    font-size: 16px;
    color: #555;
  }
</style>"""

FOOTER = f"""<div class="post-footer">
  <p>
    The full technical series is on
    <a href="{MEDIUM_SERIES_URL}">Medium</a>.
    The reference code is at
    <a href="{REPO_URL}">GitHub</a>.
  </p>
</div>"""


# ── substack-specific preprocessing ───────────────────────────────────────────

def add_table_notices(html: str) -> str:
    notice = (
        '<div class="table-notice">'
        f'📋 <em>Table formatting may not render in Substack. '
        f'See the <a href="{REPO_URL}">GitHub repo</a> for the formatted version.</em>'
        '</div>'
    )
    return html.replace('</table>', f'</table>\n{notice}')


def replace_medium_placeholder(text: str) -> str:
    return text.replace(
        "[link to be added when live]",
        f'<a href="{MEDIUM_SERIES_URL}">{MEDIUM_SERIES_URL}</a>'
        if "YOUR-MEDIUM-SERIES-URL" not in MEDIUM_SERIES_URL
        else "← ADD MEDIUM SERIES URL BEFORE PUBLISHING →"
    )


# ── build ──────────────────────────────────────────────────────────────────────

def build(post_path: Path, render_images: bool = False) -> Path:
    DIST_DIR.mkdir(parents=True, exist_ok=True)
    images_dir = DIST_DIR / "images"
    stem   = post_path.stem
    source = post_path.read_text(encoding="utf-8")
    source = replace_medium_placeholder(source)

    cleaned = preprocess(source, REPO_URL,
                         render_images=render_images,
                         images_dir=images_dir,
                         post_stem=stem)
    body = to_html(cleaned)

    if render_images:
        from render_elements import render_tables_in_html
        from _build_shared import _get_page
        body = render_tables_in_html(body, images_dir, stem, _get_page())
    else:
        body = add_table_notices(body)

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
        paths = [POSTS_DIR / p for p in DEFAULT_POSTS]

    built = []
    for path in paths:
        if not path.exists():
            print(f"  skip  {path} (not found)")
            continue
        out = build(path, render_images=render_images)
        built.append(out)
        print(f"  built {out.relative_to(Path.cwd())}")

    print(f"\n{len(built)} file(s) written to dist/substack/")
    print("\nWorkflow:")
    print("  1. Open the .html file in your browser")
    print("  2. Ctrl+A  →  Ctrl+C")
    print("  3. Paste into Substack editor")
    print("  4. Set Title + Subtitle in Substack's own fields")

    if "YOUR-MEDIUM-SERIES-URL" in MEDIUM_SERIES_URL:
        print("\n  ⚠  Update MEDIUM_SERIES_URL in this script before publishing!")


if __name__ == "__main__":
    main()
