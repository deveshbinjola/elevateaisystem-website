#!/bin/bash
# Rebuild the compiled Tailwind CSS for the pages that used the Play CDN.
# Run after adding or changing Tailwind utility classes on any of them:
#
#   ./tailwind/build.sh
#
# One file per page (assets/tw-<page>.css), scanned from that page only.
# The homepage keeps Tailwind's preflight (it ran the CDN with no config);
# the other pages had preflight turned off, so theirs stays off.
set -euo pipefail
cd "$(dirname "$0")/.."
SITE="$(pwd)"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
printf '@tailwind base;\n@tailwind components;\n@tailwind utilities;\n' > "$TMP/in.css"

# five-leaks, the-ten-second-run and behavioral-health moved to site.css (+svc.css) on 2026-10-01; the old
# five-leaks content now lives at guides/billing-census-checks.
for p in index leak-checklist guides/billing-census-checks; do
  n="$(basename "$p")"
  pf=false; [ "$p" = index ] && pf=true
  printf 'module.exports={content:["%s/%s.html"],corePlugins:{preflight:%s}}\n' "$SITE" "$p" "$pf" > "$TMP/cfg-$n.js"
  npx --yes tailwindcss@3.4.17 -c "$TMP/cfg-$n.js" -i "$TMP/in.css" -o "assets/tw-$n.css" --minify 2>/dev/null
  echo "built assets/tw-$n.css ($(wc -c < "assets/tw-$n.css") bytes)"
done
