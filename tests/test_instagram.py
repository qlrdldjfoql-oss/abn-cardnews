"""instagram/cdp_post.py — 브라우저 단계는 흉내 내고 대기열·승인·기록·대체 텍스트 읽기를 확인 (크롬·네트워크 없음)."""
import importlib.util
from datetime import datetime
from pathlib import Path

import pytest
import yaml
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent


@pytest.fixture()
def ig(tmp_path, monkeypatch):
    spec = importlib.util.spec_from_file_location("cdppost", ROOT / "instagram" / "cdp_post.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    for k, v in {"DOCS": tmp_path / "docs", "QUEUE": tmp_path / "queue.yaml", "POSTED": tmp_path / "posted.yaml",
                 "LOGS": tmp_path / "logs"}.items():
        monkeypatch.setattr(m, k, v)
    monkeypatch.setattr(m.time, "sleep", lambda s: None)
    d = tmp_path / "docs" / "news-s1-20261022"
    d.mkdir(parents=True)
    for k in range(1, 4):
        Image.new("RGB", (1080, 1350)).save(d / f"{k:02d}.jpg")
    (d / "caption.txt").write_text("첫 줄\n\n#ABNi", encoding="utf-8")
    (d / "alt.txt").write_text("1. 표지 — 가격표\n2. 둘째 장\n3. 셋째 장", encoding="utf-8")
    calls = []

    def fake_browser(deck, imgs, caption, alts, dry_run):
        calls.append({"deck": deck, "imgs": [p.name for p in imgs], "caption": caption, "alts": alts, "dry": dry_run})
        return {"dry_run": True} if dry_run else {"posted_at": "2026-10-22T08:00:05+09:00", "via": "cdp"}

    monkeypatch.setattr(m, "browser_post", fake_browser)
    m._calls = calls
    return m


def queue(ig, approved):
    ig.QUEUE.write_text(yaml.safe_dump({"2026-10-22": {"deck": "news-s1-20261022", "approved": approved}}), encoding="utf-8")


def at(ig, monkeypatch, h, mi):
    monkeypatch.setattr(ig, "datetime", type("D", (), {"now": staticmethod(lambda tz=None: datetime(2026, 10, 22, h, mi, tzinfo=tz))}))


def test_post_reads_deck_and_records(ig):
    queue(ig, True)
    assert ig.cmd_post("2026-10-22", dry_run=False, force=False) == 0
    c = ig._calls[0]
    assert c["imgs"] == ["01.jpg", "02.jpg", "03.jpg"] and c["caption"] == "첫 줄\n\n#ABNi"
    assert c["alts"] == ["표지 — 가격표", "둘째 장", "셋째 장"]          # "1. " 번호는 뗀다
    assert yaml.safe_load(ig.POSTED.read_text(encoding="utf-8"))["news-s1-20261022"]["via"] == "cdp"
    assert ig.cmd_post("news-s1-20261022", dry_run=False, force=False) == 0   # 두 번째는 건너뜀
    assert len(ig._calls) == 1


def test_due_skips_unapproved_but_dry_run_checks(ig, monkeypatch):
    queue(ig, False)
    at(ig, monkeypatch, 7, 55)
    assert ig.cmd_due("08:00", dry_run=False) == 0 and not ig._calls
    assert ig.cmd_due(None, dry_run=True) == 0 and ig._calls[0]["dry"]
    assert not ig.POSTED.exists()                        # 점검은 기록하지 않는다


def test_due_posts_approved_and_failure_is_reported(ig, monkeypatch):
    queue(ig, True)
    at(ig, monkeypatch, 7, 55)
    assert ig.cmd_due("08:00", dry_run=False) == 0 and ig.POSTED.exists()
    ig.POSTED.unlink()

    def boom(*a, **k):
        raise ig.PostError("화면에서 '공유하기' 을(를) 못 찾음")
    monkeypatch.setattr(ig, "browser_post", boom)
    assert ig.cmd_due(None, dry_run=False) == 1
    assert "게시 실패" in (ig.LOGS / "post.log").read_text(encoding="utf-8")
