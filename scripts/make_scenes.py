"""맥락 장면 이미지(자체 제작) — 사진 라이브러리에 없는 주제를 '화면을 찍은 사진' 느낌으로 만든다.
메신저 주문·쇼핑 상품·광고 화면·가격 그래프·일정·코드·약관·연결망 + 사물(칩·서버·정부 건물·로봇·택배 등).
흑백으로 만들고, 시안에서 흑백/듀오톤으로 칠한다.
    python scripts/make_scenes.py            →  assets/photos/scenes/*.png  (catalog.yaml 에 tags 와 함께 등록)
    python scripts/make_scenes.py chip bot   →  그 장면만"""
import random
import sys
from pathlib import Path
from PIL import Image, ImageFilter, ImageOps
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from abn import render as R

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "photos" / "scenes"
FONTS = (ROOT / "assets" / "fonts").as_uri()

BASE = f"""<style>
@font-face{{font-family:P;font-weight:400;src:url("{FONTS}/Pretendard-Regular.woff2")}}
@font-face{{font-family:P;font-weight:700;src:url("{FONTS}/Pretendard-Bold.woff2")}}
*{{box-sizing:border-box;margin:0;padding:0}}
.scene{{width:1080px;height:1350px;position:relative;overflow:hidden;font-family:P;background:radial-gradient(70% 60% at 50% 45%,#4a4a4a,#161616 70%,#0b0b0b)}}
.tilt{{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%) perspective(1700px) rotateX(16deg) rotateZ(-9deg)}}
.phone{{width:560px;height:1120px;border-radius:72px;background:#0c0c0c;padding:22px;box-shadow:0 60px 120px rgba(0,0,0,.7)}}
.screen{{width:100%;height:100%;border-radius:54px;background:#e9e9e9;overflow:hidden;padding:90px 34px 34px}}
.b{{max-width:78%;padding:22px 28px;border-radius:30px;font-size:30px;line-height:1.35;margin-bottom:22px;color:#111}}
.l{{background:#fff}}.r{{background:#bdbdbd;margin-left:auto}}
.bar{{height:20px;border-radius:10px;background:#cfcfcf;margin:12px 0}}
.card{{background:#fff;border-radius:28px;overflow:hidden}}
.img{{background:linear-gradient(135deg,#9a9a9a,#d6d6d6);}}
.btn{{background:#222;color:#fff;border-radius:22px;text-align:center;font-size:28px;font-weight:700;padding:20px}}
</style>"""

