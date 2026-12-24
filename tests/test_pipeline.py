import pytest
import sys
from datetime import datetime, timezone
from pathlib import Path
import feedparser, pytest
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from abn import config, db, collect as C, crossverify as X, pipeline as P, verify as V, layouts as LY, render as R

NOW = datetime(2026, 10, 16, 0, 0, tzinfo=timezone.utc)  # 금요일 09:00 KST
FIX = Path(__file__).resolve().parent.parent / "fixtures"


def social(text, link, eng):
    return {"source_id": text, "url": f"https://reddit.com/{abs(hash(text))}", "norm_url": f"https://reddit.com/{abs(hash(text))}",
            "title": text, "summary": text, "publisher": "Reddit r/artificial", "trust": 1, "lang": "en",
            "published_at": "2026-10-14T00:00:00+00:00", "kind": "reddit", "role": "signal", "engagement": eng, "link_url": link}


def fake_fetch(src):
    if src["name"] == "Reddit":
        return [social("OpenAI workflow agents are wild for small teams", "https://example.com/a", 900),
                social("Rumor: secret model leaks next week", "", 5000)]
    f = {"Sample": "sample_feed.xml", "Second": "second_feed.xml"}[src["name"]]
    return C.fetch_source(src, parsed=feedparser.parse((FIX / f).read_text()))


@pytest.fixture()
def env(tmp_path, monkeypatch):
    cfg = config.load()
    cfg["sources"] = [{"name": "Sample", "url": "x", "trust": 5}, {"name": "Second", "url": "y", "trust": 3},
                      {"name": "Reddit", "kind": "reddit", "trust": 1, "role": "signal"}]
    monkeypatch.setattr(P, "OUT", tmp_path / "out"); monkeypatch.setattr(P, "SITE", tmp_path / "site")
    monkeypatch.setattr(P, "alert", lambda m: None)
    return cfg, db.connect(tmp_path / "t.db")


def test_norm_url_strips_tracking():
    assert C.norm_url("https://www.Example.com/a/?utm_source=x&id=2") == "https://example.com/a?id=2"


def test_collect_dedupes_within_publisher_only(env):
    cfg, con = env
    s = C.collect(con, cfg, NOW, fake_fetch)
    assert s["dup"] == 1                       # 같은 매체 내 유사 제목만 제거
    assert s["new"] == 4 + 2 + 2               # 다른 매체의 같은 소식은 교차검증 재료로 보존
    assert C.collect(con, cfg, NOW, fake_fetch)["new"] == 0


def test_cross_verification_grades(env):
    cfg, con = env
    C.collect(con, cfg, NOW, fake_fetch)
    rows = [dict(r) for r in con.execute("SELECT * FROM items")]
    stories = {s["facts"][0]["title"] if s["facts"] else s["signals"][0]["title"]: s for s in map(X.assess, X.cluster(rows))}
    agents = next(s for t, s in stories.items() if "workflow agents" in t)
    assert agents["confidence"] == "verified" and len(agents["publishers"]) == 2
    assert agents["signals"] and agents["buzz"] > 0         # 소셜 링크 공유 → 화제성 반영
    assert next(s for t, s in stories.items() if "Rumor" in t)["confidence"] == "rumor"
    assert next(s for t, s in stories.items() if "Nvidia" in t)["confidence"] == "primary_only"
    picked = X.pick_stories(con, cfg, "news", NOW)
    assert all(s["confidence"] != "rumor" for s in picked)
    assert picked[0]["confidence"] == "verified"            # 교차검증 + 화제성 → 최상위


