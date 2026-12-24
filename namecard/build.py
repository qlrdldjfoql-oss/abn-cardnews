"""ABN 명함 — 인쇄용 PDF(재단 90×50mm + 사방 1mm 여백 = 92×52mm)와 미리보기 PNG, 한눈에 보는 시안 판.

  .venv/bin/python namecard/build.py 최종        → output/명함/최종_<이름>/ + ABN_명함_<이름>.zip  (사람마다: 미리보기 · 인쇄용 PDF · 인쇄소 전달사항)
  .venv/bin/python namecard/build.py <SETS 이름>  → output/명함/       (시안 판, 예: 1안_기본폰트4)
  이름·연락처는 아래 PERSON 만 바꾸면 모두 바뀐다. 한글 글자를 바꾸면 namecard/fetch_fonts.py 도 다시 돌린다(한글 서브셋 폰트).
"""
import base64
import io
import os
import re
import shutil
import subprocess
from functools import lru_cache
from pathlib import Path

from PIL import Image, ImageChops
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "output" / "명함"
FONTS = ROOT / "assets" / "fonts"
BRAND = ROOT / "assets" / "brand"

PERSON = {  # 사용자가 준 정보(10/27) — 직함은 모임장, 그 아래 가게 상호
    "name": "백홍규",
    "name_en": "Honggyu Baek",
    "initials": "H.K. BAIK",
    "title": "모임장",
    "title_en": "",
    "store": "반포양꼬치 우고집 대표",
    "phone": "010-4939-4053",
    "email": "baeppong.studio@gmail.com",
    "insta": "@baeppong.studio",
    "web": "www.gagebak.co.kr",        # 가게밖
    "roles": ['<span class="k-lat">ABN</span> 모임장', "반포양꼬치 우고집 대표"],   # 뒷면 직함 줄(가운데 점으로 잇는다)
}
HYESOO = {  # 10/27 사용자 본인 명함 — 영문은 구글 계정 표기(hye soo sim)를 따름
    "name": "심혜수",
    "initials": "H.S. SIM",
    "phone": "010-4790-1954",
    "email": "hello@justforfreefont.com",   # justforfreefont.com/ko/help 공식 메일(사용자 확인)
    "insta": "@just_for_free_font",
    "web": "justforfreefont.com",
    "roles": ['<span class="k-lat">AI Creator</span>', '<span class="k-lat">Builder</span>'],   # 영문 직함(원티드 산스)
}
ORG = {"word": "ABN", "full": "AI Business Network", "ko": "에이아이 비즈니스 네트워크",
       "slogan": "손님이 AI에게 물을 때,<br><b>우리 가게</b>가 답이 되게."}

# 브랜드 9색(config.yaml)
C = {"black": "#000000", "white": "#FFFFFF", "red": "#E70101", "deep": "#7E0D12", "charcoal": "#131313",
     "graphite": "#2E2E2E", "gray": "#8C8C8C", "silver": "#D9D9D9", "mist": "#F2F2F2"}


def uri(p):
    ext = p.suffix.lstrip(".").replace("woff2", "font/woff2")
    mime = ext if "/" in ext else f"image/{ext}"
    return f"data:{mime};base64,{base64.b64encode(p.read_bytes()).decode()}"


def font_faces():
    faces = [("P", "Pretendard-Regular", 400), ("P", "Pretendard-Medium", 500), ("P", "Pretendard-SemiBold", 600),
             ("P", "Pretendard-Bold", 700), ("P", "Pretendard-ExtraBold", 800),
             ("I", "Inter-Regular", 400), ("I", "Inter-Medium", 500), ("I", "Inter-SemiBold", 600),
             ("D", "InterDisplay-Medium", 500), ("D", "InterDisplay-SemiBold", 600), ("D", "InterDisplay-Bold", 700),
             ("WS", "WantedSans-Regular", 400), ("WS", "WantedSans-Medium", 500), ("WS", "WantedSans-SemiBold", 600),
             ("WS", "WantedSans-Bold", 700)]
    # 폰트 시안용 무료 폰트(namecard/fetch_fonts.py 로 받음) — 라틴은 가변 굵기, 한글은 명함 글자만
    faces += [(f, f"free/{n}", w) for f, n, w in (
        ("CG", "CormorantGaramond-latin", "300 700"), ("SG", "SpaceGrotesk-latin", "300 700"), ("MS", "Montserrat-latin", "100 900"),
        ("BM", "BodoniModa-latin", "400 900"), ("PF", "PlayfairDisplay-latin", "400 900"), ("CGS", "CormorantGaramond-600", 600),
        ("SS4", "SourceSerif4-500", 500), ("EBG", "EBGaramond-500", 500), ("LC", "LibreCaslonText-latin", 400),
        *(("NSK", f"NotoSerifKR-{w}", w) for w in (400, 500, 600, 700)), *(("PKR", f"IBMPlexSansKR-{w}", w) for w in (400, 500, 600)),
        *(("GA", f"GothicA1-{w}", w) for w in (400, 500, 600, 700))) if (FONTS / f"free/{n}.woff2").exists()]
    return "\n".join(f"@font-face{{font-family:{f};src:url({uri(FONTS / (n + '.woff2'))});font-weight:{w}}}" for f, n, w in faces)


# ABN 로고타입(사용자 제공 이미지 → 잉크 영역만 잘라 흰 · 검정 PNG). 가로:세로 = 3.6939
WORDMARK = {k: uri(BRAND / f"abn_wordmark_{k}.png") for k in ("white", "black")}
WM_RATIO = 4200 / 1137
EM = {k: uri(BRAND / f"abni_emblem{s}.png") for k, s in (("red", ""), ("black", "_black"), ("white", "_white"), ("scan", "_scan"), ("scan_s", "_scan_s"))}

