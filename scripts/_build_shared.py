"""
Shared preprocessing and HTML conversion for Medium and Substack build scripts.
"""

import re
import markdown
from pathlib import Path


def strip_yaml_frontmatter(text: str) -> str:
    """Remove YAML frontmatter block if present."""
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            return text[end + 4:].lstrip("\n")
    return text


def strip_html_comments(text: str) -> str:
    """Remove HTML comments (<!-- YOUR VOICE -->, etc.)"""
    return re.sub(r'<!--.*?-->', '', text, flags=re.DOTALL)


def strip_series_header(text: str) -> str:
    """
    Remove the **Series:** / **Part:** / **Tags:** header block.
    Both platforms have their own title/subtitle fields.
    """
    return re.sub(
        r'(\*\*Series:\*\*.*?\n)(\*\*Part:\*\*.*?\n)?(\*\*Tags:\*\*.*?\n)?(\*\*Status:\*\*.*?\n)?\n?---\n',
        '',
        text,
        flags=re.DOTALL
    )


def convert_mermaid(text: str, repo_url: str) -> str:
    """Replace mermaid code blocks with a styled notice."""
    def replace(m):
        return (
            f'<div class="mermaid-notice">'
            f'📊 <strong>Diagram:</strong> See the '
            f'<a href="{repo_url}">GitHub repo</a> '
            f'for the rendered version of this architecture diagram.'
            f'</div>'
        )
    return re.sub(r'```mermaid.*?```', replace, text, flags=re.DOTALL)


def convert_images(text: str) -> str:
    """Replace markdown image syntax with an upload placeholder."""
    def replace(m):
        alt   = m.group(1)
        path  = m.group(2)
        fname = Path(path).name
        return (
            f'<div class="image-placeholder">'
            f'📸 Upload: <strong>{fname}</strong><br>'
            f'<em>Alt text: {alt}</em>'
            f'</div>'
        )
    return re.sub(r'!\[([^\]]*)\]\(([^)]+)\)', replace, text)


def convert_italic_captions(text: str) -> str:
    """Standalone *italic lines* after image placeholders become styled captions."""
    return re.sub(
        r'^(\*[^*\n]+\*)\s*$',
        lambda m: f'<p class="caption">{m.group(1)[1:-1]}</p>',
        text,
        flags=re.MULTILINE
    )


def preprocess(text: str, repo_url: str, render_images: bool = False,
               images_dir=None, post_stem: str = "") -> str:
    """
    Preprocess markdown text for HTML conversion.

    If render_images=True, mermaid diagrams are rendered to PNGs via
    Playwright before the markdown→HTML step. Tables are handled after
    to_html() — call render_tables() separately on the HTML output.
    """
    text = strip_yaml_frontmatter(text)
    text = strip_html_comments(text)
    text = strip_series_header(text)

    if render_images and images_dir is not None:
        from render_elements import render_mermaid_in_markdown
        text = render_mermaid_in_markdown(text, images_dir, post_stem, _get_page())
    else:
        text = convert_mermaid(text, repo_url)

    text = convert_images(text)
    text = convert_italic_captions(text)
    return text


# Shared Playwright page — initialised lazily, reused across calls in one build
_pw_context = None

def _get_page():
    """Return a shared Playwright page, starting the browser if needed."""
    global _pw_context
    if _pw_context is None:
        from playwright.sync_api import sync_playwright
        _pw = sync_playwright().start()
        browser = _pw.chromium.launch()
        _pw_context = browser.new_page(viewport={"width": 900, "height": 1200})
    return _pw_context


def to_html(md_text: str) -> str:
    md = markdown.Markdown(extensions=[
        'tables',
        'fenced_code',
        'codehilite',
        'nl2br',
        'sane_lists',
    ])
    return md.convert(md_text)


def render_page(title: str, body: str, css: str, footer: str) -> str:
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1.0">
  <title>{title}</title>
  {css}
</head>
<body>
{body}
{footer}
</body>
</html>"""
