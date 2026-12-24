"""브랜드 컬러 — config.yaml brand.colors 한 곳에서 읽어 카드뉴스·리포트(PDF)가 같이 쓴다."""
from functools import lru_cache

# 이름·역할 (가이드 장과 DESIGN.md 표에 쓰는 순서)
SPEC = [
    ("black", "Black", "블랙", "기본 배경"),
    ("red", "Red", "레드", "포인트 · 장당 한 곳"),
    ("white", "White", "화이트", "글자·밝은 면"),
    ("deep_red", "Deep Red", "딥 레드", "사진 듀오톤 중간색 전용"),
    ("charcoal", "Charcoal", "차콜", "검정 위 카드·패널"),
    ("graphite", "Graphite", "그래파이트", "구분선·비활성"),
    ("gray", "Gray", "그레이", "보조 글자"),
    ("silver", "Silver", "실버", "밝은 면 위 블록"),
    ("mist", "Mist", "미스트", "밝은 배경"),
]


# 역할 토큰 — 면(tone)마다 같은 역할 이름에 팔레트 색 하나씩. 템플릿은 hex 대신 이 이름만 쓴다.
#   bg 면 · surface 면 위 카드/패널/원 · fg 제목·핵심 값 · sub2 본문 · sub 라벨·부제·출처
#   line 강한 선 · soft 가는 구분선·비활성 막대 · hot 초점 하나 · on-hot 초점 면 위 글자
TONES = {
    "dark":  dict(bg="black", surface="charcoal", fg="white", sub2="silver", sub="gray", line="white",
                  soft="graphite", hot="red", on_hot="white"),
    "light": dict(bg="mist", surface="white", fg="black", sub2="graphite", sub="gray", line="black",
                  soft="silver", hot="red", on_hot="white"),
    "paper": dict(bg="white", surface="mist", fg="black", sub2="graphite", sub="gray", line="black",
                  soft="silver", hot="red", on_hot="white"),        # 흰 면(리포트 밝은 장)
    "photo": dict(bg="black", surface="charcoal", fg="white", sub2="silver", sub="silver", line="white",
                  soft="graphite", hot="red", on_hot="white"),      # 사진 배경 위: 보조 글자도 한 단계 밝게
    "red":   dict(bg="red", surface="black", fg="white", sub2="white", sub="black", line="white",
                  soft="black", hot="black", on_hot="white"),       # 레드 면(결론 장·C16 표지): 강조는 검정
}


@lru_cache(maxsize=1)
def colors() -> dict:
    from .config import load
    return dict(load()["brand"]["colors"])


def css() -> str:
    """:root{--c-black:#000000; …} — 템플릿 맨 앞에 넣는다."""
    return ":root{" + ";".join(f"--c-{k.replace('_', '-')}:{v}" for k, v in colors().items()) + "}"


def tone_css(selectors: dict | None = None) -> str:
    """.tone-dark{--bg:var(--c-black);…} — 장(section)마다 tone-* 클래스 하나.
    selectors 로 면 이름 → 선택자를 바꿀 수 있다(리포트: {"dark": ".slide", "paper": ".light"}). 순서대로 뒤가 이긴다."""
    out = []
    for name in (selectors or TONES):
        decl = ";".join(f"--{k.replace('_', '-')}:var(--c-{v.replace('_', '-')})" for k, v in TONES[name].items())
        out.append(f"{(selectors or {}).get(name, '.tone-' + name)}{{{decl};--dot:var(--hot);--bg-solid:var(--bg)}}")
    return "\n".join(out)


def palette_hex() -> list[str]:
    return sorted({v.upper() for v in colors().values()})


def rgb(hex_: str) -> tuple[int, int, int]:
    h = hex_.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def tint(hex_: str, amount: float) -> str:
    """흰색을 amount 만큼 섞은 색 (듀오톤 밝은 끝 등)."""
    return "#" + "".join(f"{round(v + (255 - v) * amount):02X}" for v in rgb(hex_))


def is_dark(hex_: str) -> bool:
    r, g, b = rgb(hex_)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b < 140


def guide() -> list[dict]:
    """가이드 장용: [{key, name, ko, role, hex, rgb, dark}]"""
    c = colors()
    return [{"key": k, "name": n, "ko": ko, "role": role, "hex": c[k].upper(), "rgb": ", ".join(map(str, rgb(c[k]))),
             "dark": is_dark(c[k])} for k, n, ko, role in SPEC if k in c]
