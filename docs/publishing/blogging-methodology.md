# AI-Assisted Technical Blogging Methodology

A reusable framework for planning, writing, reviewing, and publishing technical blog series using AI assistance. Developed across the "Homelab as Production" series and intended for general use.

---

## Overview

This methodology covers the full lifecycle of a technical blog series:

1. Series planning and structure
2. Post anatomy and voice conventions
3. AI collaboration patterns for writing
4. Multi-agent review process
5. Editorial checklist before publication
6. Build pipeline (Medium and Substack)
7. Cover image generation
8. Social media and platform strategy

---

## Part 1: Series Planning

### Before Writing Anything

Answer these questions first. They shape everything downstream.

**Audience:**
- Who is the primary reader? (practitioner, beginner, engineering manager, general tech)
- What do they already know? What can you skip?
- What do they want to walk away with?

**Series shape:**
- Is this a linear journey (build something from start to finish) or a reference (modular posts that stand alone)?
- How many posts? Aim for a number you can actually complete. 12-16 is a manageable range for a technical series.
- What is the emotional arc? Every series needs a before, a middle, and a resolution.

**The honest angle:**
- What failed? Every strong technical series documents failures. Posts about things going wrong get more engagement than posts about things going right.
- What did you learn that you couldn't have known upfront?
- Where did the AI get it wrong?

### Series Plan Document

Create a `SERIES-PLAN.md` at the root. For each post, define:

```markdown
## Post N — [Title]

**Core question:** What problem does this post solve for the reader?
**Hook:** What is the opening moment or problem statement?
**Key technical content:** (3-5 bullet points)
**Failure or gotcha:** What went wrong and how was it fixed?
**AI collaboration angle:** What did the AI contribute? Where did it need correction?
**Target word count:** 1,200-2,500 words for technical posts
**Flair/tags:** (for Reddit, Medium, etc.)
```

---

## Part 2: Post Anatomy

Every post should follow this structure. Deviation is allowed but should be intentional.

### 1. Opener (first 150 words)

Start with a concrete moment, problem, or decision. Not a table of contents. Not "In this post I will cover." The reader should understand what the post is about and why it matters before they scroll.

Good opener patterns:
- A specific failure or incident ("The CI run failed with a 429. Three K3s nodes couldn't pull images.")
- A decision moment ("When I had reset the same application's credentials three times in two weeks, the decision was made.")
- A surprising outcome ("Three sessions. One login button that refused to appear.")

Bad opener patterns:
- "In this post, we will..."
- "Today I'm going to show you..."
- A definition of a technology the reader already knows

### 2. Context

What was already in place? What needed to happen next? This is where you establish the prior state so the reader can follow the decisions. Keep it tight — one or two paragraphs, not a history lesson.

### 3. The Work

Decisions explained with code shown inline. This is the technical core.

Guidelines:
- Show real code (sanitized if needed). Readers skip posts with fake examples.
- Explain why before explaining what. "We need `rombar=0` because QEMU calls `pci_map_rom()` which..." is more useful than "Set `rombar=0`."
- Include the failure before the fix. The debugging path is often more valuable than the answer.
- Code blocks should be focused. A 50-line block of YAML with no annotation teaches less than a 15-line block with comments on the non-obvious parts.

### 4. AI Collaboration Note

A structured callout in every post. Required format, all four fields:

```markdown
> **AI Collaboration Note**
>
> *What Claude contributed:* [specific contribution — scaffold, diagnosis, option-presenting]
>
> *Where it needed correction:* [specific failure and how it was caught — be honest]
>
> *Prompt that worked:* [example prompt, paraphrased or verbatim]
>
> *Using a different AI tool?* [how to adapt the approach to other tools]
```

The "Where it needed correction" field is the most important. If every AI Collaboration Note says the AI was perfect, the reader will not trust any of them.

### 5. How to Adapt (optional)

For readers not using the same tool or stack, a short section on how the approach generalizes. Keep it to a paragraph or a short callout.

### 6. Lessons

3-6 bullet points. Each one should be actionable or memorable, not a restatement of what the post already said.

Good lesson format:
- **Bold the principle.** Then one sentence explaining why. ("**`KC_HOSTNAME_URL` is the single source of truth for every OIDC consumer.** Change it after deployment and you'll spend an afternoon updating every service.")