SCENES = {
 "chat": ("메신저 주문", """<div class="tilt"><div class="phone"><div class="screen">
   <div class="b l">오늘 저녁 뭐 먹지?</div>
   <div class="b r">근처 국밥집을 찾았어요</div>
   <div class="card" style="width:82%;margin-bottom:22px"><div class="img" style="height:230px"></div>
     <div style="padding:24px"><div style="font-size:32px;font-weight:700;color:#111">얼큰 국밥</div><div class="bar" style="width:60%"></div>
     <div class="btn" style="margin-top:18px">바로 주문</div></div></div>
   <div class="b l">여기서 결제할게요</div>
   <div class="b r">주문이 접수됐어요</div></div></div></div>"""),
 "shop": ("쇼핑 상품", """<div class="tilt"><div class="phone"><div class="screen" style="padding-top:70px">
   <div class="bar" style="width:46%;height:28px;background:#9d9d9d"></div>
   <div style="display:grid;grid-template-columns:1fr 1fr;gap:20px;margin-top:26px">""" +
   "".join('<div class="card"><div class="img" style="height:230px"></div><div style="padding:16px"><div class="bar" style="width:80%"></div><div class="bar" style="width:50%;background:#999"></div></div></div>' for _ in range(6)) +
   """</div></div></div></div>"""),
 "screen": ("광고 화면", """<div class="tilt" style="transform:translate(-50%,-50%) perspective(1700px) rotateY(-22deg) rotateZ(-3deg)">
   <div style="width:980px;height:600px;background:#0c0c0c;border-radius:26px;padding:20px;box-shadow:0 60px 140px rgba(0,0,0,.8)">
   <div style="width:100%;height:100%;border-radius:12px;background:linear-gradient(120deg,#cfcfcf,#7a7a7a);position:relative;overflow:hidden">
     <div style="position:absolute;left:70px;top:90px;width:360px;height:360px;border-radius:50%;background:#efefef;box-shadow:inset -30px -30px 0 #bdbdbd"></div>
     <div style="position:absolute;left:520px;top:150px;width:330px;height:46px;border-radius:23px;background:#222"></div>
     <div style="position:absolute;left:520px;top:226px;width:250px;height:30px;border-radius:15px;background:#444"></div>
     <div style="position:absolute;left:40px;right:40px;bottom:34px;height:10px;border-radius:5px;background:#555"><div style="width:38%;height:100%;background:#fff;border-radius:5px"></div></div>
   </div></div>
   <div style="width:260px;height:60px;margin:0 auto;background:#111"></div></div>"""),
 "chart": ("가격 그래프", """<div class="tilt"><div style="width:860px;height:640px;background:#ececec;border-radius:36px;padding:60px;box-shadow:0 60px 120px rgba(0,0,0,.7)">
   <div class="bar" style="width:40%;height:30px;background:#8f8f8f"></div><div class="bar" style="width:24%"></div>
   <svg width="740" height="420" viewBox="0 0 740 420" style="margin-top:20px"><g stroke="#cfcfcf" stroke-width="2">""" +
   "".join(f'<line x1="0" y1="{y}" x2="740" y2="{y}"/>' for y in (60, 160, 260, 360)) +
   """</g><polyline points="0,60 120,90 240,80 360,170 480,210 600,300 740,330" fill="none" stroke="#222" stroke-width="10" stroke-linejoin="round"/>
   <circle cx="740" cy="330" r="18" fill="#222"/></svg></div></div>"""),
 "calendar": ("일정", """<div class="tilt"><div style="width:860px;height:820px;background:#ececec;border-radius:36px;padding:56px;box-shadow:0 60px 120px rgba(0,0,0,.7)">
   <div class="bar" style="width:34%;height:34px;background:#8f8f8f"></div>
   <div style="display:grid;grid-template-columns:repeat(7,1fr);gap:14px;margin-top:40px">""" +
   "".join(f'<div style="height:96px;border-radius:18px;background:{"#222" if i in (11, 26) else "#fff"};display:flex;align-items:flex-start;justify-content:flex-end;padding:10px 14px;font-size:24px;color:{"#fff" if i in (11, 26) else "#888"}">{i + 1 if i < 31 else ""}</div>' for i in range(35)) +
   """</div></div></div>"""),
 "code": ("코드", """<div class="tilt"><div style="width:900px;height:700px;background:#1c1c1c;border-radius:30px;padding:50px 54px;box-shadow:0 60px 120px rgba(0,0,0,.7);font-family:monospace">
   <div style="display:flex;gap:14px;margin-bottom:40px"><i style="width:22px;height:22px;border-radius:50%;background:#666"></i><i style="width:22px;height:22px;border-radius:50%;background:#555"></i><i style="width:22px;height:22px;border-radius:50%;background:#444"></i></div>""" +
   "".join(f'<div style="height:22px;border-radius:11px;margin:20px 0 20px {ind}px;width:{w}px;background:{c}"></div>' for ind, w, c in
           [(0, 420, "#9a9a9a"), (40, 560, "#d0d0d0"), (40, 380, "#7a7a7a"), (80, 500, "#bdbdbd"), (80, 300, "#e6e6e6"), (40, 220, "#7a7a7a"), (0, 160, "#9a9a9a"), (0, 460, "#cfcfcf"), (40, 340, "#8a8a8a")]) +
   """</div></div>"""),
 "document": ("약관·규정", """<div class="tilt"><div style="position:relative;width:760px;height:980px">
   <div style="position:absolute;left:60px;top:40px;width:700px;height:940px;background:#cfcfcf;border-radius:18px;transform:rotate(5deg)"></div>
   <div style="position:absolute;left:0;top:0;width:700px;height:940px;background:#f1f1f1;border-radius:18px;padding:70px 64px;box-shadow:0 50px 100px rgba(0,0,0,.6)">
     <div class="bar" style="width:62%;height:34px;background:#7d7d7d"></div>""" +
   "".join(f'<div class="bar" style="width:{w}%;height:16px;background:#c4c4c4;margin:22px 0"></div>' for w in (96, 90, 94, 70, 92, 88, 60, 95, 85, 40)) +
   """<div style="display:flex;gap:18px;align-items:center;margin-top:40px"><i style="width:44px;height:44px;border:4px solid #444;border-radius:8px"></i><div class="bar" style="width:50%;margin:0"></div></div>
   </div></div></div>"""),
 "network": ("연결망·플랫폼", """<svg width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;inset:0"><g stroke="#8a8a8a" stroke-width="3">""" +
   "".join(f'<line x1="540" y1="640" x2="{x}" y2="{y}"/>' for x, y in [(200, 300), (880, 260), (160, 880), (920, 940), (540, 1150), (540, 180), (90, 600), (990, 600)]) +
   """</g><circle cx="540" cy="640" r="130" fill="#e6e6e6"/>""" +
   "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="#bdbdbd"/>' for x, y, r in [(200, 300, 60), (880, 260, 48), (160, 880, 54), (920, 940, 66), (540, 1150, 46), (540, 180, 40), (90, 600, 36), (990, 600, 40)]) +
   """</svg>"""),

 "search": ("검색창", """<div class="tilt"><div class="phone"><div class="screen" style="padding-top:80px">
   <div style="background:#fff;border-radius:40px;padding:26px 32px;display:flex;gap:18px;align-items:center;box-shadow:0 10px 30px rgba(0,0,0,.15)">
     <i style="width:34px;height:34px;border:6px solid #333;border-radius:50%"></i><div class="bar" style="width:60%;margin:0"></div></div>""" +
   "".join('<div style="display:flex;gap:18px;margin-top:34px"><div class="img" style="width:120px;height:120px;border-radius:20px"></div><div style="flex:1"><div class="bar" style="width:90%"></div><div class="bar" style="width:60%;background:#aaa"></div></div></div>' for _ in range(5)) +
   """</div></div></div>"""),
 "review": ("리뷰 별점", """<div class="tilt"><div class="phone"><div class="screen">""" +
   "".join('<div class="card" style="padding:26px;margin-bottom:22px"><div style="font-size:44px;letter-spacing:6px;color:#222">★★★★<span style="color:#bbb">★</span></div><div class="bar" style="width:92%"></div><div class="bar" style="width:70%"></div></div>' for _ in range(4)) +
   """</div></div></div>"""),
 "payment": ("결제 카드", """<div class="tilt"><div style="position:relative;width:820px;height:700px">
   <div style="position:absolute;left:80px;top:60px;width:640px;height:400px;border-radius:40px;background:linear-gradient(135deg,#d8d8d8,#8a8a8a);transform:rotate(-8deg);box-shadow:0 50px 100px rgba(0,0,0,.6)"></div>
   <div style="position:absolute;left:150px;top:200px;width:640px;height:400px;border-radius:40px;background:linear-gradient(135deg,#f2f2f2,#b9b9b9);box-shadow:0 50px 100px rgba(0,0,0,.6);padding:50px">
     <div style="width:110px;height:80px;border-radius:14px;background:#9d9d9d"></div>
     <div class="bar" style="width:70%;height:30px;margin-top:80px;background:#777"></div><div class="bar" style="width:36%;background:#999"></div></div></div></div>"""),
 "receipt": ("영수증·매출", """<div class="tilt"><div style="width:560px;height:1040px;background:#f3f3f3;padding:70px 56px;box-shadow:0 50px 100px rgba(0,0,0,.6);clip-path:polygon(0 0,100% 0,100% 97%,90% 100%,80% 97%,70% 100%,60% 97%,50% 100%,40% 97%,30% 100%,20% 97%,10% 100%,0 97%)">
   <div class="bar" style="width:50%;height:30px;margin:0 auto 40px;background:#777"></div>""" +
   "".join('<div style="display:flex;justify-content:space-between;margin:26px 0"><div class="bar" style="width:55%;margin:0"></div><div class="bar" style="width:22%;margin:0;background:#999"></div></div>' for _ in range(9)) +
   """<div style="border-top:4px dashed #999;margin-top:40px;padding-top:30px;display:flex;justify-content:space-between"><div class="bar" style="width:30%;height:30px;margin:0;background:#555"></div><div class="bar" style="width:30%;height:30px;margin:0;background:#333"></div></div></div></div>"""),
 "map": ("지도·동네", """<div class="tilt"><div style="width:900px;height:900px;border-radius:40px;background:#d9d9d9;position:relative;overflow:hidden;box-shadow:0 60px 120px rgba(0,0,0,.7)">""" +
   "".join(f'<div style="position:absolute;left:{x}px;top:0;width:{w}px;height:900px;background:#f1f1f1"></div>' for x, w in [(140, 40), (420, 60), (700, 34)]) +
   "".join(f'<div style="position:absolute;top:{y}px;left:0;height:{h}px;width:900px;background:#f1f1f1"></div>' for y, h in [(200, 44), (520, 60), (760, 30)]) +
   "".join(f'<div style="position:absolute;left:{x}px;top:{y}px;width:56px;height:56px;border-radius:50% 50% 50% 0;transform:rotate(-45deg);background:#222"></div>' for x, y in [(300, 330), (600, 420), (500, 660)]) +
   """</div></div>"""),
 "notify": ("알림", """<div class="tilt"><div class="phone"><div class="screen" style="background:#cfcfcf;padding-top:220px">""" +
   "".join('<div style="background:rgba(255,255,255,.92);border-radius:30px;padding:26px;display:flex;gap:20px;margin-bottom:18px"><div style="width:72px;height:72px;border-radius:18px;background:#555"></div><div style="flex:1"><div class="bar" style="width:60%;background:#888"></div><div class="bar" style="width:90%"></div></div></div>' for _ in range(4)) +
   """</div></div></div>"""),
 "dashboard": ("대시보드·성과", """<div class="tilt"><div style="width:940px;height:700px;background:#ececec;border-radius:36px;padding:44px;display:grid;grid-template-columns:1fr 1fr 1fr;gap:24px;box-shadow:0 60px 120px rgba(0,0,0,.7)">""" +
   "".join('<div style="background:#fff;border-radius:22px;padding:24px"><div class="bar" style="width:50%"></div><div style="font-size:54px;font-weight:700;color:#222;margin-top:20px">▲</div></div>' for _ in range(3)) +
   """<div style="grid-column:1/-1;background:#fff;border-radius:22px;padding:30px;display:flex;align-items:flex-end;gap:22px;height:380px">""" +
   "".join(f'<div style="flex:1;height:{h}%;background:{c};border-radius:12px 12px 0 0"></div>' for h, c in [(30, "#bbb"), (45, "#bbb"), (40, "#bbb"), (60, "#999"), (72, "#777"), (90, "#222")]) +
   """</div></div></div>"""),
 "mail": ("메일·뉴스레터", """<div class="tilt"><div style="width:900px;height:760px;background:#ececec;border-radius:30px;display:flex;overflow:hidden;box-shadow:0 60px 120px rgba(0,0,0,.7)">
   <div style="width:300px;background:#dcdcdc;padding:30px">""" + "".join('<div class="bar" style="width:80%;margin:30px 0"></div>' for _ in range(6)) + """</div>
   <div style="flex:1;padding:40px">""" + "".join('<div style="background:#fff;border-radius:18px;padding:22px;margin-bottom:18px"><div class="bar" style="width:40%;background:#888"></div><div class="bar" style="width:86%"></div></div>' for _ in range(5)) + """</div></div></div>"""),
 "growth": ("성장 막대", """<div style="position:absolute;left:120px;right:120px;bottom:220px;height:780px;display:flex;align-items:flex-end;gap:40px">""" +
   "".join(f'<div style="flex:1;height:{h}%;background:linear-gradient(#f0f0f0,#8a8a8a);border-radius:20px 20px 0 0"></div>' for h in (22, 34, 48, 66, 100)) +
   """</div><div style="position:absolute;left:120px;right:120px;bottom:200px;height:4px;background:#777"></div>"""),
}


