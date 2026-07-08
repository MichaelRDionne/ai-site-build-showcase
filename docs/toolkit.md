# Workflow Toolkit

Curated, verified tools and models that fit this repo's workflow: AI-assisted,
healthcare-facing **static** sites (self-contained HTML/CSS, no build step),
synthetic-data dashboards, and GitHub Pages deploys.

Every item below was checked to exist and be maintained (verified 2026-07).
Items are grouped by the workflow improvement they enable. ⚠️ marks tools that
would introduce a build step or otherwise conflict with the "self-contained
pages, no tooling" philosophy — adopt those consciously.

## 1. Pre-deploy quality gate (implemented)

Wired into `.github/workflows/pages.yml`. `check-site.py` is the hard gate; the
rest run as advisory checks until you promote them.

- **[lycheeverse/lychee-action](https://github.com/lycheeverse/lychee-action)** —
  Rust link checker (internal + external). Drop-in Action.
- **[Cyb3r-Jak3/html5validator-action](https://github.com/Cyb3r-Jak3/html5validator-action)** —
  runs the real W3C Nu validator (Docker action; validates inline CSS too).
- **[Vale](https://github.com/vale-cli/vale)** + custom style in
  `.vale/styles/Healthcare/` — flags overpromising copy. Single Go binary, no
  npm. The custom "no overpromising" rule is the piece no off-the-shelf tool
  offers.

Accessibility auditing (not yet wired, worth adding):
- **[pa11y/pa11y-ci](https://github.com/pa11y/pa11y-ci)** — CI a11y runner;
  `npx pa11y-ci ./gallery/*.html`. (Automated a11y catches ~⅓ of WCAG issues —
  a floor, not a certification.)
- **[dequelabs/axe-core](https://github.com/dequelabs/axe-core)** — the engine
  behind most a11y tooling; `npx @axe-core/cli`.

## 2. Faster synthetic data for dashboards

- **[faker-js/faker](https://github.com/faker-js/faker)** — runs **in the
  browser** via one ESM import; a dashboard page can generate its own synthetic
  rows at load time. Zero data files, zero pipeline. Best fit.
- **[synthetichealth/synthea](https://github.com/synthetichealth/synthea)**
  (MITRE) — clinically realistic synthetic patient populations; generate CSV/
  JSON once offline and drop it next to the HTML.
- **[joke2k/faker](https://github.com/joke2k/faker)** (Python) — pre-generate a
  `data.json` with a seed for reproducible demos.
- ⚠️ **[sdv-dev/SDV](https://github.com/sdv-dev/SDV)** — ML-based synthetic data
  (lives on PyPI, not HF). Overkill unless you need distributions matching a
  real dataset.

Ready-made synthetic datasets:
- **[gretelai/gretel-patient-events-v1](https://huggingface.co/datasets/gretelai/gretel-patient-events-v1)** —
  ~1 MB synthetic patient-event timelines, Apache-2.0. Instant seed.
- **[richardyoung/synthea-575k-patients](https://huggingface.co/datasets/richardyoung/synthea-575k-patients)** —
  575k synthetic patients (large; subsample a split).

## 3. Make AI-generated HTML look designed (no framework)

- **[picocss/pico](https://github.com/picocss/pico)** — classless CSS, one
  `<link>`, semantic HTML looks designed, free dark mode. Fully aligned with the
  no-build rule.
- **[argyleink/open-props](https://github.com/argyleink/open-props)** — design
  tokens as plain CSS variables you can reference in prompts (`var(--size-3)`)
  for consistency across pages.
- **[alpinejs/alpine](https://github.com/alpinejs/alpine)** — a little
  dashboard interactivity (filters, tabs) in HTML attributes; one script tag,
  no SPA.
- **[kognise/water.css](https://github.com/kognise/water.css)** — even smaller
  classless option for throwaway prototypes.
- ⚠️ **[tabler/tabler](https://github.com/tabler/tabler)** — free dashboard UI
  kit, but pulls in Bootstrap's weight. Fine if you vendor the compiled files.
- ⚠️ **[11ty/eleventy](https://github.com/11ty/eleventy)** — the gentlest static
  site generator; adopt only when repeated headers/footers across pages become
  painful (it is a Node build step).

## 4. Prompt-to-site workflow systematization

- **[danielmiessler/Fabric](https://github.com/danielmiessler/Fabric)** —
  reusable prompts as plain-markdown "patterns" with a CLI. Closest thing to
  what `prompts/` wants to grow into; worth copying the format even without the
  tool.
- **[anthropics/prompt-eng-interactive-tutorial](https://github.com/anthropics/prompt-eng-interactive-tutorial)** —
  hands-on prompt-engineering course.
- **[dair-ai/Prompt-Engineering-Guide](https://github.com/dair-ai/Prompt-Engineering-Guide)** —
  comprehensive technique reference.
- ⚠️ **[promptfoo/promptfoo](https://github.com/promptfoo/promptfoo)** — YAML
  testing/comparison of prompt variants; `npx`, but an eval-tooling mindset.

## 5. Copy safety & accessibility models (Hugging Face)

Use these as an occasional **pre-publish gate in a separate `tools/` script**,
never inside the static repo. All are CPU-feasible unless noted.

Overpromising / claim safety:
- **[vectara/hallucination_evaluation_model](https://huggingface.co/vectara/hallucination_evaluation_model)**
  (HHEM, Apache-2.0) — scores whether a claim is supported by a source; use as a
  claim-vs-evidence checker. Most mature item here.
- **[copenlu/scientific-exaggeration-detection](https://huggingface.co/copenlu/scientific-exaggeration-detection)** —
  trained to detect when copy overstates the science. Research-grade.

Plain-language editing:
- **[grammarly/coedit-large](https://huggingface.co/grammarly/coedit-large)** —
  instruction editor ("Simplify this sentence" / "Make this more neutral").
- **[haining/scientific_abstract_simplification](https://huggingface.co/haining/scientific_abstract_simplification)** —
  rewrites dense clinical text into lay prose.

Synthetic-data safety net (de-identification):
- **[StanfordAIMI/stanford-deidentifier-base](https://huggingface.co/StanfordAIMI/stanford-deidentifier-base)** —
  credible PHI detection/replacement.
- **[obi/Medical-Note-Deidentification](https://huggingface.co/spaces/obi/Medical-Note-Deidentification)** —
  click-and-try Space; no install.

Alt-text generation (accessibility):
- **[vikhyatk/moondream2](https://huggingface.co/vikhyatk/moondream2)** —
  captioning + VQA; good for describing charts/dashboards to screen readers.
- **[HuggingFaceTB SmolVLM-256M WebGPU Space](https://huggingface.co/spaces/HuggingFaceTB/SmolVLM-256M-Instruct-WebGPU)** —
  runs 100% in your browser; nothing leaves your machine.

**Honest gaps:** there is no turnkey "medical-claims compliance checker" on HF —
HHEM + exaggeration detection + a human review pass is the realistic stack. For
readability grades, the Python `textstat` package needs no model at all.

## Avoid (verified archived / conflicting)

- **tldraw/make-real**, **shoelace-style/shoelace**, **kevquirk/simple.css** —
  all archived; don't build new work on them.