# ── 시안: (이름, 설명, 방향, 앞, 뒤). 좌표는 mm, 작업 크기(여백 포함) 기준. 재단선 = 사방 1mm 안쪽, 안전선 = 재단선에서 3mm 안쪽
P = PERSON
CARDS = [
    ("A", "블랙 엠블럼", "가로", f"""
<div class="s bg-black">
  <img class="em" src="{EM['red']}" style="height:66mm;right:-9mm;top:-7mm">
  <div class="fade"></div>
  <div class="ab" style="left:6mm;bottom:7.5mm">
    <div class="wm" style="font-size:25pt;color:{C['white']}">{ORG['word']}</div>
    <div class="full" style="color:{C['gray']};margin-top:1.6mm">{ORG['full']}</div>
  </div>
</div>""", f"""
<div class="s bg-black">
  <img class="em" src="{EM['red']}" style="height:10mm;left:6mm;top:6mm">
  <div class="ab" style="right:6mm;top:6.5mm;text-align:right">
    <div class="wm" style="font-size:9pt;color:{C['white']}">{ORG['word']}</div>
    <div class="full" style="color:{C['gray']};font-size:5pt;margin-top:.6mm">{ORG['full']}</div>
  </div>
  <div class="ab" style="left:6mm;bottom:6.5mm">
    <div class="nm" style="color:{C['white']}">{P['name']}<span class="ti" style="color:{C['gray']}">{P['title']} · {P['title_en']}</span></div>
    <div class="rule" style="background:{C['red']}"></div>
    <div class="ct" style="color:{C['silver']}"><i style="color:{C['gray']}">M</i>{P['phone']}<br><i style="color:{C['gray']}">E</i>{P['email']}</div>
  </div>
</div>"""),

    ("B", "레드 면", "가로", f"""
<div class="s" style="background:{C['red']}">
  <div class="ab cen" style="left:0;right:0;top:0;bottom:0">
    <img src="{EM['black']}" style="height:22mm;transform:translateX(-.6mm)">
    <div class="wm" style="font-size:15pt;color:{C['black']};margin-top:3.2mm">{ORG['word']}</div>
    <div class="full" style="color:{C['black']};opacity:.72;margin-top:1mm">{ORG['full']}</div>
  </div>
</div>""", f"""
<div class="s" style="background:{C['white']}">
  <div style="position:absolute;left:0;right:0;bottom:0;height:3.4mm;background:{C['red']}"></div>
  <img class="em" src="{EM['black']}" style="height:9mm;right:6mm;top:6mm">
  <div class="ab" style="left:6mm;top:6.5mm">
    <div class="nm" style="color:{C['black']}">{P['name']}</div>
    <div class="ti2" style="color:{C['gray']}">{P['title']} · {P['title_en']}</div>
  </div>
  <div class="ab" style="left:6mm;bottom:8mm">
    <div class="ct" style="color:{C['black']}"><i style="color:{C['red']}">M</i>{P['phone']}<br><i style="color:{C['red']}">E</i>{P['email']}</div>
  </div>
  <div class="ab" style="right:6mm;bottom:8mm;text-align:right">
    <div class="wm" style="font-size:9pt;color:{C['black']}">{ORG['word']}</div>
    <div class="full" style="color:{C['gray']};font-size:5pt;margin-top:.6mm">{ORG['full']}</div>
  </div>
</div>"""),

    ("C", "화이트 미니멀", "가로", f"""
<div class="s" style="background:{C['white']}">
  <div class="ab" style="left:6mm;top:6.5mm"><div class="full" style="color:{C['gray']}">{ORG['full']}</div></div>
  <img class="em" src="{EM['black']}" style="height:12mm;right:6mm;top:6mm">
  <div class="ab" style="left:5.4mm;bottom:4.6mm">
    <div class="wm" style="font-size:46pt;color:{C['black']};letter-spacing:-.045em">{ORG['word']}<span style="color:{C['red']}">.</span></div>
  </div>
</div>""", f"""
<div class="s" style="background:{C['white']}">
  <div class="ab" style="left:6mm;right:6mm;top:6.5mm;display:flex;justify-content:space-between;align-items:flex-start">
    <div>
      <div class="nm" style="color:{C['black']}">{P['name']}</div>
      <div class="en" style="color:{C['gray']}">{P['name_en']}</div>
    </div>
    <div class="ti2" style="color:{C['black']};text-align:right;margin-top:1mm">{P['title']}<br><span style="color:{C['gray']}">{P['title_en']}</span></div>
  </div>
  <div class="ab" style="left:6mm;right:6mm;bottom:6mm">
    <div class="line" style="background:{C['silver']}"></div>
    <div class="grid">
      <div><i style="color:{C['gray']}">Mobile</i><b>{P['phone']}</b></div>
      <div><i style="color:{C['gray']}">Email</i><b>{P['email']}</b></div>
      <div style="text-align:right"><i style="color:{C['gray']}">{ORG['full']}</i><b>{ORG['word']}<span style="color:{C['red']}">.</span></b></div>
    </div>
  </div>
</div>"""),

    ("D", "세로 슬로건", "세로", f"""
<div class="s bg-black">
  <img class="em" src="{EM['red']}" style="height:40mm;left:50%;top:8mm;transform:translateX(-50%)">
  <div class="ab" style="left:6mm;right:6mm;bottom:7mm">
    <div class="slo">{ORG['slogan']}</div>
    <div class="row" style="margin-top:4mm">
      <span class="wm" style="font-size:8pt;color:{C['white']}">{ORG['word']}</span>
      <span class="full" style="color:{C['gray']};font-size:5pt">{ORG['full']}</span>
    </div>
  </div>
</div>""", f"""
<div class="s" style="background:{C['white']}">
  <div style="position:absolute;left:0;right:0;top:0;height:31mm;background:{C['red']}"></div>
  <img class="em" src="{EM['black']}" style="height:17mm;left:6mm;top:8mm">
  <div class="ab" style="right:6mm;top:8mm;text-align:right">
    <div class="wm" style="font-size:11pt;color:{C['black']}">{ORG['word']}</div>
  </div>
  <div class="ab" style="left:6mm;right:6mm;top:39mm">
    <div class="nm" style="color:{C['black']};font-size:14pt">{P['name']}</div>
    <div class="en" style="color:{C['gray']}">{P['name_en']}</div>
    <div class="ti2" style="color:{C['black']};margin-top:2.6mm">{P['title']} · <span style="color:{C['gray']}">{P['title_en']}</span></div>
  </div>
  <div class="ab" style="left:6mm;right:6mm;bottom:7mm">
    <div class="line" style="background:{C['silver']}"></div>
    <div class="ct" style="color:{C['black']};margin-top:2.6mm"><i style="color:{C['red']}">M</i>{P['phone']}<br><i style="color:{C['red']}">E</i>{P['email']}</div>
    <div class="full" style="color:{C['gray']};margin-top:3mm;font-size:5pt">{ORG['full']}</div>
  </div>
</div>"""),
]

# ── 표지(앞면) 3안 — 90×50mm 가로형. 뒷면은 표지를 고른 뒤에 맞춘다
FRONTS = [
    ("1", "블랙 스캔", "가로", f"""
<div class="s bg-black">
  <img class="em" src="{EM['scan']}" style="height:58mm;right:-1mm;top:1.4mm">
  <div class="fade"></div>
  <div class="ab" style="left:6mm;bottom:7.5mm">
    <div style="width:5mm;height:.6mm;background:{C['red']};margin-bottom:3.4mm"></div>
    <div class="wm" style="font-size:27pt;color:{C['white']}">{ORG['word']}</div>
    <div class="full" style="color:{C['gray']};margin-top:1.8mm">{ORG['full']}</div>
  </div>
</div>""", None),

    ("2", "레드 면", "가로", f"""
<div class="s" style="background:{C['red']}">
  <div class="ab cen" style="left:0;right:0;top:0;bottom:0">
    <img src="{EM['black']}" style="height:25mm;transform:translateX(-.6mm)">
    <div class="wm" style="font-size:15pt;color:{C['black']};margin-top:3mm">{ORG['word']}</div>
    <div class="full" style="color:{C['black']};opacity:.72;margin-top:1mm">{ORG['full']}</div>
  </div>
</div>""", None),

    ("3", "화이트 타이포", "가로", f"""
<div class="s" style="background:{C['white']}">
  <div class="ab" style="left:6mm;top:6.5mm"><div class="full" style="color:{C['gray']}">{ORG['full']}</div></div>
  <img class="em" src="{EM['black']}" style="height:12mm;right:6mm;top:6mm">
  <div class="ab" style="left:5.4mm;bottom:4.6mm">
    <div class="wm" style="font-size:46pt;color:{C['black']};letter-spacing:-.045em">{ORG['word']}<span style="color:{C['red']}">.</span></div>
  </div>
</div>""", None),
]

# ── 뒷면(정보 면) — 참고 명함의 배치를 따른다: 왼쪽 위 로고 · 왼쪽 아래 회사명과 주소 · 오른쪽 위 이름과 직함 · 오른쪽 아래 연락처(라벨 + 값)
ADDR = {"org": "ABN · AI 비즈니스 네트워크", "ko": None, "en": None, "tel": None}  # 주소 · 회사 전화가 없으면 그 자리에 슬로건


