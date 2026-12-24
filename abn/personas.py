"""독자 페르소나: 소식 타게팅(선별 점수)과 초안 브리프에 쓴다. 정의는 personas.yaml."""
from functools import lru_cache
import yaml
from .config import ROOT


@lru_cache(maxsize=1)
def _raw() -> dict:
    p = ROOT / "personas.yaml"
    return yaml.safe_load(p.read_text(encoding="utf-8")) if p.exists() else {}


def load() -> list[dict]:
    return _raw().get("personas", [])


def segments() -> dict[str, dict]:
    return _raw().get("segments", {})


def in_segment(segment: str | None) -> list[dict]:
    """판(세그먼트)에 속한 페르소나 (없으면 전체). 소속은 personas[].segment."""
    if not segment:
        return load()
    return [p for p in load() if p.get("segment") == segment]


def by_id() -> dict[str, dict]:
    return {p["id"]: p for p in load()}


def match(text: str) -> list[str]:
    """본문에 관심 키워드가 걸리는 페르소나 ID."""
    t = text.lower()
    return [p["id"] for p in load() if any(k.lower() in t for k in p["keywords"])]


def audience_score(story: dict, series: str, domain: str | None = None, segment: str | None = None) -> float:
    """0~1: 이 소식이 닿는 독자 비중 (종류별 affinity 가중, 도메인 덱은 해당 업종 페르소나 가중 2배).
    segment 를 주면 그 세그먼트 페르소나만 센다 → 세그먼트판 타게팅."""
    ps = in_segment(segment)
    if not ps:
        return 0.0
    text = " ".join(f"{i['title']} {i.get('summary', '')}" for i in story.get("facts", []))
    hit = set(match(text))
    story["personas"] = sorted(hit)
    hit &= {p["id"] for p in ps}
    total = got = 0.0
    for p in ps:
        w = p["affinity"].get(series, 0.5) * (2 if domain and domain in p.get("domains", []) else 1)
        total += w
        got += w if p["id"] in hit else 0
    return round(got / total, 3) if total else 0.0


def targets_for(series: str, stories: list[dict], domain: str | None = None, k: int = 4,
                segment: str | None = None) -> list[dict]:
    """덱 대상 후보: 소식에 많이 걸리고 종류 관심도가 높은 페르소나 상위 k."""
    counts: dict[str, int] = {}
    for st in stories:
        for pid in st.get("personas", []):
            counts[pid] = counts.get(pid, 0) + 1
    def rank(p):
        dom = 1 if domain and domain in p.get("domains", []) else 0
        return (dom, counts.get(p["id"], 0) * p["affinity"].get(series, 0.5), p["affinity"].get(series, 0.5))
    return sorted(in_segment(segment), key=rank, reverse=True)[:k]


def brief(personas: list[dict]) -> str:
    """초안 프롬프트용: 누구이고, AI로 어떻게 버는지, 어디서 막혔고, 무엇을 저장하는지."""
    out = []
    for p in personas:
        out.append(f"- {p['id']} {p['name']} ({p['profile']}, AI {p['ai_level']})\n"
                   f"  버는 방식: {p.get('money', '-')}\n"
                   f"  막힌 것: {', '.join(p.get('pains', []))}\n"
                   f"  원하는 것: {', '.join(p['wants'])}\n"
                   f"  저장하게 만드는 정보: {', '.join(p.get('saves', []))}\n"
                   f"  싫어하는 것: {', '.join(p['avoid'])}")
    return "\n".join(out)
