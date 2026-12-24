"""인사이트 리포트(16:9) → PDF + 장별 PNG + 미리보기.
    python report/build.py report/sample.yaml            # → output/_report/sample/
    python report/build.py report/sample.yaml --out output/_report/oct
내용(YAML)만 바꾸면 같은 디자인으로 다시 만든다. meta.template 으로 판을 고른다.
  report(기본) — 스위스 격자 판. 장 종류: cover contents section statement numbers milestones split timeline values
                 tricolor compare quote chart takeaways closing (report/sample.yaml 참고)
  read         — 읽히는 판(카드뉴스와 중간, 본문 34px). 장 종류: cover contents point numbers steps split chart compare
                 quote list checklist closing (report/topic.yaml 참고)"""
import argparse
import html
import os
import re
import sys
from pathlib import Path

import yaml
from jinja2 import Environment, FileSystemLoader
from markupsafe import Markup

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
from abn import brand as B  # noqa: E402  브랜드 컬러는 카드뉴스와 같은 곳(config.yaml)에서
from abn.render import photo_bw  # noqa: E402  사진 흑백·레드 듀오톤 처리는 카드뉴스와 같은 함수

W, H = 1920, 1080


def md(text: str) -> Markup:
    """**강조** → 레드, __굵게__ → 굵은 글씨(얇은 문장 속 핵심), 나머지는 이스케이프. 둘을 겹쳐 __**전화**부터 받으세요__ 처럼 쓴다."""
    out = re.sub(r"\*\*(.+?)\*\*", r"<em>\1</em>", html.escape(str(text)))
    return Markup(re.sub(r"__(.+?)__", r"<b>\1</b>", out))


def hang(text: Markup) -> Markup:
    """가운데 정렬 줄 끝의 쉼표·마침표를 폭 0 으로 밀어내, 글자만으로 가운데가 맞게(문장부호 내어쓰기)."""
    return Markup(re.sub(r"([,.])(?=\n|$|</(?:em|b)>\s*(?:\n|$))", r'<span class="hang">\1</span>', str(text)))


def week_label(published) -> str:
    """발행일 → '2026.10 3주' (그 달에서 몇 번째 발행 요일인지 = 몇 주. 금요일 발행이면 그 달 몇 번째 금요일)."""
    from datetime import date
    d = published if isinstance(published, date) else date.fromisoformat(str(published))
    return f"{d.year}.{d.month:02d} {(d.day - 1) // 7 + 1}주"


def photo(spec: dict | None, w: int, h: int) -> str | None:
    if not spec:
        return None
    return photo_bw(spec["src"], w, h, tuple(spec.get("focus", (0.5, 0.5))), spec.get("zoom", 1.0),
                    spec.get("grain", 0.04), spec.get("mode", "duo"))


# 면 → 선택자: 기본은 검정 면, 밝은 장·분할 장은 흰 면, 미스트 장, 딥 레드 장 (뒤가 이긴다)
TONE_SEL = {"dark": ".slide", "paper": ".light,.split", "light": ".mist", "red": ".deep"}
TEMPLATES = {  # 판 → (템플릿, 면 선택자 — None 이면 카드뉴스처럼 장마다 tone-* 클래스, 사진 칸 크기)
    "report": ("report.html.j2", TONE_SEL, {"cover": (760, 1080), "split": (960, 1080), "values": (720, 1080)}),
    "read": ("read.html.j2", None, {"cover": (860, 1080), "split": (860, 1080), "closing": (1920, 1080)}),
}


def render_html(doc: dict) -> str:
    tpl, tone_sel, boxes = TEMPLATES[doc["meta"].get("template", "report")]
    if doc["meta"].get("published"):                           # PDF 제목(문서 속성)에 '2026.10 3주'
        doc["meta"]["week"] = week_label(doc["meta"]["published"])
    for s in doc["slides"]:
        if s.get("emblem"):                                    # 브랜드 표지의 로고(심볼) 이미지
            s["emblem_uri"] = (ROOT / s["emblem"]).as_uri()
        if s.get("photo") and (s["type"] in boxes or s["photo"].get("box")):              # photo.box: [w, h] 로 칸 크기를 장마다 바꿀 수 있다(표지 시안)
            s["photo_uri"] = photo(s["photo"], *(s["photo"].get("box") or boxes[s["type"]]))
        for p in s.get("panels", []):
            p["photo_uri"] = photo(p.get("photo"), 960 if p is s["panels"][0] else 480, 520)
    env = Environment(loader=FileSystemLoader([Path(__file__).parent / "templates", ROOT / "templates"]), autoescape=True)  # 아이콘은 카드뉴스와 같은 icons.j2
    env.filters["md"] = md
    env.filters["hang"] = hang
    return env.get_template(tpl).render(meta=doc["meta"], slides=doc["slides"], brand_css=Markup(B.css()),
                                                     tone_css=Markup(B.tone_css(tone_sel)),
                                                     palette=B.guide(),
                                                     fonts=(ROOT / "assets" / "fonts").as_uri())