def test_schedule_daily_news_and_alternating_insights():
    """뉴스는 매일 1덱(판이 S1→S2→S3 순환), 비즈니스·도메인은 2일마다 번갈아."""
    from datetime import date
    cfg = config.load()
    cfg["schedule"]["anchor"] = date(2026, 10, 16)
    got = [(s["date"].day, s["series"], s["segment"], s["issue_no"]) for s in P.upcoming(cfg, date(2026, 10, 15), 6)]
    assert got == [(16, "news", "S1", 1), (16, "business", None, 1), (17, "news", "S2", 2),
                   (18, "news", "S3", 3), (18, "domain", None, 1), (19, "news", "S1", 4),
                   (20, "news", "S2", 5), (20, "business", None, 2)]
    assert sum(s["series"] == "news" for s in P.upcoming(cfg, date(2026, 10, 16), 30)) == 30   # 하루 1덱
    assert P.today_series(cfg, datetime(2026, 10, 17, 0, tzinfo=timezone.utc)) == ["news"]     # 뉴스만 나가는 날
    assert P.today_series(cfg, datetime(2026, 10, 16, 0, tzinfo=timezone.utc)) == ["news", "business"]
    assert P.issue_no_for(cfg, "domain", date(2026, 10, 23)) == 2
    assert P.domain_order(cfg, 2)[0] == cfg["series"]["domain"]["domains"][1]
    cfg["series"]["news"]["rotate_editions"] = False                                       # 끄면 매일 판마다
    assert [s["segment"] for s in P.slots_for(cfg, date(2026, 10, 17)) if s["series"] == "news"] == ["S1", "S2", "S3"]


def test_series_weights_change_ranking(env):
    cfg, con = env
    C.collect(con, cfg, NOW, fake_fetch)
    news = X.pick_stories(con, cfg, "news", NOW)
    dom = X.pick_stories(con, cfg, "domain", NOW, "제조·물류")
    assert news and all("제조·물류" in s["domains"] for s in dom)


def test_run_idempotent_and_flags_review(env):
    cfg, con = env
    cfg["series"]["news"].pop("editions", None)          # 단일 판 동작
    r = P.run(con, cfg, "news", NOW, offline=True, fetcher=fake_fetch)
    assert r["result"] == "needs_review" and (Path(r["path"]) / "01.png").exists()
    assert any("교차검증 미달" in i for i in r["issues"])       # primary_only 소식 포함 → 검수 표시
    assert P.run(con, cfg, "news", NOW, offline=True, fetcher=fake_fetch)["result"] == "skipped"
    with pytest.raises(SystemExit):
        P.publish(con, r["deck_id"])
    P.set_status(con, r["deck_id"], "approved")
    assert (P.publish(con, r["deck_id"]) / "01.png").exists()
    P.unpublish(con, r["deck_id"])
    assert con.execute("SELECT status FROM decks").fetchone()[0] == "approved"


def test_no_candidates(env):
    cfg, con = env
    cfg["series"]["news"].pop("editions", None)
    assert P.run(con, cfg, "news", NOW, offline=True, fetcher=lambda s: [])["result"] == "no_candidates"


def test_domain_falls_back_to_next_industry(env):
    cfg, con = env
    r = P.run(con, cfg, "domain", NOW, offline=True, fetcher=fake_fetch)   # 1호 업종(소매)에 없으면 다음 업종
    assert r["result"] == "needs_review"
    import json
    assert json.loads((Path(r["path"]) / "meta.json").read_text())["domain"]


def test_verify_flags_invented_numbers_and_repeats():
    src = [{"title": "T", "summary": "costs 20 dollars", "published_at": "2026-10-12", "trust": 5, "publisher": "P"}]
    deck = {"slides": [{"layout": "T02", "title": "t", "body": "가격은 20달러, 고객 500명 증가", "source": 0},
                       {"layout": "T02", "title": "t2", "stats": [{"value": "300%", "label": "성장"}]}]}
    v = V.verify(deck, src, config.load())
    joined = " ".join(v["issues"])
    assert "500" in joined and "300" in joined and "'20'" not in joined and "연속" in joined


def test_layout_catalog():
    assert len(LY.L) >= 50 and len(LY.MAIN10) == 10 and all(m in LY.L for m in LY.MAIN10)
    html = R.render_html({"title": "t", "subtitle": "s", "caption": "", "slides": [{"layout": k, "title": "x"} for k in LY.SELECTABLE]},
                         [], "L", "dark", "2026W42", config.load())
    closing = 0 if config.load().get("closing", "none") == "none" else 1
    assert html.count('<section class="slide') == len(LY.SELECTABLE) + 1 + closing


