import argparse
import json
from datetime import datetime, timezone
from . import config, db, pipeline as P


def main():
    ap = argparse.ArgumentParser(prog="abn", description="ABN-i 카드뉴스 자동 발행 (AI 뉴스 매일 1덱 · 비즈니스/도메인 2일마다 번갈아)")
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run", help="수집→교차검증→초안→렌더→검증 (auto: 발행일이 아니면 수집만)")
    r.add_argument("--series", default="auto", help="news | business | domain | auto")
    r.add_argument("--domain"); r.add_argument("--force", action="store_true")
    r.add_argument("--segment", help="뉴스 판 지정 (S1 빌더 | S2 사장님 | S3 대행). 기본: 오늘 순번의 판")
    r.add_argument("--offline", action="store_true", help="LLM 없이 기계적 초안")
    r.add_argument("--skip-collect", action="store_true")
    sub.add_parser("collect", help="수집만")
    s = sub.add_parser("schedule", help="다가오는 발행 일정"); s.add_argument("-n", type=int, default=7, help="며칠치")
    b = sub.add_parser("build", help="리서치·작성한 덱 JSON 빌드 (issues/*.json)"); b.add_argument("path")
    sub.add_parser("list", help="덱 목록/상태")
    for n in ("approve", "reject", "publish", "unpublish"):
        x = sub.add_parser(n); x.add_argument("deck_id"); x.add_argument("--note", default="")
    sub.add_parser("site", help="공개 사이트 재생성")
    q = sub.add_parser("ig-queue", help="인스타 게시 대기열로 내보내기 (JPEG·캡션·대체 텍스트 → 게시 저장소)")
    q.add_argument("repo", help="게시용 저장소 폴더 (instagram/ 템플릿을 복제한 곳)")
    q.add_argument("decks", nargs="+"); q.add_argument("--approve", action="store_true", help="승인까지 표시")
    a = ap.parse_args()

    cfg, con = config.load(), db.connect()
    now = datetime.now(timezone.utc)
    if a.cmd == "collect":
        from . import collect
        print(json.dumps(collect.collect(con, cfg, now), ensure_ascii=False))
    elif a.cmd == "schedule":
        from . import personas
        segs = personas.segments()
        for sl in P.upcoming(cfg, P.local_date(cfg, now), a.n):
            sc = cfg["series"][sl["series"]]
            seg = f" · {segs.get(sl['segment'], {}).get('name', sl['segment'])}" if sl["segment"] else ""
            print(f"{sl['date']:%Y-%m-%d %a}  {sc['label'] + seg:<22} No.{sl['issue_no']:02d}")
    elif a.cmd == "run":
        todo = P.today_series(cfg, now) if a.series == "auto" else [a.series]
        if not todo:
            from . import collect
            print("발행일 아님 → 수집만:", json.dumps(collect.collect(con, cfg, now), ensure_ascii=False))
            return
        out = []
        for k, series in enumerate(todo):     # 수집은 한 번만
            out.append(P.run(con, cfg, series, now, a.domain, a.force, a.offline, a.skip_collect or k > 0, segment=a.segment))
        print(json.dumps(out[0] if len(out) == 1 else out, ensure_ascii=False, indent=2))
    elif a.cmd == "build":
        print(json.dumps(P.build_external(con, cfg, a.path), ensure_ascii=False, indent=2))
    elif a.cmd == "list":
        for d in con.execute("SELECT * FROM decks ORDER BY substr(deck_id, -8) DESC"):
            title = d["title"].replace("**", "").replace("\n", " ")
            print(f"{d['deck_id']:<20} {d['status']:<13} {title}" + (f"\n    ⚠ {d['notes']}" if d["notes"] else ""))
    elif a.cmd in ("approve", "reject"):
        P.set_status(con, a.deck_id, "approved" if a.cmd == "approve" else "rejected", a.note); print("ok")
    elif a.cmd == "publish":
        print("published →", P.publish(con, a.deck_id))
    elif a.cmd == "unpublish":
        P.unpublish(con, a.deck_id); print("ok")
    elif a.cmd == "ig-queue":
        from . import igqueue
        print("\n".join(igqueue.export(a.repo, a.decks, a.approve)))
    elif a.cmd == "site":
        print(P.build_site(con))


main()
