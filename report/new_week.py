"""이번 호 Weekly AI Insight 뼈대를 만든다 — 표지 · PART 1(이번 호 주제) · 마지막 장(공통)을 묶은 한 권. 발행은 금요일 오후.
    python report/new_week.py --topic "AI 검색에 가게 올리기"              # 다음 금요일 호
    python report/new_week.py 2026-10-23 --topic "AI 검색에 가게 올리기"   # 발행일을 직접
주제는 그 주 뉴스에 묶이지 않는다: 한 달에 4가지, 그때그때 맞게(report/weekly/topics.md 에 적는다).
만드는 것: report/weekly/<발행일>.yaml(묶음) · report/weekly/<발행일>/cover.yaml · news.yaml(뼈대 + 최근 4주 카드뉴스 리서치 목록)
빌드:      python report/build.py report/weekly/<발행일>.yaml  →  output/_report/<발행일>/
모임 인사이트가 있는 호는 _insight_template.yaml 을 호 폴더에 insight.yaml 로 복사해 채우고 묶음 파일의 주석을 푼다."""
import argparse
import re
import sys
from datetime import date, timedelta
from pathlib import Path


ROOT = Path(__file__).resolve().parent.parent
WEEKLY = ROOT / "report" / "weekly"
COVER = ROOT / "report" / "biweekly" / "2026-10-cover.yaml"      # 확정 표지(주제·기간만 바꾼다)


def issue(a: date, b: date) -> str:
    return f"{a.year}. {a.month}. {a.day} – {b.month}. {b.day}" if a.year == b.year else f"{a:%Y. %-m. %-d} – {b:%Y. %-m. %-d}"


def sources(a: date, b: date) -> list[str]:
    out = []
    for f in sorted((ROOT / "issues").glob("*.json")):
        try:
            d = date.fromisoformat(f.name[:10])
        except ValueError:
            continue
        if a <= d <= b:
            out.append(f"issues/{f.name}")
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("publish", nargs="?", help="발행일(기본: 다음 금요일)")
    ap.add_argument("--topic", default="○○○○", help="이번 호 주제 한 줄")
    a = ap.parse_args()
    today = date.today()
    end = date.fromisoformat(a.publish) if a.publish else today + timedelta(days=(4 - today.weekday()) % 7 or 7)
    start = end - timedelta(days=6)                                  # 표지 기간: 발행일까지 한 주
    name, rng = end.isoformat(), issue(start, end)
    folder, edition = WEEKLY / name, WEEKLY / f"{name}.yaml"
    if edition.exists() or folder.exists():
        sys.exit(f"이미 있다: {edition.relative_to(ROOT)} — 지우거나 다른 날짜로")
    folder.mkdir(parents=True)

    cover = COVER.read_text(encoding="utf-8").split("\n", 1)[1]                  # 첫 줄(설명 주석)만 새로
    cover = re.sub(r'issue: ".*?"', f'issue: "{rng}"', cover)
    cover = re.sub(r'topic: ".*?"', 'topic: "○○○○ __**○○**○○__"', cover)        # 표지 주제: 그 주 결론 한 줄(본문 문장과 겹치지 않게)
    (folder / "cover.yaml").write_text(f"# Weekly AI Insight 표지({rng}) — 확정 디자인 그대로, topic·issue 만 바꾼다.\n" + cover, encoding="utf-8")

    news = (WEEKLY / "_news_template.yaml").read_text(encoding="utf-8")
    found = sources(end - timedelta(days=27), end)                   # 주제에 맞는 근거 후보: 최근 4주
    listing = "\n".join(f"#   {s}" for s in found) or "#   (그 주 issues/*.json 이 없다 — WebSearch 로 모은다)"
    news = news.replace("# 자료: (new_week.py 가 최근 4주 issues/*.json 목록을 아래에 적는다)", f"# 자료 후보(최근 4주 카드뉴스 리서치, 확인된 출처) — 주제에 맞는 것만 + WebSearch 교차 확인\n{listing}")
    (folder / "news.yaml").write_text(f"# Weekly AI Insight {rng} 호 · 주제: {a.topic}\n" + news, encoding="utf-8")

    edition.write_text(f"""# Weekly AI Insight 한 권({rng} · 발행 {end.month}월 {end.day}일 금요일) · 주제: {a.topic}
#   표지 1 + PART 1(주제) 9 + 마지막 장 1 = 11쪽 · 배경 전부 검정
#   python report/build.py report/weekly/{name}.yaml   →  output/_report/{name}/{{report.pdf, pages/*.png, preview.png}}
#   python report/publish.py report/weekly/{name}.yaml →  output/발행/ (보낼 파일: 이름 붙인 PDF · 쪽별 이미지)
meta:
  template: read
  brand: ABN-i
  title: Weekly AI Insight
  issue: "{rng}"
  published: {name}               # 발행일 → '{end.year}.{end.month:02d} {(end.day - 1) // 7 + 1}주' (PDF 제목 · publish.py 파일 이름)
  tone_all: dark

slides:
  - include: report/weekly/{name}/cover.yaml
  - include: report/weekly/{name}/news.yaml
  # - include: report/weekly/{name}/insight.yaml      # PART 2 모임 인사이트가 있는 주만
  - include: report/weekly/_cta.yaml
""", encoding="utf-8")
    print(edition.relative_to(ROOT))
    for f in ("cover.yaml", "news.yaml"):
        print((folder / f).relative_to(ROOT))
    print(f"자료 후보 {len(found)}개 — report/weekly/topics.md 에 이번 호 주제를 적는다")


if __name__ == "__main__":
    main()
