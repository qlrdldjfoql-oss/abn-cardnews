"""PDF 아카이브 사이트를 만든다 — output/발행/*/ (publish.py 결과)를 모아 output/archive/ 한 폴더로.
    python report/archive.py
결과: output/archive/index.html(호마다 표지 썸네일 · 이번 호는 크게 + 쪽 보기, 데이터는 페이지 안에) ·
      i/<호>/cover.jpg(표지 960) · pages.jpg(쪽을 세로로 이어 붙인 1440 그림 한 장) · issue.pdf
호마다 파일 3개라 artifact 한 판(파일 511개 · 256MB)에 100호 넘게 들어간다.
누구나(로그인 없이) 보는 일반 웹 호스팅판: python report/archive.py --public → output/archive_public/ 와 zip
  — 넷리파이 드롭·깃허브 페이지 등에 폴더째 올리면 끝. PDF 받기는 보통 내려받기 링크.
claude.ai 아티팩트로 올리기: Artifact publish(file_path=output/archive/index.html, files=새 호의 i/<호>/ 세 파일, capabilities={downloads: true})
  — 이미 올린 호의 파일은 다시 보내지 않아도 남는다(index.html 만 새로)."""
import argparse
import json
import shutil
from datetime import date
from pathlib import Path

from jinja2 import Environment, FileSystemLoader
from markupsafe import Markup
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "output" / "발행"
BASE = "https://qlrdldjfoql-oss.github.io/abn-cardnews/"             # 깃허브 페이지 공개 주소(저장소 abn-cardnews, Public)
DAYS = "월화수목금토일"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--public", action="store_true", help="일반 웹 호스팅판(output/archive_public/ + zip)")
    ap.add_argument("--base", default=BASE, help="공개 사이트 주소(카톡·SNS 미리보기 그림 주소에 쓴다)")
    args = ap.parse_args()
    public, base = args.public, args.base.rstrip("/") + "/"
    OUT = ROOT / "output" / ("archive_public" if public else "archive")
    issues = []
    for info in sorted(SRC.glob("*/info.json")):
        it = json.loads(info.read_text(encoding="utf-8"))
        folder, d = info.parent, date.fromisoformat(it["published"])
        it.update(dir=f"i/{it['id']}", published_ko=f"{d.month}월 {d.day}일 {DAYS[d.weekday()]}요일", month=f"{d.year}년 {d.month}월")
        dest = OUT / it["dir"]
        dest.mkdir(parents=True, exist_ok=True)
        pages = sorted((folder / "쪽별이미지").glob("*.png"))
        assert len(pages) == len(it["pages"]), f"{folder.name}: 쪽 그림 {len(pages)} · 차례 {len(it['pages'])}"
        Image.open(pages[0]).convert("RGB").resize((960, 540), Image.LANCZOS).save(dest / "cover.jpg", quality=84, optimize=True, progressive=True)
        w, h = 1440, 810                                          # 휴대폰 크게 보기(가로로 돌려 화면 가득)에서도 본문이 읽히게
        sheet = Image.new("RGB", (w, h * len(pages)))
        for k, f in enumerate(pages):
            sheet.paste(Image.open(f).convert("RGB").resize((w, h), Image.LANCZOS), (0, h * k))
        sheet.save(dest / "pages.jpg", quality=82, optimize=True, progressive=True)
        shutil.copy(folder / it["pdf"], dest / "issue.pdf")
        issues.append(it)
    if not issues:
        raise SystemExit("output/발행/ 에 호가 없다 — 먼저 report/publish.py")
    issues.sort(key=lambda i: i["published"], reverse=True)
    months = []
    for it in issues:
        if not months or months[-1]["label"] != it["month"]:
            months.append({"label": it["month"], "list": []})
        months[-1]["list"].append(it)
    env = Environment(loader=FileSystemLoader(ROOT / "report" / "archive"), autoescape=True)
    data = Markup(json.dumps([{k: i[k] for k in ("id", "week", "topic", "pdf", "pages", "dir")} for i in issues], ensure_ascii=False).replace("</", "<\\/"))
    (OUT / "index.html").write_text(env.get_template("index.html.j2").render(issues=issues, months=months, issues_json=data, public=public), encoding="utf-8")
    if public:                                                         # 아티팩트판은 틀을 claude.ai 가 씌우고, 공개판은 스스로 완전한 문서
        page = (OUT / "index.html").read_text(encoding="utf-8")
        it0 = issues[0]
        desc = f"사장님을 위한 AI 인사이트, 매주 금요일 발행 · 이번 호 {it0['week']}: {it0['topic']}"
        meta = "".join([
            '<!doctype html><html lang="ko"><head><meta charset="utf-8">',
            '<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">',
            '<meta name="theme-color" content="#000000">',
            f'<meta name="description" content="{desc}">',
            '<link rel="icon" href="icon.png" type="image/png"><link rel="apple-touch-icon" href="icon.png">',
            # 카톡·문자·SNS 링크 미리보기 — 그림 주소는 절대 주소여야 뜬다
            '<meta property="og:type" content="website"><meta property="og:site_name" content="ABN-i">',
            '<meta property="og:title" content="ABN-i Weekly AI Insight">',
            f'<meta property="og:description" content="{desc}">',
            f'<meta property="og:url" content="{base}">',
            f'<meta property="og:image" content="{base}{it0["dir"]}/cover.jpg"><meta property="og:image:width" content="960"><meta property="og:image:height" content="540">',
            '<meta name="twitter:card" content="summary_large_image">',
            '<style>body{margin:0}img{max-width:100%}[hidden]{display:none!important}:root{padding-top:env(safe-area-inset-top);padding-bottom:env(safe-area-inset-bottom)}</style></head><body>'])
        (OUT / "index.html").write_text(meta + page + '</body></html>', encoding="utf-8")
        icon = Image.new("RGB", (180, 180), (0, 0, 0))                  # 사이트 아이콘: 검정 바탕에 레드 엠블럼
        em = Image.open(ROOT / "assets" / "brand" / "abni_emblem.png").convert("RGBA")
        em.thumbnail((140, 140), Image.LANCZOS)
        icon.paste(em, ((180 - em.width) // 2, (180 - em.height) // 2), em)
        icon.save(OUT / "icon.png", optimize=True)
        (OUT / ".nojekyll").write_text("")                                # 깃허브 페이지가 파일을 그대로 내보내게
        z = shutil.make_archive(str(ROOT / "output" / "ABN-i_Weekly-AI-Insight_사이트"), "zip", OUT)
        print(Path(z).relative_to(ROOT))
    print(OUT.relative_to(ROOT) / "index.html")
    for it in issues:
        sizes = " · ".join(f"{f.name} {f.stat().st_size // 1024}KB" for f in sorted((OUT / it["dir"]).iterdir()))
        print(f"  {it['dir']}: {sizes}")


if __name__ == "__main__":
    main()
