"""인스타 게시 대기열 내보내기 — 완성된 덱(output/<덱>)을 게시용 공개 저장소(instagram/)로 옮긴다.
PNG → JPEG(인스타 API 는 JPEG 만 받는다), caption.txt·alt.txt 복사, queue.yaml 에 날짜별로 등록.
    python -m abn ig-queue ../abn-instagram news-s3-20261018 news-s1-20261019 …   # 대기열에 올리기(미승인)
    python -m abn ig-queue ../abn-instagram news-s3-20261018 --approve            # 승인까지"""
import re
import shutil
from datetime import date
from pathlib import Path

import yaml
from PIL import Image

from .config import ROOT

OUT = ROOT / "output"
HEAD = ("# 게시 대기열 — 날짜마다 덱 하나. 확인이 끝나면 approved: true 로 바꾸세요(그날 08:00 KST 에 올라감).\n"
        "# 덱 이미지·캡션은 docs/<덱>/ 에 있다 (본 프로젝트의 `python -m abn ig-queue` 가 채움).\n")


def deck_date(deck: str) -> str:
    m = re.search(r"(\d{8})$", deck)
    if not m:
        raise SystemExit(f"덱 이름에 날짜(YYYYMMDD)가 없음: {deck}")
    d = m.group(1)
    return date(int(d[:4]), int(d[4:6]), int(d[6:])).isoformat()


def export(repo: Path, decks: list[str], approve: bool = False) -> list[str]:
    repo = Path(repo)
    qf = repo / "queue.yaml"
    queue = {str(k): v for k, v in ((yaml.safe_load(qf.read_text(encoding="utf-8")) or {}) if qf.exists() else {}).items()}
    done = []
    for deck in decks:
        src = OUT / deck
        pngs = sorted(src.glob("[0-9][0-9].png"))
        if not pngs:
            raise SystemExit(f"렌더된 장 없음: output/{deck}")
        dst = repo / "docs" / deck
        if dst.exists():
            shutil.rmtree(dst)
        dst.mkdir(parents=True)
        for p in pngs:                   # 1080×1350 그대로, sRGB JPEG
            Image.open(p).convert("RGB").save(dst / f"{p.stem}.jpg", "JPEG", quality=92, optimize=True)
        for f in ("caption.txt", "alt.txt"):
            if (src / f).exists():
                shutil.copy(src / f, dst / f)
        day = deck_date(deck)
        prev = queue.get(day) or {}
        queue[day] = {"deck": deck, "approved": bool(approve or (prev.get("approved") and prev.get("deck") == deck))}
        done.append(f"{day} {deck} {len(pngs)}장 {'승인' if queue[day]['approved'] else '미승인'}")
    body = yaml.safe_dump(dict(sorted(queue.items())), allow_unicode=True, sort_keys=False, default_flow_style=None)
    qf.write_text(HEAD + body, encoding="utf-8")
    return done
