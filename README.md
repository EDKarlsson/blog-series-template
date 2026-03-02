# Blog Series Template

A template for AI-assisted technical blog series. Clone this repo to start a new series with the full build pipeline, review methodology, and publishing workflow already in place.

Developed during the [Homelab as Production](https://github.com/EDKarlsson/homelab-as-production) series.

---

## What's Included

| File/Dir | Purpose |
|----------|---------|
| `scripts/build_medium.py` | Build all posts to Medium-ready HTML |
| `scripts/build_substack.py` | Build Substack launch post to HTML |
| `scripts/render_elements.py` | Render mermaid diagrams and tables to PNG via Playwright |
| `scripts/_build_shared.py` | Shared preprocessing (frontmatter, images, mermaid) |
| `docs/publishing/blogging-methodology.md` | Full reusable methodology reference |
| `docs/publishing/cover-image-prompts-example.md` | AI image generation prompt examples |
| `SERIES-PLAN.md` | Per-post planning template |
| `SANITIZATION-MAP.md` | Personal info substitution table |
| `CLAUDE.md` | Claude Code project instructions |
| `posts/substack-launch.md` | Substack launch post template |

---

## Quick Start

```bash
# 1. Clone and rename for your series
git clone https://github.com/EDKarlsson/blog-series-template my-series-name
cd my-series-name

# 2. Remove the template's git history, start fresh
rm -rf .git
git init && git add . && git commit -m "feat: initialize from blog-series-template"

# 3. Install dependencies
uv sync
uv run playwright install chromium

# 4. Update configuration
#    Edit SERIES-PLAN.md with your series outline
#    Edit SANITIZATION-MAP.md with your personal info substitutions
#    Edit CLAUDE.md with your series title and topic
#    Update REPO_URL, SUBSTACK_URL in scripts/build_medium.py
#    Update REPO_URL, MEDIUM_SERIES_URL in scripts/build_substack.py

# 5. Write posts in posts/ and build
uv run scripts/build_medium.py --images
```

---

## Build Commands

```bash
# Medium: all posts, tables and diagrams rendered to PNG
uv run scripts/build_medium.py --images

# Medium: single post
uv run scripts/build_medium.py --images posts/05-my-post.md

# Substack: launch post
uv run scripts/build_substack.py

# Medium: without image rendering (fast preview)
uv run scripts/build_medium.py
```

**Output:** `dist/medium/*.html` and `dist/substack/*.html`

Open any HTML file in a browser, `Ctrl+A`, `Ctrl+C`, paste into editor.

---

## Post Template

Every post in `posts/` should follow this structure:

```markdown
**Series:** Your Series Title
**Part:** N of Total
**Tags:** tag1, tag2, tag3

# Post Title

*One-sentence subtitle*

---

## Opening section

[Concrete problem or decision. Not a table of contents.]

## Context

[What was already in place. What needed to happen next.]

## The Work

[Decisions explained with code shown inline.]

---

> **AI Collaboration Note**
>
> *What Claude contributed:* [specific]
> *Where it needed correction:* [honest]
> *Prompt that worked:* [example]
> *Using a different AI tool?* [how to adapt]

---

## Lessons

- **Bold principle.** One sentence why.
- **Bold principle.** One sentence why.
```

---

## Review Process

Before publishing each post, run at least two independent AI reviews using the prompt in `docs/publishing/blogging-methodology.md` (Part 5: Multi-Agent Review Process).

---

## License

MIT — use this for any blog series, commercial or personal.