Bad lesson format:
- "We learned that Keycloak requires configuration." (obvious)
- A bullet that just summarizes a section (redundant)

---

## Part 3: Voice and Style Conventions

These apply to all content: posts, social posts, image captions, alt text.

### Rules

- **First-person narrative.** "I deployed," not "one should deploy."
- **No em-dashes (—) or hyphens used as dashes.** Replace with: colons, commas, semicolons, or parentheses. This is a hard rule with no exceptions.
- **Specific over generic.** "The SSH username must be the OS root user, not the API token ID" beats "you may encounter authentication issues."
- **Show the failure.** Don't sanitize the narrative. The post where everything goes wrong on the first try is the most valuable one.
- **Personal moments belong.** "I was beyond ecstatic. I wanted to scream expletives into the chat but had to save the tokens." These are what readers remember.
- **Headers are titles, not sentences.** Use title case for `## Headers`.

### What to Avoid

- Filler transitions ("Now that we've covered X, let's move on to Y")
- Hedging language ("It might be worth considering possibly...")
- Generic AI disclaimers at the top of every post
- Explaining what Kubernetes is to an audience that already runs it

---

## Part 4: AI Collaboration Patterns for Writing

### Drafting from Source Material

The best technical posts come from real session logs, changelogs, and notes, not from trying to write from memory. Feed the AI:

- Commit messages and PR descriptions from the sessions being documented
- CHANGELOG entries
- Session notes and gotchas registry entries
- Actual error messages and dmesg output

Prompt pattern:
```
Here are the session notes and changelog entries for [topic]:
[paste]

Write a technical blog post following this structure:
1. Opening moment (the specific incident or decision)
2. Context (what was already in place)
3. The work (decisions with code)
4. AI Collaboration Note (all four fields)
5. Lessons (3-5 bullets)

Voice: first-person, specific, no em-dashes. Show failures before fixes.
```

### Voice Injection

When the AI draft lacks the author's voice, inject specific moments:

Prompt pattern:
```
The draft is technically accurate but reads like documentation.
Here are some personal moments from the actual experience:
[paste 2-3 specific personal notes]

Integrate these naturally without making them feel forced.
Keep the technical depth. The goal is prose that sounds like a practitioner
who was actually there, not a tutorial author who wasn't.
```

### Editing for Dashes

Run this check on every draft before review:

```
Scan this post for em-dashes (—) and hyphens used as punctuation dashes (--).
Replace each one with the most appropriate alternative: colon, comma,
semicolon, or parentheses. Do not change hyphenated compound words
(self-hosted, production-grade, etc.) or hyphens in code.
```

---

## Part 5: Multi-Agent Review Process

Run independent reviews using multiple AI agents before publishing. Each agent reviews the full post against a structured prompt and returns a score and findings.

### Review Prompt Template

```markdown
You are reviewing a technical blog post for publication.
Score it 1-10 on each dimension and list specific findings.

**Post:**
[paste full post]

**Dimensions:**
1. Technical accuracy — are facts, commands, and configs correct?
2. Narrative quality — does the opening hook work? Is the arc clear?
3. Voice authenticity — does it sound like a practitioner, not a tutorial?
4. Practical value — will readers learn something actionable?
5. Publication readiness — grammar, style, structure, completeness

**For each dimension:**
- Score (1-10)
- Specific praise (what works)
- Specific issues (what to fix, with line references if possible)

**Overall:**
- APPROVE / REVISE / REJECT
- Top 3 priorities before publishing
```

### Review Agents

Run at least two independent reviews per post (different models or tools):
- Claude (via API or Claude.ai)
- Gemini (via Gemini.google.com or API)
- GPT-4 / Codex (via ChatGPT or API)

### Scoring Rubric

| Score | Meaning |
|-------|---------|
| 9-10 | Publish as-is |
| 7-8 | Minor fixes only |
| 5-6 | Substantive revision needed |
| 3-4 | Major structural problems |
| 1-2 | Restart or abandon |

### Analysis Report

After collecting all reviews, write a synthesis:

```
## Cross-Agent Analysis

**Consensus findings (all agents flagged):** [list]
**Divergent findings (agents disagree):** [list with which agent said what]
**Unanimous praise:** [what all agents liked]
**Priority fixes:** [ranked list of what to address first]
```

### Post-Review Checklist

Before final publication:

