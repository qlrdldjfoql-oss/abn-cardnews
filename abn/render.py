"""슬라이드 렌더링: HTML → 1080×1350 PNG (인스타그램 4:5)."""
import html
import os
import itertools
import math
import re
from pathlib import Path
from jinja2 import Environment, FileSystemLoader, select_autoescape
from markupsafe import Markup
from .config import ROOT
from . import layouts as LY


def atkinson(img, levels=(0, 214)):
    """흑백 Atkinson 디더링 (브랜드 이미지 규칙). img: PIL 'L' → 2톤 'L'."""
    w, h = img.size
    px = [float(v) for v in img.getdata()]
    for y in range(h):
        for x in range(w):
            i = y * w + x
            old = px[i]
            new = 255.0 if old > 127 else 0.0
            err = (old - new) / 8
            px[i] = new
            for dx, dy in ((1, 0), (2, 0), (-1, 1), (0, 1), (1, 1), (0, 2)):
                xx, yy = x + dx, y + dy
                if 0 <= xx < w and yy < h:
                    px[yy * w + xx] += err
    img.putdata([levels[1] if v > 127 else levels[0] for v in px])
    return img


def _png_uri(img) -> str:
    import base64, io
    buf = io.BytesIO()
    img.save(buf, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


def orb_art(seed: str, size: int = 280, scale: int = 2) -> str:
    """사진이 없을 때 표지용 디더링 구체(행성) 그래픽. seed 로 빛 방향·띠 무늬가 달라진다."""
    import math, random
    from PIL import Image
    rnd = random.Random(seed)
    lx, ly = rnd.uniform(-.8, -.3), rnd.uniform(-.8, -.3)
    bands, phase = rnd.uniform(5, 9), rnd.uniform(0, 6)
    img = Image.new("L", (size, size), 0)
    r = size / 2 - 2
    data = []
    for y in range(size):
        for x in range(size):
            nx, ny = (x - size / 2) / r, (y - size / 2) / r
            d = nx * nx + ny * ny
            if d > 1:
                data.append(0)
                continue
            nz = math.sqrt(1 - d)
            light = max(0.0, -(nx * lx + ny * ly) + nz * .55)
            band = .10 * math.sin(ny * bands + phase + .6 * math.sin(nx * 3))
            rim = .18 * (1 - nz) ** 3                     # 가장자리 윤곽이 살아나도록
            data.append(int(max(0, min(255, (.22 + light * .7 + band + rim) * 255))))   # .22 = 기본광
    img.putdata(data)
    return _png_uri(atkinson(img).resize((size * scale, size * scale), Image.NEAREST))


def wave_art(seed: str, w: int = 360, h: int = 254, scale: int = 3) -> str:
    """분할 표지(C09)용 디더링 물결 텍스처 — 레퍼런스의 'Signal' 곡선을 면으로 확장."""
    import math, random
    from PIL import Image
    rnd = random.Random(seed)
    f1, f2, ph = rnd.uniform(5, 8), rnd.uniform(2, 4), rnd.uniform(0, 6)
    img = Image.new("L", (w, h))
    data = []
    for y in range(h):
        ny = y / h
        for x in range(w):
            nx = x / w
            v = .5 + .5 * math.sin(nx * f1 + ph + 1.6 * math.sin(ny * f2 + nx * 2))
            ridge = .5 + .5 * math.cos((ny * 14) + 2.2 * math.sin(nx * 4 + ph))
            data.append(int(max(0, min(255, (v * .55 + ridge * .25) * (.35 + .65 * (1 - ny)) * 255))))
    img.putdata(data)
    return _png_uri(atkinson(img).resize((w * scale, h * scale), Image.NEAREST))


def _open_photo(path: str):
    """배경 사진 열기. 사진 파일이 없으면(사진 묶음은 저장소에 없다) 어두운 빈 판으로 대신하고 알린다 — 덱은 끝까지 그려진다."""
    from PIL import Image
    f = ROOT / path if not Path(path).is_absolute() else Path(path)
    if f.exists():
        return Image.open(f)
    print(f"[사진 없음] {path} — 어두운 빈 판으로 대신함(assets/photos/ 에 넣으면 그 사진으로 그려짐)")
    return Image.new("L", (1080, 1350), 24)


def photo_art(path: str, size: int = 300, scale: int = 2) -> str:
    """사진 → 정사각 크롭 → 흑백 Atkinson 디더링 (브랜드 규칙: 흑백 디더링, 한 화면 한 장)."""
    from PIL import Image, ImageOps
    im = ImageOps.fit(_open_photo(path).convert("L"), (size, size))
    im = ImageOps.autocontrast(im, cutoff=2)
    return _png_uri(atkinson(im).resize((size * scale, size * scale), Image.NEAREST))


def photo_bw(path: str, w: int, h: int, focus=(0.5, 0.5), zoom: float = 1.0, grain: float = 0.06, mode: str = "bw") -> str:
    """사진 시안용: 실사 사진 → 흑백(bw) 또는 블랙·레드 듀오톤(duo), 대비 보정 → JPEG data URI. 디더링하지 않는다.
    원본이 작아 크게 늘려야 하면 살짝 흐리게 해서 픽셀이 깨져 보이지 않게 한다(배경용)."""
    import base64, io, random
    from PIL import Image, ImageFilter, ImageOps
    im = _open_photo(path).convert("L")
    if zoom > 1:                              # 초점 쪽으로 확대 크롭
        cw, ch = int(im.width / zoom), int(im.height / zoom)
        x = int(min(max(focus[0] * im.width - cw / 2, 0), im.width - cw))
        y = int(min(max(focus[1] * im.height - ch / 2, 0), im.height - ch))
        im = im.crop((x, y, x + cw, y + ch))
    scale = max(w / im.width, h / im.height)
    im = ImageOps.fit(im, (w, h), Image.LANCZOS, centering=focus)
    if scale > 2.2:
        im = im.filter(ImageFilter.GaussianBlur(radius=min(3.0, (scale - 2.0) * 0.9)))
    im = ImageOps.autocontrast(im, cutoff=1)
    if mode == "duo":                         # 어두운 장면(검정 배경의 사물)은 노출을 올려 실사 사진만큼 보이게
        from PIL import ImageStat
        mean = ImageStat.Stat(im).mean[0] / 255
        if 0.02 < mean < 0.3:
            g = max(0.55, math.log(0.3) / math.log(mean))
            im = im.point(lambda v: round(255 * (v / 255) ** g))
    if grain:                                 # 해상도가 낮은 사진도 필름처럼 보이게 아주 옅은 그레인 (클린 시안은 0)
        rnd = random.Random(7)
        noise = Image.frombytes("L", (w // 2, h // 2), bytes(rnd.randint(0, 255) for _ in range((w // 2) * (h // 2))))
        im = Image.blend(im, noise.resize((w, h)), grain)
    if mode == "duo":                         # 블랙 → 레드 듀오톤 (브랜드 색만으로 사진을 칠한다)
        from . import brand as B             # 브랜드 블랙 → 딥 레드 → 레드(조금 밝게)
        c = B.colors()
        im = ImageOps.colorize(im, black=c["black"], mid=c["deep_red"], white=B.tint(c["red"], 0.18))
    buf = io.BytesIO()
    im.save(buf, "JPEG", quality=86)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def _md_bold(text: str) -> str:
    return re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", html.escape(text))


# ── 타이포 디테일: 곧은 따옴표 → 둥근 따옴표, 큰 숫자의 단위·기호 축소 ──
_Q2 = re.compile(r'"([^"]+?)"')
_Q1 = re.compile(r"(?<!\w)'([^']+?)'")        # 줄바꿈을 건너는 인용도, 닫는 따옴표 뒤 조사('…'와)도
TEXT_KEYS = {"title", "subtitle", "body", "gain", "steps", "bullets", "nodes", "label", "desc", "left", "right", "stats", "items",
             "head", "text"}


_BOUND = re.compile(r" (수|줄) (있|없)")      # '쓸 수 있어요'의 '수'가 줄 앞에 홀로 가지 않게


def smart_quotes(t):
    if not isinstance(t, str):
        return t
    t = _BOUND.sub("\u00a0\\1\u00a0\\2", t)
    return _Q1.sub("‘\\1’", _Q2.sub("“\\1”", t)).replace("'", "’")


def _typo(obj, key=None):
    """화면에 찍히는 글자만 바꾼다(경로·아이콘 이름 등은 그대로)."""
    if isinstance(obj, dict):
        return {k: (_typo(v, k) if k in TEXT_KEYS else v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [_typo(v, key) for v in obj]
    return smart_quotes(obj) if key else obj


_NUM = re.compile(r"^(?P<pre>US\$|[$₩€¥£]|[×x~+](?=\d))?(?P<num>[\d][\d,.]*)(?P<suf>.*)$")


def num_html(value) -> Markup:
    """'$0.10' · '40%' · '1000만' · '×5' — 숫자는 그대로, 통화·연산 기호와 단위는 작게."""
    v = str(value or "")
    m = _NUM.match(v.strip())
    if not m:
        return Markup(html.escape(v))
    pre, num, suf = m["pre"] or "", m["num"], m["suf"].strip()
    if suf and not re.fullmatch(r"[%+가-힣A-Za-z]{1,2}( [가-힣])?", suf):   # '15만 원'처럼 띄운 단위도   # '10분의 1' 같은 문장형은 그대로
        return Markup(html.escape(v))
    out = ""
    if pre:
        cls = "u op" if pre in "×x~+" else "u pre"
        out += f'<span class="{cls}">{html.escape(pre)}</span>'
    out += html.escape(num)
    if suf:
        ko = " ko" if re.match(r"[가-힣]", suf) else ""      # 한글 단위는 획이 많아 조금 크게
        out += f'<span class="u{ko}">{html.escape(suf)}</span>'
    return Markup(out)


def _parse(value):
    """'$60' → ('$', 60.0, '') · '15만 원' → ('', 150000.0, '원') · '6배' → ('', 6.0, '배'). 숫자가 아니면 None."""
    m = _NUM.match(str(value or "").strip())
    if not m:
        return None
    try:
        n = float(m["num"].replace(",", ""))
    except ValueError:
        return None
    suf = m["suf"].strip()
    for k, mul in (("만", 1e4), ("억", 1e8), ("천", 1e3)):
        if suf.startswith(k):
            n, suf = n * mul, suf[len(k):].strip()
            break
    return (m["pre"] or ""), n, suf


def _scale(stats, top: int):
    """같은 단위 숫자면 값에 비례한 길이(최대 top), 단위가 섞였으면 None."""
    vals = [_parse(x.get("value")) for x in stats]
    if not vals or None in vals or len({(v[0], v[2]) for v in vals}) > 1:
        return None
    mx = max(v[1] for v in vals) or 1
    return [round(top * v[1] / mx) for v in vals]


def bar_px(stats) -> list[int]:
    """H15 막대 높이(px): 값에 비례, 최소 높이 없음. 숫자로 못 읽으면 pct."""
    return _scale(stats, 300) or [round(3 * (x.get("pct") or 50)) for x in stats]


def stem_h(stats) -> list[int]:
    """H12 숫자 3열 높이(px): 단위가 같으면 줄기 길이가 값에 비례, 섞였으면 같은 높이(크기 비교로 안 읽히게)."""
    base = 190                                 # 점 + 숫자 + 라벨
    sc = _scale(stats, 300)
    return [base + max(40, v) for v in sc] if sc else [base + 180] * len(stats)


def num_len(value) -> float:
    """보이는 폭 기준 길이: 숫자 1, 점·쉼표 0.4, 줄인 기호·단위 0.5."""
    v = str(value or "")
    m = _NUM.match(v.strip())
    if not m:
        return float(len(v))
    n = sum(.4 if c in ".," else 1 for c in m["num"])
    return n + .5 * len(m["pre"] or "") + .5 * len(m["suf"].strip())


def _noise() -> list[str]:
    """결정적(시드 고정) 어지러운 곡선 — 'before/혼란' 일러스트."""
    import math, random
    rnd = random.Random(7)
    paths = []
    for _ in range(16):
        a, f, ph, y0 = rnd.uniform(25, 85), rnd.uniform(.03, .09), rnd.uniform(0, 6), rnd.uniform(85, 125)
        pts = [f"{x},{y0 + a * math.sin(f * x + ph) * math.cos(.021 * x + ph * 2):.1f}" for x in range(10, 391, 10)]
        paths.append("M" + " L".join(pts))
    return paths


def _cycle_nodes(nodes: list[str]) -> list[dict]:
    import math
    n = max(len(nodes), 1)
    R = 235
    out = []
    for i, t in enumerate(nodes[:6]):
        ang = -math.pi / 2 + 2 * math.pi * i / n          # 12시부터 시계방향
        cx, cy = 460 + R * math.cos(ang), 350 + R * math.sin(ang)
        right = math.cos(ang) > 0.25
        left = math.cos(ang) < -0.25
        w = 190
        lx = cx + 34 if right else (cx - 34 - w if left else cx - w / 2)
        ly = cy - 20 if (right or left) else (cy - 100 if math.sin(ang) < 0 else cy + 40)
        out.append({"cx": round(cx), "cy": round(cy), "lx": round(lx), "ly": round(ly), "text": t,
                    "al": "left" if right else ("right" if left else "center")})
    return out


def _rings(nodes: list[str]) -> list[dict]:
    n = max(len(nodes), 1)
    out = []
    for i, t in enumerate(nodes[:5]):
        r = 60 + i * (250 / n)
        out.append({"r": round(r), "px": round(260 + r * 0.7071), "py": round(330 - r * 0.7071),
                    "ly": 120 + i * (440 // n), "text": t})
    return out


def _norm(s: dict) -> dict:
    """레이아웃 ID 결정 + 계열별 파생 필드."""
    lid = s.get("layout") or LY.LEGACY.get(s.get("type"), "T02")
    if lid not in LY.L:
        lid = "T02"
    s["layout"], s["family"] = lid, LY.L[lid][0]
    s.setdefault("bullets", [])
    if not s.get("items"):
        src = s.get("steps") or s.get("bullets") or []
        s["items"] = [{"head": "", "text": t} for t in src]
    s["items"] = [i if isinstance(i, dict) else {"head": "", "text": str(i)} for i in s["items"]]
    paras = [p for p in (s.get("body") or "").split("\n") if p.strip()]
    if len(paras) == 1:
        import re as _re
        sents = _re.split(r"(?<=[.요다])\s+", paras[0])
        if len(sents) > 1:
            h = (len(sents) + 1) // 2
            paras = [" ".join(sents[:h]), " ".join(sents[h:])]
    s["paras"] = [_md_bold(p) for p in paras]
    s["steps"] = s.get("steps") or [i["text"] for i in s["items"]]
    s["stats"] = s.get("stats") or []
    s["cells"] = s.get("cells") or []
    for side in ("left", "right"):
        d = dict(s.get(side) or {})      # 원본 덱을 바꾸지 않도록 복사
        d.setdefault("desc", "")
        d["parts"] = [x.strip() for x in d["desc"].split("|") if x.strip()]
        d["desc_html"] = _md_bold(d["desc"])
        s[side] = d
    if s["family"] == "radial":
        s["nodes"] = _cycle_nodes(s.get("nodes", [])) if lid in ("R01", "R02") else [{"text": t} for t in s.get("nodes", [])][:6]
        s["rings"] = _rings([n["text"] for n in s["nodes"]]) if lid == "R04" else []
    if s["family"] == "data":
        for st in s["stats"]:
            try:
                st["pct"] = max(0, min(100, float(str(st.get("pct", 0)).strip("%"))))
            except ValueError:
                st["pct"] = 0
    try:
        s["pct"] = max(0, min(100, float(str(s.get("pct", 50)).strip("%"))))
    except ValueError:
        s["pct"] = 50
    s["center_html"] = html.escape(s.get("center", "")).replace("\n", "<br>")
    s.setdefault("focus", None)
    s.setdefault("icons", [])
    if s.get("photo") and not s.get("photo_uri"):
        s["photo_uri"] = photo_art(s["photo"])
    s["title_html"] = _md_bold(s.get("title", "")).replace("\n", "<br>")
    s.setdefault("body_html", _md_bold(s.get("body", "")))
    if s["family"] == "graphic":
        s["nodes_raw"] = [n if isinstance(n, str) else n.get("text", "") for n in s.get("nodes", [])]
    return s


def cover_for(issue: str) -> str:
    """주차에 따라 표지 변형을 순환."""
    try:
        w = int(issue.split("W")[1])
    except Exception:
        w = 0
    return LY.COVERS[w % len(LY.COVERS)]


def build_slides(deck: dict, items: list[dict], cover_variant: str = "C01", closing: str = "X03",
                 cta: str = "", cover_art_default: bool = True) -> list[dict]:
    deck = {**deck, "title": smart_quotes(deck["title"]), "subtitle": smart_quotes(deck.get("subtitle", "")),
            "slides": [_typo(s) for s in deck["slides"]]}
    cover = {"layout": cover_variant, "title": deck["title"], "body": deck["subtitle"],
             "bullets": deck.get("tags", []), "page": 1, "icon": deck.get("cover_icon"), "stat": deck.get("cover_stat"),
             "word": deck.get("cover_word"), "rows": deck.get("cover_rows"), "rows_cap": deck.get("cover_rows_cap")}
    if deck.get("cover_art", cover_art_default):   # 표지별 그래픽: 사진이 있으면 사진(디더링), 없으면 생성
        if cover_variant in ("C07", "C08", "C10", "C11"):
            cover["art_uri"] = photo_art(deck["cover_photo"]) if deck.get("cover_photo") else orb_art(deck["title"])
        elif cover_variant == "C09":
            cover["art_uri"] = photo_art(deck["cover_photo"], 360) if deck.get("cover_photo") else wave_art(deck["title"])
    slides = [_norm(cover)]
    for s in deck["slides"]:
        idx = s.get("source")
        idx = [idx] if isinstance(idx, int) else (idx or [])
        pubs = list(dict.fromkeys(items[i]["publisher"] for i in idx if 0 <= i < len(items)))
        sl = {**s, "body_html": _md_bold(s.get("body", "")), "bullets": s.get("bullets") or [],
              "source_name": (pubs[0] + (f" 외 {len(pubs) - 1}" if len(pubs) > 1 else "")) if pubs else None,
              "page": len(slides) + 1}
        slides.append(_norm(sl))
    from urllib.parse import urlparse
    seen, srcs = set(), []
    for it in items:                    # 출처 장은 '매체 · 도메인'만, 전체 URL 은 caption.txt
        if it["publisher"] not in seen:
            seen.add(it["publisher"])
            srcs.append({"publisher": it["publisher"], "url": it["url"],
                         "domain": urlparse(it["url"]).netloc.removeprefix("www.")})
    if closing == "none":               # 마지막 장 없음 — 모든 장이 정보, CTA·출처는 캡션
        return slides
    if closing == "H07":                # 마케팅형: 저장·공유·팔로우 유도 (출처는 캡션)
        slides.append(_norm({"layout": "H07", "page": len(slides) + 1, "sources": srcs,
                             "title": deck.get("cta_title") or "저장해 두고,\n팀에 공유하세요",
                             "body": deck.get("cta_body") or cta}))
    else:
        slides.append(_norm({"layout": "X03", "sources": srcs, "page": len(slides) + 1,
                             "title": deck.get("actions_title") or "오늘 해볼 것", "actions": deck.get("actions", [])[:3]}))
    return slides


# 시안별 사진 크기: (표지 w,h,그레인), (본문 장 w,h,그레인)
PHOTO_DIMS = {"p": ((1080, 820, .06, "bw"), (1080, 640, .06, "bw")),
              "photo": ((952, 560, 0, "bw"), (920, 460, 0, "bw")),
              "split": ((1080, 720, 0, "bw"), (1080, 640, 0, "bw")),
              "bleed": ((1080, 1350, 0, "bw"), (1080, 1350, 0, "bw")),      # 사진 = 화면 전체 배경
              "duo": ((1080, 1350, 0, "duo"), (1080, 1350, 0, "duo")),       # 레드 듀오톤 배경
              "mosaic": ((1080, 780, 0, "bw"), (1080, 560, 0, "bw"))}        # 표지 모자이크 + 위 사진 띠
MOSAIC_TILES = {3: [(714, 780), (358, 386), (358, 386)], 4: [(714, 780), (358, 254), (358, 254), (358, 254)]}
ROLE_ICON = {"context": "spark", "evidence": "doc", "explain": "search", "turn": "shield"}
PHOTO_PAGES = ("H01", "H02", "H03", "H05")       # 사진을 깔 장: 그림·글이 단순한 장
SOFT_PAGES = ("H09", "H10")                      # 해설 장: 간격을 맞추려 할 때만, 전체 배경 시안에서 더 옅게(글이 먼저)
SOFT_STYLES = ("duo", "bleed")                   # 사진이 화면 전체 배경인 시안
KIND_PREF = {"gen": 2, "photo": 1}                # 같은 점수면 힉스필드 생성 사진 → 실사 → 자체 장면
SOLID_COVERS = ("C16", "C17")                     # 면이 꽉 찬 표지 — 배경 사진을 깔지 않는다
LIGHT_PAGES = ("H09", "H10", "H11", "H14", "H05", "H12")   # 밝은 면(미스트)으로 돌려도 되는 글·표 장


def photo_catalog() -> list[dict]:
    import yaml
    p = ROOT / "assets" / "photos" / "catalog.yaml"
    return (yaml.safe_load(p.read_text(encoding="utf-8")) or {}).get("photos", []) if p.exists() else []


def auto_photos(deck: dict, limit: int = 3, recent: set | None = None, soft: bool = False,
                kinds: list | None = None, cover: bool = True, exclude: set | None = None) -> dict:
    """덱에 사진 지정이 없을 때: 표지 + 그림 장에서 맥락이 맞는 장을 골라 덱 전체 1~limit장만 깐다.
    표지는 늘 한 장(맞는 사진이 없으면 질감). 사진 장은 앞에 몰리지 않게 1~2장 간격으로 띄운다(붙으면 안 쓰고,
    3장 이상 비면 벌점). soft=True(전체 배경 시안)면 간격을 맞추는 데 필요할 때만 해설 장도 쓴다.
    나머지 장은 검정 그대로 — 사진 수보다 사진 종류로 다양하게.
    장의 글에 tags가 많이 걸리는 사진부터, 같은 사진은 한 덱에 한 번만.
    recent: 최근 덱이 쓴 사진 경로 — 1점 깎아서 다른 사진이 비슷하게 맞으면 그쪽을 쓴다(날마다 같은 표지 방지).
    kinds: 쓸 종류(config photo_kinds, 예: [gen] = 힉스필드로 만든 사진만). 그 종류가 하나도 없을 때만 전부에서 고른다."""
    recent = recent or set()
    cat = photo_catalog()
    if kinds:
        cat = [p for p in cat if p.get("kind") in kinds] or cat
    if not cat:
        return {}
    import zlib
    start = zlib.crc32(deck.get("title", "").encode()) % len(cat)     # 동점이면 덱마다 다른 사진부터
    order = cat[start:] + cat[:start]

    def score(p, text):                      # 제목에 걸린 태그는 두 배 — 본문 한 단어보다 장의 주제가 우선
        head = text.split("\u2029", 1)[0].lower()
        return sum((tag.lower() in text.lower()) + (tag.lower() in head) for tag in p.get("tags", []))

    use_cover = cover
    cover = f"{deck.get('title', '')}\u2029{deck.get('subtitle', '')}"
    left = {}
    for k, s in enumerate(deck.get("slides", []), 2):
        if s.get("layout") in PHOTO_PAGES + (SOFT_PAGES if soft else ()):
            left[str(k)] = str(s.get("title", "")) + "\u2029" + " ".join(
                [str(s.get(x, "")) for x in ("body", "gain")] +
                [str(v) for x in ("steps", "nodes", "bullets") for v in (s.get(x) or [])] +
                [f"{i.get('head', '')} {i.get('text', '')}" for i in (s.get("items") or []) if isinstance(i, dict)] +
                [f"{s[x].get('label', '')} {s[x].get('desc', '')}" for x in ("left", "right") if isinstance(s.get(x), dict)])
    subject = lambda p: re.sub(r"_\d+$", "", Path(p["file"]).with_suffix("").as_posix())   # id·id_2 는 같은 장면
    gone = {subject({"file": str(f).removeprefix("assets/photos/")}) for f in (exclude or ())}
    photos = [p for p in order if not p.get("texture") and subject(p) not in gone]
    fresh = lambda p: f"assets/photos/{p['file']}" not in recent
    rank = lambda p, text: score(p, text) - (not fresh(p))     # 같은 점수면 최근에 안 쓴 사진 → 실사 → 장면 순
    out = {}
    cover_pool = [ph for ph in photos if not ph.get("no_cover") and score(ph, cover) >= 1] if use_cover else []
    if not use_cover:                         # 면이 꽉 찬 표지(C16 레드 면·C17 가격표)는 사진 없이 — 사진은 속지에만
        pass
    elif cover_pool:                            # 표지가 덱의 얼굴 — 맞는 사진이 있으면 표지가 먼저 고른다
        ph = max(cover_pool, key=lambda x: (rank(x, cover), fresh(x), KIND_PREF.get(x.get("kind"), 0), -photos.index(x)))
        out["1"] = f"assets/photos/{ph['file']}"
        photos = [p for p in photos if subject(p) != subject(ph)]   # 한 덱에 같은 장면은 한 번만
    else:                                     # 표지에 맞는 사진이 없으면 맥락 없는 질감을 옅게
        textures = [p for p in order if p.get("texture")]
        if textures:
            out["1"] = f"assets/photos/{textures[-1]['file']}"
    def assign(pgs):                          # 고른 장들에 사진 짝짓기(가장 잘 맞는 짝부터). 맥락이 안 맞는 장이 있으면 None
        pool, got, total, todo = list(photos), {}, 0, set(pgs)
        while todo:
            pg, ph = max(((pg, ph) for pg in todo for ph in pool), default=(None, None),
                         key=lambda x: (rank(x[1], left[x[0]]), fresh(x[1]), KIND_PREF.get(x[1].get("kind"), 0),
                                        -pool.index(x[1]), -int(x[0])))
            if pg is None or score(ph, left[pg]) < 1:
                return None
            got[pg], total = ph, total + rank(ph, left[pg])
            pool = [p for p in pool if subject(p) != subject(ph)]
            todo.discard(pg)
        return got, total

    last = len(deck.get("slides", [])) + 1

    def spread(pgs):                          # 사진 장 사이(표지 포함)와 마지막 사진 뒤의 빈 장 수: 0이면 탈락, 3 이상이면 벌점
        marks = [1] + sorted(int(p) for p in pgs)
        gaps = [b - a - 1 for a, b in zip(marks, marks[1:])]
        if any(g < 1 for g in gaps):
            return None
        return sum(max(0, g - 2) for g in gaps + [last - marks[-1]])

    cands = [pg for pg in left if any(score(ph, left[pg]) >= 1 for ph in photos)]
    best = None
    soft_pg = {str(k) for k, s in enumerate(deck.get("slides", []), 2) if s.get("layout") in SOFT_PAGES}
    for r in range(max(limit, 1)):            # 표지 외 0~limit-1장 — 고르게 띄운 조합 → 사진이 많은 조합 → 해설 장이 적은 조합 → 맥락 점수
        for pgs in itertools.combinations(cands, r):
            pen = spread(pgs)
            got = assign(pgs) if pen is not None else None
            key = got and (-pen, r, -len(soft_pg & set(pgs)), got[1])
            if got and (best is None or key > best[0]):
                best = (key, got[0])
    for pg, ph in (best[1] if best else {}).items():
        out[pg] = f"assets/photos/{ph['file']}"
    return dict(sorted(out.items(), key=lambda x: int(x[0])))


def render_html(deck: dict, items: list[dict], series_label: str, theme: str, issue: str, cfg: dict,
                cover: str | None = None, issue_no: int = 1, keyword: str = "abn-i", style: str | None = None) -> str:
    """style: base(기본) | a(HUD) | b(Orbit) | c(Editorial) | d(흑백 교차) | e(글로우) | p(사진형)
           | photo(클린·사진 카드) | icon(클린·아이콘 타일) | split(클린·분할 패널)
           | bleed(사진 전체 배경) | duo(레드 듀오톤 배경) | mosaic(사진 모자이크)
    — 색·브랜딩은 같고 그래픽 언어·레이아웃만 다르다. p 는 deck["photos"] {"1": 경로 | {src, focus, zoom}} 를 쓴다."""
    style = style or deck.get("style") or cfg.get("style", "base")
    env = Environment(loader=FileSystemLoader(ROOT / "templates"), autoescape=select_autoescape(["j2"]))
    env.filters.update(num=num_html, numlen=num_len, barpx=bar_px, stemh=stem_h)
    slides = build_slides(deck, items, cover or cover_for(issue), cfg.get("closing", "X03"), cfg["brand"].get("cta", ""),
                          cfg.get("cover_art", True))
    orb_bgs = [orb_art(f"{deck['title']}-{i}", size=300) for i in range(len(slides))] if style == "b" else []
    if slides[0]["layout"] == "C14":           # 반쪽 사진 표지: 지정 사진 → 없으면 라이브러리에서 표지에 맞는 사진
        ph = (deck.get("photos") or {}).get("1") or auto_photos({k: v for k, v in deck.items() if k != "photos"}, limit=1,
                                                                 kinds=cfg.get("photo_kinds")).get("1")
        if ph:
            ph = {"src": ph} if isinstance(ph, str) else ph
            slides[0]["c14_uri"] = photo_bw(ph["src"], 1080, 760, tuple(ph.get("focus", (0.5, 0.5))), ph.get("zoom", 1.0), 0.04, "duo")
    dims = PHOTO_DIMS.get(style)
    if dims:                                  # 사진을 쓰는 시안: 지정한 장(1=표지)에만 사진. 나머지는 그래픽
        for page, ph in (deck.get("photos") or {}).items():
            k = int(page) - 1
            if k == 0 and slides[0]["layout"] in SOLID_COVERS + ("C14",):   # C14 는 자기 사진 칸을 쓴다
                continue
            if 0 <= k < len(slides) and (slides[k]["layout"] != "H08" or style == "duo"):   # 포인트 장(레드 면)은 듀오톤만
                if slides[k]["layout"] in SOFT_PAGES:
                    if style not in SOFT_STYLES:  # 해설 장은 전체 배경 시안에서만, 더 옅게
                        continue
                    slides[k]["band_soft"] = True
                ph = {"src": ph} if isinstance(ph, str) else ph
                w, h, grain, mode = dims[0] if k == 0 else dims[1]
                slides[k]["band_uri"] = photo_bw(ph["src"], w, h, tuple(ph.get("focus", (0.5, 0.5))), ph.get("zoom", 1.0), grain, mode)
        cover_set = deck.get("cover_set") or []
        if style == "mosaic" and len(cover_set) in MOSAIC_TILES:   # 표지에 여러 장을 모자이크로 — 사진을 다양하게
            slides[0]["band_uris"] = [photo_bw(p if isinstance(p, str) else p["src"], w, h,
                                               tuple((p if isinstance(p, dict) else {}).get("focus", (0.5, 0.5))), 1.0, 0)
                                      for p, (w, h) in zip(cover_set, MOSAIC_TILES[len(cover_set)])]
            slides[0].pop("band_uri", None)
    light = cfg.get("light_slides", 1)
    if light and style != "d":                # 밝은 장 한 장: 검정 장 사이 쉼표. 사진 없는 글·표 장 중 덱 한가운데
        cand = [k for k, s in enumerate(slides) if 0 < k < len(slides) - 1 and s["layout"] in LIGHT_PAGES
                and not (s.get("band_uri") or s.get("band_uris"))]
        mid = (len(slides) - 1) / 2
        for k in sorted(cand, key=lambda k: (abs(k - mid), k))[:light]:
            slides[k]["tone"] = "light"
    if style in ("icon", "split"):            # 장마다 그래픽 하나: 아이콘이 없는 글 장엔 역할에 맞는 기본 아이콘
        for s in slides[1:]:
            if s["layout"] in ("H01", "H02", "H03", "H09", "H10") and not s.get("icon"):
                s["icon"] = ROLE_ICON.get(s.get("role"), "spark")
    from . import brand as B
    return env.get_template("deck.html.j2").render(brand_css=Markup(B.css()), tone_css=Markup(B.tone_css()), style=style, orb_bgs=orb_bgs, total=len(slides),
        slides=slides, noise=_noise(), theme=theme, series_label=series_label, chrome=cfg.get("chrome", "full"),
        issue=issue, issue_no=issue_no, series_keyword=keyword,
        fonts=(ROOT / "assets" / "fonts").as_uri(), brand=cfg["brand"]["name"], slogan=cfg["brand"]["slogan"])


def preview(files: list[Path], out: Path, cols: int | None = None) -> Path:
    """덱 미리보기 한 장: 슬라이드를 격자로 배치 (6장 → 3×2, 7~8장 → 4×2)."""
    from PIL import Image
    cols = cols or (4 if len(files) > 6 else 3)
    w, h, gap = 480, 600, 20
    rows = (len(files) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w + (cols + 1) * gap, rows * h + (rows + 1) * gap), (24, 24, 24))
    for k, f in enumerate(files):
        im = Image.open(f).convert("RGB").resize((w, h), Image.LANCZOS)
        sheet.paste(im, (gap + (k % cols) * (w + gap), gap + (k // cols) * (h + gap)))
    sheet.save(out)
    return out


OVERFLOW_JS = """e => { const c = e.querySelector('.content'); const cb = c.getBoundingClientRect();
  let top = 1e9, bottom = -1e9;          /* 장식(.deco: 화면 밖으로 걸친 행성 등)은 제외하고 실제 내용만 잰다 */
  c.querySelectorAll('*').forEach(n => { if (n.closest('.deco')) return; const r = n.getBoundingClientRect();
    if (r.width && r.height) { top = Math.min(top, r.top); bottom = Math.max(bottom, r.bottom); } });
  return bottom > cb.bottom + 2 || top < cb.top - 2; }"""

ORPHAN_JS = """sec => { const out = [];
  sec.querySelectorAll('.hh,.hcover,.hbody,.hgain em,.hsub,.pt-lines em,.hs .t,.hpt p,.hpara p').forEach(el => {
    const r = document.createRange(); r.selectNodeContents(el);
    const rects = [...r.getClientRects()].filter(x => x.width > 2); if (!rects.length) return;
    const lines = {}; rects.forEach(x => { const k = Math.round(x.top / 8); lines[k] = (lines[k] || 0) + x.width; });
    const ws = Object.keys(lines).sort((a, b) => a - b).map(k => lines[k]);
    if (ws.length > 1 && ws[ws.length - 1] < Math.max(...ws) * 0.2) out.push(el.textContent.trim().slice(-12)); });
  return out; }"""

MIN_FONT_JS = """e => { let m = 999; e.querySelectorAll('.content *').forEach(n => { if (n.closest('.deco')) return;   /* 표지 메타 라벨(호수·판·날짜)은 장식 */
  for (const c of n.childNodes) { if (c.nodeType === 3 && c.textContent.trim()) {
    const cs = getComputedStyle(n); if (cs.display !== 'none' && cs.visibility !== 'hidden') m = Math.min(m, parseFloat(cs.fontSize)); } } });
  return m; }"""


PALETTE_JS = """([e, pal]) => { const ok = new Set(pal), out = new Set(), photo = e.classList.contains('has-band');
  const hex = v => { const m = /rgba?\\(([^)]+)\\)/.exec(v || ''); if (!m) return null;
    const p = m[1].split(/[ ,\\/]+/).filter(Boolean).map(Number), a = p.length > 3 ? p[3] : 1;
    return [ '#' + p.slice(0, 3).map(x => Math.round(x).toString(16).padStart(2, '0')).join('').toUpperCase(), a ]; };
  for (const n of [e, ...e.querySelectorAll('*')]) {
    if (n.closest('.pband, .c14-ph') || n.tagName === 'IMG') continue;
    const cs = getComputedStyle(n), r = n.getBoundingClientRect();
    if (cs.display === 'none' || cs.visibility === 'hidden' || !r.width || !r.height) continue;
    const vs = [cs.backgroundColor];
    if ([...n.childNodes].some(c => c.nodeType === 3 && c.textContent.trim())) vs.push(cs.color);
    for (const d of ['Top', 'Right', 'Bottom', 'Left'])
      if (parseFloat(cs['border' + d + 'Width']) > 0 && cs['border' + d + 'Style'] !== 'none') vs.push(cs['border' + d + 'Color']);
    if (n instanceof SVGElement) vs.push(cs.fill, cs.stroke);
    for (const v of vs) { const h = hex(v); if (!h || h[1] === 0) continue;
      if (h[1] < 1 && h[0] === '#000000' && photo) continue;      /* 사진 위 검정 막은 허용 */
      if (h[1] < 1 || !ok.has(h[0])) out.add(h[1] < 1 ? h[0] + '@' + h[1] : h[0]); } }
  return [...out]; }"""


def render_png(html_text: str, out_dir: Path, sizes: dict | None = None,
               orphans: dict | None = None, colors: dict | None = None) -> tuple[list[Path], list[int]]:
    """PNG 저장 + 텍스트 넘친 슬라이드 번호 반환. sizes 를 주면 {장번호: 가장 작은 글씨 px} 를,
    colors 를 주면 {장번호: [브랜드 팔레트 밖 색]} 을 채운다."""
    from playwright.sync_api import sync_playwright
    out_dir.mkdir(parents=True, exist_ok=True)
    out_dir = out_dir.resolve()
    page_html = out_dir / "deck.html"
    page_html.write_text(html_text, encoding="utf-8")
    files, overflow = [], []
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None)
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        pg.goto(page_html.as_uri())
        pg.evaluate("document.fonts.ready")
        slides = pg.query_selector_all(".slide")
        for i, el in enumerate(slides, 1):
            over = pg.evaluate(OVERFLOW_JS, el)
            if over:
                overflow.append(i)
            if sizes is not None:
                sizes[i] = pg.evaluate(MIN_FONT_JS, el)
            if colors is not None:
                from . import brand as B
                off = pg.evaluate(PALETTE_JS, [el, B.palette_hex()])
                if off:
                    colors[i] = off
            if orphans is not None:
                o = pg.evaluate(ORPHAN_JS, el)
                if o:
                    orphans[i] = o
            f = out_dir / f"{i:02d}.png"
            el.screenshot(path=str(f))
            files.append(f)
        b.close()
    return files, overflow
