"""전체 흐름: 수집 → 교차검증·선별 → 초안 → 렌더 → 검증 → (승인 대기|승인) → 발행.

일정: schedule.daily(뉴스)는 매일 1덱 — 판(S1→S2→S3)이 하루씩 돌아간다.
      schedule.rotation(비즈니스→도메인)은 anchor 부터 every_days(2일)마다 번갈아 1덱.
멱등 키 = {series}[-{판}]-{발행일 YYYYMMDD}."""
import json
import re
import os
import shutil
import time
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from zoneinfo import ZoneInfo
from . import collect as C, crossverify as X, draft as D, render as R, verify as V
from .config import ROOT, load as load_cfg
from . import personas as P_

OUT = ROOT / "output"
SITE = ROOT / "site"
KNOW = ROOT / "knowledge"


def alert(msg: str) -> None:
    """관리자 알림: 로그 파일 + (설정 시) Slack 웹훅."""
    (ROOT / "data").mkdir(exist_ok=True)
    with open(ROOT / "data" / "alerts.log", "a", encoding="utf-8") as f:
        f.write(f"{datetime.now().isoformat()} {msg}\n")
    import sys
    print("ALERT:", msg, file=sys.stderr)
    url = os.environ.get("SLACK_WEBHOOK_URL")
    if url:
        import httpx
        try:
            httpx.post(url, json={"text": f"[ABN-i] {msg}"}, timeout=10)
        except Exception:
            pass


# ── 일정 ──────────────────────────────────────────────────────────────
def local_date(cfg: dict, now: datetime) -> date:
    return now.astimezone(ZoneInfo(cfg["timezone"])).date()


def _anchor(cfg: dict) -> date:
    a = cfg["schedule"]["anchor"]
    return a if isinstance(a, date) else date.fromisoformat(str(a))


def editions_for(cfg: dict, series: str, d: date) -> list[str | None]:
    """d 에 낼 판. rotate_editions 면 하루에 판 하나씩 순환(S1→S2→S3), 아니면 모든 판."""
    scfg = cfg["series"][series]
    eds = scfg.get("editions")
    if not eds:
        return [None]
    if scfg.get("rotate_editions"):
        return [eds[max(0, (d - _anchor(cfg)).days) % len(eds)]]
    return list(eds)


