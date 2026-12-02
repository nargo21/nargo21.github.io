# NARGO MIND website — guide for Claude

Read this before changing anything in this repo. Items marked **(guess)** were inferred from the code and still need the owner's confirmation.

## What NARGO MIND is

- An **online academy for mental performance in esports** ("mental training for esports").
- Founded by an esports mental coach who has worked with national teams, clubs and academies. The name comes from the founder's nickname, **Nargo**; MIND is the work itself.
- **Audience:** competitive players, teams and clubs, national teams/federations, and academies. Game-agnostic ("any title").
- **What it trains (six pillars):** Preparation, Focus, Composure under pressure, Communication, Reset after mistakes, Drive and sustainability.
- **Method (four steps):** Understand → Spot patterns → Practise → Review.
- **Values:** Clarity, Care ("the person comes before the player"), Honesty ("no hype"), Craft.
- All sessions are **online and live**. A coaching team is still forming (coach profiles say "Coming soon").
- **Primary call to action:** WhatsApp. Email is preferred for organisations.

## Brand

### Name and slogan
- Always write the name **NARGO MIND** in capitals, in every language. In the logo/brand lockup, "NARGO" is bold and "MIND" is lighter and cyan.
- Slogan (English in every language, kept LTR): **"Train the Mind. Elevate the Game."** — second half is emphasised. It is the home page headline and appears in the footer (it was deliberately removed from the header and mobile menu). Do not translate it unless the owner asks.

### Colours (exact, from `assets/css/site.css`)
Dark theme only (`color-scheme: dark`). There is no light mode.

| Token | Hex | Use |
|---|---|---|
| `--bg` | `#070B14` | "Night arena ink", page background, `theme-color` |
| `--bg2` | `#0A1120` | Alternate band background |
| `--panel` | `#0E1727` | Cards, menus |
| `--panel2` | `#121D31` | Raised panels |
| `--ink` | `#EAF5F8` | Main text |
| `--mute` | `#A6B7C0` | Secondary text, leads |
| `--dim` | `#7F939D` | Small print |
| `--cy` | `#2BD4E3` | **Signal cyan**, primary accent: labels, links, lines, "MIND" |
| `--cy2` | `#168C9D` | Darker cyan |
| `--lime` | `#C3F160` | **Clutch lime**, used sparingly: primary buttons, focus rings, highlights |
| `--lime2` | `#D6F78F` | Lime hover |
| `--line` / `--line2` | `rgba(226,240,246,.10)` / `.18` | Borders |

Text on lime buttons is `#0A1206`. Use the CSS variables, never new hard-coded colours. Lime is "one sharp" accent; don't spread it across large areas.

### Typography
- Headings: **Space Grotesk** (400–700). Body: **Inter** (400–600).
- Arabic: **Readex Pro** for both headings and body (loaded only on `/ar/` pages), larger body size (17px, line-height 1.8) and no negative letter-spacing.
- Fonts are self-hosted in `assets/fonts/` (woff2: latin, latin-ext and arabic subsets, SIL OFL). The `@font-face` rules are at the top of `site.css`, and `head()` in `tools/build.py` preloads the first fonts each page needs. No Google Fonts requests.

### Visual idea
The site behaves like a **broadcast overlay / tactical HUD**: reticles, readouts, signal lines. Hero picture: noisy particle trails pass through a focus reticle and leave as clean parallel lines (noise → focus → clear decisions). Illustrations and icons are hand-written inline SVG in `tools/art.py` (line icons, 24px grid, `currentColor` strokes). No stock photos.

Layout: wide cinematic hero, full-bleed bands, 1240px content width (`--max`), 16px radius (`--r`), cards that stack below ~600px.

### Voice and tone
- **Confident, calm, precise. A coach talking to competitors, not a hype reel.**
- Plain language, short sentences, second person ("you"). Practical over abstract ("tools for your next scrim, not just ideas").
- Uses esports vocabulary naturally: scrims, rounds, maps, comms, tilt, clutch.
- **Evidence-based and honest:** claims are backed by cited research (see `REFS` in `build.py` and the Science page) and the site says where evidence is thin. Never invent statistics, studies, testimonials, client names or results. Never promise wins or guaranteed outcomes.
- The owner deliberately **removed** the disclaimer copy (the "this is not therapy / no guaranteed results" notice bands, footer note and related FAQ items) on 2026-12-01. Don't add disclaimer notices back unless asked; simply avoid making clinical or guaranteed-result claims in the copy.
- No exclamation-mark hype, no emojis in site copy.

