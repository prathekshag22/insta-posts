#!/usr/bin/env bash
# Render one post: studio/render.sh posts/<date-slug>
# Reads <post>/post.json, writes <post>/slides/slide_NN.png and <post>/preview.png
set -euo pipefail
POST="${1:?usage: studio/render.sh posts/<date-slug>}"
HERE="$(cd "$(dirname "$0")" && pwd)"
BUILD="$(mktemp -d)"
THEME=$(python3 -c "import json,sys;print(json.load(open(sys.argv[1])).get('theme','editorial'))" "$POST/post.json")
if [ "$THEME" = "riso" ]; then R=render_riso.py; else R=render_html.py; fi
N=$(python3 "$HERE/$R" "$POST/post.json" "$BUILD")
if [ "$N" -gt 10 ]; then echo "ERROR: $N slides. Instagram's API allows max 10 per carousel." >&2; exit 1; fi
CHROME=$(command -v google-chrome || command -v chromium || command -v chromium-browser)
mkdir -p "$POST/slides"
for f in "$BUILD"/s*.html; do
  i=$(basename "$f" .html | sed 's/^s//')
  "$CHROME" --headless=new --no-sandbox --disable-gpu --hide-scrollbars --allow-file-access-from-files \
    --virtual-time-budget=3000 --window-size=1080,1350 --screenshot="$POST/slides/slide_$i.png" "file://$f" 2>/dev/null
done
python3 - "$POST" <<'PY'
import sys,glob
from PIL import Image
p=sys.argv[1]; fs=sorted(glob.glob(p+'/slides/slide_*.png'))
w,h=270,338; cols=5; rows=(len(fs)+cols-1)//cols
m=Image.new('RGB',(w*cols,h*rows),'#F3EDE3')
for k,f in enumerate(fs): m.paste(Image.open(f).resize((w,h)),((k%cols)*w,(k//cols)*h))
m.save(p+'/preview.png'); print(f'{len(fs)} slides -> {p}/slides, preview -> {p}/preview.png')
PY