def test_personas_targeting():
    """독자 = AI로 사업하는 사람 10명, 버는 방식으로 3판. 판 덱은 그 판 독자만 겨냥한다."""
    from abn import personas as PS
    assert len(PS.load()) == 10
    segs = {s: [p["id"] for p in PS.in_segment(s)] for s in PS.segments()}
    assert segs == {"S1": ["P01", "P02", "P03"], "S2": ["P04", "P05", "P06", "P07"], "S3": ["P08", "P09", "P10"]}
    assert all(p.get("money") and p.get("pains") and p.get("saves") for p in PS.load())
    assert "버는 방식" in PS.brief(PS.in_segment("S3"))
    story = {"facts": [{"title": "Government budget for factory robots triples", "summary": "manufacturing automation 실증"}]}
    score = PS.audience_score(story, "news")
    assert "P08" in story["personas"] and 0 < score <= 1          # 구축 대행사에게 '일감' 소식
    assert PS.targets_for("domain", [story], "제조·물류")[0]["id"] == "P08"
    assert PS.audience_score(story, "news", segment="S2") == 0       # 사장님판에는 닿지 않음
    cfg = config.load()
    src = [{"title": "T", "summary": "s", "published_at": "2026-10-12", "trust": 5, "publisher": "P"}]
    off = V.verify({"target_personas": ["P01", "P04"], "slides": []}, src, cfg, segment="S1")["issues"]
    assert any("다른 판 독자" in i and "P04" in i for i in off)


def test_verify_marketing_rules():
    cfg = config.load()
    src = [{"title": "T", "summary": "s", "published_at": "2026-10-12", "trust": 5, "publisher": "P"}]
    deck = {"target_personas": ["P01"], "slides": [{"layout": "H01", "kicker": "NEWS", "title": "가" * 100}]}
    joined = " ".join(V.verify(deck, src, cfg, font_sizes={2: 24})["issues"])
    assert "페르소나" in joined and "kicker" in joined and "글이 많음" in joined and "작은 글씨" in joined


def test_news_editions_target_segments(env):
    cfg, con = env
    from datetime import date
    cfg["schedule"]["anchor"] = date(2026, 10, 16)
    r = P.run(con, cfg, "news", NOW, offline=True, fetcher=fake_fetch)          # 하루 1덱: 오늘 순번의 판만
    assert [e["deck_id"] for e in r["editions"]] == ["news-s1-20261016"]
    r = P.run(con, cfg, "news", NOW, offline=True, skip_collect=True, segment="S3")   # 판 지정 실행
    assert [e["deck_id"] for e in r["editions"]] == ["news-s3-20261016"]
    from abn import crossverify as X2
    s3 = X2.pick_stories(con, cfg, "news", NOW, segment="S3")          # 사용 처리 후라 비어도 됨
    assert all(st["components"]["audience"] > 0 for st in s3)


GOOD_DECK = {"title": "AI 모델값,\n**반값**까지", "subtitle": "빌더판 · 할인 소식", "point": "싸지고 무거워진다",
             "target_personas": ["P04", "P05"], "caption": "요약 #AI",
             "slides": [{"role": "context", "layout": "H01", "title": "흐름은 원가 싸움", "body": "할인과 자체 칩", "gain": "비용이 내려간다"},
                        {"role": "evidence", "layout": "H04", "title": "세 단계", "steps": ["하나", "둘", "셋"], "gain": "흐름이 보인다"},
                        {"role": "point", "layout": "H08", "title": "싸지고,\n무거워진다", "steps": ["얻는 것|싼 비용", "바꿀 것|안전 설계"]}]}


def test_self_revision_loop(env, monkeypatch):
    cfg, con = env
    cfg["series"]["news"].pop("editions", None)
    from abn import draft as D
    bad = {**GOOD_DECK, "slides": [{**GOOD_DECK["slides"][0], "kicker": "NEWS", "gain": ""}] + GOOD_DECK["slides"][1:]}
    calls = []
    monkeypatch.setattr(D, "draft", lambda *a, **k: dict(bad))
    def fake_revise(cfg_, deck, issues, *a, **k):
        calls.append(issues)
        return dict(GOOD_DECK)
    monkeypatch.setattr(D, "revise", fake_revise)
    r = P.run(con, cfg, "news", NOW, fetcher=fake_fetch)
    assert calls and any("kicker" in i for i in calls[0]) and any("gain" in i for i in calls[0])
    assert r["revisions"] == 1
    assert not V.fixable(r["issues"])                  # 남은 건 사람 판단 몫(교차검증·위험 키워드)뿐