def slots_for(cfg: dict, d: date) -> list[dict]:
    """d 에 발행할 덱 목록 [{series, segment, issue_no, date}] — 매일(뉴스) + 2일마다(비즈니스·도메인 번갈아)."""
    sch = cfg["schedule"]
    delta = (d - _anchor(cfg)).days
    if delta < 0:
        return []
    out = [{"series": s, "segment": seg, "issue_no": issue_no_for(cfg, s, d), "date": d}
           for s in sch.get("daily", []) for seg in editions_for(cfg, s, d)]
    rot = sch.get("rotation") or []
    if rot and delta % sch["every_days"] == 0:
        n = delta // sch["every_days"]
        out.append({"series": rot[n % len(rot)], "segment": None, "issue_no": n // len(rot) + 1, "date": d})
    return out


def issue_no_for(cfg: dict, series: str, d: date) -> int:
    """d 이전(포함) 해당 종류의 발행 회차 수 = 호수. 수동 실행에도 일관된 번호."""
    sch = cfg["schedule"]
    delta = (d - _anchor(cfg)).days
    if delta < 0:
        return 1
    if series in sch.get("daily", []):
        return delta + 1
    rot = sch.get("rotation") or [series]
    k = rot.index(series) if series in rot else 0
    n_slots = delta // sch["every_days"] + 1
    return max(1, (n_slots - k + len(rot) - 1) // len(rot))


def upcoming(cfg: dict, start: date, n: int = 9) -> list[dict]:
    """start 부터 n 일 동안의 발행 목록."""
    out = []
    for i in range(n):
        out += slots_for(cfg, start + timedelta(days=i))
    return out


def today_series(cfg: dict, now: datetime) -> list[str]:
    """오늘 발행할 종류들 (뉴스는 매일, 비즈니스·도메인은 2일마다 번갈아)."""
    return list(dict.fromkeys(s["series"] for s in slots_for(cfg, local_date(cfg, now))))


def style_for(cfg: dict, series: str, d: date) -> str:
    """시안 순환: style_cycle(예: 3덱마다 1번 레드 듀오톤). 뉴스는 판이 3일 주기라 같은 판만 걸리지 않게
    블록(every 일)마다 한 칸씩 밀어서 판이 돌아가며 받는다."""
    base = cfg.get("style", "base")
    sc = cfg.get("style_cycle")
    if not sc:
        return base
    every = sc.get("every", 3)
    n = issue_no_for(cfg, series, d) - 1
    return sc["style"] if (n + n // every + sc.get("offset", 0)) % every == 0 else base


def caption_with_sources(caption: str, items: list[dict]) -> str:
    """출처 줄을 해시태그 위에: 소식별로 매체 두 곳까지, 괄호 속 내부 표기(보도자료·정리·X)는 뺀다.
    인스타 캡션 링크는 눌리지 않으니 URL 은 sources.txt 에만 둔다."""
    groups: dict = {}
    for it in items:
        pub = re.sub(r"\s*\([^)]*\)", "", str(it.get("publisher", ""))).strip()
        if pub and pub not in groups.setdefault(it.get("story", ""), []) and len(groups[it.get("story", "")]) < 2:
            groups[it.get("story", "")].append(pub)
    line = "출처: " + " | ".join("·".join(v) for v in groups.values() if v)
    lines = caption.rstrip().split("\n")
    if lines and lines[-1].lstrip().startswith("#"):
        return "\n".join(lines[:-1]).rstrip() + "\n\n" + line + "\n\n" + lines[-1]
    return caption.rstrip() + "\n\n" + line


def alt_lines(deck: dict) -> list[str]:
    """장마다 화면에 보이는 글 전부(목록·표·숫자·결론 포함)를 한 줄로 — 스크린리더용 대체 텍스트."""
    clean = lambda t: str(t).replace("**", "").replace("\n", " ").replace("\u2029", " ").strip()
    cover = deck.get("cover_stat", {}).get("value") if isinstance(deck.get("cover_stat"), dict) else None
    out = [f"1. 표지 — {clean(deck['title'])}" + (f" · {cover}" if cover else "") + (f" / {clean(deck['subtitle'])}" if deck.get("subtitle") else "")]
    if deck.get("cover_rows"):
        out[0] += " — " + ", ".join(f"{clean(r.get('label', ''))} {clean(r.get('value', ''))}" for r in deck["cover_rows"])
    for k, sl in enumerate(deck["slides"], 2):
        parts = [clean(sl[x]) for x in ("title", "body") if sl.get(x)]
        for st in sl.get("stats") or []:
            parts.append(" ".join(clean(st.get(x, "")) for x in ("value", "label") if st.get(x)))
        for it in sl.get("items") or []:
            parts.append(f"{clean(it.get('head', ''))}: {clean(it.get('text', ''))}" if isinstance(it, dict) else clean(it))
        for x in ("left", "right"):
            if isinstance(sl.get(x), dict):
                side = sl[x]
                parts.append(f"{clean(side.get('label', ''))}: " + ", ".join(clean(v) for v in side.get("parts") or
                                                                        str(side.get("desc", "")).split("|")))
        for x in ("steps", "nodes", "bullets"):
            for v in sl.get(x) or []:
                parts.append(clean(str(v).replace("|", ": ")))
        if sl.get("quote"):
            parts.append(clean(sl["quote"]))
        if sl.get("gain"):
            parts.append("요점: " + clean(sl["gain"]))
        out.append(f"{k}. " + " — ".join(p for p in parts if p))
    return out


def same_positions(d: date, did: str, slides: list[dict]) -> list[int]:
    """전날 덱과 같은 자리에 같은 레이아웃이 온 장 번호 — 날마다 같은 모양으로 넘어가지 않게."""
    for m in OUT.glob(f"{did.split('-')[0]}-*{(d - timedelta(days=1)):%Y%m%d}/meta.json"):   # 같은 시리즈의 전날 덱
        if m.parent.name == did:
            continue
        try:
            prev = [x.get("layout") for x in json.loads(m.read_text(encoding="utf-8"))["deck"]["slides"]]
        except (KeyError, json.JSONDecodeError):
            continue
        return [k for k, (a, b) in enumerate(zip(prev, [x.get("layout") for x in slides]), 2) if a == b and a != "H08"]
    return []


def recent_photos(d: date, did: str, days: int = 3) -> set:
    """d 이전 days일 안에 만든 덱들이 쓴 배경 사진(meta.json) — 날마다 같은 사진이 이어지지 않게."""
    used = set()
    for m in OUT.glob("*-20??????/meta.json"):
        if m.parent.name == did:
            continue
        try:
            md = datetime.strptime(m.parent.name[-8:], "%Y%m%d").date()
            if 0 <= (d - md).days <= days:
                used |= set((json.loads(m.read_text(encoding="utf-8"))["deck"].get("photos") or {}).values())
        except (ValueError, KeyError, json.JSONDecodeError):
            continue
    return {p for p in used if isinstance(p, str)}


def deck_id_for(series: str, d: date, segment: str | None = None) -> str:
    return f"{series}-{segment.lower()}-{d:%Y%m%d}" if segment else f"{series}-{d:%Y%m%d}"


def domain_order(cfg: dict, issue_no: int) -> list[str]:
    """이번 회차 업종부터 시작하는 순환 목록(소식 부족 시 다음 업종으로)."""
    doms = cfg["series"]["domain"]["domains"]
    i = (issue_no - 1) % len(doms)
    return doms[i:] + doms[:i]


def knowledge_note(domain: str | None) -> str:
    """운영자가 관리하는 업종 노트(knowledge/<업종>.md). 검증된 일반 지식·수치의 근거로 쓴다."""
    if not domain:
        return ""
    p = KNOW / f"{domain}.md"
    return p.read_text(encoding="utf-8") if p.exists() else ""


# ── 실행 ──────────────────────────────────────────────────────────────
def run(con, cfg: dict, series: str, now: datetime | None = None, domain: str | None = None,
        force: bool = False, offline: bool = False, skip_collect: bool = False, fetcher=None,
        segment: str | None = None) -> dict:
    """editions(세그먼트판)가 있는 종류는 그날의 판(rotate_editions 면 하나)마다 덱을 만든다. segment 로 판을 지정할 수 있다."""
    now = now or datetime.now(timezone.utc)
    editions = [segment] if segment else editions_for(cfg, series, local_date(cfg, now))
    if editions == [None]:
        return _run_one(con, cfg, series, now, domain, force, offline, skip_collect, fetcher)
    if not skip_collect:
        stats = C.collect(con, cfg, now, fetcher)
        if stats["failed_sources"]:
            alert(f"수집 실패 출처: {stats['failed_sources']}")
    results, used = [], []
    for seg in editions:
        r = _run_one(con, cfg, series, now, None, force, offline, True, fetcher, segment=seg, mark=False)
        results.append(r)
        used += [(r["deck_id"], st) for st in r.pop("_stories", [])]
    for did, st in used:                 # 같은 날 여러 판이면 판끼리 소식을 공유할 수 있게 마지막에 사용 처리
        for it in st.get("all", []):
            con.execute("UPDATE items SET used_in=?, story_id=? WHERE id=?", (did, st["id"], it["id"]))
    con.commit()
    return {"series": series, "editions": results}


def _run_one(con, cfg: dict, series: str, now: datetime, domain: str | None = None, force: bool = False,
             offline: bool = False, skip_collect: bool = False, fetcher=None, segment: str | None = None,
             mark: bool = True) -> dict:
    d = local_date(cfg, now)
    scfg = cfg["series"][series]
    did = deck_id_for(series, d, segment)
    existing = con.execute("SELECT status FROM decks WHERE deck_id=?", (did,)).fetchone()
    if existing and not force:
        return {"deck_id": did, "result": "skipped", "reason": f"이미 존재({existing['status']}) — 멱등 처리"}

    if not skip_collect:
        stats = C.collect(con, cfg, now, fetcher)
        if stats["failed_sources"]:
            alert(f"수집 실패 출처: {stats['failed_sources']}")

    issue_no = issue_no_for(cfg, series, d)
    if series == "domain":
        stories = []
        for dom in ([domain] if domain else domain_order(cfg, issue_no)):
            stories = X.pick_stories(con, cfg, series, now, dom)
            if len(stories) >= scfg["min_stories"]:
                domain = dom
                break
    else:
        domain = None
        stories = X.pick_stories(con, cfg, series, now, segment=segment)
    items = X.flatten(stories)
    if len(stories) < scfg["min_stories"]:
        msg = f"{did}: 교차검증 통과 소식 {len(stories)}건 < 최소 {scfg['min_stories']} → 발행 0건"
        con.execute("INSERT INTO runs(started_at,series,ok,message) VALUES(?,?,0,?)", (now.isoformat(), series, msg))
        con.commit()
        alert(msg)
        return {"deck_id": did, "result": "no_candidates"}

    note = knowledge_note(domain)
    deck, last = None, None
    for attempt in range(cfg["review"]["retries"]):
        try:
            deck = D.draft(cfg, series, stories, items, domain, force_offline=offline, note=note, segment=segment)
            break
        except Exception as e:  # 네트워크·스키마 오류
            last = e
            time.sleep(2 ** attempt)
    if deck is None:
        alert(f"{did}: 초안 생성 {cfg['review']['retries']}회 실패 — {last}")
        return {"deck_id": did, "result": "draft_failed"}

    # 스스로 수정: 고칠 수 있는 문제가 남아 있으면 LLM 에 돌려보내 다시 쓰게 한다 (최대 revise_rounds 회)
    rounds = cfg["review"].get("revise_rounds", 2)
    for r in range(rounds + 1):
        res = finalize(con, cfg, series, d, deck, items, stories, domain, note, now, segment, notify=False)
        fix = V.fixable(res["issues"])
        if not fix or r == rounds:
            break
        try:
            new = D.revise(cfg, deck, fix, series, stories, items, domain, note, segment)
        except Exception as e:
            alert(f"{did}: 스스로 수정 실패 — {e}")
            new = None
        if not new:
            break
        deck = new
    res["revisions"] = r
    if res["result"] == "needs_review":
        alert(f"{did}: 검수 필요 ({len(res['issues'])}건, 스스로 수정 {r}회 후) → python -m abn list")
    if mark:                            # 스토리에 속한 모든 글(소셜 포함) 재사용 방지
        for st in stories:
            for it in st.get("all", []):
                con.execute("UPDATE items SET used_in=?, story_id=? WHERE id=?", (did, st["id"], it["id"]))
        con.commit()
    else:
        res["_stories"] = stories
    return res


def finalize(con, cfg: dict, series: str, d: date, deck: dict, items: list[dict], stories: list[dict],
             domain: str | None = None, note: str = "", now: datetime | None = None, segment: str | None = None,
             notify: bool = True) -> dict:
    """렌더 → 검증 → 저장. 자동 초안과 외부(리서치) 초안이 공유한다."""
    now = now or datetime.now(timezone.utc)
    scfg = cfg["series"][series]
    did = deck_id_for(series, d, segment)
    issue_no = issue_no_for(cfg, series, d)
    issue = f"No.{issue_no:02d} · {d:%Y.%m.%d}"
    covers = scfg.get("covers") or ["C01"]
    seg_name = P_.segments().get(segment, {}).get("name") if segment else None
    label = scfg["label"] + (f" · {domain}" if domain else "") + (f" · {seg_name}" if seg_name else "")
    max_body = cfg.get("max_pages", 6) - (1 if cfg.get("closing", "none") == "none" else 2)  # 표지(·마지막 장) 제외
    cut = len(deck["slides"]) - max_body
    if cut > 0:                                      # 상한은 강제: 넘치는 장은 잘라내고 검수 표시
        deck = {**deck, "slides": deck["slides"][:max_body]}
    out_dir = OUT / did
    if out_dir.exists():
        shutil.rmtree(out_dir)
    style = deck.get("style") or style_for(cfg, series, d)
    cover_v = deck.get("cover") or covers[(issue_no - 1) % len(covers)]
    if style in R.PHOTO_DIMS and not deck.get("photos_fixed"):    # 사진 시안: 라이브러리에서 고르고, 덱에 지정한 장은 그 사진으로
        auto = R.auto_photos({k: v for k, v in deck.items() if k != "photos"}, limit=cfg.get("photos_per_deck", 3),
                             soft=style in R.SOFT_STYLES, recent=recent_photos(d, did, cfg.get("photo_gap_days", 3)),
                             kinds=cfg.get("photo_kinds"), exclude=set((deck.get("photos") or {}).values()),
                             cover=cover_v not in R.SOLID_COVERS and "1" not in (deck.get("photos") or {}))
        deck = {**deck, "photos": {**auto, **(deck.get("photos") or {})}}
    html_text = R.render_html(deck, items, label, cfg.get("theme", "dark"), issue, cfg,
                              cover=cover_v,
                              issue_no=issue_no, keyword=scfg.get("keyword", "abn-i"), style=style)
    sizes: dict[int, float] = {}
    orphans: dict[int, list] = {}
    colors: dict[int, list] = {}
    files, overflow = R.render_png(html_text, out_dir, sizes, orphans, colors)
    ver = V.verify(deck, items, cfg, overflow, stories, extra_source_text=note, font_sizes=sizes, orphans=orphans,
                   segment=segment, off_colors=colors)
    same = same_positions(d, did, deck.get("slides", []))
    if len(same) >= 2:
        ver["issues"].append(f"전날 덱과 같은 자리에 같은 레이아웃(슬라이드 {same}) — 순서 바꾸기")
        ver["status"] = "needs_review"
    if not deck.get("_offline"):
        si = D.schema_issues(deck, cfg)
        if si:
            ver["issues"] += si
            ver["status"] = "needs_review"
    if cut > 0:
        ver["issues"].append(f"본문 {cut}장 초과 → 잘라냄 (최대 {cfg.get('max_pages', 6)}장)")
        ver["status"] = "needs_review"
    R.preview(files, out_dir / "preview.png")
    (out_dir / "alt.txt").write_text("\n".join(alt_lines(deck)), encoding="utf-8")   # 인스타그램 대체 텍스트

    tags = " ".join(scfg.get("hashtags", []))
    caption = deck["caption"] if "#" in deck["caption"] else f"{deck['caption']}\n\n{tags}"
    (out_dir / "caption.txt").write_text(caption_with_sources(R.smart_quotes(caption), items), encoding="utf-8")
    (out_dir / "sources.txt").write_text("\n".join(f"{i.get('publisher', '')} · {i.get('published_at', '')} · {i['url']}"
                                                   for i in {i["url"]: i for i in items}.values()), encoding="utf-8")
    (out_dir / "meta.json").write_text(json.dumps(
        {"deck_id": did, "series": series, "segment": segment, "label": label, "issue": issue, "domain": domain, "style": style, "deck": deck,
         "target_personas": [{"id": x, "name": P_.by_id().get(x, {}).get("name", "?")} for x in deck.get("target_personas", [])],
         "items": items, "verification": ver,
         "stories": [{"id": st["id"], "title": st.get("title") or (st["facts"][0]["title"] if st.get("facts") else ""),
                      "confidence": st["confidence"], "publishers": st["publishers"], "buzz": st.get("buzz", 0),
                      "components": st.get("components", {}), "personas": st.get("personas", []),
                      "signals": [{"publisher": g["publisher"], "url": g["url"], "engagement": g.get("engagement", 0)}
                                  for g in st.get("signals", [])]} for st in stories],
         "slides": [f.name for f in files]}, ensure_ascii=False, indent=2), encoding="utf-8")

    stamp = now.isoformat()
    con.execute("INSERT OR REPLACE INTO decks VALUES(?,?,?,?,?,?,?,?)",
                (did, series, deck["title"], ver["status"], str(out_dir), stamp, stamp, "; ".join(ver["issues"])))
    con.execute("INSERT INTO runs(started_at,series,ok,message) VALUES(?,?,1,?)", (stamp, series, f"{did} → {ver['status']}"))
    con.commit()
    if notify and ver["status"] == "needs_review":
        alert(f"{did}: 검수 필요 ({len(ver['issues'])}건) → python -m abn list")
    return {"deck_id": did, "result": ver["status"], "issues": ver["issues"], "path": str(out_dir)}


def build_external(con, cfg: dict, path: Path) -> dict:
    """외부에서 리서치·작성한 덱(JSON) 빌드. 형식은 issues/README.md 참고."""
    spec = json.loads(Path(path).read_text(encoding="utf-8"))
    d = date.fromisoformat(spec["date"])
    by_story: dict[str, list] = {}
    for s in spec["sources"]:
        s.setdefault("summary", "")
        s.setdefault("trust", 3)
        by_story.setdefault(s["story"], []).append(s)
    stories = []
    for st in spec["stories"]:
        pubs = sorted({x["publisher"].lower() for x in by_story.get(st["id"], [])})
        st.setdefault("publishers", pubs)
        st.setdefault("confidence", "verified" if len(pubs) >= 2 else ("primary_only" if any(
            x["trust"] >= 5 for x in by_story.get(st["id"], [])) else "single"))
        st["facts"] = by_story.get(st["id"], [])
        P_.audience_score(st, spec["series"], spec.get("domain"), spec.get("segment"))   # st["personas"] 채움
        stories.append(st)
    return finalize(con, cfg, spec["series"], d, spec["deck"], spec["sources"], stories,
                    spec.get("domain"), knowledge_note(spec.get("domain")), segment=spec.get("segment"))


# ── 상태·발행 ─────────────────────────────────────────────────────────
def set_status(con, deck_id: str, status: str, note: str = "") -> None:
    row = con.execute("SELECT * FROM decks WHERE deck_id=?", (deck_id,)).fetchone()
    if not row:
        raise SystemExit(f"덱 없음: {deck_id}")
    if status == "published" and row["status"] not in ("approved", "published"):
        raise SystemExit(f"승인되지 않은 덱은 발행할 수 없음 (현재 {row['status']})")
    con.execute("UPDATE decks SET status=?, updated_at=?, notes=COALESCE(NULLIF(?,''),notes) WHERE deck_id=?",
                (status, datetime.now().isoformat(), note, deck_id))
    con.commit()


def publish(con, deck_id: str) -> Path:
    """승인된 덱을 site/ 로 복사하고 공개 아카이브(index.html)를 갱신. 롤백 = unpublish."""
    set_status(con, deck_id, "published")
    src = OUT / deck_id
    dst = SITE / "cards" / deck_id
    if dst.exists():
        shutil.rmtree(dst)
    dst.mkdir(parents=True)
    for f in src.glob("*.png"):
        shutil.copy(f, dst / f.name)
    shutil.copy(src / "caption.txt", dst / "caption.txt")
    build_site(con)
    return dst


def unpublish(con, deck_id: str) -> None:
    set_status(con, deck_id, "approved", "게시 취소")
    shutil.rmtree(SITE / "cards" / deck_id, ignore_errors=True)
    build_site(con)


def build_site(con) -> Path:
    """공개 아카이브: 모바일 우선 리스트형."""
    from jinja2 import Environment, FileSystemLoader
    rows = [dict(r) for r in con.execute("SELECT * FROM decks WHERE status='published' ORDER BY substr(deck_id, -8) DESC")]
    for r in rows:
        meta = json.loads((OUT / r["deck_id"] / "meta.json").read_text(encoding="utf-8"))
        r["slides"] = meta["slides"]
        r["label"] = meta.get("label", meta["series"])
        r["issue"] = meta.get("issue", "")
        r["caption"] = meta["deck"]["caption"]
        r["title"] = r["title"].replace("**", "").replace("\n", " ")
    SITE.mkdir(exist_ok=True)
    env = Environment(loader=FileSystemLoader(ROOT / "templates"))
    (SITE / "index.html").write_text(env.get_template("site.html.j2").render(decks=rows), encoding="utf-8")
    return SITE / "index.html"
