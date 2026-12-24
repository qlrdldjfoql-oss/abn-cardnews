"""빌드한 한 권을 보낼 파일로 정리한다 — 이름 붙인 PDF · 검수용 썸네일(PDF 를 직접 그린 것) · 쪽별 이미지(쪽 제목).
    python report/publish.py report/biweekly/2026-10.yaml
먼저 build.py 로 빌드한다(output/_report/<묶음 이름>/). 결과: output/발행/<2026.10_3주>/
  ABN-i_Weekly-AI-Insight_2026.10_3주.pdf · 쪽별이미지/01_표지.png …
묶음 파일 meta.published(발행일 YYYY-MM-DD) → 그 달 몇 번째 금요일인지로 'N주'"""
import json
import re
import shutil
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
from build import week_label  # noqa: E402  PDF 제목과 같은 '2026.10 3주'

ROOT = Path(__file__).resolve().parent.parent
ROLE = {"brand": "표지", "cover": "표지", "cta": "마지막 장"}           # 제목 대신 역할 이름을 쓰는 장


def page_name(s: dict) -> str:
    if s["type"] in ROLE:
        return ROLE[s["type"]]
    text = s.get("title") or s.get("text") or s["type"]
    text = re.sub(r"\*\*|__|[,.!?“”\"'‘’:·]", "", str(text)).replace("\n", " ")
    return re.sub(r'[\\/:*?"<>|]', "", " ".join(text.split()))       # 제목 그대로(잘라 내면 뜻이 끊긴다)


def thumbs(pdf: Path, names: list[str], dest: Path) -> None:
    """검수용 썸네일 — 쪽별 PNG 가 아니라 **PDF 파일을 직접** 그림으로 그려(pdftoppm) 쪽 번호·제목을 붙인 한 장. 받는 사람이 보는 그대로 확인한다."""
    import html
    import os
    import subprocess
    import tempfile
    from playwright.sync_api import sync_playwright
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdftoppm", "-scale-to-x", "640", "-scale-to-y", "360", "-png", str(pdf), f"{tmp}/p"], check=True)
        imgs = sorted(Path(tmp).glob("p-*.png"))
        fonts = (ROOT / "assets" / "fonts").as_uri()
        cells = "".join(f'<figure><img src="{im.as_uri()}"><figcaption><b>{k:02d}</b>{html.escape(n)}</figcaption></figure>'
                        for k, (im, n) in enumerate(zip(imgs, names), 1))
        doc = f"""<!doctype html><meta charset="utf-8"><style>
@font-face{{font-family:P;font-weight:500;src:url("{fonts}/Pretendard-Medium.woff2")}}
@font-face{{font-family:P;font-weight:700;src:url("{fonts}/Pretendard-Bold.woff2")}}
body{{margin:0;background:#1a1a1a;color:#d9d9d9;font:500 15px/1.3 P}}
h1{{margin:0;padding:28px 28px 4px;font-size:20px;color:#fff}} p{{margin:0;padding:0 28px 20px;color:#8c8c8c}}
main{{display:grid;grid-template-columns:repeat(3,640px);gap:24px 20px;padding:0 28px 32px}}
figure{{margin:0}} img{{display:block;width:640px;height:360px;border-radius:6px}}
figcaption{{display:flex;gap:10px;padding-top:9px}} b{{color:#fff}}
</style><h1>{html.escape(pdf.stem)}</h1><p>PDF 파일을 그대로 그린 검수용 썸네일 · {len(imgs)}쪽</p><main>{cells}</main>"""
        page = Path(tmp) / "sheet.html"
        page.write_text(doc, encoding="utf-8")
        with sync_playwright() as pw:
            b = pw.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None)
            pg = b.new_page(viewport={"width": 3 * 640 + 2 * 20 + 56, "height": 800})
            pg.goto(page.as_uri()); pg.evaluate("document.fonts.ready"); pg.wait_for_timeout(200)
            pg.screenshot(path=str(dest), full_page=True)
            b.close()


def main() -> None:
    src = Path(sys.argv[1])
    doc = yaml.safe_load(src.read_text(encoding="utf-8"))
    slides = []
    for s in doc["slides"]:
        slides += yaml.safe_load((ROOT / s["include"]).read_text(encoding="utf-8"))["slides"] if "include" in s else [s]
    meta, built = doc["meta"], ROOT / "output" / "_report" / src.stem
    pages = sorted((built / "pages").glob("*.png"))
    if not (built / "report.pdf").exists() or len(pages) != len(slides):
        sys.exit(f"먼저 빌드: python report/build.py {src}  (쪽 {len(pages)} / 장 {len(slides)})")
    week = week_label(meta.get("published") or src.stem).replace(" ", "_")
    base = f"{meta['brand']}_{meta['title'].replace(' ', '-')}_{week}"
    out = ROOT / "output" / "발행" / week
    if out.exists():
        shutil.rmtree(out)
    (out / "쪽별이미지").mkdir(parents=True)
    shutil.copy(built / "report.pdf", out / f"{base}.pdf")
    names = []
    for k, (f, s) in enumerate(zip(pages, slides), 1):
        names.append(f"{k:02d}_{page_name(s)}.png")
        shutil.copy(f, out / "쪽별이미지" / names[-1])
    thumbs(out / f"{base}.pdf", [n[3:-4] for n in names], out / f"{base}_썸네일.png")
    cover = next((s for s in slides if s["type"] in ("brand", "cover")), {})
    pub = str(meta.get("published") or src.stem)
    (out / "info.json").write_text(json.dumps({                      # 아카이브 사이트(report/archive.py)가 읽는다
        "id": f"{pub[:7]}-w{week.split('_')[1].rstrip('주')}", "week": week.replace("_", " "), "published": pub,
        "range": meta.get("issue", ""), "topic": re.sub(r"\*\*|__", "", str(cover.get("topic", ""))).strip(),
        "pdf": f"{base}.pdf", "pages": [n[3:-4] for n in names]}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(out.relative_to(ROOT))
    for p in [f"{base}.pdf", f"{base}_썸네일.png", *[f"쪽별이미지/{n}" for n in names]]:
        print("  " + p)


if __name__ == "__main__":
    main()
