#!/usr/bin/env bash
# Build one zip per skill (for uploading to Claude apps) into dist/.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
"$root/scripts/sync-skills.sh"
mkdir -p "$root/dist"
cd "$root/parbake-skills/skills"
for s in */; do
  s="${s%/}"; rm -f "$root/dist/$s.zip"
  zip -qr "$root/dist/$s.zip" "$s" -x '*/__pycache__/*' '*.DS_Store'
  echo "dist/$s.zip"
done
