"""표지 비교 시트: 각 덱의 표지를 C07~C11 로 렌더링해 한 장에 모은다 (행 = 덱, 열 = 표지, 레드 테두리 = 현재 배정).
    python scripts/covers.py issues/2026-10-16-*.json   →  output/_covers/covers_sheet.png"""
import json
import sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from abn import config, render as R

cfg = config.load()
VARIANTS = ["C07", "C08", "C09", "C10", "C11"]
W, H, G = 324, 405, 16
paths = sys.argv[1:]
sheet = Image.new("RGB", (G + len(VARIANTS) * (W + G), G + len(paths) * (H + G)), (24, 24, 24))
draw = ImageDraw.Draw(sheet)
for r, p in enumerate(paths):
    spec = json.loads(Path(p).read_text(encoding="utf-8"))
    deck = {**spec["deck"], "slides": []}
    chosen = deck.get("cover") or cfg["series"][spec["series"]]["covers"][0]
    if not deck.get("cover_stat"):       # 숫자 표지 미리보기용: 첫 숫자 장의 값을 빌려 온다
        for s in spec["deck"]["slides"]:
            if s.get("stats"):
                deck["cover_stat"] = {"value": s["stats"][-1]["value"]}
                break
    for c, v in enumerate(VARIANTS):
        out = Path("output/_covers") / Path(p).stem / v
        html = R.render_html(deck, spec["sources"], "", "dark", "", cfg, cover=v)
        files, over = R.render_png(html, out)
        im = Image.open(files[0]).convert("RGB").resize((W, H), Image.LANCZOS)
        x, y = G + c * (W + G), G + r * (H + G)
        sheet.paste(im, (x, y))
        if v == chosen:
            draw.rectangle([x - 5, y - 5, x + W + 4, y + H + 4], outline=(231, 1, 1), width=5)
        if over:
            print("넘침:", Path(p).stem, v)
Path("output/_covers").mkdir(parents=True, exist_ok=True)
sheet.save("output/_covers/covers_sheet.png")
print("output/_covers/covers_sheet.png")