def info_back(dark, accent=False):
    fg, sub, em = (C["white"], C["gray"], EM["red"]) if dark else (C["black"], C["gray"], EM["black"])
    bg = C["black"] if dark else C["white"]
    rows = "".join(f'<dt style="color:{sub}">{k}</dt><dd style="color:{fg}">{v}</dd>'
                   for k, v in (("Telephone", ADDR["tel"]), ("Mobile", P["phone"]), ("E-mail", P["email"]),
                                ("Instagram", P.get("insta")), ("Web", P.get("web"))) if v)
    title = P["title"] + (f" / {P['title_en']}" if P["title_en"] else "")
    lower = (f"{ADDR['ko']}<br>{ADDR['en']}" if ADDR["ko"] else ORG["slogan"].replace("<b>", "").replace("</b>", ""))
    bar = f'<div style="width:5mm;height:.6mm;background:{C["red"]};margin-bottom:2.8mm"></div>' if accent else ""
    inline = rows.count("<dt") > 3          # 연락처가 4줄 이상이면 라벨을 값 옆으로(한 줄씩) — 위아래 공간이 모자라다
    col = 52 if inline else 61
    return f"""
<div class="s" style="background:{bg}">
  <div class="ab logo" style="left:5.8mm;top:6.6mm">
    <img src="{em}" style="height:9.4mm">
    <div><div class="wm" style="font-size:16pt;color:{fg}">{ORG['word']}</div><div class="full" style="color:{sub};font-size:5pt;margin-top:1mm">{ORG['full']}</div></div>
  </div>
  <div class="ab" style="left:5.8mm;bottom:5.6mm">
    {bar}<div class="org" style="color:{fg}">{ADDR['org']}</div>
    <div class="addr" style="color:{sub if not ADDR['ko'] else fg}">{lower}</div>
  </div>
  <div class="ab" style="left:{col}mm;right:4mm;top:6.3mm">  <!-- 이름 글자 윗선 = 로고 엠블럼 윗선 -->
    <div class="nm sp" style="color:{fg}">{P['name']}</div>
    <div class="en2" style="color:{sub}">{P['initials']}</div>
    <div class="ti3" style="color:{fg}">{title}</div>
  </div>
  <dl class="ab info{' inline' if inline else ''}" style="left:{col}mm;right:4mm;bottom:5.4mm">{rows}</dl>
</div>"""


BACKS = [  # (번호, 이름, 방향, 앞면, 뒷면) — 표지 3안 각각에 어울리는 뒷면을 짝지어 보여 준다
    ("1", "블랙 스캔 + 검정 뒷면", "가로", FRONTS[0][3], info_back(True, accent=True)),
    ("2", "레드 면 + 흰 뒷면", "가로", FRONTS[1][3], info_back(False)),
    ("3", "화이트 타이포 + 흰 뒷면", "가로", FRONTS[2][3], info_back(False)),
]

# ── 1안(블랙 스캔) 레이아웃 3종 — 빨강은 엠블럼에만. 여백 6mm(재단선에서 5mm), 글자는 5pt 이상
def contacts(p=None):
    p = p or P
    return [(k, v) for k, v in (("Mobile", p["phone"]), ("E-mail", p.get("email")), ("Instagram", p.get("insta")), ("Web", p.get("web"))) if v]


ICON = {  # 연락처 아이콘(16×16 칸, 선 1.5) — 이름표 대신, 긴 이메일도 여백선 안에 들어가게
    "Mobile": '<rect x="3.75" y="1.25" width="8.5" height="13.5" rx="2"/><path d="M7 12h2"/>',
    "E-mail": '<rect x="1.25" y="3.25" width="13.5" height="9.5" rx="1.5"/><path d="M1.8 4.2 8 9l6.2-4.8"/>',
    "Instagram": '<rect x="1.75" y="1.75" width="12.5" height="12.5" rx="3.8"/><circle cx="8" cy="8" r="3.1"/>'
                 '<circle cx="11.7" cy="4.3" r=".95" fill="currentColor" stroke="none"/>',
    "Web": '<circle cx="8" cy="8" r="6.5"/><ellipse cx="8" cy="8" rx="2.9" ry="6.5"/><path d="M1.5 8h13"/>',
}


def icon(x, y, key, size=1.7):
    """연락처 아이콘 — 가운데를 옆 글자(6pt)의 대문자 높이 가운데에 맞춤. y = 그 글자의 기준선(재단선 기준 mm)"""
    return f'<svg class="ico" viewBox="0 0 16 16" style="left:{x + 1:.2f}mm;top:{y + 1 - .77 - size / 2:.2f}mm;width:{size}mm;height:{size}mm">{ICON[key]}</svg>'


def lockup(size, align="left", stack=False):
    full = ORG["full"].replace(" Network", "<br>Network") if stack else ORG["full"]
    return (f'<div style="text-align:{align}"><div class="wm2" style="font-size:{size}pt">{ORG["word"]}</div>'
            f'<div class="full2" style="margin-top:{size * .075:.2f}mm">{full}</div></div>')


def name_block(align="left"):
    return (f'<div style="text-align:{align}"><div class="nm2">{P["name"]}</div>'
            f'<div class="en3">{P["initials"]}</div><div class="ti4">{P["title"]}</div></div>')


SCAN_FRONT = f'<img class="em" src="{EM["scan"]}" style="height:58mm;{{side}}:-1mm;top:1.4mm">'

def bl(x, y, html, cls, style=""):
    """글자 한 줄을 재단선 기준 mm로 놓기 — x는 왼쪽, y는 기준선(base line)"""
    return f'<div class="bl {cls}" style="left:{x + 1:.2f}mm;--y:{y + 1:.2f}mm;{style}">{html}</div>'


# ── 인쇄용 그림: 투명도 없이 검정 바탕에 미리 합친 불투명 그림으로 넣는다(인쇄소 투명도 평탄화 문제 예방, 보이는 결과는 같다)
def png_uri(im):
    buf = io.BytesIO()
    im.save(buf, "PNG", optimize=True)
    return f"data:image/png;base64,{base64.b64encode(buf.getvalue()).decode()}"


def on_black(rgba, k=lambda i: 1.0):
    """RGBA 그림을 검정 바탕에 합친 RGB — k(열 번호)는 그 열의 불투명도 배율(옅게 · 그라데이션)"""
    r, g, b, a = rgba.split()
    w, h = rgba.size
    cols = Image.new("L", (w, 1))
    cols.putdata([round(255 * k(i)) for i in range(w)])
    a = ImageChops.multiply(a, cols.resize((w, h), Image.NEAREST))
    return Image.composite(Image.merge("RGB", (r, g, b)), Image.new("RGB", (w, h)), a)


@lru_cache(None)
def wordmark_src(w_mm):
    """ABN 로고타입 인쇄용 — 스텐실 틈(A|B · B 가운데)이 인쇄에서 메워지지 않게 0.11mm 이상으로 벌린 판(작은 크기용 최적화)"""
    im = Image.open(BRAND / "abn_wordmark_white.png").convert("RGBA")
    px_mm = w_mm / im.width
    a = im.getchannel("A")
    ap = a.load()
    for c in (1429, 1972):  # 틈 가운데(3배 확대본 x) — 그 줄이 비어 있을 때만 양옆을 넓힌다(위아래 가로 획은 그대로)
        half = max(round(.11 / px_mm / 2), 1)
        for y in range(im.height):
            if ap[c, y] < 128:
                for x in range(c - half, c + half + 1):
                    ap[x, y] = 0
    im.putalpha(a)
    return png_uri(on_black(im))


def wordmark(x, y, w=None, h=None):
    """ABN 로고타입 — 그림 테두리 = 잉크 테두리. x·y = 왼쪽 · 위(재단선 기준 mm), w나 h 중 하나"""
    w = w or h * WM_RATIO
    return f'<img class="em" src="{wordmark_src(round(w, 2))}" style="left:{x + 1:.2f}mm;top:{y + 1:.2f}mm;width:{w:.2f}mm;height:{w / WM_RATIO:.2f}mm">'


def fade(px):
    """앞면 왼쪽 검정 그라데이션(쪽 너비 92mm 기준 0–30% 검정, 52% 55%, 72% 0) — 엠블럼에 미리 굽는다. px = 쪽 x(mm)"""
    f = px / 92
    return 1 if f <= .3 else 1 - .45 * (f - .3) / .22 if f <= .52 else .55 * (1 - (f - .52) / .2) if f <= .72 else 0


