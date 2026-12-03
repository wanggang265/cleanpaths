#!/usr/bin/env bash
# pt-follow-svg2jpg probes: sleep 60 -> fetch pt/svg-para-jpg + EN svg-to-jpg + sitemap + PT sampling pages
set -u
TMP=/tmp/ptfollow-prod
mkdir -p "$TMP"
sleep 60
fetch() { curl -s -m 30 -o "$TMP/$1.html" -w "FETCH $1 %{url_effective} -> %{http_code} (%{size_download} bytes)\n" "$2"; }
fetch pt https://cleanpaths.io/pt/svg-para-jpg/
fetch en https://cleanpaths.io/svg-to-jpg/
fetch sm https://cleanpaths.io/sitemap.xml
fetch pthub https://cleanpaths.io/pt/hub/
fetch ptjpeg https://cleanpaths.io/pt/jpeg-para-dxf/
grep -c "Para que as pessoas realmente usam SVG para JPG?" "$TMP/pt.html" | xargs echo "pt H2 hits:"
grep -c "Print Then Cut" "$TMP/pt.html" | xargs echo "pt PTC hits:"
