#!/usr/bin/env bash
set -u
TMP=/tmp/bsegclose-prod
mkdir -p "$TMP"
sleep 60
declare -A P=(
 [sts]="https://cleanpaths.io/screenshot-to-svg/"
 [jpg]="https://cleanpaths.io/jpeg-to-dxf/"
 [pho]="https://cleanpaths.io/photo-to-dxf/"
 [pt-jpeg]="https://cleanpaths.io/pt/jpeg-para-dxf/"
 [pt-foto]="https://cleanpaths.io/pt/foto-para-dxf/"
 [home]="https://cleanpaths.io/"
)
for k in "${!P[@]}"; do
  code=$(curl -sS -o "$TMP/$k.html" -w '%{http_code}' "${P[$k]}")
  echo "FETCH $k ${P[$k]} -> $code ($(wc -c < "$TMP/$k.html") bytes)"
done
# old title site-wide census on fetched prod pages (incl. sitemap)
curl -sS -o "$TMP/sitemap.xml" https://cleanpaths.io/sitemap.xml
echo "old-title hits: home=$(grep -c 'Clean Vectors' "$TMP/home.html" || true) sitemap=$(grep -c 'Clean Vectors' "$TMP/sitemap.xml" || true) pt-jpeg=$(grep -c 'Clean Vectors' "$TMP/pt-jpeg.html" || true) pt-foto=$(grep -c 'Clean Vectors' "$TMP/pt-foto.html" || true)"