- [ ] All `[User Added]` or similar editorial markers removed
- [ ] All `<!-- comment -->` HTML comments removed or filled
- [ ] No em-dashes or hyphens as dashes in prose
- [ ] Grammar issues fixed (run through grammar checker as final pass)
- [ ] AI Collaboration Note has all four fields
- [ ] Code blocks are accurate and tested (or clearly marked as illustrative)
- [ ] Personal identifiers sanitized per your sanitization map
- [ ] YAML frontmatter stripped (for Substack) or retained (for static sites)

---

## Part 6: Build Pipeline

### Dependencies

```bash
uv add markdown playwright
uv run playwright install chromium
```

### Medium Build

Converts markdown posts to browser-pasteable HTML with:
- YAML frontmatter stripped automatically
- Mermaid diagrams rendered to PNG via Playwright
- Tables rendered to PNG via Playwright (upload markers included)
- Image upload placeholders for screenshots
- Series footer added automatically

```bash
uv run scripts/build_medium.py                          # all posts
uv run scripts/build_medium.py posts/05-*.md            # single post
uv run scripts/build_medium.py --images                 # render tables + diagrams
uv run scripts/build_medium.py --images posts/05-*.md   # single post with images
```

**Workflow:** Open `dist/medium/<post>.html` in browser, `Ctrl+A`, `Ctrl+C`, paste into Medium editor.

Upload markers appear as colored banners:
- Yellow: `📊 TABLE N — upload image: filename.png`
- Blue: `📐 DIAGRAM N — upload image: filename.png`

### Substack Build

Builds only the Substack-specific posts by default:

```bash
uv run scripts/build_substack.py                        # Substack launch post only
uv run scripts/build_substack.py posts/any-post.md      # any specific post
uv run scripts/build_substack.py --images               # with rendered images
```

### Updating URLs

Two constants to update in each script once platforms are live:

In `scripts/build_medium.py`:
```python
SUBSTACK_URL = "https://YOUR-SUBSTACK-URL"
```

In `scripts/build_substack.py`:
```python
MEDIUM_SERIES_URL = "https://YOUR-MEDIUM-SERIES-URL"
```

---

## Part 7: Cover Image Generation

### Style Guide

Consistent visual language makes a series look intentional on a profile page.

**Recommended base style (append to every prompt):**
> photorealistic render, dramatic cinematic lighting, deep blue and purple color palette, dark background, high detail, 16:9 aspect ratio, sharp focus, no text

**Dimensions:** 1400 x 787px minimum (Medium recommended)

**Tools:** Midjourney, DALL-E 3, Stable Diffusion, Ideogram, Flux

### Consistency Tip

Once you find a style you like, use Midjourney's `--sref` (style reference) flag to regenerate all other covers in the same style. This is faster than regenerating from scratch and ensures visual cohesion.

### Prompt Structure

```
[Subject specific to post content],
[Action or state that conveys the post's theme],
[1-2 specific visual elements],
[base style: photorealistic render, dramatic cinematic lighting,
deep blue and purple color palette, dark background, high detail,
16:9 aspect ratio, sharp focus, no text]
```

---

## Part 8: Platform Strategy

### Publication Order

1. **Medium first** — build the series content and get the URLs
2. **Substack second** — publish the launch/intro post with the Medium series link
3. **Reddit and social same day** — link to Medium

### Platform Roles

| Platform | Content | Audience |
|----------|---------|---------|
| Medium | Full technical series | Practitioners, discovery |
| Substack | High-level methodology newsletter | Followers of your work |
| r/homelab | Full series link | Homelab community |
| r/selfhosted | SSO/self-hosted angle | Self-hosted community |
| LinkedIn | Build story, methodology, numbers | Engineering professionals |
| Twitter/X | Hook + link | General tech audience |

### Medium Tips

- Publish in forward order (Post 01 first, Post 16 last) so your profile shows them in correct sequence
- Create a Series (List) on Medium and add each post as you publish
- Use 5 tags per post — mix broad (kubernetes, devops) with specific (gitops, fluxcd)
- Submit to publications (Better Programming, Level Up Coding, HackerNoon) after publishing
- Add a standard footer to every post linking to your newsletter and GitHub repo

### Substack Tips

- Substack is a newsletter first — the email is the product, not the page
- The launch post should be a narrative hook, not a technical tutorial
- Future posts: high-level methodology, not technical deep dives (those live on Medium)
- Include a link to the Medium series in every Substack post

