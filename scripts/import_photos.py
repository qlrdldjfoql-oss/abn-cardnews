"""생성·촬영한 사진을 라이브러리에 등록한다.
assets/photos/gen/ 에 prompts.json 의 id 이름으로 저장한 이미지(예: store_counter.jpg, store_counter_2.jpg)를 찾아
catalog.yaml 에 tags 와 함께 추가한다. 이미 등록된 파일은 건너뛴다.
    python scripts/import_photos.py                       # 기본: assets/photos/gen
    python scripts/import_photos.py --source "AI 생성 · Higgsfield Seedream 5.0 Lite"
"""
import argparse
import json
import re
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
PHOTOS = ROOT / "assets" / "photos"


def run(gen_dir: Path, catalog: Path, source: str) -> list[str]:
    spec = json.loads((gen_dir / "prompts.json").read_text(encoding="utf-8"))
    tags = {p["id"]: p["tags"] for p in spec["photos"]}
    data = yaml.safe_load(catalog.read_text(encoding="utf-8")) or {}
    have = {p["file"] for p in data.get("photos", [])}
    added = []
    for f in sorted(gen_dir.iterdir()):
        if f.suffix.lower() not in (".jpg", ".jpeg", ".png", ".webp"):
            continue
        base = re.sub(r"_\d+$", "", f.stem)
        rel = str(f.relative_to(catalog.parent))
        if base not in tags or rel in have:
            continue
        added.append(rel)
        with catalog.open("a", encoding="utf-8") as fh:    # 사람이 단 주석을 지키려고 끝에 덧붙인다
            fh.write(f"  - {{file: {rel}, kind: gen, source: \"{source}\", tags: [{', '.join(tags[base])}]}}\n")
    return added


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default=str(PHOTOS / "gen"))
    ap.add_argument("--catalog", default=str(PHOTOS / "catalog.yaml"))
    ap.add_argument("--source", default="AI 생성 · Higgsfield Seedream 5.0 Lite")
    a = ap.parse_args()
    new = run(Path(a.dir), Path(a.catalog), a.source)
    print(f"등록 {len(new)}장:", *new, sep="\n  ")
