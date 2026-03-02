"""
Render markdown tables and mermaid diagrams to PNG images using Playwright.

Called automatically by the build scripts when --images flag is used.
Falls back gracefully to placeholder text if rendering fails.
"""

import re
import hashlib
from pathlib import Path
from playwright.sync_api import sync_playwright

# ── table rendering ────────────────────────────────────────────────────────────

TABLE_CSS = """
  body { margin: 0; padding: 16px; background: white; font-family: Georgia, serif; }
  table {
    border-collapse: collapse;
    font-size: 16px;
    line-height: 1.5;
    color: #292929;
  }
  th, td {
    border: 1px solid #d0d0d0;
    padding: 10px 16px;
    text-align: left;
  }
  th {
    background: #f2f2f2;
    font-weight: 700;
    font-family: -apple-system, BlinkMacSystemFont, sans-serif;
    font-size: 14px;
    letter-spacing: 0.02em;
  }
  td { font-size: 15px; }
  tr:nth-child(even) td { background: #fafafa; }
"""

def render_table(table_html: str, out_path: Path, page) -> bool:
    """Render a single <table> element to PNG. Returns True on success."""
    try:
        html = f"""<!DOCTYPE html>
<html><head><meta charset="UTF-8">
<style>{TABLE_CSS}</style>
</head><body>{table_html}</body></html>"""

        page.set_content(html, wait_until="networkidle")
        element = page.query_selector("table")
        if not element:
            return False

        # Add 2px padding around the element
        box = element.bounding_box()
        element.screenshot(path=str(out_path))
        return True
    except Exception as e:
        print(f"    warn  table render failed: {e}")
        return False


def render_tables_in_html(html: str, images_dir: Path, post_stem: str, page) -> str:
    """
    Find all <table>...</table> blocks in HTML, render each to PNG,
    and replace with <img> tags.
    """
    table_pattern = re.compile(r'<table>.*?</table>', re.DOTALL)
    tables = table_pattern.findall(html)
    if not tables:
        return html

    images_dir.mkdir(parents=True, exist_ok=True)
    result = html

    for i, table_html in enumerate(tables, 1):
        # Use a hash so identical tables across rebuilds reuse the same file
        digest  = hashlib.md5(table_html.encode()).hexdigest()[:8]
        fname   = f"{post_stem}-table-{i}-{digest}.png"
        out     = images_dir / fname
        rel     = f"images/{fname}"

        if out.exists() or render_table(table_html, out, page):
            img_tag = (
                # Visible upload marker — pastes into Medium as text you can see
                f'<div style="background:#fff3cd;border:2px dashed #e6a817;'
                f'border-radius:6px;padding:12px 16px;margin:32px 0 4px;'
                f'font-family:monospace;font-size:14px;color:#7a4f00;">'
                f'📊 TABLE {i} — upload image: <strong>{fname}</strong>'
                f'</div>'
                # The actual image for browser preview
                f'<figure style="margin:0 0 32px;">'
                f'<img src="{rel}" alt="Table {i}" '
                f'style="max-width:100%;height:auto;display:block;'
                f'border:1px solid #e8e8e8;border-radius:4px;">'
                f'</figure>'
            )
            result = result.replace(table_html, img_tag, 1)
            print(f"    table {i} → {fname}")
        else:
            print(f"    table {i} → render failed, keeping HTML")

    return result


# ── mermaid rendering ──────────────────────────────────────────────────────────

MERMAID_HTML = """<!DOCTYPE html>
<html><head>
<meta charset="UTF-8">
<script src="https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.min.js"></script>
<script>mermaid.initialize({{ startOnLoad: true, theme: 'base',
  themeVariables: {{
    primaryColor: '#e8f4ff', primaryBorderColor: '#4a90d9',
    secondaryColor: '#f0f7ff', tertiaryColor: '#f8f8f8',
    fontFamily: 'Georgia, serif', fontSize: '15px',
  }}
}});</script>
<style>
  body {{ margin: 0; padding: 24px; background: white; }}
  .mermaid {{ display: inline-block; }}
</style>
</head><body>
<div class="mermaid">{diagram}</div>
</body></html>"""