# ── 사물 장면 (2차): 화면이 아닌 물건 — 칩·서버·정부 건물·로봇·의사봉·택배·영상 편집·선물·방패·설정·가게·헤드셋·카트·확성기·챗봇
def _iso_box(x, y, w, d, h, tape=True):
    """등각 상자: (x, y) = 앞쪽 아래 모서리."""
    rx, ry, lx, ly = w * .866, -w * .5, -d * .866, -d * .5
    pt = lambda *v: " ".join(f"{a:.0f},{b:.0f}" for a, b in v)
    B, R_, L, U = (x, y), (x + rx, y + ry), (x + lx, y + ly), (x, y - h)
    UR, UL, ULR = (x + rx, y + ry - h), (x + lx, y + ly - h), (x + rx + lx, y + ry + ly - h)
    out = (f'<polygon points="{pt(B, R_, UR, U)}" fill="#a6a6a6"/><polygon points="{pt(B, L, UL, U)}" fill="#767676"/>'
           f'<polygon points="{pt(U, UR, ULR, UL)}" fill="#d9d9d9"/>')
    if tape:
        a, b = (x + lx / 2, y + ly / 2 - h), (x + lx / 2 + rx, y + ly / 2 + ry - h)
        out += f'<line x1="{a[0]:.0f}" y1="{a[1]:.0f}" x2="{b[0]:.0f}" y2="{b[1]:.0f}" stroke="#f2f2f2" stroke-width="22"/>'
    return out