@lru_cache(None)
def emblem_src(key, opacity=1.0, left=None, width=None):
    """엠블럼 인쇄용 불투명 그림 — opacity(옅기)와, left · width(쪽 mm)를 주면 앞면 그라데이션까지 구워 넣는다"""
    im = Image.open(BRAND / f"abni_emblem{'' if key == 'red' else '_' + key}.png").convert("RGBA")
    k = (lambda i: opacity) if left is None else (lambda i: opacity * (1 - fade(left + (i + .5) / im.width * width)))
    return png_uri(on_black(im, k))


def emblem(key, x, y, h, opacity=1.0, faded=False):
    """엠블럼을 잉크(불투명 영역) 기준으로 놓기 — PNG 673×987 중 잉크 38–635 × 39–949. x·y = 잉크 왼쪽·위(재단선 기준 mm), h = 잉크 높이"""
    H = h * 987 / 910
    W = H * 673 / 987
    left, top = x + 1 - W * 38 / 673, y + 1 - H * 39 / 987
    src = emblem_src(key, opacity, *((round(left, 3), round(W, 3)) if faded else ()))
    return f'<img class="em" src="{src}" style="height:{H:.2f}mm;left:{left:.2f}mm;top:{top:.2f}mm">'


# 1 좌우 — 사방 5mm 여백선에 잉크를 맞춘다. 윗줄: 엠블럼 위 = ABN 대문자 위 = 이름 위(5mm),
# 엠블럼 아래 = 영문 설명 기준선 = 영문 이름 기준선. 아랫줄: 연락처 4줄과 왼쪽 3줄이 같은 기준선(3.2mm 간격, 끝 45mm)
TOP, BASE2, X1, PITCH = 5, 11.86, 51, 3.2
ROWS = [45 - PITCH * i for i in (3, 2, 1, 0)]


# AI BUSINESS NETWORK 세리프 3안(.s 에 붙이는 클래스) → 잉크 너비(mm). 앞면 로고 너비를 이 너비에 맞춘다(원래 산세리프 25.83)
DESC_W = {"": 25.83, "d-bm": 23.48, "d-pf": 22.32, "d-cg": 25.13, "d-ss": 26.43, "d-eb": 25.76, "d-lc": 23.98, "d-ws": 24.48}


def front1(base=45, top=5, font="", desc=""):
    """1 좌우 앞면 — base = 영문 설명 기준선, top = 엠블럼 윗끝(재단선 기준 mm). font = 폰트 시안, desc = 영문 설명 세리프 시안
    ABN 로고타입: 너비 = 아래 AI BUSINESS NETWORK 잉크 너비, 아래끝 = base 3.9mm 위"""
    w = DESC_W[desc]
    return f"""
<div class="s bg-black {font} {desc}">
  {emblem("scan", 91.5 - 62 * 597 / 910, top, 62, opacity=.78, faded=True)}
  {wordmark(5.05, base - 3.9 - w / WM_RATIO, w=w)}
  {bl(5, base, ORG['full'], "k-full")}
</div>"""


SLOGAN = ORG['slogan'].replace('<b>', '').replace('</b>', '').split('<br>')
# 뒷면 왼쪽 아래 문구 — (기준선 줄 번호 0–3, 글, 클래스). 줄 번호는 연락처 4줄(ROWS)과 같은 기준선
TAGS = {
    "현재": [(1, "AI 비즈니스 네트워크", "k-org"), (2, SLOGAN[0], "k-slo"), (3, SLOGAN[1], "k-slo")],
    "소개": [(2, "AI 비즈니스 네트워크", "k-slo"), (3, "AI로 장사하는 사장님들의 모임", "k-org")],
    "슬로건": [(2, SLOGAN[0], "k-lead"), (3, SLOGAN[1], "k-org")],
    "활동": [(1, "AI 비즈니스 네트워크", "k-slo"), (2, "매주 AI 인사이트로", "k-org"), (3, "함께 배우는 사장님 모임", "k-org")],
    # 2차 3안(10/27) — 지금과 같은 꼴(단체명 + 두 줄), 문구만 바꿈
    "미션": [(1, "AI 비즈니스 네트워크", "k-org"), (2, "AI가 먼저 추천하는 가게,", "k-slo"), (3, "함께 만듭니다.", "k-slo")],
    "시간": [(1, "AI 비즈니스 네트워크", "k-org"), (2, "장사는 사장님이,", "k-slo"), (3, "반복 업무는 AI가.", "k-slo")],
    "함께": [(1, "AI 비즈니스 네트워크", "k-org"), (2, "혼자 하면 어려운 AI,", "k-slo"), (3, "함께하면 바로 씁니다.", "k-slo")],
    # 3차 3안 — 가게가 아니라 네트워크 자체의 슬로건
    "연결": [(1, "AI 비즈니스 네트워크", "k-org"), (2, "사람을 잇고,", "k-slo"), (3, "AI로 비즈니스를 키웁니다.", "k-slo")],
    "먼저": [(1, "AI 비즈니스 네트워크", "k-org"), (2, "AI가 바꾸는 비즈니스,", "k-slo"), (3, "먼저 만나는 사람들.", "k-slo")],
    "문답": [(2, "AI 시대의 비즈니스", "k-slo"), (3, "함께 묻고 함께 답합니다", "k-slo k-hi")],   # 한글 단체명 줄은 뺌(사용자 요청)
}


def back1(font="", tag="현재", desc="", person=None):
    """1 좌우 뒷면. font = 폰트 시안, tag = 왼쪽 아래 문구(TAGS), desc = 영문 설명 세리프 시안, person = 사람(기본 PERSON).
    ABN 로고타입은 위 5mm ~ 이름 높이(8.62mm). 연락처가 4줄보다 적으면 아래 줄(45mm)부터 채운다"""
    p = person or P
    cs = contacts(p)
    return f"""
<div class="s bg-black {font} {desc}">
  {emblem("red", 5, TOP, BASE2 - TOP)}
  {wordmark(12.13, TOP, h=8.62 - TOP)}
  {bl(12.1, BASE2, ORG['full'], "k-full")}
  {bl(X1 - .1, 8.26, p['name'], "k-nm")}
  {bl(X1, BASE2, p['initials'], "k-en")}
  {bl(X1, 45 - PITCH * 9, '<i class="k-dot">·</i>'.join(p["roles"]), "k-role")}
  {''.join(bl(5, ROWS[i], t, c) for i, t, c in TAGS[tag])}
  {''.join(icon(X1, y, k) + bl(X1 + 3.7, y, v, "k-dd") for (k, v), y in zip(cs, ROWS[len(ROWS) - len(cs):]))}
</div>"""


# 앞면은 B안(엠블럼 8mm 위로), 폰트는 영문 · 숫자 원티드 산스 + 한글 프리텐다드(f4)로 확정
L1 = (front1(top=-3, font="f4", desc="d-ws"), back1("f4", "문답", "d-ws"))   # 왼쪽 아래 문구: AI 시대의 비즈니스, 함께 묻고 함께 답합니다.

# 로고 아래 AI BUSINESS NETWORK 세리프 3안 — 자간은 기존(.16em)보다 좁게
SERIF3 = [(k, label, "가로", front1(top=-3, font="f4", desc=d), back1("f4", "문답", d)) for k, label, d in (
    ("1", "Bodoni Moda", "d-bm"), ("2", "Playfair Display", "d-pf"), ("3", "Cormorant Garamond", "d-cg"))]

# 더 기본적인 폰트 4안(Cormorant 가 거슬린다는 의견) — 로고 아래 영문 + 같은 줄 H.K. BAIK
BASIC4 = [(k, label, "가로", front1(top=-3, font="f4", desc=d), back1("f4", "문답", d)) for k, label, d in (
    ("1", "Source Serif 4 · 기본 세리프", "d-ss"), ("2", "EB Garamond · 책 세리프", "d-eb"),
    ("3", "Libre Caslon · 고전 세리프", "d-lc"), ("4", "원티드 산스 · 기본 고딕", "d-ws"))]

