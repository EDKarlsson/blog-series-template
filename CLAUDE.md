# CLAUDE.md

This file provides guidance to Claude Code when working in this blog series repository.

## What This Repository Is

A content repository for **"[Your Series Title]"**, a [Medium/Substack] blog series about [topic]. This is a writing and editorial repo. No build system, no tests, no deployments.

**Status:** [Planning / Drafting / In review / Publishing]

## Repository Structure

```
posts/          # Markdown blog posts (00-intro through NN-conclusion)
assets/
  screenshots/  # PNG/JPG screenshots (naming: post-NN-description.png)
  diagrams/     # Architecture diagrams and static images
docs/publishing/
  blogging-methodology.md  # Full reusable methodology reference
  publishing-guide.md      # Platform-specific publishing instructions
  social-posts.md          # Platform posts (Twitter, LinkedIn, Reddit)
  medium-summaries.md      # Per-post subtitle text for Medium
  cover-image-prompts.md   # AI image generation prompts per post
SERIES-PLAN.md             # Per-post outlines — canonical reference
SANITIZATION-MAP.md        # Personal info substitution table
```

## Writing Conventions

### Voice and Style
- **First-person narrative throughout.** "I deployed," not "one should deploy."
- **No em-dashes (—) or hyphens used as dashes.** Replace with colons, commas, semicolons, or parentheses. No exceptions.
- **Specific over generic.** Show real decisions, real failures, real commands.
- **Personal moments belong.** They are what readers remember.

### Post Structure (every post)
1. **Opener** — concrete problem or decision, not a table of contents
2. **Context** — what was already in place
3. **The work** — decisions with code shown inline
4. **AI Collaboration Note** — all four fields required (see below)
5. **Lessons** — 3-6 actionable bullet points

### AI Collaboration Note Format
```
> **AI Collaboration Note**
>
> *What Claude contributed:* [specific contribution]
> *Where it needed correction:* [specific failure and how it was caught]
> *Prompt that worked:* [example prompt]
> *Using a different AI tool?* [how to adapt]
```

### Code Blocks
- Show real code (sanitized per SANITIZATION-MAP.md)
- Include comments explaining the non-obvious
- Prefer focused blocks over wall-of-config dumps

### Post Header Format
```
**Series:** [Your Series Title]
**Part:** [N] of [Total]
**Tags:** [comma-separated tags]
```

## Sanitization
Every piece of content must be sanitized before publication.
Apply all substitutions from SANITIZATION-MAP.md.

## Build Scripts
```bash
uv run scripts/build_medium.py --images    # build all posts with rendered images
uv run scripts/build_substack.py           # build Substack launch post
```

Update REPO_URL, SUBSTACK_URL, and MEDIUM_SERIES_URL in the scripts before publishing.
