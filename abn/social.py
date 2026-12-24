"""소셜·뉴스 확장 수집기. 모두 '공식 API/공개 피드'만 쓴다(스크래핑 금지 — 약관·차단 위험).
- reddit : OAuth(REDDIT_CLIENT_ID/SECRET) 있으면 JSON API(추천수 포함), 없으면 공개 RSS
- x      : X API v2 recent search (X_BEARER_TOKEN, 유료 플랜 필요)
- threads: Threads API keyword_search (THREADS_ACCESS_TOKEN)
- google_news: 키워드 검색 RSS — 다양한 매체를 모아 교차검증용 사실 출처로 사용
소셜(reddit/x/threads)은 role=signal: '무엇이 화제인가·현장 반응'을 알려줄 뿐, 사실 근거로는 쓰지 않는다."""
import os
import re
from datetime import datetime, timezone
from urllib.parse import quote_plus
import feedparser
import httpx
from .collect import clean, norm_url, _entry_time

UA = "ABN-i-bot/1.0 (cardnews research)"
URL_RE = re.compile(r"https?://[^\s)\]]+")


def _item(src, *, sid, url, title, summary, ts, engagement=0, link_url="", publisher=None):
    return {"source_id": sid, "url": url, "norm_url": norm_url(url), "title": clean(title)[:300],
            "summary": clean(summary)[:1500], "publisher": publisher or src["name"], "trust": src.get("trust", 2),
            "lang": src.get("lang", "en"), "published_at": ts.isoformat(), "kind": src["kind"],
            "role": src.get("role", "signal"), "engagement": int(engagement), "link_url": link_url}


def fetch_google_news(src: dict) -> list[dict]:
    """여러 매체 기사를 키워드로 모은다. publisher = 실제 매체명(교차검증의 '독립 출처' 단위)."""
    out = []
    for q in src["queries"]:
        url = f"https://news.google.com/rss/search?q={quote_plus(q)}+when:7d&hl={src.get('hl','en-US')}&gl={src.get('gl','US')}&ceid={src.get('ceid','US:en')}"
        for e in feedparser.parse(url, agent=UA).entries:
            ts = _entry_time(e)
            if not ts or not e.get("link"):
                continue
            pub = (e.get("source") or {}).get("title") or src["name"]
            out.append(_item({**src, "role": "fact"}, sid=e.get("id", e.link), url=e.link, title=e.get("title", ""),
                             summary=e.get("summary", ""), ts=ts, publisher=pub))
    return out


def fetch_reddit(src: dict) -> list[dict]:
    cid, sec = os.environ.get("REDDIT_CLIENT_ID"), os.environ.get("REDDIT_CLIENT_SECRET")
    out = []
    if cid and sec:
        tok = httpx.post("https://www.reddit.com/api/v1/access_token", auth=(cid, sec),
                         data={"grant_type": "client_credentials"}, headers={"User-Agent": UA}, timeout=20).json()["access_token"]
        h = {"Authorization": f"bearer {tok}", "User-Agent": UA}
        for sub in src["subreddits"]:
            r = httpx.get(f"https://oauth.reddit.com/r/{sub}/top", params={"t": "week", "limit": 25}, headers=h, timeout=20)
            for c in r.json()["data"]["children"]:
                d = c["data"]
                link = "" if d.get("is_self") else d.get("url", "")
                out.append(_item(src, sid=d["name"], url="https://www.reddit.com" + d["permalink"], title=d["title"],
                                 summary=d.get("selftext", ""), ts=datetime.fromtimestamp(d["created_utc"], tz=timezone.utc),
                                 engagement=d.get("score", 0) + d.get("num_comments", 0), link_url=link, publisher=f"Reddit r/{sub}"))
        return out
    for sub in src["subreddits"]:   # 공개 RSS (추천수 없음)
        for e in feedparser.parse(f"https://www.reddit.com/r/{sub}/top/.rss?t=week", agent=UA).entries:
            ts = _entry_time(e)
            if not ts:
                continue
            links = [u for u in URL_RE.findall(e.get("summary", "")) if "reddit.com" not in u and "redd.it" not in u]
            out.append(_item(src, sid=e.get("id", e.link), url=e.link, title=e.get("title", ""), summary=e.get("summary", ""),
                             ts=ts, link_url=links[0] if links else "", publisher=f"Reddit r/{sub}"))
    return out


def fetch_x(src: dict) -> list[dict]:
    tok = os.environ.get("X_BEARER_TOKEN")
    if not tok:
        return []   # 비활성 (토큰 없음)
    out = []
    for q in src["queries"]:
        r = httpx.get("https://api.x.com/2/tweets/search/recent", headers={"Authorization": f"Bearer {tok}"}, timeout=20,
                      params={"query": f"{q} -is:retweet lang:en", "max_results": 50, "sort_order": "relevancy",
                              "tweet.fields": "created_at,public_metrics,entities", "expansions": "author_id", "user.fields": "username"})
        data = r.json()
        users = {u["id"]: u["username"] for u in data.get("includes", {}).get("users", [])}
        for t in data.get("data", []):
            m = t.get("public_metrics", {})
            urls = [u.get("expanded_url", "") for u in t.get("entities", {}).get("urls", [])]
            name = users.get(t.get("author_id"), "i")
            out.append(_item(src, sid=t["id"], url=f"https://x.com/{name}/status/{t['id']}", title=t["text"][:140], summary=t["text"],
                             ts=datetime.fromisoformat(t["created_at"].replace("Z", "+00:00")),
                             engagement=m.get("like_count", 0) + m.get("retweet_count", 0) + m.get("reply_count", 0),
                             link_url=next((u for u in urls if "x.com" not in u and "twitter.com" not in u), ""), publisher=f"X @{name}"))
    return out


def fetch_threads(src: dict) -> list[dict]:
    tok = os.environ.get("THREADS_ACCESS_TOKEN")
    if not tok:
        return []
    out = []
    for q in src["queries"]:
        r = httpx.get("https://graph.threads.net/v1.0/keyword_search", timeout=20, params={
            "q": q, "search_type": "TOP", "fields": "id,text,permalink,timestamp,username,like_count", "access_token": tok})
        for t in r.json().get("data", []):
            text = t.get("text", "")
            links = URL_RE.findall(text)
            out.append(_item(src, sid=t["id"], url=t.get("permalink", ""), title=text[:140], summary=text,
                             ts=datetime.fromisoformat(t["timestamp"].replace("Z", "+00:00").replace("+0000", "+00:00")),
                             engagement=t.get("like_count", 0), link_url=links[0] if links else "", publisher=f"Threads @{t.get('username','')}"))
    return out


FETCHERS = {"google_news": fetch_google_news, "reddit": fetch_reddit, "x": fetch_x, "threads": fetch_threads}