# 뒷면 왼쪽 아래 문구 3안(현재와 비교) — 뒷면만
COPY3 = [(k, label, "가로", None, back1("f4", k)) for k, label in (
    ("현재", "지금"), ("연결", "사람과 AI를 잇는"), ("먼저", "먼저 아는 사람들"), ("문답", "함께 묻고 답하는"))]

# 무료 폰트 3안(영문 + 한글, 모두 SIL OFL 1.1 · Google Fonts) — 자리는 그대로, 글꼴 · 굵기 · 자간 · 크기 배율만 바꾼다
FONT3 = [(k, label, "가로", front1(top=-3, font=f), back1(f)) for k, label, f in (
    ("1", "클래식 · Cormorant Garamond + 본명조", "f1"), ("2", "테크 · Space Grotesk + IBM Plex Sans KR", "f2"),
    ("3", "모던 · Montserrat + Gothic A1", "f3"))]

# 원티드 산스(사용자 선택, OFL) — 한글은 프리텐다드와 같은 설계 계열이라 거의 같고, 영문 · 숫자가 달라진다. 이전 · 이후 비교
WANTED = [("전", "프리텐다드 + Inter (이전)", "가로", front1(top=-3), back1()),
          ("후", "원티드 산스 (영문 · 숫자까지)", "가로", front1(top=-3, font="f4"), back1("f4"))]

L2 = (f"""
<div class="s bg-black">
  <div class="ab cen" style="left:0;right:0;top:0;bottom:0">
    <img src="{EM['scan_s']}" style="height:27mm;transform:translateX(-.5mm)">
    <div style="margin-top:3.2mm">{lockup(13, "center")}</div>
  </div>
</div>""", f"""
<div class="s bg-black">
  <div class="ab" style="left:0;right:0;top:6.4mm;display:flex;justify-content:center;align-items:center;gap:1.8mm">
    <img src="{EM['red']}" style="height:6.4mm"><div class="wm2" style="font-size:10pt">{ORG['word']}</div>
  </div>
  <div class="ab" style="left:0;right:0;top:16.6mm">{name_block("center")}</div>
  <div class="ab hair" style="left:40mm;right:40mm;top:32.4mm"></div>
  <div class="ab cline" style="left:0;right:0;bottom:6.2mm">{''.join('<p>' + '<span class="sep"></span>'.join(f'<i>{k}</i>{v}' for k, v in pair) + '</p>' for pair in (contacts()[:2], contacts()[2:]))}</div>
</div>""")

L3 = (f"""
<div class="s bg-black">
  {SCAN_FRONT.format(side="left")}
  <div class="fade r"></div>
  <div class="ab" style="right:6mm;bottom:6.4mm">{lockup(24, "right")}</div>
</div>""", f"""
<div class="s bg-black">
  <div class="ab" style="left:6mm;top:6.2mm"><img src="{EM['red']}" style="height:12mm;display:block"></div>
  <div class="ab" style="left:6mm;bottom:6.2mm">{lockup(11, stack=True)}</div>
  <div class="ab vhair" style="left:33mm;top:6.2mm;bottom:6.2mm"></div>
  <div class="ab" style="left:38mm;top:6.2mm">{name_block()}</div>
  <div class="ab grid2" style="left:38mm;right:5mm;bottom:6.2mm">{''.join(f'<div><i>{k}</i><b>{v}</b></div>' for k, v in contacts())}</div>
</div>""")

