# Healthcare Vale style

Self-contained Vale style enforcing this repo's healthcare copy discipline. No
external Vale packages are used, so `vale sync` is not required and CI runs
deterministically offline.

## Rules

- **Overpromising.yml** — flags overpromising / unsupported-claim vocabulary
  (guaranteed, cure, miracle, clinically proven, 100% safe, risk-free,
  breakthrough, etc.). Level: `error`.

## Adding terms

Edit `Overpromising.yml` and add regex tokens under `tokens:`. Keep them
high-signal to avoid false positives on legitimate copy — for example, prefer
`proven (results?|to work)` over a bare `proven`, and avoid words that also
appear in copy *describing* restraint (e.g. "active-placement" appears in
"no active-placement claims").

## Running locally

Install Vale (https://vale.sh), then from the repo root:

```
vale gallery
```

In CI this runs as an advisory step in `.github/workflows/pages.yml`. It does
not block deploys yet; promote it to the `validate` job once you're confident
in the ruleset.
