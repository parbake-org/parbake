#!/usr/bin/env bash
# Copy canonical spec artefacts into the skills bundle so each skill stays self-contained.
# Run after changing anything in manifest/.
set -euo pipefail
root="$(cd "$(dirname "$0")/.." && pwd)"
dest="$root/parbake-skills/skills/parbake-manifest/references"
cp "$root/manifest/parbake.schema.json" "$dest/parbake.schema.json"
cp "$root/manifest/example.parbake.yaml" "$dest/example.parbake.yaml"
echo "synced manifest schema + example into parbake-manifest"