LAYOUTS = [("1", "좌우", "가로", *L1), ("2", "가운데 정렬", "가로", *L2), ("3", "분할", "가로", *L3)]

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{background:#000}
body{width:var(--w);height:var(--h);-webkit-print-color-adjust:exact;print-color-adjust:exact}
@page{size:var(--w) var(--h);margin:0}
.s{position:relative;width:var(--w);height:var(--h);overflow:hidden;font-family:P,sans-serif;word-break:keep-all}
.bg-black{background:#000}
.ab{position:absolute}
.cen{display:flex;flex-direction:column;align-items:center;justify-content:center;transform:translateY(-.4mm)}
.em{position:absolute;display:block}
.fade{position:absolute;inset:0;background:linear-gradient(90deg,#000 0,#000 30%,rgba(0,0,0,.55) 52%,rgba(0,0,0,0) 72%)}
.wm{font-family:D,I,P;font-weight:700;letter-spacing:-.03em;line-height:.9}
.full{font-family:I,P;font-weight:500;font-size:5.2pt;letter-spacing:.06em;text-transform:uppercase;line-height:1.2}
.nm{font-weight:700;font-size:12.5pt;letter-spacing:-.02em;line-height:1.1}
.ti{font-weight:500;font-size:6pt;letter-spacing:0;margin-left:2.2mm}
.ti2{font-weight:500;font-size:6.2pt;line-height:1.45;margin-top:1.4mm}
.en{font-family:I,P;font-weight:500;font-size:5.6pt;margin-top:1mm;letter-spacing:.01em}
.rule{width:6mm;height:.5mm;margin:2.6mm 0 2.4mm}
.ct{font-family:I,P;font-weight:500;font-size:6.4pt;line-height:1.62;letter-spacing:.01em}
.ct i{font-style:normal;font-weight:600;display:inline-block;width:3.6mm}
.line{height:.25mm}
.grid{display:grid;grid-template-columns:1fr 1.25fr 1fr;gap:3mm;margin-top:2.6mm}
.grid i{display:block;font-family:I,P;font-style:normal;font-weight:500;font-size:5pt;letter-spacing:.06em;text-transform:uppercase;margin-bottom:1mm}
.grid b{display:block;font-family:I,P;font-weight:600;font-size:6.2pt;color:#000;letter-spacing:.005em}
.slo{font-weight:800;font-size:10.6pt;line-height:1.32;letter-spacing:-.03em;color:#fff}
.slo b{color:#E70101;font-weight:800}
.row{display:flex;align-items:baseline;gap:2mm}
.logo{display:flex;align-items:center;gap:2.2mm}
.org{font-weight:700;font-size:7.4pt;letter-spacing:-.01em}
.addr{font-weight:400;font-size:5pt;line-height:1.5;margin-top:1.4mm}
.nm.sp{font-size:12pt;letter-spacing:.42em;font-weight:600}
.en2{font-family:I,P;font-weight:500;font-size:5pt;letter-spacing:.06em;margin-top:1.2mm}
.ti3{font-weight:500;font-size:6pt;margin-top:2.2mm}
.info dt{font-family:I,P;font-weight:500;font-size:5pt;letter-spacing:.02em;margin-top:1.3mm}
.info dt:first-child{margin-top:0}
.info dd{font-family:I,P;font-weight:500;font-size:6.6pt;letter-spacing:.01em;margin-top:.3mm}
.info.inline{display:grid;grid-template-columns:max-content 1fr;column-gap:2mm;row-gap:1.15mm;align-items:baseline}
.fade.r{background:linear-gradient(270deg,#000 0,#000 30%,rgba(0,0,0,.55) 52%,rgba(0,0,0,0) 72%)}
.wm2{font-family:D,I,P;font-weight:600;letter-spacing:-.02em;line-height:.9;color:#fff}
.full2{font-family:I,P;font-weight:500;font-size:5pt;letter-spacing:.16em;text-transform:uppercase;color:#8C8C8C;line-height:1.2}
.logo2{display:flex;align-items:center;gap:2.4mm}
.org2{font-weight:600;font-size:6.6pt;letter-spacing:-.005em;color:#fff}
.slo2{font-weight:400;font-size:5.2pt;line-height:1.55;color:#8C8C8C;margin-top:1.2mm}
.nm2{font-weight:600;font-size:11pt;letter-spacing:.38em;line-height:1.1;color:#fff;margin-right:-.38em}
.en3{font-family:I,P;font-weight:500;font-size:5pt;letter-spacing:.12em;color:#8C8C8C;margin-top:1.3mm}
.ti4{font-weight:500;font-size:6pt;color:#fff;margin-top:2.3mm;letter-spacing:.02em}
.ct2{display:grid;grid-template-columns:max-content 1fr;column-gap:2.2mm;row-gap:1.05mm;align-items:baseline}
.ct2 dt{font-family:I,P;font-weight:500;font-size:5pt;letter-spacing:.04em;color:#8C8C8C}
.ct2 dd{font-family:I,P;font-weight:500;font-size:6.2pt;letter-spacing:.01em;color:#fff}
.hair{height:.15mm;background:#2E2E2E}
.vhair{width:.15mm;background:#2E2E2E}
.cline p{text-align:center;font-family:I,P;font-weight:500;font-size:6pt;line-height:1.72;color:#fff;letter-spacing:.01em}
.cline i{font-style:normal;font-size:5pt;color:#8C8C8C;letter-spacing:.04em;margin-right:1.6mm}
.cline .sep{display:inline-block;width:.15mm;height:2mm;background:#2E2E2E;margin:0 2.6mm;vertical-align:-.2mm}
.grid2{display:grid;grid-template-columns:1fr 1.15fr;column-gap:3mm;row-gap:2.2mm}
.grid2 i{display:block;font-family:I,P;font-style:normal;font-weight:500;font-size:5pt;letter-spacing:.06em;color:#8C8C8C}
.grid2 b{display:block;font-family:I,P;font-weight:500;font-size:6.2pt;color:#fff;letter-spacing:.01em;margin-top:.5mm}
.info.inline dt,.info.inline dd{margin:0}.info.inline dd{font-size:6.4pt}
.bl{position:absolute;line-height:1;white-space:nowrap;--b:.8638em;top:calc(var(--y) - var(--b))}
.k-wm{font-family:D,I,P;font-weight:600;font-size:calc(var(--pt) * var(--k-wm, 1));letter-spacing:-.02em;color:#fff}
.k-full{font-family:I,P;font-weight:500;font-size:calc(5pt * var(--k-lat, 1));letter-spacing:.16em;text-transform:uppercase;color:#8C8C8C}
.k-nm{font-family:I,P;font-weight:600;font-size:calc(11.5pt * var(--k-ko, 1));letter-spacing:.3em;color:#fff}
.k-role{font-family:I,P;font-weight:500;font-size:calc(6pt * var(--k-ko, 1));letter-spacing:.01em;color:#fff}
.k-dot{font-style:normal;color:#8C8C8C;margin:0 .9mm}  /* 직함 줄 가운데 점 */
.ico{position:absolute;fill:none;stroke:#8C8C8C;stroke-width:1.5;stroke-linecap:round;stroke-linejoin:round;color:#8C8C8C}
.k-en{font-family:I,P;font-weight:500;font-size:calc(5pt * var(--k-lat, 1));letter-spacing:.14em;color:#8C8C8C}
.k-org{font-family:I,P;font-weight:600;font-size:calc(6pt * var(--k-ko, 1));letter-spacing:-.005em;color:#fff}
.k-lead{font-family:I,P;font-weight:500;font-size:calc(6pt * var(--k-ko, 1));color:#8C8C8C}
.k-slo.k-hi{color:#D9D9D9}  /* 슬로건 둘째 줄 한 단계 밝게 */
.k-slo{font-family:I,P;font-weight:500;font-size:calc(5.4pt * var(--k-ko, 1));color:#8C8C8C}
.k-dt{font-family:I,P;font-weight:500;font-size:5pt;letter-spacing:.04em;color:#8C8C8C}
.k-dd{font-family:I,P;font-weight:500;font-size:calc(6pt * var(--k-ct, 1));letter-spacing:.01em;color:#fff}
/* 폰트 3안 — 크기 배율(--k-*)은 대문자 · 한글 높이를 기본안(Inter · Pretendard)과 같게 맞춘 값 */
.f1{--k-wm:1.14;--k-lat:1.14;--k-ct:1.12;--k-ko:.96}
.f1 *{font-family:CG,NSK !important}
.f1 :is(.k-nm,.k-role,.k-org,.k-slo){font-family:NSK,CG !important}  /* 한글 줄의 영문(AI 등)은 한글 폰트의 영문으로 */
.f1 .k-wm{font-weight:600;letter-spacing:.05em}
.f1 .k-full,.f1 .k-en{font-weight:600}
.f1 .k-dd{font-weight:600;font-variant-numeric:lining-nums;letter-spacing:.02em}
.f2{--k-wm:1.075;--k-lat:1;--k-ct:.98;--k-ko:1.058}
.f2 *{font-family:SG,PKR !important}
.f2 :is(.k-nm,.k-role,.k-org,.k-slo){font-family:PKR,SG !important}  /* 한글 줄의 영문(AI 등)은 한글 폰트의 영문으로 */
.f2 .k-wm{font-weight:600;letter-spacing:-.03em}
.f2 .k-full,.f2 .k-en{font-weight:500}
.f2 .k-dd{font-weight:400}
.f3{--k-wm:1.075;--k-lat:1;--k-ct:.9;--k-ko:.98}
.f3 *{font-family:MS,GA !important}
.f3 :is(.k-nm,.k-role,.k-org,.k-slo){font-family:GA,MS !important}  /* 한글 줄의 영문(AI 등)은 한글 폰트의 영문으로 */
.f3 .k-wm{font-weight:700;letter-spacing:.02em}
.f3 .k-full,.f3 .k-en{font-weight:500}
.f3 .k-dd{font-weight:500}
.f4{--k-wm:1.04;--k-lat:1.06;--k-ct:1.04;--k-ko:1}
.f4 *{font-family:WS,P !important}
.f4 :is(.k-nm,.k-role,.k-org,.k-slo,.k-lead){font-family:P !important}  /* 한글 줄은 프리텐다드(사용자 선택) */
.f4 .k-role .k-lat{font-family:WS !important;font-weight:500}  /* 한글 줄 안의 ABN 은 영문 폰트로 */
.f4 .k-wm{font-weight:700;letter-spacing:-.025em}
.f4 .k-full,.f4 .k-en{font-weight:500}
.f4 .k-dd{font-weight:500;letter-spacing:0}
/* 로고 아래 영문 설명 세리프 3안 — 대문자 높이를 비슷하게 맞춘 크기 */
.d-bm .k-full{font-family:BM !important;font-weight:500;font-size:5pt;letter-spacing:.06em;font-optical-sizing:auto}
.d-pf .k-full{font-family:PF !important;font-weight:500;font-size:5.2pt;letter-spacing:.06em}
.d-cg .k-full{font-family:CGS !important;font-weight:600;font-size:5.8pt;letter-spacing:.08em}
.d-cg .k-en{font-family:CGS !important;font-weight:600;font-size:5.8pt;letter-spacing:.1em}  /* 같은 줄 H.K. BAIK 도 같은 세리프 */
/* 기본 폰트 4안 — 대문자 높이 약 1.32mm로 맞춘 크기(Libre Caslon 은 최소 5pt) */
.d-ss :is(.k-full,.k-en){font-family:SS4 !important;font-weight:500;font-size:5.6pt}
.d-eb :is(.k-full,.k-en){font-family:EBG !important;font-weight:500;font-size:5.8pt}
.d-lc :is(.k-full,.k-en){font-family:LC !important;font-weight:400;font-size:5pt}
.d-ws :is(.k-full,.k-en){font-family:WS !important;font-weight:500;font-size:5.3pt}
:is(.d-ss,.d-eb) .k-full{letter-spacing:.08em} .d-lc .k-full{letter-spacing:.06em} .d-ws .k-full{letter-spacing:.12em}
:is(.d-ss,.d-eb,.d-lc) .k-en{letter-spacing:.1em} .d-ws .k-en{letter-spacing:.12em}

"""

MM = 96 / 25.4  # CSS px per mm
# 쪽 크기 반올림으로 남는 가장자리(재단 여백 바깥) 틈을 장 바탕색으로
# .bl 글자 줄의 기준선을 --y에 정확히 — 크롬은 글꼴 높이를 정수 px로 반올림해 크기마다 0.1–0.3mm 어긋난다
BASE_FIX = """document.querySelectorAll('.bl').forEach(e => { const p = document.createElement('span'); p.style.cssText = 'display:inline-block;width:0;height:0';
  e.insertBefore(p, e.firstChild); const want = parseFloat(getComputedStyle(e).getPropertyValue('--y')) * 96 / 25.4 + e.closest('.s').getBoundingClientRect().top;
  e.style.transform = `translateY(${want - p.getBoundingClientRect().bottom}px)`; p.remove() })"""
BLEED_FILL = "(() => { const s = document.querySelector('.s'), c = getComputedStyle(s).backgroundColor; document.documentElement.style.background = document.body.style.background = c; s.style.boxShadow = '0 0 0 3mm ' + c })()"


PT = 72 / 25.4  # 1mm = PT pt


def pdf_edit(path, edits):
    """PDF 바이트 몇 곳을 바꾸고(edits = [(시작, 끝, 새 바이트)]) 길이가 달라진 만큼 xref 위치를 밀어 준다(크롬 · pdfunite 모두 xref 표 방식)"""
    b = path.read_bytes()
    out, shifts, last = [], [], 0
    for s0, e0, nb in sorted(edits):
        out += [b[last:s0], nb]
        shifts.append((s0, len(nb) - (e0 - s0)))
        last = e0
    b = b"".join(out) + b[last:]
    xs = [m.start() for m in re.finditer(rb"(?<=[\r\n])xref(?=[\r\n])", b)][-1]  # 줄바꿈이 \n(크롬) · \r\n(pdfunite) 둘 다
    head, xref, tail = b[:xs], b[xs:b.rindex(b"trailer")], b[b.rindex(b"trailer"):b.rindex(b"startxref")]
    xref = re.sub(rb"(\d{10}) (\d{5}) n", lambda e: b"%010d %s n" % (int(e[1]) + sum(d for at, d in shifts if int(e[1]) > at), e[2]), xref)
    path.write_bytes(head + xref + tail + b"startxref\n%d\n%%%%EOF\n" % xs)


def fix_boxes(path, w, h):
    """크롬 PDF 쪽 크기(92.12×52.24mm 등 반올림)를 정확히 w×h mm로 + 재단(TrimBox, 사방 1mm 안) · 여백(BleedBox) 상자 기록.
    내용은 위 · 왼쪽 기준이라 남는 띠(아래 · 오른쪽)를 잘라낸다"""
    m = re.search(rb"/MediaBox \[0 0 ([\d.]+) ([\d.]+)\]", path.read_bytes())
    H = float(m[2])
    y0 = H - h * PT
    box = f"[0 {y0:.3f} {w * PT:.3f} {H:.3f}]"
    pdf_edit(path, [(m.start(), m.end(), f"/MediaBox {box} /BleedBox {box} /TrimBox "
                     f"[{PT:.3f} {y0 + PT:.3f} {w * PT - PT:.3f} {H - PT:.3f}]".encode())])


def fix_trim(path):
    """pdfunite 가 TrimBox 를 쪽 전체로 덮어써서, 합친 PDF의 쪽마다 재단 상자(사방 1mm 안) · 여백 상자를 다시 적는다"""
    edits = []
    for m in re.finditer(rb"/TrimBox \[([\d. ]+)\]", path.read_bytes()):
        x0, y0, x1, y1 = map(float, m[1].split())
        edits.append((m.start(), m.end(), f"/TrimBox [{x0 + PT:.3f} {y0 + PT:.3f} {x1 - PT:.3f} {y1 - PT:.3f}] "
                                          f"/BleedBox [{x0:.3f} {y0:.3f} {x1:.3f} {y1:.3f}]".encode()))
    pdf_edit(path, edits)


def page_html(body, w, h):
    return f"<!doctype html><html><head><meta charset='utf-8'><title>ABN 명함</title><style>{font_faces()}:root{{--w:{w}mm;--h:{h}mm}}{CSS}</style></head><body>{body}</body></html>"


SETS = {  # 이름: (시안 목록, 시안 판 제목, 부제)
    "4종": (CARDS, "ABN 명함 시안 4종", "재단 90×50mm(세로형 50×90mm) · 인쇄용 PDF는 사방 1mm 여백 포함 · 이름과 연락처는 자리표시예요"),
    "뒷면": (BACKS, "ABN 명함 뒷면 · 표지 3안과 짝", "재단 90×50mm · 뒷면은 참고 명함의 정보 면 배치(로고 · 회사와 주소 · 이름과 직함 · 연락처) · 주소와 연락처는 자리표시예요"),
    "1안_레이아웃3": (LAYOUTS, "ABN 명함 1안 · 레이아웃 3종", "재단 90×50mm · 빨강은 엠블럼에만 · 인쇄용 PDF는 사방 1mm 여백 포함"),
    # 앞면 엠블럼 높이 2안(글자는 그대로): A 3mm 올림(윗끝 2mm) · B 8mm 올림(위쪽 햇살 끝이 재단선 밖으로)
    "1안_엠블럼위": ([("A", "엠블럼 3mm 위로", "가로", front1(top=2), None), ("B", "엠블럼 8mm 위로", "가로", front1(top=-3), None)],
                 "ABN 명함 1안 · 앞면 엠블럼 높이 2안", "재단 90×50mm · 글자 위치는 그대로, 엠블럼만 올림 · 인쇄용 PDF는 사방 1mm 여백 포함"),
    "1안_기본폰트4": (BASIC4, "ABN 명함 1안 · 로고 아래 영문 기본 폰트 4안", "재단 90×50mm · AI BUSINESS NETWORK 와 같은 줄 H.K. BAIK 만 바꿈 · 앞면 로고 너비 = 영문 너비"),
    "1안_세리프3": (SERIF3, "ABN 명함 1안 · 로고 아래 영문 세리프 3안", "재단 90×50mm · AI BUSINESS NETWORK 만 세리프로, 자간은 좁게 · 앞면 로고 너비 = 영문 너비"),
    "1안_문구3": (COPY3, "ABN 명함 1안 · 뒷면 왼쪽 아래 문구 3안", "재단 90×50mm · 첫 칸이 지금 · 나머지 셋은 같은 꼴(단체명 + 두 줄)에 문구만 바꿈"),
    "1안_원티드": (WANTED, "ABN 명함 1안 · 원티드 산스", "재단 90×50mm · 원티드 산스(SIL OFL 1.1, 상업 이용 · 인쇄 가능) · 위 이전, 아래 적용 · 자리는 그대로"),
    "1안_폰트3": (FONT3, "ABN 명함 1안 · 무료 폰트 3안", "재단 90×50mm · 영문 + 한글 무료 폰트(모두 SIL OFL 1.1, 상업 이용 · 인쇄 가능) · 자리는 그대로"),
    "1안_좌우": ([LAYOUTS[0]], "ABN 명함 1안 · 좌우", "재단 90×50mm · 사방 5mm 여백선에 글자 잉크를 맞춤 · 인쇄용 PDF는 사방 1mm 여백 포함"),
    **{f"최종_{name}": ([("1", name, "가로", L1[0], back1("f4", "문답", "d-ws", person))], f"ABN 명함 · {name}",
                        "재단 90×50mm · 작업 92×52mm(사방 1mm 여백) · ABN 로고타입 · 한글 프리텐다드 · 영문 · 숫자 원티드 산스")
       for name, person in (("백홍규", PERSON), ("심혜수", HYESOO))},
    "1안": ([("1", "블랙 스캔", "가로", FRONTS[0][3], info_back(True, accent=True))], "ABN 명함 1안 · 블랙 스캔",
            "재단 90×50mm · 앞면 · 뒷면 · 인쇄용 PDF는 사방 1mm 여백 포함"),
    "표지_3안": (FRONTS, "ABN 명함 표지 3안", "재단 90×50mm 가로형 · 앞면(표지)만 · 인쇄용 PDF는 사방 1mm 여백 포함"),
}


def build(name, out=OUT):
    cards, title, sub = SETS[name]
    out.mkdir(parents=True, exist_ok=True)
    exe = os.environ.get("CHROMIUM_PATH")
    previews, pdfs = [], []
    with sync_playwright() as p:
        b = p.chromium.launch(**({"executable_path": exe} if exe else {}))
        for key, label, orient, front, back in cards:
            w, h = (92, 52) if orient == "가로" else (52, 92)
            row = []
            for side, body in (("앞", front), ("뒤", back)):
                if body is None:
                    continue
                pg = b.new_page(viewport={"width": round(w * MM), "height": round(h * MM)}, device_scale_factor=8)
                pg.set_content(page_html(body, w, h), wait_until="load")
                pg.evaluate("document.fonts.ready")
                pg.evaluate(BASE_FIX)
                pg.evaluate(BLEED_FILL)
                stem = f"ABN_명함_{name.split('_')[0]}_{key}_{label}_{side}" if name != "4종" else f"ABN_명함_{key}_{label}_{side}"
                pdf = out / f"{stem}_인쇄용.pdf"
                pg.pdf(path=str(pdf), width=f"{w}mm", height=f"{h}mm", print_background=True)
                fix_boxes(pdf, w, h)
                png = out / f"{stem}.png"   # 미리보기 = 재단선 안쪽(90×50mm)
                pg.screenshot(path=str(png), clip={"x": MM, "y": MM, "width": (w - 2) * MM, "height": (h - 2) * MM})
                pg.close()
                row.append((png, "앞면" if side == "앞" else "뒷면"))
                pdfs.append(str(pdf))
            previews.append((key, label, orient, row))
        sheet(b, previews, title, sub, out / f"ABN_명함_{name.replace('4종', '시안_4종')}.png")
        b.close()
    # 한 PDF로 잇기(poppler pdfunite) — 크롬 한 번에 여러 크기 쪽을 뽑으면 쪽 경계가 밀린다
    merged = out / f"ABN_명함_{name.replace('4종', '시안_4종')}_인쇄용.pdf"
    subprocess.run(["pdfunite", *pdfs, str(merged)], check=True)
    fix_trim(merged)


PEOPLE = ("백홍규", "심혜수")   # 최종 명함을 만드는 사람(SETS 의 최종_<이름>)
PRINT_NOTE = """ABN 명함({name}) 인쇄 주문 시 전달사항

- 파일: ABN_명함_{name}_인쇄용_앞뒤.pdf (1쪽 앞면 · 2쪽 뒷면). 면별 파일이 필요하면 ABN_명함_{name}_앞면_인쇄용.pdf · ABN_명함_{name}_뒷면_인쇄용.pdf
- 크기: 재단 90×50mm, 작업 92×52mm(사방 1mm 여백). PDF에 재단 상자(TrimBox) 정보 포함
- 색: 파일은 RGB입니다. CMYK 변환 부탁드립니다
  · 바탕 검정은 리치 블랙(C60 M40 Y40 K100)으로 부탁드립니다
  · 흰 글씨 · 회색 글씨가 5–6pt로 작습니다. 판 어긋남 방지 처리(트래핑) 부탁드립니다
- 앞면 빨간 엠블럼은 재단선 밖으로 넘치게(잘리게) 디자인한 것입니다
- 글꼴은 PDF에 모두 포함되어 있고, 투명 효과는 없습니다
"""


def final(name):
    """확정안을 output/명함/최종_<이름>/ 에 알기 쉬운 이름으로 — 미리보기 PNG · 인쇄용 PDF(앞뒤 · 면별) · 인쇄소 전달사항,
    그리고 폴더째 묶은 output/명함/ABN_명함_<이름>.zip (메일 · 드라이브로 한 번에 보내기용)"""
    out = OUT / f"최종_{name}"
    shutil.rmtree(out, ignore_errors=True)
    build(f"최종_{name}", out)
    s = f"최종_{name}"
    for a, b in ((f"최종_1_{name}_앞.png", "앞면_미리보기.png"), (f"최종_1_{name}_뒤.png", "뒷면_미리보기.png"),
                 (f"{s}.png", "앞뒤_미리보기.png"), (f"{s}_인쇄용.pdf", "인쇄용_앞뒤.pdf"),
                 (f"최종_1_{name}_앞_인쇄용.pdf", "앞면_인쇄용.pdf"), (f"최종_1_{name}_뒤_인쇄용.pdf", "뒷면_인쇄용.pdf")):
        (out / f"ABN_명함_{a}").rename(out / f"ABN_명함_{name}_{b}")
    (out / "인쇄소_전달사항.txt").write_text(PRINT_NOTE.format(name=name), encoding="utf-8")
    shutil.make_archive(str(OUT / f"ABN_명함_{name}"), "zip", OUT, out.name)


def sheet(b, previews, title, sub, path):
    """시안 판 한 장: 줄마다 한 시안(앞면 · 뒷면), 밝은 회색 바탕에 그림자"""
    rows = []
    for key, label, orient, imgs in previews:
        h = (330 if len(previews) == 1 else 300) if orient == "가로" else 420
        cards = "".join(f'<figure><img src="{uri(x)}" style="height:{h}px"><figcaption>{c}</figcaption></figure>' for x, c in imgs)
        rows.append(f'<section><h2><b>{key}</b>{label}<span>{orient}형</span></h2><div class="r">{cards}</div></section>')
    html = f"""<!doctype html><html><head><meta charset="utf-8"><style>{font_faces()}
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1400px;background:#E9E9E9;font-family:P,sans-serif;color:#111;padding:64px 72px 40px}}
h1{{font-weight:800;font-size:34px;letter-spacing:-.02em}} .sub{{margin-top:8px;font-size:17px;color:#777}}
section{{margin-top:48px}} h2{{display:flex;align-items:baseline;gap:12px;font-weight:700;font-size:24px}}
h2 b{{font-family:D,I;font-weight:700;color:#E70101}} h2 span{{font-weight:500;font-size:16px;color:#888}}
.r{{display:flex;gap:44px;margin-top:18px;align-items:flex-start}}
figure img{{display:block;border-radius:6px;box-shadow:0 14px 30px rgba(0,0,0,.22),0 2px 6px rgba(0,0,0,.12)}}
figcaption{{margin-top:12px;font-size:15px;color:#888}}
main.one{{display:grid;grid-template-columns:1fr 1fr;column-gap:44px}}  /* 앞면만 있는 시안 판: 두 줄로 */
</style></head><body><h1>{title}</h1><p class="sub">{sub}</p><main class="{'one' if all(len(r[3]) == 1 for r in previews) else ''}">{''.join(rows)}</main></body></html>"""
    pg = b.new_page(viewport={"width": 1400, "height": 400}, device_scale_factor=2)   # 높이는 내용만큼(full_page)
    pg.set_content(html, wait_until="load")
    pg.evaluate("document.fonts.ready")
    pg.screenshot(path=str(path), full_page=True)
    pg.close()


if __name__ == "__main__":
    import sys
    arg = sys.argv[1] if len(sys.argv) > 1 else "최종"
    if arg == "최종":
        for name in PEOPLE:
            final(name)
    else:
        build(arg)
    print(OUT)
