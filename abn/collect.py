"""① 수집 ② 정규화 ③ 중복 제거 ④ 점수화"""
import re
import time
import difflib
import calendar
from datetime import datetime, timedelta, timezone
from urllib.parse import urlparse, urlunparse, parse_qsl, urlencode
import feedparser

TRACKING = re.compile(r"^(utm_|fbclid|gclid|mc_|ref$|source$)")


def norm_url(url: str) -> str:
    u = urlparse(url.strip())
    q = [(k, v) for k, v in parse_qsl(u.query) if not TRACKING.match(k)]
    path = u.path.rstrip("/") or "/"
    return urlunparse((u.scheme.lower(), u.netloc.lower().removeprefix("www."), path, "", urlencode(q), ""))


def clean(text: str) -> str:
    text = re.sub(r"<[^>]+>", " ", text or "")
    return re.sub(r"\s+", " ", text).strip()


def _entry_time(e) -> datetime | None:
    for k in ("published_parsed", "updated_parsed"):
        t = e.get(k)
        if t:
            return datetime.fromtimestamp(calendar.timegm(t), tz=timezone.utc)
    return None


def fetch_source(src: dict, parsed=None) -> list[dict]:
    """parsed 를 주면 네트워크 없이 처리(테스트용)."""
    feed = parsed or feedparser.parse(src["url"], agent="ABN-i-bot/1.0")
    out = []
    for e in feed.entries:
        link = e.get("link")
        ts = _entry_time(e)
        if not link or not ts:
            continue  # 날짜·링크 없는 항목은 검증 불가 → 제외
        out.append({
            "source_id": e.get("id") or link,
            "url": link, "norm_url": norm_url(link),
            "title": clean(e.get("title", "")),
            "summary": clean(e.get("summary", ""))[:1500],
            "publisher": src["name"], "trust": src.get("trust", 3), "lang": src.get("lang", "en"),
            "published_at": ts.isoformat(),
            "kind": "rss", "role": src.get("role", "fact"), "engagement": 0, "link_url": "",
        })
    return out


def fetch_any(src: dict) -> list[dict]:
    kind = src.get("kind", "rss")
    if kind == "rss":
        return fetch_source(src)
    from .social import FETCHERS
    return FETCHERS[kind](src)


def tag_domains(item: dict, cfg: dict) -> list[str]:
    blob = f"{item['title']} {item['summary']}".lower()
    return [d for d, kws in cfg["domain_keywords"].items() if any(k.lower() in blob for k in kws)]


def score(item: dict, cfg: dict, now: datetime) -> float:
    """신규성(최근성) + 출처 신뢰도 + 사업 적용성 키워드."""
    age_days = max((now - datetime.fromisoformat(item["published_at"])).total_seconds() / 86400, 0)
    recency = max(0.0, 1 - age_days / 14) * 3
    trust = item["trust"] * 1.0
    blob = f"{item['title']} {item['summary']}".lower()
    biz = min(sum(k.lower() in blob for k in cfg["business_keywords"]), 4) * 0.75
    return round(recency + trust + biz, 2)


def is_dup(item: dict, existing_titles: list[str], thresh: float = 0.82) -> bool:
    t = item["title"].lower()
    return any(difflib.SequenceMatcher(None, t, x.lower()).ratio() >= thresh for x in existing_titles)


def collect(con, cfg: dict, now: datetime | None = None, fetcher=None) -> dict:
    fetcher = fetcher or fetch_any
    now = now or datetime.now(timezone.utc)
    stats = {"fetched": 0, "new": 0, "dup": 0, "failed_sources": []}
    for src in cfg["sources"]:
        items = None
        for attempt in range(cfg["review"]["retries"]):
            try:
                items = fetcher(src)
                break
            except Exception:
                time.sleep(2 ** attempt)
        if items is None:
            stats["failed_sources"].append(src["name"])
            continue
        for it in items:
            stats["fetched"] += 1
            it.setdefault("kind", "rss"); it.setdefault("role", "fact"); it.setdefault("engagement", 0); it.setdefault("link_url", "")
            # 제목 유사 중복은 '같은 출처 유형' 안에서만 제거 — 다른 매체의 같은 소식은 교차검증 재료라 남긴다
            same = [r["title"] for r in con.execute("SELECT title FROM items WHERE publisher=?", (it["publisher"],))]
            if con.execute("SELECT 1 FROM items WHERE norm_url=?", (it["norm_url"],)).fetchone() or is_dup(it, same):
                stats["dup"] += 1
                continue
            it["domains"] = ",".join(tag_domains(it, cfg))
            it["score"] = score(it, cfg, now)
            it["collected_at"] = now.isoformat()
            con.execute(
                "INSERT INTO items(source_id,url,norm_url,title,summary,publisher,trust,lang,published_at,collected_at,domains,score,kind,role,engagement,link_url)"
                " VALUES(:source_id,:url,:norm_url,:title,:summary,:publisher,:trust,:lang,:published_at,:collected_at,:domains,:score,:kind,:role,:engagement,:link_url)", it)
            stats["new"] += 1
    con.commit()
    return stats