# 정렬·넘침 확인 — 빌드할 때마다 돈다. 제목이 위에 있는 장은 제목 상자 위 140 · 내용 아래 끝 960(read 판 공통 선)
CHECK_JS = r"""() => [...document.querySelectorAll('section.slide')].map((s, i) => {
  const r0 = s.getBoundingClientRect(), out = [];
  let top = 1e9, bot = 0;
  s.querySelectorAll('*').forEach(el => {
    if (el.closest('.ph') || el.classList.contains('emb') || el.closest('.hd')) return;
    const r = el.getBoundingClientRect(); if (!r.width || !r.height) return;
    if (r.right - r0.left > 1921 || r.bottom - r0.top > 1081 || r.left < r0.left - 1) out.push('쪽 밖으로 나감: ' + (el.className || el.tagName));
    if (el.matches('.box,.k,.pr,.hs') && el.scrollHeight > el.clientHeight + 1) out.push('상자 넘침: ' + el.className);
    if (!el.matches('.col,.hb,.top,.pt,.cmp,.cards,.trio,.checks')) { top = Math.min(top, r.top - r0.top); bot = Math.max(bot, r.bottom - r0.top); }
  });
  if (s.matches('.compare,.numbers,.trio,.howto') && (Math.abs(top - 140) > 2 || Math.abs(bot - 960) > 2)) out.push(`정렬 선 벗어남: 위 ${Math.round(top)} · 아래 ${Math.round(bot)} (140 · 960)`);
  if (s.innerText.includes('○○')) out.push('채우지 않은 자리(○○)가 남음');
  return out.length ? `${String(i + 1).padStart(2, '0')}쪽 ${out.join(' / ')}` : '';
}).filter(Boolean)"""


def bake(browser, pg, out: Path) -> None:
    """PDF 는 CSS 필터(blur 등)·일부 마스크를 그리지 못한다 — 효과가 걸린 장(fx-*)은 2배 해상도 JPEG 로 구워 그 장 자리에 넣는다.
    화면(PNG)과 PDF 가 같은 그림이 되게. 글자도 그 장만 그림이 되므로 효과 장(표지)에만 쓴다."""
    idx = pg.evaluate("() => [...document.querySelectorAll('section.slide')].map((s, i) => /\\bfx-/.test(s.className) ? i : -1).filter(i => i >= 0)")
    if not idx:
        return
    from PIL import Image
    hi = browser.new_page(viewport={"width": W, "height": H}, device_scale_factor=2)
    hi.goto((out / "report.html").as_uri())
    hi.evaluate("document.fonts.ready")
    hi.wait_for_timeout(300)
    secs = hi.locator("section.slide").all()
    for i in idx:
        png, jpg = out / f"_bake{i:02d}.png", out / f"_bake{i:02d}.jpg"
        secs[i].screenshot(path=str(png))
        Image.open(png).convert("RGB").save(jpg, quality=90, optimize=True)
        png.unlink()
        pg.evaluate("([i, src]) => { const s = document.querySelectorAll('section.slide')[i];"
                    " s.innerHTML = `<img src='${src}' style='position:absolute;inset:0;width:100%;height:100%;display:block'>`;"
                    " s.className = 'slide baked'; }", [i, jpg.as_uri()])
    hi.close()
    pg.wait_for_timeout(200)


