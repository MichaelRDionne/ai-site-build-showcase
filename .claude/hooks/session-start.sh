#!/bin/bash
set -euo pipefail

# SessionStart hook for ai-site-build-showcase.
#
# This is a dependency-free static site (plain HTML/CSS + Markdown), so there
# is nothing to install. Instead we validate the deployable site up front, so
# every session (web, mobile, or terminal) begins knowing whether gallery/ is
# healthy to ship to GitHub Pages.
#
# Runs synchronously: the check is fast and its output should be in context
# before the session starts.

# Persist a couple of conveniences for the session.
if [ -n "${CLAUDE_ENV_FILE:-}" ]; then
  echo "export SITE_DIR=\"${CLAUDE_PROJECT_DIR:-$PWD}/gallery\"" >> "$CLAUDE_ENV_FILE"
fi

# Validate the static site. Don't fail the session if the site has problems —
# surface them so the assistant can fix them, but let the session start.
python3 "${CLAUDE_PROJECT_DIR:-$PWD}/scripts/check-site.py" || {
  echo "check-site: reported problems above (see gallery/ HTML). Session will still start."
}