def test_schema_blocks_action_pages_and_allows_chips():
    from abn import draft as D
    cfg = config.load()
    deck = {**GOOD_DECK, "slides": GOOD_DECK["slides"][:2] + [{"role": "evidence", "layout": "H06", "title": "할 일"}, GOOD_DECK["slides"][2]]}
    assert any("H06" in i or "layout" in i for i in D.schema_issues(deck, cfg))
    chips = {**GOOD_DECK, "slides": [{**GOOD_DECK["slides"][0], "bullets": list("가나다라마바사아")}] + GOOD_DECK["slides"][1:]}
    assert not D.schema_issues(chips, cfg)


def test_offline_skeleton_follows_narrative(env):
    cfg, con = env
    from abn import crossverify as X2, draft as D
    C.collect(con, cfg, NOW, fake_fetch)
    st = X2.pick_stories(con, cfg, "news", NOW)
    d = D.draft_offline("news", st, X2.flatten(st), None, "AI 뉴스")
    roles = [s["role"] for s in d["slides"]]
    assert roles[0] == "context" and roles[-1] == "point" and d["slides"][-1]["layout"] == "H08"
    assert len(d["slides"]) <= cfg["max_pages"] - 1


def test_typography_details():
    """곧은 따옴표는 둥근 따옴표로, 큰 숫자의 통화·단위 기호는 작게(문장형 값은 그대로)."""
    from abn.render import smart_quotes, num_html, num_len, build_slides
    assert smart_quotes("'AI 붙이면 손해'") == "‘AI 붙이면 손해’"
    assert smart_quotes('그는 "됩니다"라고') == "그는 “됩니다”라고"
    assert str(num_html("$0.10")) == '<span class="u pre">$</span>0.10'
    assert str(num_html("40%")) == '40<span class="u">%</span>'
    assert str(num_html("1000만")) == '1000<span class="u ko">만</span>'
    assert str(num_html("×5")) == '<span class="u op">×</span>5'
    assert str(num_html("10분의 1")) == "10분의 1"
    assert num_len("1000만") == 4.5 and num_len("2027.4") == 5.4
    deck = {"title": "'손해'", "subtitle": "", "slides": [{"layout": "H01", "title": "a", "gain": "'설명하는' 글",
                                                         "icon": "doc", "photo": None}]}
    sl = build_slides(deck, [], "C08", "none", cover_art_default=False)
    assert sl[0]["title"] == "‘손해’" and sl[1]["gain"] == "‘설명하는’ 글" and sl[1]["icon"] == "doc"
    assert deck["title"] == "'손해'"          # 원본 덱은 그대로


def test_text_support_pages():
    """8장 덱: 정보 6장 이상이면 해설 장(H09·H10) 필수, 해설 장은 글자 상한이 따로, 스키마는 정보 7장까지."""
    from abn import draft as D, verify as V
    cfg = config.load()
    assert cfg["max_pages"] == 8 and D.deck_tool(cfg)["input_schema"]["properties"]["slides"]["maxItems"] == 7
    src = [{"title": "t", "summary": "s", "publisher": "A", "trust": 4, "published_at": "2026-10-12"}]
    base = [{"role": "context", "layout": "H01", "title": "맥락", "gain": "g"}] + \
           [{"role": "evidence", "layout": L, "title": "근거", "gain": "g"} for L in ("H04", "H01", "H05", "H01")] + \
           [{"role": "point", "layout": "H08", "title": "결론", "steps": ["얻는 것|a", "바꿀 것|b"]}]
    deck = {"title": "t", "subtitle": "부제가 충분히 길다", "caption": "", "point": "결론", "target_personas": ["P01", "P02"], "slides": base}
    assert any("해설 장" in i for i in V.verify(deck, src, cfg)["issues"])
    long = "가" * 120
    deck["slides"] = base[:2] + [{"role": "explain", "layout": "H10", "title": "왜", "body": long}] + base[2:]
    issues = V.verify(deck, src, cfg)["issues"]
    assert not any("해설 장" in i or "글이 많음" in i for i in issues), issues
    deck["slides"][2]["layout"] = "H01"        # 같은 글이 일반 장이면 90자 상한에 걸린다
    assert any("글이 많음" in i for i in V.verify(deck, src, cfg)["issues"])


