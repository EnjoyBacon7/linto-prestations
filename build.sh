#!/usr/bin/env bash
# Construit dist/guide-conference-linto.pdf à partir de src/guide.md.
# Prérequis : pandoc 3+, Google Chrome (ou Chromium).
set -euo pipefail
cd "$(dirname "$0")"

CHROME="${CHROME:-}"
if [ -z "$CHROME" ]; then
  for c in "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" \
           "/Applications/Chromium.app/Contents/MacOS/Chromium" \
           google-chrome google-chrome-stable chromium chromium-browser; do
    if command -v "$c" >/dev/null 2>&1 || [ -x "$c" ]; then CHROME="$c"; break; fi
  done
fi
[ -n "$CHROME" ] || { echo "Chrome/Chromium introuvable (variable CHROME)" >&2; exit 1; }

mkdir -p build dist
pandoc src/guide.md \
  --from markdown+task_lists+fenced_divs \
  --standalone --embed-resources --resource-path=src \
  --toc --toc-depth=2 \
  --css src/style.css \
  --template src/template.html \
  --metadata pagetitle="Guide de prestation LinTO" \
  -o build/guide.html

"$CHROME" --headless=new --disable-gpu --no-pdf-header-footer \
  --print-to-pdf="$PWD/dist/guide-conference-linto.pdf" \
  "file://$PWD/build/guide.html" 2>/dev/null

echo "dist/guide-conference-linto.pdf"
