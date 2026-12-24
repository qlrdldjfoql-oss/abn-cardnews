"""SQLite 저장소: 수집 후보(items) 와 발행 덱(decks)."""
import sqlite3
from pathlib import Path
from .config import ROOT

SCHEMA = """
CREATE TABLE IF NOT EXISTS items (
  id INTEGER PRIMARY KEY,
  source_id TEXT, url TEXT, norm_url TEXT UNIQUE,
  title TEXT, summary TEXT, publisher TEXT, trust INTEGER, lang TEXT,
  published_at TEXT, collected_at TEXT,
  domains TEXT DEFAULT '', score REAL DEFAULT 0,
  kind TEXT DEFAULT 'rss',           -- rss | google_news | reddit | x | threads
  role TEXT DEFAULT 'fact',          -- fact(사실 근거 가능) | signal(소셜 반응, 사실 근거 불가)
  engagement INTEGER DEFAULT 0,      -- 추천·좋아요·댓글 합 (관심도)
  link_url TEXT DEFAULT '',          -- 소셜 글이 가리키는 외부 기사
  story_id TEXT DEFAULT NULL,
  used_in TEXT DEFAULT NULL          -- 사용된 deck_id (재사용 방지)
);
CREATE TABLE IF NOT EXISTS decks (
  deck_id TEXT PRIMARY KEY,            -- {series}-{ISO주차}  → 멱등 키
  series TEXT, title TEXT, status TEXT, -- draft/needs_review/approved/published/rejected
  path TEXT, created_at TEXT, updated_at TEXT, notes TEXT
);
CREATE TABLE IF NOT EXISTS runs (
  id INTEGER PRIMARY KEY, started_at TEXT, series TEXT, ok INTEGER, message TEXT
);
"""


def connect(path: str | Path | None = None) -> sqlite3.Connection:
    p = Path(path) if path else ROOT / "data" / "abn.db"
    p.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(p)
    con.row_factory = sqlite3.Row
    con.executescript(SCHEMA)
    return con
