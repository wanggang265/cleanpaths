#!/usr/bin/env bash
set -u
EV=/home/ubuntu/projects/cleanpaths/docs/evidence/bseg3-deepen-2026-12-03
TMP=/tmp/bseg3-prod
mkdir -p "$EV" "$TMP"
sleep 60
# --- fetch (curl -o, never stdout) ---
declare -A P=(
 [svg-to-jpg]="https://cleanpaths.io/svg-to-jpg/"
 [for-cricut-sellers]="https://cleanpaths.io/for/cricut-sellers/"
 [jpg-to-dxf]="https://cleanpaths.io/jpg-to-dxf/"
 [jpeg-to-dxf]="https://cleanpaths.io/jpeg-to-dxf/"
 [photo-to-dxf]="https://cleanpaths.io/photo-to-dxf/"
 [pt-svg-para-jpg]="https://cleanpaths.io/pt/svg-para-jpg/"
 [home]="https://cleanpaths.io/"
)
for k in "${!P[@]}"; do
  code=$(curl -sS -o "$TMP/$k.html" -w '%{http_code}' "${P[$k]}")
  echo "FETCH $k ${P[$k]} -> $code ($(wc -c < "$TMP/$k.html") bytes)"
done
echo "FEEDBACK $(curl -sS -o /dev/null -w '%{http_code}' -X POST https://cleanpaths.io/api/feedback)"
