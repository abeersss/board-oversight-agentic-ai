#!/usr/bin/env bash
# Render the SVG figures to PNG at 2x (3200 px wide, about 500 dpi at a 6.3 inch print width). Needs Chrome or Chromium.
set -euo pipefail
cd "${1:-$(dirname "$0")/../figures}"; C="$(command -v google-chrome || command -v chromium)"
for f in *.svg; do
  h=$(grep -o 'height="[0-9]*"' "$f" | head -1 | tr -dc 0-9)
  "$C" --headless --no-sandbox --disable-gpu --hide-scrollbars --force-device-scale-factor=2 --window-size=1600,"$h" --screenshot="$PWD/${f%.svg}.png" "file://$PWD/$f" 2>/dev/null
done; ls -la ./*.png