def test_visual_variants_photo_paper_glow():
    """시안 P(사진형)는 지정한 장에만 흑백 사진 띠, D(흑백 교차)는 짝수 장이 종이 면, E(글로우)는 빛 배경."""
    cfg = config.load()
    deck = {"title": "t", "subtitle": "s", "caption": "", "photos": {"1": "assets/photos/coffee.png", "3": {"src": "assets/photos/coffee.png", "zoom": 1.5}},
            "slides": [{"layout": L, "title": "제목", "body": "본문"} for L in ("H01", "H02", "H01", "H09", "H01", "H10", "H08")]}
    p = R.render_html(deck, [], "L", "dark", "No.01", cfg, cover="C08", style="p")
    assert p.count('class="pband"') == 2 and "data:image/jpeg" in p
    assert 'class="pband"' not in R.render_html(deck, [], "L", "dark", "No.01", cfg, cover="C08")   # 기본 시안엔 사진 없음
    d = R.render_html(deck, [], "L", "dark", "No.01", cfg, cover="C08", style="d")
    assert d.count(" paper ") == 3                       # 2·4·6장 (표지·포인트 장 제외)
    assert "style-e" in R.render_html(deck, [], "L", "dark", "No.01", cfg, cover="C08", style="e")


def test_photo_background_variants():
    """사진 배경 3안: bleed(흑백 전체 배경) · duo(레드 듀오톤) · mosaic(표지 사진 격자). 장마다 다른 사진."""
    cfg = config.load()
    ph = {"1": "assets/photos/rocket.jpg", "2": "assets/photos/hubble_deep_field.jpg", "8": "assets/photos/brick.png"}
    deck = {"title": "t", "subtitle": "s", "caption": "", "photos": ph,
            "cover_set": ["assets/photos/rocket.jpg", "assets/photos/coins.png", "assets/photos/clock_motion.png"],
            "slides": [{"layout": L, "title": "제목", "body": "본문"} for L in ("H01", "H02", "H01", "H09", "H01", "H10", "H08")]}
    bleed = R.render_html(deck, [], "L", "dark", "No.01", cfg, cover="C08", style="bleed")
    assert bleed.count('class="pband"') == 2                     # 포인트 장(레드 면)엔 사진을 깔지 않는다
    duo = R.render_html(deck, [], "L", "dark", "No.01", cfg, cover="C08", style="duo")
    assert duo.count('class="pband"') == 3                       # 듀오톤만 포인트 장에도 옅게
    mosaic = R.render_html(deck, [], "L", "dark", "No.01", cfg, cover="C08", style="mosaic")
    assert 'pband mosaic n3' in mosaic and mosaic.count("<img src=\"data:image/jpeg") == 4


@pytest.mark.skipif(not (Path(__file__).resolve().parent.parent / "assets/photos/catalog.yaml").exists(),
                    reason="사진 묶음(assets/photos/catalog.yaml)이 저장소에 없음")