def pdf_check(out: Path, files: list[Path]) -> None:
    """PDF 를 그림으로 다시 그려 쪽별 PNG 와 견준다 — PDF 에서만 깨지는 장(쪽 나눔에 잘린 목록, 빠진 효과)을 잡는다. pdftoppm 이 없으면 건너뛴다."""
    import shutil
    import subprocess
    import tempfile
    from PIL import Image, ImageChops, ImageFilter, ImageStat
    if not shutil.which("pdftoppm"):
        print("PDF 확인: pdftoppm 이 없어 건너뜀", file=sys.stderr)
        return
    bad = []
    with tempfile.TemporaryDirectory() as tmp:
        subprocess.run(["pdftoppm", "-scale-to-x", "480", "-scale-to-y", "270", "-png", str(out / "report.pdf"), f"{tmp}/p"], check=True)
        got = sorted(Path(tmp).glob("p-*.png"))
        if len(got) != len(files):
            bad.append(f"쪽 수가 다름: PDF {len(got)} · 화면 {len(files)}")
        small = lambda im: im.convert("L").resize((240, 135), Image.BOX).filter(ImageFilter.GaussianBlur(1.5))   # 글자 테두리 차이는 지우고 큰 차이만
        for k, (a, f) in enumerate(zip(got, files), 1):
            d = ImageStat.Stat(ImageChops.difference(small(Image.open(a)), small(Image.open(f)))).mean[0]
            if d > 2.5:                                                # 같은 그림이면 1 안팎 · 잘린 목록 7 · 빠진 표지 효과 5 (2026-10 판으로 맞춤)
                bad.append(f"{k:02d}쪽 화면과 다름({d:.1f})")
    print("PDF 확인: " + ("화면과 같음" if not bad else "\n  ".join(["다시 볼 것", *bad])), file=sys.stderr)


def build(src: Path, out: Path, cover: Path | None = None) -> Path:
    from playwright.sync_api import sync_playwright
    from PIL import Image
    doc = yaml.safe_load(src.read_text(encoding="utf-8"))
    slides = []                                               # {include: 파일} 장은 그 파일의 장들로 펼친다(격주판 = 표지 + PART 1 + PART 2)
    for s in doc["slides"]:
        slides += yaml.safe_load((ROOT / s["include"]).read_text(encoding="utf-8"))["slides"] if "include" in s else [s]
    doc["slides"] = slides
    if cover:                                                 # ABN-i 표지(brand 장)를 맨 앞에 붙여 한 파일로
        doc["slides"] = yaml.safe_load(cover.read_text(encoding="utf-8"))["slides"] + doc["slides"]
    out = out.resolve()                                       # --out 상대 경로도 file:// 로 열 수 있게
    out.mkdir(parents=True, exist_ok=True)
    (out / "pages").mkdir(exist_ok=True)
    for old in [*(out / "pages").glob("*.png"), *out.glob("_bake*.jpg")]:   # 쪽 수가 줄면 예전 쪽 PNG 가 남지 않게
        old.unlink()
    page_html = render_html(doc)
    (out / "report.html").write_text(page_html, encoding="utf-8")
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None)
        pg = b.new_page(viewport={"width": W, "height": H})
        pg.goto((out / "report.html").as_uri())
        pg.evaluate("document.fonts.ready")
        pg.wait_for_timeout(300)
        files = []
        for k, sec in enumerate(pg.locator("section.slide").all(), 1):
            f = out / "pages" / f"{k:02d}.png"
            sec.screenshot(path=str(f))
            files.append(f)
        warn = pg.evaluate(CHECK_JS) if doc["meta"].get("template") == "read" else []
        print("레이아웃 확인: " + ("이상 없음" if not warn else f"{len(warn)}쪽 확인 필요\n  " + "\n  ".join(warn)), file=sys.stderr)
        bake(b, pg, out)
        pg.pdf(path=str(out / "report.pdf"), width=f"{W}px", height=f"{H}px", print_background=True,
               prefer_css_page_size=True)
        b.close()
    pdf_check(out, files)
    cols, tw, th, gap = 3, 640, 360, 16                 # 미리보기: 3열 격자
    rows = (len(files) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * tw + (cols + 1) * gap, rows * th + (rows + 1) * gap), (24, 24, 24))
    for k, f in enumerate(files):
        sheet.paste(Image.open(f).convert("RGB").resize((tw, th), Image.LANCZOS),
                    (gap + (k % cols) * (tw + gap), gap + (k // cols) * (th + gap)))
    sheet.save(out / "preview.png")
    return out


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("src")
    ap.add_argument("--out")
    ap.add_argument("--cover", help="맨 앞에 붙일 표지 YAML (예: report/abn_cover.yaml)")
    a = ap.parse_args()
    src = Path(a.src)
    print(build(src, Path(a.out) if a.out else ROOT / "output" / "_report" / src.stem, Path(a.cover) if a.cover else None))