def _racks(flip=False):
    xs = [0, 150, 255, 325, 372, 402, 420]
    ty = lambda x: 470 * x / 420
    by = lambda x: 1350 - 590 * x / 420
    fx = (lambda x: 1080 - x) if flip else (lambda x: x)
    rnd, out = random.Random("racks" + str(flip)), ""
    for x0, x1 in zip(xs, xs[1:]):
        a, b = x0 + 4, x1 - 4
        shade = 70 - int(40 * x0 / 420)
        out += f'<polygon points="{fx(a)},{ty(a):.0f} {fx(b)},{ty(b):.0f} {fx(b)},{by(b):.0f} {fx(a)},{by(a):.0f}" fill="rgb({shade},{shade},{shade})"/>'
        for j in range(14):
            for k in (0.25, 0.45):
                xx = a + (b - a) * k
                yy = ty(xx) + (by(xx) - ty(xx)) * (j + .5) / 14
                r = 2 + 6 * (1 - x0 / 420)
                out += f'<circle cx="{fx(xx):.0f}" cy="{yy:.0f}" r="{r:.1f}" fill="{"#f0f0f0" if rnd.random() < .45 else "#8c8c8c"}"/>'
    return out


SCENES.update({
 "chip": ("칩", """<div class="tilt" style="transform:translate(-50%,-50%) perspective(1800px) rotateX(36deg) rotateZ(-22deg)">
   <svg width="1080" height="1080" viewBox="0 0 1080 1080"><defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9a9a9a"/><stop offset="1" stop-color="#4a4a4a"/></linearGradient>
   <linearGradient id="d" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2e2e2"/><stop offset="1" stop-color="#9a9a9a"/></linearGradient></defs>
   <rect width="1080" height="1080" rx="40" fill="#262626"/>""" +
   "".join(f'<polyline points="{q}" fill="none" stroke="#6a6a6a" stroke-width="7"/>' for q in
           [f"{330 + i * 44 + 9},280 {330 + i * 44 + 9},220 {330 + i * 44 + 9 + (i - 4.5) * 50:.0f},40" for i in range(10)] +
           [f"{330 + i * 44 + 9},800 {330 + i * 44 + 9},860 {330 + i * 44 + 9 + (i - 4.5) * 50:.0f},1040" for i in range(10)] +
           [f"280,{330 + i * 44 + 9} 220,{330 + i * 44 + 9} 40,{330 + i * 44 + 9 + (i - 4.5) * 50:.0f}" for i in range(10)] +
           [f"800,{330 + i * 44 + 9} 860,{330 + i * 44 + 9} 1040,{330 + i * 44 + 9 + (i - 4.5) * 50:.0f}" for i in range(10)]) +
   "".join(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="4" fill="#cfcfcf"/>' for i in range(10) for x, y, w, h in
           [(330 + i * 44, 280, 18, 50), (330 + i * 44, 750, 18, 50), (280, 330 + i * 44, 50, 18), (750, 330 + i * 44, 50, 18)]) +
   """<rect x="320" y="320" width="440" height="440" rx="28" fill="url(#g)"/><rect x="400" y="400" width="280" height="280" rx="14" fill="url(#d)"/>
   <circle cx="362" cy="362" r="14" fill="#333"/></svg></div>"""),
 "server": ("서버실", """<svg width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;inset:0">
   <defs><linearGradient id="f" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="#5a5a5a"/><stop offset="1" stop-color="#151515"/></linearGradient></defs>
   <polygon points="0,0 1080,0 660,470 420,470" fill="#161616"/><polygon points="505,0 575,0 546,470 534,470" fill="#cfcfcf"/>
   <polygon points="0,1350 1080,1350 660,760 420,760" fill="url(#f)"/><rect x="420" y="470" width="240" height="290" fill="#bdbdbd"/>""" +
   _racks() + _racks(True) + """</svg>"""),
 "building": ("정부 건물", """<svg width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;inset:0">
   <defs><linearGradient id="c" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7a7a7a"/><stop offset=".45" stop-color="#ededed"/><stop offset="1" stop-color="#8a8a8a"/></linearGradient>
   <radialGradient id="dm" cx=".4" cy=".35" r=".8"><stop offset="0" stop-color="#e6e6e6"/><stop offset="1" stop-color="#6a6a6a"/></radialGradient></defs>
   <rect x="532" y="180" width="16" height="70" fill="#bdbdbd"/>
   <path d="M330 420 A210 180 0 0 1 750 420 Z" fill="url(#dm)"/><rect x="350" y="420" width="380" height="70" fill="#b5b5b5"/>
   <rect x="150" y="490" width="780" height="40" fill="#cdcdcd"/><rect x="170" y="530" width="740" height="50" fill="#dedede"/>""" +
   "".join(f'<rect x="{210 + i * 88}" y="580" width="48" height="330" fill="url(#c)"/>' for i in range(8)) +
   """<rect x="180" y="910" width="720" height="70" fill="#d4d4d4"/><rect x="150" y="980" width="780" height="40" fill="#bcbcbc"/>
   <rect x="110" y="1020" width="860" height="40" fill="#a6a6a6"/><rect x="70" y="1060" width="940" height="40" fill="#909090"/></svg>"""),
 "robot": ("로봇 팔", """<svg width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;inset:0">
   <rect x="0" y="1090" width="1080" height="70" fill="#4e4e4e"/>""" +
   "".join(f'<circle cx="{x}" cy="1160" r="22" fill="#6a6a6a"/>' for x in range(40, 1080, 110)) +
   _iso_box(700, 1090, 130, 110, 100, False) + _iso_box(980, 1090, 130, 110, 100, False) +
   """<ellipse cx="300" cy="1060" rx="170" ry="42" fill="#3a3a3a"/><rect x="215" y="920" width="170" height="140" rx="16" fill="#9a9a9a"/>
   <line x1="300" y1="900" x2="520" y2="540" stroke="#bdbdbd" stroke-width="112" stroke-linecap="round"/>
   <circle cx="300" cy="900" r="76" fill="#d0d0d0"/><circle cx="300" cy="900" r="26" fill="#6a6a6a"/>
   <line x1="520" y1="540" x2="800" y2="660" stroke="#cfcfcf" stroke-width="82" stroke-linecap="round"/>
   <circle cx="520" cy="540" r="66" fill="#e2e2e2"/><circle cx="520" cy="540" r="24" fill="#777"/>
   <line x1="800" y1="660" x2="830" y2="790" stroke="#dcdcdc" stroke-width="52" stroke-linecap="round"/><circle cx="800" cy="660" r="46" fill="#ececec"/>
   <rect x="790" y="800" width="26" height="110" rx="10" fill="#e6e6e6"/><rect x="846" y="800" width="26" height="110" rx="10" fill="#e6e6e6"/></svg>"""),
 "gavel": ("의사봉", """<svg width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;inset:0">
   <defs><linearGradient id="h" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#ededed"/><stop offset="1" stop-color="#8a8a8a"/></linearGradient></defs>
   <ellipse cx="540" cy="1100" rx="320" ry="84" fill="#5a5a5a"/><rect x="220" y="1010" width="640" height="90" fill="#7a7a7a"/>
   <ellipse cx="540" cy="1010" rx="320" ry="84" fill="#d2d2d2"/>
   <g transform="rotate(-32 540 560)"><rect x="518" y="600" width="44" height="560" rx="22" fill="#b5b5b5"/>
   <rect x="320" y="440" width="440" height="160" rx="34" fill="url(#h)"/><rect x="380" y="430" width="26" height="180" rx="8" fill="#777"/>
   <rect x="674" y="430" width="26" height="180" rx="8" fill="#777"/></g></svg>"""),
 "boxes": ("택배 상자", """<svg width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;inset:0">""" +
   _iso_box(470, 1180, 380, 320, 280) + _iso_box(500, 900, 300, 250, 220) + _iso_box(880, 1260, 210, 190, 180) + """</svg>"""),
 "video": ("영상 편집", """<div class="tilt"><div class="phone"><div class="screen" style="background:#1f1f1f;padding:80px 28px 28px">
   <div class="img" style="height:620px;border-radius:26px;position:relative;background:linear-gradient(160deg,#d8d8d8,#6a6a6a)">
     <div style="position:absolute;left:50%;top:50%;transform:translate(-40%,-50%);width:0;height:0;border-left:90px solid #fff;border-top:56px solid transparent;border-bottom:56px solid transparent"></div></div>
   <div style="display:flex;gap:8px;margin-top:46px;position:relative">""" +
   "".join(f'<div style="flex:{w};height:120px;border-radius:12px;background:linear-gradient(135deg,{a},{b})"></div>' for w, a, b in
           [(2, "#bdbdbd", "#6a6a6a"), (3, "#e0e0e0", "#8a8a8a"), (1.5, "#a0a0a0", "#555"), (2.5, "#d0d0d0", "#7a7a7a")]) +
   """<div style="position:absolute;left:42%;top:-24px;width:8px;height:168px;background:#fff;border-radius:4px"></div></div>
   <div style="display:flex;gap:6px;align-items:center;height:90px;margin-top:20px">""" +
   "".join(f'<div style="flex:1;height:{h}%;background:#8a8a8a;border-radius:4px"></div>' for h in (30, 60, 45, 80, 35, 70, 90, 50, 25, 65, 40, 85, 55, 30, 75, 45)) +
   """</div></div></div></div>"""),
 "gift": ("선물 상자", """<svg width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;inset:0">
   <defs><linearGradient id="b" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#b0b0b0"/><stop offset="1" stop-color="#5a5a5a"/></linearGradient></defs>
   <g opacity=".5"><rect x="90" y="880" width="260" height="230" fill="url(#b)"/><rect x="74" y="830" width="292" height="70" fill="#a8a8a8"/><rect x="205" y="830" width="30" height="280" fill="#d8d8d8"/></g>
   <rect x="300" y="700" width="500" height="420" fill="url(#b)"/><rect x="270" y="590" width="560" height="130" fill="#cbcbcb"/>
   <rect x="518" y="590" width="64" height="530" fill="#ececec"/>
   <ellipse cx="465" cy="545" rx="105" ry="56" transform="rotate(-24 465 545)" fill="none" stroke="#efefef" stroke-width="34"/>
   <ellipse cx="635" cy="545" rx="105" ry="56" transform="rotate(24 635 545)" fill="none" stroke="#efefef" stroke-width="34"/>
   <rect x="510" y="548" width="80" height="60" rx="20" fill="#f4f4f4"/></svg>"""),
 "shield": ("보호", """<svg width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;inset:0">
   <defs><linearGradient id="s" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2e2e2"/><stop offset="1" stop-color="#6a6a6a"/></linearGradient></defs>
   <path d="M540 290 L840 400 C840 720 730 960 540 1080 C350 960 240 720 240 400 Z" fill="url(#s)"/>
   <path d="M540 360 L780 450 C780 720 690 920 540 1010 C390 920 300 720 300 450 Z" fill="#333"/>
   <path d="M480 680 L480 620 A60 60 0 0 1 600 620 L600 680" fill="none" stroke="#e8e8e8" stroke-width="30"/>
   <rect x="440" y="670" width="200" height="170" rx="24" fill="#e8e8e8"/><rect x="530" y="720" width="20" height="60" rx="10" fill="#555"/></svg>"""),
 "toggle": ("설정 스위치", """<div class="tilt"><div style="width:860px;height:960px;background:#ececec;border-radius:36px;padding:60px 64px;box-shadow:0 60px 120px rgba(0,0,0,.7)">
   <div class="bar" style="width:38%;height:34px;background:#8f8f8f;margin-bottom:46px"></div>""" +
   "".join(f'<div style="display:flex;align-items:center;justify-content:space-between;padding:30px 0;border-bottom:3px solid #d6d6d6">'
           f'<div style="flex:1"><div class="bar" style="width:{w}%;background:#9a9a9a"></div><div class="bar" style="width:{w - 20}%"></div></div>'
           f'<div style="width:150px;height:80px;border-radius:40px;background:{"#222" if on else "#bdbdbd"};position:relative">'
           f'<i style="position:absolute;top:8px;{"right" if on else "left"}:8px;width:64px;height:64px;border-radius:50%;background:#fff"></i></div></div>'
           for w, on in [(70, True), (56, True), (64, False), (50, True), (60, False)]) +
   """</div></div>"""),
 "storefront": ("가게 앞", """<svg width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;inset:0">
   <defs><linearGradient id="w" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e2e2e2"/><stop offset="1" stop-color="#8a8a8a"/></linearGradient></defs>
   <rect x="150" y="360" width="780" height="800" fill="#3a3a3a"/><rect x="200" y="400" width="680" height="120" rx="10" fill="#cfcfcf"/>""" +
   "".join(f'<rect x="{170 + i * 92.5:.0f}" y="560" width="93" height="90" fill="{"#e6e6e6" if i % 2 == 0 else "#8a8a8a"}"/>'
           f'<circle cx="{216 + i * 92.5:.0f}" cy="650" r="46.5" fill="{"#e6e6e6" if i % 2 == 0 else "#8a8a8a"}"/>' for i in range(8)) +
   """<rect x="220" y="740" width="390" height="380" fill="url(#w)"/>""" +
   "".join(f'<rect x="240" y="{y}" width="350" height="10" fill="#6a6a6a"/>' for y in (850, 960, 1070)) +
   """<rect x="660" y="740" width="210" height="420" fill="#b5b5b5"/><rect x="690" y="780" width="150" height="200" fill="#e0e0e0"/>
   <circle cx="690" cy="1000" r="10" fill="#555"/><rect x="0" y="1160" width="1080" height="190" fill="#222"/></svg>"""),
 "headset": ("상담 헤드셋", """<svg width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;inset:0">
   <defs><linearGradient id="e" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e2e2e2"/><stop offset="1" stop-color="#6a6a6a"/></linearGradient></defs>
   <path d="M290 760 C290 420 790 420 790 760" fill="none" stroke="#cfcfcf" stroke-width="54" stroke-linecap="round"/>
   <rect x="220" y="680" width="140" height="250" rx="60" fill="url(#e)"/><rect x="720" y="680" width="140" height="250" rx="60" fill="url(#e)"/>
   <path d="M300 920 C320 1040 420 1080 500 1060" fill="none" stroke="#a8a8a8" stroke-width="22" stroke-linecap="round"/>
   <rect x="490" y="1030" width="90" height="56" rx="28" fill="#e6e6e6"/></svg>"""),
 "cart": ("장바구니", """<svg width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;inset:0">
   <rect x="420" y="560" width="160" height="200" rx="10" fill="#9a9a9a"/><rect x="600" y="520" width="140" height="240" rx="10" fill="#cfcfcf"/>
   <rect x="740" y="600" width="110" height="160" rx="10" fill="#7a7a7a"/>
   <polyline points="150,440 290,440 400,900 850,900" fill="none" stroke="#d6d6d6" stroke-width="30" stroke-linejoin="round" stroke-linecap="round"/>
   <polygon points="330,560 930,560 870,820 380,820" fill="none" stroke="#d6d6d6" stroke-width="26" stroke-linejoin="round"/>""" +
   "".join(f'<line x1="{x}" y1="560" x2="{x - 30}" y2="820" stroke="#a8a8a8" stroke-width="10"/>' for x in (460, 590, 720, 850)) +
   """<line x1="355" y1="690" x2="900" y2="690" stroke="#a8a8a8" stroke-width="10"/>
   <circle cx="450" cy="990" r="50" fill="#e0e0e0"/><circle cx="800" cy="990" r="50" fill="#e0e0e0"/></svg>"""),
 "megaphone": ("확성기", """<svg width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;inset:0">
   <defs><linearGradient id="m" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="#7a7a7a"/><stop offset="1" stop-color="#d8d8d8"/></linearGradient></defs>
   <g transform="rotate(-14 540 680)"><rect x="200" y="590" width="90" height="180" rx="22" fill="#9a9a9a"/>
   <polygon points="280,600 680,420 680,940 280,760" fill="url(#m)"/><ellipse cx="680" cy="680" rx="64" ry="260" fill="#ededed"/>
   <rect x="380" y="760" width="64" height="200" rx="24" fill="#8a8a8a"/>""" +
   "".join(f'<path d="M{760 + r * .2:.0f} {680 - r} A{r} {r} 0 0 1 {760 + r * .2:.0f} {680 + r}" fill="none" stroke="#cfcfcf" stroke-width="20" stroke-linecap="round" opacity="{o}"/>'
           for r, o in [(150, .9), (240, .6), (330, .35)]) +
   """</g></svg>"""),
 "delivery": ("배달 스쿠터", """<svg width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;inset:0">
   <defs><linearGradient id="k" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e6e6e6"/><stop offset="1" stop-color="#7a7a7a"/></linearGradient></defs>
   <rect x="0" y="1100" width="1080" height="250" fill="#1e1e1e"/>
   <rect x="190" y="560" width="300" height="250" rx="18" fill="url(#k)"/><rect x="190" y="560" width="300" height="56" rx="18" fill="#f0f0f0"/>
   <path d="M260 840 L560 840 L640 960 L820 960 L760 640 L700 640 L740 900 L600 900 L540 820 Z" fill="#b5b5b5"/>
   <rect x="240" y="810" width="330" height="60" rx="26" fill="#5a5a5a"/>
   <line x1="760" y1="650" x2="700" y2="470" stroke="#cfcfcf" stroke-width="26" stroke-linecap="round"/>
   <line x1="640" y1="470" x2="780" y2="460" stroke="#e6e6e6" stroke-width="22" stroke-linecap="round"/>
   <circle cx="320" cy="1010" r="96" fill="#d6d6d6"/><circle cx="320" cy="1010" r="40" fill="#555"/>
   <circle cx="820" cy="1010" r="96" fill="#d6d6d6"/><circle cx="820" cy="1010" r="40" fill="#555"/>
   <ellipse cx="800" cy="560" rx="26" ry="18" fill="#f4f4f4"/></svg>"""),
 "bot": ("챗봇", """<svg width="1080" height="1350" viewBox="0 0 1080 1350" style="position:absolute;inset:0">
   <defs><linearGradient id="t" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e6e6e6"/><stop offset="1" stop-color="#8a8a8a"/></linearGradient></defs>
   <line x1="540" y1="470" x2="540" y2="380" stroke="#cfcfcf" stroke-width="16"/><circle cx="540" cy="360" r="28" fill="#ececec"/>
   <rect x="250" y="610" width="56" height="130" rx="22" fill="#9a9a9a"/><rect x="774" y="610" width="56" height="130" rx="22" fill="#9a9a9a"/>
   <rect x="290" y="470" width="500" height="400" rx="130" fill="url(#t)"/><rect x="350" y="550" width="380" height="240" rx="90" fill="#2a2a2a"/>
   <rect x="440" y="620" width="54" height="90" rx="27" fill="#f0f0f0"/><rect x="586" y="620" width="54" height="90" rx="27" fill="#f0f0f0"/>
   <rect x="380" y="900" width="320" height="280" rx="70" fill="#8a8a8a"/>
   <rect x="740" y="250" width="250" height="140" rx="56" fill="#dcdcdc"/><path d="M790 380 L770 440 L840 388 Z" fill="#dcdcdc"/>""" +
   "".join(f'<circle cx="{x}" cy="320" r="16" fill="#777"/>' for x in (810, 865, 920)) + """</svg>"""),
})

def main():
    from playwright.sync_api import sync_playwright
    import os
    OUT.mkdir(parents=True, exist_ok=True)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=os.environ.get("CHROMIUM_PATH") or None)
        pg = b.new_page(viewport={"width": 1080, "height": 1350})
        only = set(sys.argv[1:])                               # 이름을 주면 그 장면만 다시 만든다
        for name, (label, body) in SCENES.items():
            if only and name not in only:
                continue
            pg.set_content(f"{BASE}<div class='scene'>{body}</div>")
            pg.wait_for_timeout(250)
            raw = OUT / f"{name}.png"
            pg.locator(".scene").screenshot(path=str(raw))
            im = ImageOps.grayscale(Image.open(raw))          # 사진처럼: 살짝 흐림 + 그레인 + 비네트
            im = im.filter(ImageFilter.GaussianBlur(2.4))      # 장면 속 글자는 읽히지 않게(슬라이드 글과 겹치지 않도록)
            rnd = random.Random(name)
            noise = Image.frombytes("L", (540, 675), bytes(rnd.randint(0, 255) for _ in range(540 * 675))).resize(im.size)
            im = Image.blend(im, noise, 0.07)
            im.save(raw)
            print("scene", name, label)
        b.close()


if __name__ == "__main__":
    main()
