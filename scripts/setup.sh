#!/bin/bash
# setup.sh - instaluje zaleznosci potrzebne do trybu "wierna kopia" (ekstrakcja + scoring).
# Tryb "marka" (design.md / repo / strona) NIE wymaga niczego z tego.
set -e
HERE="$(cd "$(dirname "$0")" && pwd)"
echo "1/2 Python: python-pptx + pillow + scikit-image + numpy"
python3 -m pip install --quiet --user python-pptx pillow scikit-image numpy
echo "2/2 Node: Playwright + Chromium (do renderowania i porownan)"
if [ ! -d "$HERE/node_modules/playwright" ]; then
  ( cd "$HERE" && [ -f package.json ] || echo '{"name":"wierna-prezka-scripts","type":"module","private":true}' > package.json
    npm install playwright >/dev/null 2>&1
    npx playwright install chromium >/dev/null 2>&1 )
fi
chmod +x "$HERE"/*.sh 2>/dev/null || true
echo "Gotowe. Skrypty w: $HERE"