### Reddit Tips

- **r/homelab:** Link post, `Blog` flair, include a detailed writeup in the body or comments
- **r/selfhosted:** Text post (not link post), link in body, explain what the self-hosted angle is — the audience cares about the apps, not the AI
- Post r/selfhosted on a Friday if the `Built With AI (Fridays!)` flair is available

### Social Post Templates

**Tweet/X (240 chars + URL):**
```
[One-sentence hook about the problem]

[One-sentence outcome]

[Short series description]:
[LINK]
```

**LinkedIn:**
- Open with the personal before/after story
- List the technical outcomes as bullets
- Close with why it matters to practitioners
- Link to Medium and newsletter

---

## Part 9: Sanitization

If your content includes personal identifiers, build a sanitization map before writing any posts.

### Sanitization Map Template

```markdown
# Sanitization Map

## Network Addressing
| Real value | Sanitized value | Context |
|---|---|---|
| 192.168.x.x | 10.0.0.x | Home LAN subnet |

## Hostnames
| Real value | Sanitized value |
|---|---|
| your-real-hostname | generic-hostname |

## Personal Identifiers
| Real value | Sanitized value |
|---|---|
| yourusername | homelab-admin |
| your@email.com | admin@example.com |

## Omitted Content
| Content | Reason |
|---|---|
| [specific apps/content] | [why omitted] |
```

### Sanitization Verification

```bash
grep -r "real-value" --include="*.yaml" --include="*.md" .
```

Run this check against your sanitization map before every publication.

---

## Appendix A: Post Review Checklist

```
[ ] Series header present (Series, Part, Tags)
[ ] Opening hook — specific moment or problem, not a table of contents
[ ] No em-dashes or hyphens as punctuation dashes
[ ] Code blocks are accurate and properly language-tagged
[ ] AI Collaboration Note has all four fields
[ ] All editorial markers removed ([User Added], HTML comments, etc.)
[ ] Personal identifiers sanitized
[ ] YAML frontmatter decision made (strip for Substack/Medium, keep for static sites)
[ ] Lessons section has 3-6 bullets, each actionable
[ ] Footer with links to GitHub repo and newsletter
[ ] Medium build tested (open HTML in browser, verify paste result)
[ ] Cover image generated and sized at 1400x787px or larger
```

---

## Appendix B: AI Collaboration Note Examples

**Strong note (specific, honest):**
```
*What Claude contributed:* The rombar/pci_map_rom root cause analysis,
the udev FLR rule, and the cgroup2 dynamic major number detection were
all produced by Claude given crash symptoms and dmesg output.

*Where it needed correction:* Claude was optimistic after each fix —
"this should resolve it" after rombar, again after FLR, again after
vendor-reset removal. Each fix addressed a real issue but none addressed
the underlying hardware incompatibility. Human judgment was required
to recognize the pattern and call it.

*Prompt that worked:* "The host kernel panicked during NVIDIA driver init.
Here is the dmesg output. What is pci_map_rom doing and why would it
fail on X299 hardware?"

*Using a different AI tool?* Any model can interpret dmesg output and
suggest VFIO fixes. The value is in the iterative loop — share the error,
get a hypothesis, test it, share the result.
```

**Weak note (avoid):**
```
*What Claude contributed:* Claude helped write the code.
*Where it needed correction:* Sometimes it made mistakes.
*Prompt that worked:* "Write the configuration."
*Using a different AI tool?* Any AI tool will work similarly.
```

---

## Appendix C: Multi-Agent Review Scoring Sheet

```markdown
## Review: [Post Title]
**Date:** YYYY-MM-DD
**Reviewers:** [list agents used]

| Dimension | Agent 1 | Agent 2 | Agent 3 | Consensus |
|-----------|---------|---------|---------|-----------|
| Technical accuracy | /10 | /10 | /10 | |
| Narrative quality | /10 | /10 | /10 | |
| Voice authenticity | /10 | /10 | /10 | |
| Practical value | /10 | /10 | /10 | |
| Publication readiness | /10 | /10 | /10 | |
| **Total** | /50 | /50 | /50 | |

**Consensus issues:**

**Divergent findings:**

**Priority fixes before publishing:**
1.
2.
3.

**Decision:** APPROVE / REVISE / REJECT
```
