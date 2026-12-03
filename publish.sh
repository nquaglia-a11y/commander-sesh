#!/usr/bin/env bash
# Usage: ./publish.sh <folder with snapshot.json [leaderboard.html] [art/]>
set -euo pipefail
SRC="${1:?source folder}"; cd "$(dirname "$0")"
cp "$SRC/snapshot.json" snapshot.json
[ -f "$SRC/leaderboard.html" ] && python3 build-index.py "$SRC/leaderboard.html"
[ -d "$SRC/art" ] && cp "$SRC"/art/*.webp art/ 2>/dev/null || true
[ -d "$SRC/avatars" ] && mkdir -p avatars && cp "$SRC"/avatars/*.webp avatars/ || true
git add -A
git diff --cached --quiet && { echo "Nothing changed."; exit 0; }
AT=$(python3 -c "import json;print(json.load(open('snapshot.json'))['at'][:16])")
git commit -qm "Update leaderboard snapshot ($AT)"
git push -q origin HEAD:main && echo "Pushed. Live in ~1 min."
