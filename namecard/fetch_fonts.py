"""명함 폰트 시안용 무료 폰트(Google Fonts, 모두 SIL OFL 1.1) 받기 → assets/fonts/free/

  .venv/bin/python namecard/fetch_fonts.py
  라틴 폰트는 latin 묶음(가변 굵기) 통째로, 한글 폰트는 명함에 쓰인 글자만(text= 서브셋) 받는다.
  명함 글자를 바꾸면 다시 돌려야 한글이 빠지지 않는다.
"""
import re
import sys
import urllib.parse
import urllib.request
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import build as B  # noqa: E402
from fontTools.ttLib import TTFont  # noqa: E402
from fontTools.varLib import instancer  # noqa: E402

DEST = B.FONTS / "free"
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36"
LATIN = {"CormorantGaramond": "Cormorant Garamond:wght@300..700", "SpaceGrotesk": "Space Grotesk:wght@300..700",
         "Montserrat": "Montserrat:wght@100..900", "BodoniModa": "Bodoni Moda:opsz,wght@6..96,400..900",
         "PlayfairDisplay": "Playfair Display:wght@400..900", "SourceSerif4": "Source Serif 4:opsz,wght@8..60,200..900",
         "EBGaramond": "EB Garamond:wght@400..800", "LibreCaslonText": "Libre Caslon Text:wght@400"}
# 명함에 쓰는 가변 폰트의 고정 굵기(+ 작은 글씨용 광학 크기) — (이름, 축)
STATIC = [("CormorantGaramond", {"wght": 600}), ("SourceSerif4", {"wght": 500, "opsz": 8}), ("EBGaramond", {"wght": 500})]
KOREAN = {"NotoSerifKR": ("Noto Serif KR", (400, 500, 600, 700)), "IBMPlexSansKR": ("IBM Plex Sans KR", (400, 500, 600)),
          "GothicA1": ("Gothic A1", (400, 500, 600, 700))}


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": UA})).read()


def card_text():
    html = "".join(B.L1)
    return "".join(sorted(set(re.sub(r"<[^>]+>|\{[^}]*\}", " ", html)) - set("\n\t"))) + "0123456789-.,@·"


def main():
    DEST.mkdir(parents=True, exist_ok=True)
    for name, fam in LATIN.items():  # 가변 폰트: 한 파일에 모든 굵기
        css = get(f"https://fonts.googleapis.com/css2?family={fam.replace(' ', '+')}").decode()
        url = re.search(r"/\* latin \*/.*?url\((.*?)\)", css, re.S).group(1)
        (DEST / f"{name}-latin.woff2").write_bytes(get(url))
    text = urllib.parse.quote(card_text())
    for name, (fam, weights) in KOREAN.items():
        for w in weights:
            css = get(f"https://fonts.googleapis.com/css2?family={fam.replace(' ', '+')}:wght@{w}&text={text}").decode()
            (DEST / f"{name}-{w}.woff2").write_bytes(get(re.search(r"url\((.*?)\)", css).group(1)))
    # 인쇄용 고정 굵기 — 가변 폰트는 크롬 PDF에 Type 3(윤곽선 그림)로 들어가 인쇄소 RIP에서 말썽. 고정 굵기는 TrueType으로 박힌다
    for name, axes in STATIC:
        f = instancer.instantiateVariableFont(TTFont(DEST / f"{name}-latin.woff2"), axes)
        f.flavor = "woff2"
        f.save(DEST / f"{name}-{axes['wght']}.woff2")
    for f in sorted(DEST.iterdir()):
        print(f"{f.name:32} {f.stat().st_size // 1024:>5} KB")


if __name__ == "__main__":
    main()