## Languages

Three languages with identical structure:
- English at the root (`/`, default and `x-default`)
- Arabic at `/ar/` (`dir="rtl"`)
- French at `/fr/`

Rules:
- Every text change must be made in **all three** content files. The build fails if their keys or list lengths differ.
- Arabic should be natural Modern Standard Arabic, not a word-for-word translation. Keep brand name, slogan and game titles (e.g. Counter-Strike) in Latin script.
- Use logical CSS properties (`margin-inline`, `inset-inline-start`, etc.) so RTL works; add `class="flip"` to directional icons.
- French numbers use a comma decimal separator (handled in `build.py`).

## Tech stack and files

Plain static site on **GitHub Pages** (no Jekyll: `.nojekyll`). No framework, no npm, no bundler. Pages are **generated by a Python 3 script**.

```
index.html, programs.html, method.html, science.html,
academy.html, faq.html, contact.html, 404.html   # English output (generated, except 404)
ar/*.html, fr/*.html                              # Arabic and French output (generated)
assets/css/site.css    # all styles + design tokens (hand-written)
assets/js/site.js      # header, language menu, mobile drawer, reveal animations (vanilla JS)
assets/img/logo.svg, logo-mark.svg
favicon.ico, apple-touch-icon.png, site.webmanifest  # app icons (root, hand-made)
assets/img/favicon.svg, icon-192.png, icon-512.png, icon-maskable-512.png
tools/build.py         # page templates, contact details, research references, builds everything
tools/content_en.py    # all English wording
tools/content_ar.py    # all Arabic wording
tools/content_fr.py    # all French wording
tools/art.py           # inline SVG icons and illustrations
```

**Never edit the generated `.html` files directly.** Change the source in `tools/` (or the CSS/JS in `assets/`), then rebuild. `404.html` is not generated by the build **(guess: edit it by hand)**.

Where things live:
- Wording → `tools/content_*.py`
- Contact links (WhatsApp, email, Instagram, LinkedIn), site URL, slogan, research references → top of `tools/build.py`
- Page list and nav order → `PAGES` / `NAV` in `tools/build.py`
- Colours, spacing, fonts → `:root` in `assets/css/site.css`

Conventions:
- CSS and JS links get a cache-busting `?v=<hash>` automatically from the build, so rebuild after any CSS/JS change.
- Escape text with `e()` / attributes with `a()` in `build.py`.
- External links open in a new tab with `rel="noopener"` (use the `ext()` helper).
- Keep accessibility features: skip link, `aria-current`, `aria-expanded`, visible lime focus ring, `prefers-reduced-motion` handling in `site.js`.
- Short class names are the existing style (`.hdr`, `.ftr`, `.btn-p`, `.btn-g`, `.rv` for reveal). Reuse existing components before adding new ones.

## Build, preview, deploy

```bash
python3 tools/build.py          # rebuilds all 21 pages (3 languages × 7 pages)
python3 -m http.server 8000     # preview at http://localhost:8000/
```

Deploy: push to `main`; GitHub Pages serves the repo root at https://nargo21.github.io/ **(guess: Pages source is `main` / root)**. Commit the regenerated HTML together with the source change.

Automatic build: `.github/workflows/build.yml` runs `tools/build.py` on every push to a branch other than `main` and commits the regenerated HTML, `sitemap.xml` and `robots.txt` back to that branch ("Rebuild pages"). You can push source-only changes and let it build; pull before pushing again on the same branch.

Previews: Vercel is connected only for preview links. `vercel.json` serves the committed HTML with no build step and sends `X-Robots-Tag: noindex` so Vercel URLs never get indexed. Every pull request gets a Vercel preview link; production stays on GitHub Pages. Don't add the custom domain or production DNS to Vercel without the owner's approval.

Before committing, check the build prints `built 21 pages`, and look at the changed page in EN, AR and FR (especially RTL layout on mobile width). Don't commit `tools/__pycache__/`.

## Don't

- Don't add a light theme, new brand colours or new fonts without the owner's approval.
- Don't change contact details, the slogan or the brand name casing.
- Don't add trackers, analytics or third-party scripts without asking.
- Don't push directly to `main`; open a pull request for the owner to review.
