# CLAUDE.md

Guidance for AI assistants working in this repository.

## What This Is

`ai-site-build-showcase` is a **portfolio gallery** for AI-assisted website and
app builds, with a healthcare focus. It demonstrates a prompt-to-interface
workflow: define the audience, generate structure, build a working static
version, inspect it, and iterate toward clarity.

There is **no application code, no build step, and no dependencies**. The repo
is plain static HTML/CSS plus Markdown documentation, deployed to GitHub Pages.
Treat it as content and static markup, not a software project.

## Repository Structure

```
.
├── README.md                    # Project overview, live demo links, recruiter framing
├── LICENSE                      # MIT
├── assets/
│   └── site-build-dashboard-preview.svg   # Preview graphic used in README
├── case-studies/                # Markdown write-ups (Brief / Build Approach / Result)
│   ├── clinical-landing-page.md
│   ├── education-waitlist-page.md
│   └── ops-dashboard.md
├── docs/
│   ├── recruiter-quick-scan.md  # "What this demonstrates" / "What to ask me"
│   └── toolkit.md               # Curated, verified tools/models for this workflow
├── gallery/                     # The deployed site (this dir is published to Pages)
│   ├── index.html               # Landing page with case-study cards
│   └── synthetic-ops-dashboard.html   # Standalone dashboard prototype
├── prompts/
│   └── prompt-to-site-workflow.md     # The 6-step build workflow
├── scripts/
│   └── check-site.py            # Stdlib-only validator for gallery/ (lint/test)
├── .vale.ini                    # Vale config (copy linting)
├── .vale/styles/Healthcare/     # Self-contained Vale style (overpromising rule)
├── .claude/
│   ├── settings.json            # Registers the SessionStart hook
│   └── hooks/session-start.sh   # Runs check-site.py at session start
└── .github/workflows/
    └── pages.yml                # CI (validate + advisory quality) + Pages deploy
```

## Development Workflow

- **No build tooling / dependencies.** There is nothing to install, bundle, or
  transpile. Do not add a package manager, bundler, or framework unless
  explicitly asked.
- **Preview locally** by opening the HTML files directly in a browser:
  - `gallery/index.html` — the landing/gallery page
  - `gallery/synthetic-ops-dashboard.html` — the dashboard prototype

### Validate the site (`scripts/check-site.py`)

`python3 scripts/check-site.py` is the repo's lint/test. It's a
**dependency-free, stdlib-only** validator for the deployable `gallery/`
directory. It fails (exit 1) if any page:

- doesn't parse as HTML,
- references an **external resource** (`<link href>`, `<script src>`, or
  `<img src>` pointing at `http://`, `https://`, or `//`) — pages must stay
  self-contained; `data:` URIs are allowed,
- has an internal `<a href>` relative link that doesn't resolve to a file in
  `gallery/`, or
- (dashboard) is missing the synthetic-data disclaimer (the word "synthetic").

Run it after editing anything under `gallery/`, and before pushing to `main`
(which auto-deploys). It accepts an optional path arg to override the gallery
dir.

### SessionStart hook (web / mobile sessions)

`.claude/hooks/session-start.sh` (registered in `.claude/settings.json`) runs
`check-site.py` at the start of every session so you immediately know whether
the site is deploy-healthy — useful on web/mobile where you can't eyeball the
rendered page. It runs **synchronously** and is non-fatal: it surfaces problems
but still lets the session start, and also exports `SITE_DIR` for convenience.
The hook takes effect for all future sessions once merged into `main`.
- **CI + deployment (`.github/workflows/pages.yml`).** Runs on pushes to `main`,
  on pull requests, and via `workflow_dispatch`. Three jobs:
  - `validate` — **hard gate**: runs `check-site.py`. Deploy depends on it, so a
    broken site never reaches Pages.
  - `quality` — **advisory** (`continue-on-error`, does not block deploy): W3C Nu
    HTML validation, `lychee` link checking, and Vale copy linting. Promote any
    of these into `validate` once you trust their runs.
  - `deploy` — uploads `gallery/` to GitHub Pages; runs only on non-PR events
    after `validate` passes. Only files under `gallery/` are served.
  Live URLs:
  - Gallery: https://michaelrdionne.github.io/ai-site-build-showcase/
  - Dashboard: https://michaelrdionne.github.io/ai-site-build-showcase/synthetic-ops-dashboard.html

### Copy linting (Vale)

`.vale.ini` + `.vale/styles/Healthcare/` define a **self-contained** Vale style
(no external packages, no `vale sync`) that flags overpromising language in the
gallery copy — enforcing the healthcare copy discipline below. Runs as an
advisory CI step; run locally with `vale gallery` after installing Vale. Keep
tokens high-signal to avoid false positives (see the style's README).

See `docs/toolkit.md` for a curated, verified list of other tools and models
that fit this workflow (synthetic data, classless CSS, prompt systematization,
copy-safety and accessibility models).

## Key Conventions

### HTML pages (`gallery/`)
- **Single-file, self-contained.** Each page is one `.html` file with all CSS
  inlined in a `<style>` block. No external stylesheets, scripts, fonts, or
  images. Keep it that way — pages must render standalone offline.
- Start with `<!doctype html>`, `<html lang="en">`, `charset=utf-8`, and a
  responsive viewport meta tag.
- Use semantic elements (`header`, `main`, `section`, `article`) and
  `aria-label` on sections, as the existing pages do.
- Responsive layout via CSS grid with `repeat(auto-fit, minmax(...))`; fluid
  type via `clamp()`. Avoid fixed pixel widths for containers.
- The dashboard page defines its palette with CSS custom properties in
  `:root` (`--bg`, `--ink`, `--teal`, `--gold`, `--red`, etc.). Reuse those
  variables rather than hardcoding new colors.
- Internal links between gallery pages are **relative** (e.g.
  `href="synthetic-ops-dashboard.html"`), since both files sit in `gallery/`.
  Links to case studies point at the GitHub `blob/main/...` URLs.

### Case studies (`case-studies/`)
- Follow the established three-heading structure: `## Brief`, `## Build
  Approach` (bulleted), `## Result`. Keep them short and concrete.

### Content / copy discipline (applies everywhere)
This is a **healthcare-facing** portfolio. Copy must stay restrained and
credible:
- **Synthetic and sanitized only.** Never introduce real or realistic patient
  data, private business data, production screenshots, or vendor/workflow
  exports. Gallery pages and the dashboard must be clearly synthetic (the
  dashboard states this explicitly in its footer note — preserve such
  disclaimers).
- **Live-build case studies stay unnamed.** Two case studies describe real
  sites shipped for the author's own ventures and are labeled "Live build."
  Keep that label accurate, and do **not** name the sites, brands, or URLs —
  the anonymity is deliberate, not an oversight to fix.
- **No overpromising.** Avoid guaranteed outcomes, active-placement/active-
  enrollment claims, or inflated capability statements. Separate future intent
  from current availability.
- Favor clarity and first-screen usefulness over decoration. Prefer plain
  language around clinical scope and next steps.

## Git & Contribution

- Default branch: `main`. Pushing to `main` triggers the Pages deploy.
- Keep commit messages short and descriptive (see history, e.g.
  "Add live demo links and license").
- When adding a new gallery page, also add a linking card in
  `gallery/index.html` and, where relevant, a matching case study in
  `case-studies/`.
- Do not open a pull request unless explicitly asked.
