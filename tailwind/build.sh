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

for p in index behavioral-health five-leaks the-ten-second-run leak-checklist; do
  pf=false; [ "$p" = index ] && pf=true
  printf 'module.exports={content:["%s/%s.html"],corePlugins:{preflight:%s}}\n' "$SITE" "$p" "$pf" > "$TMP/cfg-$p.js"
  npx --yes tailwindcss@3.4.17 -c "$TMP/cfg-$p.js" -i "$TMP/in.css" -o "assets/tw-$p.css" --minify 2>/dev/null
  echo "built assets/tw-$p.css ($(wc -c < "assets/tw-$p.css") bytes)"
done