def test_style_cycle_one_in_three_and_auto_photos():
    """3덱마다 1번 레드 듀오톤: 뉴스는 3일 블록마다 정확히 1번, 판은 돌아가며. 사진은 라이브러리에서 덱당 1~3장, 장마다 다르게."""
    from datetime import date, timedelta
    cfg = config.load()
    OLD = ["photo", "scene"]                                       # 고르는 규칙만 보려고 예전 라이브러리로 고정
    cfg["schedule"]["anchor"] = date(2026, 10, 16)
    cfg["style_cycle"] = {"style": "duo", "every": 3, "offset": 2}
    days = [date(2026, 10, 16) + timedelta(days=i) for i in range(18)]
    duo = [(d, P.editions_for(cfg, "news", d)[0]) for d in days if P.style_for(cfg, "news", d) == "duo"]
    assert len(duo) == 6 and all(sum(1 for d, _ in duo if (d - days[0]).days // 3 == b) == 1 for b in range(6))
    assert {seg for _, seg in duo} == {"S1", "S2", "S3"}           # 같은 판만 받지 않는다
    deck = {"title": "손님이 카톡으로 주문", "subtitle": "사장님판", "slides": [
        {"layout": "H01", "title": "콘텐츠로 판다"}, {"layout": "H04", "title": "흐름"},
        {"layout": "H02", "title": "값이 내려간 가격", "body": "비용 절감"}, {"layout": "H05", "title": "내년 상반기 예정"},
        {"layout": "H08", "title": "기준을 준비"}]}
    ph = R.auto_photos(deck, kinds=OLD)
    assert ph["1"].endswith("scenes/chat.png")                       # 표지 '카톡으로 주문' → 메신저 장면이 먼저
    assert list(ph) == ["1", "4"] and ph["4"].endswith("coins.png")  # 사진 장은 붙지 않게: 1·2장 연속 대신 1·4장
    assert "3" not in ph and "6" not in ph                           # 흐름도 장·포인트 장은 사진 없음
    long = {"title": "손님이 카톡으로 주문", "slides": [{"layout": "H01", "title": w} for w in ("가격", "카페", "검색", "후기", "결제", "일정", "코드")]}
    marks = [int(k) for k in R.auto_photos(long, kinds=OLD)]
    assert len(marks) == 3 and all(2 <= b - a <= 3 for a, b in zip(marks, marks[1:]))   # 1~2장 간격으로 고르게
    mid = {"title": "AI 플랫폼이 빌더를 모신다", "slides": [{"layout": l, "title": t} for l, t in
           [("H01", "크레딧 주고"), ("H02", "요금제 무료"), ("H09", "받으려면 조건"), ("G05", "카톡 파트너"),
            ("H10", "개발 부담"), ("H05", "기다릴 것"), ("H08", "지원은 지금")]]}
    assert [int(k) for k in R.auto_photos(mid, kinds=OLD)] == [1, 3, 7]         # 그림 장만으로는 4~6장이 빈다
    marks = [1] + [int(k) for k in R.auto_photos(mid, soft=True, kinds=OLD)][1:]
    assert len(marks) == 3 and all(2 <= b - a <= 3 for a, b in zip(marks, marks[1:] + [9]))  # 듀오톤은 해설 장으로 간격을 맞춘다
    assert len(R.auto_photos(deck, limit=1, kinds=OLD)) == 1                    # 상한 1이면 표지만
    off = R.auto_photos({"title": "x", "slides": [{"layout": "H01", "title": "아무 관련 없는 문장"}]}, kinds=OLD)
    assert "2" not in off and len(off) == 1                          # 맥락이 안 맞으면 깔지 않는다(표지는 질감 1장)
    assert len(set(ph.values())) == len(ph)                          # 한 덱에 같은 사진 두 번 없음
    shop = {"title": "가게", "slides": []}                         # 실사(카페)·장면(가게 앞)이 같은 점수
    assert R.auto_photos(shop, kinds=OLD)["1"].endswith("coffee.png")
    again = R.auto_photos(shop, recent={"assets/photos/coffee.png"}, kinds=OLD)
    assert not again["1"].endswith("coffee.png")                     # 최근 덱이 쓴 사진은 비슷하게 맞는 다른 사진에 양보


def test_templates_use_palette_tokens_only():
    """DESIGN.md 0-2: 템플릿에 hex 색을 직접 쓰지 않는다 (사진 스크림·그림자의 검정 반투명만 예외)."""
    import re
    from pathlib import Path
    root = Path(__file__).resolve().parent.parent
    for f in [root / "templates" / "deck.html.j2", *(root / "templates" / "layouts").glob("*.j2"),
              root / "report" / "templates" / "report.html.j2", root / "report" / "templates" / "read.html.j2"]:
        text = f.read_text(encoding="utf-8")
        assert not re.findall(r"#[0-9a-fA-F]{3,8}\b(?![^<]*\}\})", re.sub(r"&#\w+;", "", text)), f.name
        assert all(m.startswith("rgba(0,0,0,") for m in re.findall(r"rgba?\([^)]*\)", text)), f.name