def render_mermaid(diagram_code: str, out_path: Path, page) -> bool:
    """Render a mermaid diagram string to PNG. Returns True on success."""
    try:
        html = MERMAID_HTML.format(diagram=diagram_code.replace('{', '{{').replace('}', '}}')
                                   .replace('{{{{', '{').replace('}}}}', '}'))
        # Simpler approach — just replace once
        html = MERMAID_HTML.replace('{diagram}', diagram_code)

        page.set_content(html, wait_until="networkidle")
        # Wait for mermaid to finish rendering
        page.wait_for_timeout(800)

        element = page.query_selector(".mermaid svg")
        if not element:
            # Try the div itself if SVG not found
            element = page.query_selector(".mermaid")
        if not element:
            return False

        element.screenshot(path=str(out_path))
        return True
    except Exception as e:
        print(f"    warn  mermaid render failed: {e}")
        return False


def render_mermaid_in_markdown(text: str, images_dir: Path, post_stem: str, page) -> str:
    """
    Find all ```mermaid...``` blocks in markdown, render each to PNG,
    and replace with an img reference that the markdown converter will handle.
    """
    pattern = re.compile(r'```mermaid\s*\n(.*?)\n```', re.DOTALL)
    diagrams = pattern.findall(text)
    if not diagrams:
        return text

    images_dir.mkdir(parents=True, exist_ok=True)
    result = text

    for i, diagram_code in enumerate(diagrams, 1):
        digest = hashlib.md5(diagram_code.encode()).hexdigest()[:8]
        fname  = f"{post_stem}-diagram-{i}-{digest}.png"
        out    = images_dir / fname
        rel    = f"images/{fname}"

        original_block = f"```mermaid\n{diagram_code}\n```"

        if out.exists() or render_mermaid(diagram_code.strip(), out, page):
            # Raw HTML block so we can include both the marker div and the img.
            # Using an HTML block in markdown (blank lines around it) bypasses
            # the markdown converter for this section.
            img_block = (
                f'\n\n<div style="background:#e8f4ff;border:2px dashed #4a90d9;'
                f'border-radius:6px;padding:12px 16px;margin:32px 0 4px;'
                f'font-family:monospace;font-size:14px;color:#1a4a7a;">'
                f'📐 DIAGRAM {i} — upload image: <strong>{fname}</strong>'
                f'</div>'
                f'<figure style="margin:0 0 32px;">'
                f'<img src="{rel}" alt="Diagram {i}" '
                f'style="max-width:100%;height:auto;display:block;">'
                f'</figure>\n\n'
            )
            result = result.replace(original_block, img_block, 1)
            print(f"    diagram {i} → {fname}")
        else:
            print(f"    diagram {i} → render failed, using notice")

    return result


# ── main entry point ───────────────────────────────────────────────────────────

def render_all(
    markdown_text: str,
    html_body: str,
    images_dir: Path,
    post_stem: str,
) -> tuple[str, str]:
    """
    Render all mermaid diagrams (in markdown) and tables (in HTML) to PNGs.

    Returns (updated_markdown, updated_html).
    Called by build scripts when --images is passed.
    """
    with sync_playwright() as pw:
        browser = pw.chromium.launch()
        page    = browser.new_page(viewport={"width": 900, "height": 1200})

        # Mermaid: process in markdown before HTML conversion
        markdown_text = render_mermaid_in_markdown(
            markdown_text, images_dir, post_stem, page
        )

        # Tables: process in HTML after conversion
        html_body = render_tables_in_html(
            html_body, images_dir, post_stem, page
        )

        browser.close()

    return markdown_text, html_body
