#!/usr/bin/env python3
"""check-site.py -- validate the static HTML portfolio site in gallery/.

Checks performed on every gallery/*.html page:
  1. The file parses as HTML without raising.
  2. No external resources: <link href>, <script src>, and <img src> must not
     point at http://, https://, or protocol-relative // URLs (pages must be
     fully self-contained; data: URIs are allowed).
  3. Every internal relative <a href> resolves to a file that exists in the
     gallery directory (external links, mailto:, and #anchors are skipped).

Whole-site check:
  4. gallery/synthetic-ops-dashboard.html contains the word "synthetic"
     (case-insensitive) -- the synthetic/sanitized-data disclaimer.

Uses only the Python standard library. Exit code 0 on success, 1 on any
problem (consumed by the SessionStart hook and CI).

Usage:
  python3 scripts/check-site.py [optional/path/to/gallery]
"""

import sys
from html.parser import HTMLParser
from pathlib import Path

# Prefixes that mark an <a href> as external or a non-file target; such links
# are skipped by the file-existence check.
SKIP_LINK_PREFIXES = ("http://", "https://", "mailto:", "#", "//")

# Prefixes that mark a resource URL (<link>/<script>/<img>) as external.
EXTERNAL_RESOURCE_PREFIXES = ("http://", "https://", "//")

DASHBOARD_NAME = "synthetic-ops-dashboard.html"


class ReferenceCollector(HTMLParser):
    """Collect link and resource references from an HTML document.

    Gathers:
      * anchor_hrefs   -- every href attribute found on <a> tags
      * resource_refs  -- (tag, url) for external-resource-capable references:
                          <link href>, <script src>, <img src>
    """

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.anchor_hrefs = []
        self.resource_refs = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "a":
            href = attrs.get("href")
            if href:
                self.anchor_hrefs.append(href)
        elif tag == "link":
            href = attrs.get("href")
            if href:
                self.resource_refs.append((tag, href))
        elif tag in ("script", "img"):
            src = attrs.get("src")
            if src:
                self.resource_refs.append((tag, src))

    # <img> can appear as a self-closing (startend) tag; HTMLParser routes
    # those to handle_startendtag, whose default already calls
    # handle_starttag, so no extra handling is needed here.


def strip_fragment_and_query(url):
    """Return the path portion of a relative URL (drop #fragment and ?query)."""
    return url.split("#", 1)[0].split("?", 1)[0]


def check_file(html_path, gallery_dir):
    """Run all per-file checks on one HTML file.

    Returns a list of problem strings (empty means the file passed).
    """
    problems = []
    rel = html_path.name  # short name for messages

    # Check 1: the file parses without raising.
    text = html_path.read_text(encoding="utf-8")
    collector = ReferenceCollector()
    try:
        collector.feed(text)
        collector.close()
    except Exception as exc:  # noqa: BLE001 - report any parse failure
        problems.append(f"{rel}: failed to parse HTML: {exc}")
        return problems

    # Check 2: no external <link>/<script>/<img> resources.
    for tag, url in collector.resource_refs:
        if url.startswith("data:"):
            continue  # inline data-URI images are allowed
        if url.startswith(EXTERNAL_RESOURCE_PREFIXES):
            problems.append(f"{rel}: external resource <{tag}> -> {url}")

    # Check 3: internal relative <a href> links resolve to real files.
    for href in collector.anchor_hrefs:
        if href.startswith(SKIP_LINK_PREFIXES):
            continue  # external link, mailto, or in-page anchor
        path_part = strip_fragment_and_query(href)
        if not path_part:
            continue  # href was only a fragment/query, e.g. "?tab=1"
        target = (gallery_dir / path_part).resolve()
        if not target.is_file():
            problems.append(f"{rel}: broken internal link -> {href}")

    return problems


def main():
    # Repo root is the parent of this script's directory (script lives in
    # scripts/), so the check works regardless of the current working dir.
    script_dir = Path(__file__).resolve().parent
    repo_root = script_dir.parent

    # Optional CLI argument overrides the gallery directory.
    if len(sys.argv) > 1:
        gallery_dir = Path(sys.argv[1]).resolve()
    else:
        gallery_dir = repo_root / "gallery"

    print("check-site: validating static site")
    print(f"  gallery dir: {gallery_dir}")
    print()

    if not gallery_dir.is_dir():
        print(f"FAIL  gallery directory not found: {gallery_dir}")
        print("\ncheck-site: FAILED (1 problem)")
        return 1

    html_files = sorted(gallery_dir.glob("*.html"))
    if not html_files:
        print(f"FAIL  no *.html files found in {gallery_dir}")
        print("\ncheck-site: FAILED (1 problem)")
        return 1

    all_problems = []

    # Per-file checks.
    for html_path in html_files:
        problems = check_file(html_path, gallery_dir)
        status = "PASS" if not problems else "FAIL"
        print(f"{status}  {html_path.name}")
        for problem in problems:
            print(f"      - {problem}")
        all_problems.extend(problems)

    # Whole-site check: the dashboard page must carry a synthetic-data
    # disclaimer (the word "synthetic", case-insensitive).
    dashboard = gallery_dir / DASHBOARD_NAME
    if not dashboard.is_file():
        problem = f"{DASHBOARD_NAME}: file is missing from gallery/"
        print(f"FAIL  {DASHBOARD_NAME} (disclaimer check)")
        print(f"      - {problem}")
        all_problems.append(problem)
    elif "synthetic" not in dashboard.read_text(encoding="utf-8").lower():
        problem = f"{DASHBOARD_NAME}: missing 'synthetic' data disclaimer"
        print(f"FAIL  {DASHBOARD_NAME} (disclaimer check)")
        print(f"      - {problem}")
        all_problems.append(problem)
    else:
        print(f"PASS  {DASHBOARD_NAME} (disclaimer check)")

    # Summary and exit code.
    print()
    if all_problems:
        print(f"check-site: FAILED ({len(html_files)} files, "
              f"{len(all_problems)} problems)")
        for problem in all_problems:
            print(f"  - {problem}")
        return 1

    print(f"check-site: OK ({len(html_files)} files, 0 problems)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
