"""디자인 시안 비교: 같은 덱(issues/*.json)을 시안 A·B·C 로 렌더링한다. DB 에 기록하지 않는다.
    python scripts/concepts.py issues/2026-10-16-business.json   →  output/_concepts/<덱>/<시안>/ + preview"""
import json
import sys
from datetime import date
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from abn import config, pipeline as P, render as R

NAMES = {"a": "HUD", "b": "Orbit", "c": "Editorial", "d": "흑백교차", "e": "글로우", "p": "사진형", "photo": "클린_사진카드", "icon": "클린_아이콘타일", "split": "클린_분할패널", "bleed": "사진배경_풀블리드", "duo": "사진배경_레드듀오톤", "mosaic": "사진배경_모자이크"}
cfg = config.load()
spec = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
styles = sys.argv[2].split(",") if len(sys.argv) > 2 else ["a", "b", "c"]
d = date.fromisoformat(spec["date"])
scfg = cfg["series"][spec["series"]]
issue_no = P.issue_no_for(cfg, spec["series"], d)
deck = spec["deck"]
name = Path(sys.argv[1]).stem
for st in styles:
    out = Path("output/_concepts") / name / st
    html = R.render_html(deck, spec["sources"], scfg["label"], cfg.get("theme", "dark"), f"No.{issue_no:02d}", cfg,
                         cover=deck.get("cover") or scfg["covers"][0], issue_no=issue_no, style=st)
    sizes = {}
    files, over = R.render_png(html, out, sizes)
    R.preview(files, out.parent / f"preview_{st}_{NAMES.get(st, st)}.png")
    small = [k for k, v in sizes.items() if v < cfg["review"]["min_font_px"]]
    print(f"{name} 시안 {st.upper()}({NAMES.get(st, st)}): {len(files)}장, 넘침 {over or '없음'}, 작은 글씨 {small or '없음'}")
