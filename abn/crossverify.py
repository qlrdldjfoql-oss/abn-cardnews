"""교차검증: 같은 소식을 다룬 글을 '스토리'로 묶고 신뢰도를 매긴다.

신뢰도 등급
- verified     : 서로 다른 사실 출처(매체) 2곳 이상이 같은 내용을 보도
- primary_only : 공식 1차 출처(trust 5) 1곳뿐 → 발행 가능하나 검수 필요
- single       : 일반 매체 1곳뿐 → 기본 제외
- rumor        : 소셜에서만 화제 → 항상 제외 (사실 근거 없음)
화제성(buzz) = 소셜 언급 수·반응 → '고객이 궁금해하는 것' 신호로 점수에 반영."""
import difflib
import math
import re
from datetime import datetime, timedelta
from .collect import norm_url
from . import personas as P

STOP = set("the a an and or for with from that this into your you are was were will has have new how why what its our their about over more than just".split())
TOK = re.compile(r"[a-z0-9][a-z0-9\-\.]{2,}|[가-힣]{2,}")


def _tokens(t: str) -> set[str]:
    return {w.strip(".-") for w in TOK.findall(t.lower()) if w not in STOP}


def _related(a: dict, b: dict) -> bool:
    if a["norm_url"] == b["norm_url"]:
        return True
    for x, y in ((a, b), (b, a)):   # 소셜 글이 기사 링크를 공유
        if x.get("link_url") and norm_url(x["link_url"]) == y["norm_url"]:
            return True
    ta, tb = _tokens(a["title"]), _tokens(b["title"])
    shared = ta & tb
    if len(shared) >= 3 and len(shared) / max(len(ta | tb), 1) >= 0.3:
        return True
    return difflib.SequenceMatcher(None, a["title"].lower(), b["title"].lower()).ratio() >= 0.6


def cluster(items: list[dict]) -> list[list[dict]]:
    parent = list(range(len(items)))

    def find(i):
        while parent[i] != i:
            parent[i] = parent[parent[i]]
            i = parent[i]
        return i
    for i in range(len(items)):
        for j in range(i + 1, len(items)):
            if _related(items[i], items[j]):
                parent[find(i)] = find(j)
    groups: dict[int, list[dict]] = {}
    for i, it in enumerate(items):
        groups.setdefault(find(i), []).append(it)
    return list(groups.values())


def assess(group: list[dict], now: datetime | None = None) -> dict:
    facts = sorted([i for i in group if i.get("role", "fact") == "fact"], key=lambda i: (-i["trust"], i["published_at"]))
    signals = sorted([i for i in group if i.get("role") == "signal"], key=lambda i: -i.get("engagement", 0))
    pubs = sorted({i["publisher"].lower() for i in facts})
    primary = any(i["trust"] >= 5 for i in facts)
    if len(pubs) >= 2:
        conf = "verified"
    elif primary:
        conf = "primary_only"
    elif facts:
        conf = "single"
    else:
        conf = "rumor"
    eng = sum(i.get("engagement", 0) for i in signals)
    buzz = math.log10(1 + eng) + 0.5 * min(len(signals), 6)
    latest = max((i["published_at"] for i in facts), default=None)
    domains = sorted({d for i in group for d in (i.get("domains") or "").split(",") if d})
    return {"id": f"s{min(i['id'] for i in group)}", "facts": facts, "signals": signals[:3], "publishers": pubs,
            "confidence": conf, "buzz": round(buzz, 2), "latest": latest,
            "trust": max((i["trust"] for i in facts), default=0), "domains": domains, "all": group}


def _topic_hits(story: dict, keywords: list[str]) -> int:
    blob = " ".join(f"{i['title']} {i['summary']}" for i in story["facts"]).lower()
    return sum(k.lower() in blob for k in keywords)


def score_story(story: dict, scfg: dict, cfg: dict, now: datetime, domain: str | None = None) -> float:
    """종류별 가중치로 점수화. 각 요소는 0~1 로 정규화.
    news=최신성·화제성, business=투자·가격·매출 키워드, domain=해당 업종 관련도 를 중시."""
    w = scfg["weights"]
    age = (now - datetime.fromisoformat(story["latest"])).total_seconds() / 86400 if story["latest"] else 99
    kws = cfg["domain_keywords"].get(domain, []) if domain else scfg.get("topic_keywords", [])
    comp = {"recency": max(0.0, 1 - age / scfg["lookback_days"]), "trust": story["trust"] / 5,
            "topic": min(_topic_hits(story, kws), 4) / 4, "cross": min(len(story["publishers"]), 4) / 4,
            "buzz": min(story["buzz"] / 5, 1.0),
            "audience": P.audience_score(story, scfg.get("_key", ""), domain, scfg.get("_segment"))}
    story["components"] = {k: round(v, 2) for k, v in comp.items()}
    return round(sum(w.get(k, 0) * v for k, v in comp.items()), 3)


def pick_stories(con, cfg: dict, series: str, now: datetime, domain: str | None = None,
                 segment: str | None = None) -> list[dict]:
    scfg = {**cfg["series"][series], "_key": series, "_segment": segment}
    cc = scfg.get("cross_check", {})
    allowed = {"verified"} | ({"primary_only"} if cc.get("allow_primary_only", True) else set()) \
        | ({"single"} if cc.get("allow_single", False) else set())
    # 후보는 lookback(뉴스 3일) 안에 새 글이 있는 소식, 교차확인은 더 넓은 창(verify_days, 기본 7일)의 글까지 본다.
    # → 매일 발행해도 며칠 전 다른 매체의 같은 보도가 근거로 남는다.
    since = (now - timedelta(days=scfg["lookback_days"])).isoformat()
    wide = (now - timedelta(days=max(scfg.get("verify_days", 7), scfg["lookback_days"]))).isoformat()
    rows = [dict(r) for r in con.execute("SELECT * FROM items WHERE used_in IS NULL AND published_at >= ?", (wide,))]
    stories = [assess(g) for g in cluster(rows)]
    stories = [s for s in stories if s["confidence"] in allowed and (s["latest"] or "") >= since]
    if domain:
        stories = [s for s in stories if domain in s["domains"]]
    for s in stories:
        s["score"] = score_story(s, scfg, cfg, now, domain)
    if segment:                          # 강한 타게팅: 세그먼트 독자에게 닿지 않으면 제외
        stories = [s for s in stories if s["components"]["audience"] > 0]
    stories.sort(key=lambda s: -s["score"])
    return stories[: scfg["stories"]]


def flatten(stories: list[dict], per_story: int = 3) -> list[dict]:
    """렌더·검증용 사실 출처 목록(전역 번호). 소셜은 제외."""
    out = []
    for s in stories:
        for it in s["facts"][:per_story]:
            out.append({**it, "story": s["id"]})
    return out
