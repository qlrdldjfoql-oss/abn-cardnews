"""ABN-i 인스타그램 자동 게시 (포근이 CDP) — 로그인된 크롬(원격 디버깅)에 붙어 instagram.com 화면에서 직접 올린다.
API·토큰 없이, 사람이 웹에서 올리는 순서 그대로: 만들기 → 사진 선택 → 4:5 → 다음 → 다음 → 문구·대체 텍스트 → 공유하기.

    py -3.12 cdp_post.py due [--wait-until 08:00]     # 작업 스케줄러가 매일 실행: 오늘 날짜의 승인된 덱
    py -3.12 cdp_post.py post <날짜 YYYY-MM-DD | 덱 폴더> [--force]
    py -3.12 cdp_post.py <due|post …> --dry-run       # 공유하기 직전까지만 하고 버림(첫 점검용)
    py -3.12 cdp_post.py check                         # 크롬(CDP) 연결·인스타 로그인 확인

설정: 같은 폴더 cdp.json (선택) {"cdp": "http://127.0.0.1:9222", "launch": "크롬을 원격 디버깅으로 띄우는 명령"}
      launch 가 있으면 9222 포트가 닫혀 있을 때 그 명령으로 크롬을 먼저 띄운다(포근이 실행 방법 그대로).
게시할 덱: docs/<덱>/01.jpg… · caption.txt · alt.txt, 대기열 queue.yaml(날짜 → 덱, approved), 기록 posted.yaml.
로그·화면 캡처: logs/ (실패하면 그 순간 화면이 남는다)."""
import argparse
import json
import os
import random
import re
import socket
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path
from urllib.parse import urlparse

import yaml

ROOT = Path(__file__).resolve().parent
DOCS = ROOT / "docs"
QUEUE = ROOT / "queue.yaml"
POSTED = ROOT / "posted.yaml"
LOGS = ROOT / "logs"
KST = timezone(timedelta(hours=9))
WEB = os.environ.get("IG_WEB_URL", "https://www.instagram.com/")   # 시험용으로만 바꾼다
MAX_ITEMS = 10              # 캐러셀 최대 장 수(웹)
MAX_CAPTION = 2200

# 화면 문구(한국어·영어 화면 모두)
T_CREATE = r"^(새로운 게시물|만들기|New post|Create)$"
T_POST = r"^(게시물|Post)$"
T_CROP = r"^(자르기 선택|Select crop)$"
T_NEXT = r"^(다음|Next)$"
T_SHARE = r"^(공유하기|Share)$"
T_SHARED = r"(게시물이 공유되었습니다|Your post has been shared|게시물이 공유됨)"
T_A11Y = r"^(접근성|Accessibility)$"
T_NOTNOW = r"^(나중에 하기|Not Now|Not now)$"
T_DISCARD = r"^(삭제|Discard)$"


class PostError(RuntimeError):
    pass


def log(msg: str) -> None:
    LOGS.mkdir(exist_ok=True)
    line = f"{datetime.now(KST):%Y-%m-%d %H:%M:%S} {msg}"
    print(line, flush=True)
    with open(LOGS / "post.log", "a", encoding="utf-8") as f:
        f.write(line + "\n")


def notify(msg: str) -> None:
    log(msg)
    hook = os.environ.get("SLACK_WEBHOOK_URL")
    if hook:
        try:
            import httpx
            httpx.post(hook, json={"text": f"[ABN-i 인스타] {msg}"}, timeout=10)
        except Exception:
            pass


def load_yaml(p: Path) -> dict:
    """키는 늘 문자열 — YAML 이 2026-10-18 을 날짜로 읽어도 '2026-10-18' 로 맞춘다."""
    data = (yaml.safe_load(p.read_text(encoding="utf-8")) or {}) if p.exists() else {}
    return {str(k): v for k, v in data.items()}


def record(deck: str, data: dict) -> None:
    posted = load_yaml(POSTED)
    posted[deck] = data
    POSTED.write_text(yaml.safe_dump(posted, allow_unicode=True, sort_keys=True), encoding="utf-8")


def settings() -> dict:
    f = ROOT / "cdp.json"
    cfg = json.loads(f.read_text(encoding="utf-8")) if f.exists() else {}
    cfg.setdefault("cdp", os.environ.get("CDP_URL", "http://127.0.0.1:9222"))
    cfg.setdefault("launch", os.environ.get("CDP_LAUNCH", ""))
    return cfg


# ── 덱 읽기 ──────────────────────────────────────────────────────────
def deck_files(deck: str) -> tuple[list[Path], str, list[str]]:
    d = DOCS / deck
    imgs = sorted(d.glob("[0-9][0-9].jpg")) or sorted(d.glob("[0-9][0-9].png"))
    if not imgs:
        raise SystemExit(f"이미지 없음: docs/{deck}/01.jpg …")
    if len(imgs) > MAX_ITEMS:
        raise SystemExit(f"캐러셀은 {MAX_ITEMS}장까지 — {deck} 는 {len(imgs)}장")
    caption = (d / "caption.txt").read_text(encoding="utf-8").strip()
    if len(caption) > MAX_CAPTION:
        raise SystemExit(f"캡션이 {len(caption)}자 — 인스타그램 한도 {MAX_CAPTION}자")
    alts = []
    if (d / "alt.txt").exists():         # "1. 표지 — …" 한 줄에 한 장
        alts = [re.sub(r"^\d+\.\s*", "", ln.strip()) for ln in (d / "alt.txt").read_text(encoding="utf-8").splitlines() if ln.strip()]
    return imgs, caption, alts


# ── 크롬(CDP) ────────────────────────────────────────────────────────
def port_open(url: str) -> bool:
    u = urlparse(url)
    try:
        with socket.create_connection((u.hostname or "127.0.0.1", u.port or 9222), timeout=2):
            return True
    except OSError:
        return False


def ensure_chrome(cfg: dict) -> None:
    if port_open(cfg["cdp"]):
        return
    if not cfg.get("launch"):
        raise PostError(f"크롬 원격 디버깅({cfg['cdp']})이 꺼져 있음 — 포근이 크롬을 켜거나 cdp.json 에 launch 명령을 넣어 주세요")
    log("크롬(CDP) 실행: " + cfg["launch"])
    subprocess.Popen(cfg["launch"], shell=True)
    for _ in range(30):
        time.sleep(1)
        if port_open(cfg["cdp"]):
            time.sleep(3)
            return
    raise PostError("크롬을 띄웠지만 원격 디버깅 포트가 열리지 않음")


def pause(a: float = 0.8, b: float = 2.2) -> None:
    time.sleep(random.uniform(a, b))      # 사람 손 속도 — 한 번에 몰아치지 않게


def shot(page, name: str) -> Path:
    LOGS.mkdir(exist_ok=True)
    f = LOGS / f"{datetime.now(KST):%Y%m%d-%H%M%S}-{name}.png"
    try:
        page.screenshot(path=str(f))
    except Exception:
        pass
    return f


def click_name(scope, pattern: str, roles=("button", "link", "menuitem"), timeout: int = 15000) -> None:
    """버튼·링크·아이콘(aria-label) 중 이름이 맞는 첫 번째를 누른다."""
    rx = re.compile(pattern)
    end = time.time() + timeout / 1000
    while time.time() < end:
        for role in roles:
            loc = scope.get_by_role(role, name=rx)
            if loc.count():
                loc.first.click()
                return
        icon = scope.locator("svg[aria-label]")
        for i in range(icon.count()):
            el = icon.nth(i)
            if rx.search(el.get_attribute("aria-label") or ""):
                el.click()
                return
        time.sleep(0.5)
    raise PostError(f"화면에서 '{pattern}' 을(를) 못 찾음")


def dismiss_popups(page) -> None:
    for _ in range(2):
        loc = page.get_by_role("button", name=re.compile(T_NOTNOW))
        if loc.count():
            loc.first.click()
            pause(0.5, 1.0)


def type_caption(page, box, caption: str) -> None:
    box.click()
    pause(0.4, 0.8)
    lines = caption.split("\n")
    for i, line in enumerate(lines):
        if line:
            page.keyboard.type(line, delay=random.randint(8, 18))
        if i < len(lines) - 1:
            page.keyboard.press("Enter")
    pause(0.6, 1.2)


def browser_post(deck: str, imgs: list[Path], caption: str, alts: list[str], dry_run: bool) -> dict:
    from playwright.sync_api import sync_playwright
    cfg = settings()
    ensure_chrome(cfg)
    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp(cfg["cdp"])
        ctx = browser.contexts[0] if browser.contexts else browser.new_context()
        page = ctx.new_page()
        try:
            page.goto(WEB, wait_until="domcontentloaded")
            page.wait_for_timeout(4000)
            if page.locator("input[name='username']").count():
                raise PostError("인스타그램에 로그인돼 있지 않음 — 포근이 크롬에서 한 번 로그인해 주세요")
            dismiss_popups(page)
            click_name(page, T_CREATE)
            pause()
            try:                                  # '만들기'를 누르면 게시물/릴스 등 하위 메뉴가 뜨는 화면
                click_name(page, T_POST, timeout=3000)
                pause()
            except PostError:
                pass
            dlg = page.get_by_role("dialog").last
            dlg.locator("input[type='file']").first.set_input_files([str(f) for f in imgs])
            page.wait_for_timeout(4000)
            try:                                  # 기본 자르기는 1:1 — 4:5(원본과 같은 비율)로
                click_name(dlg, T_CROP, timeout=8000)
                pause(0.5, 1.0)
                pick = dlg.get_by_text(re.compile(r"^4:5$"))
                (pick if pick.count() else dlg.get_by_text(re.compile(r"^(원본|Original)$"))).first.click()
                pause()
            except PostError:
                log("자르기 버튼을 못 찾아 기본값으로 진행")
            click_name(dlg, T_NEXT)               # 자르기 → 필터
            pause(1.5, 2.5)
            click_name(dlg, T_NEXT)               # 필터 → 문구
            pause(1.5, 2.5)
            box = dlg.locator("div[contenteditable='true'][role='textbox'], div[contenteditable='true']").first
            box.wait_for(timeout=15000)
            type_caption(page, box, caption)
            if alts:
                try:
                    click_name(dlg, T_A11Y, timeout=5000)
                    pause()
                    fields = dlg.locator("input[placeholder*='대체 텍스트'], input[placeholder*='alt text'], input[placeholder*='Alt text']")
                    for i in range(min(fields.count(), len(alts))):
                        fields.nth(i).fill(alts[i][:500])
                        pause(0.3, 0.7)
                except PostError:
                    log("접근성(대체 텍스트) 칸을 못 찾아 대체 텍스트 없이 진행")
            shot(page, f"{deck}-before-share")
            if dry_run:
                log("점검 끝(dry-run): 공유하기 직전 화면을 logs/ 에 남기고 게시물은 버림")
                page.keyboard.press("Escape")
                pause()
                try:
                    click_name(page, T_DISCARD, timeout=5000)
                except PostError:
                    pass
                return {"dry_run": True}
            click_name(dlg, T_SHARE)
            page.get_by_text(re.compile(T_SHARED)).first.wait_for(timeout=180000)
            pause(2, 3)
            shot(page, f"{deck}-shared")
            return {"posted_at": datetime.now(KST).isoformat(timespec="seconds"), "via": "cdp"}
        except Exception as e:
            f = shot(page, f"{deck}-error")
            raise PostError(f"{e} (화면: {f.name})") from e
        finally:
            try:
                page.close()                       # 크롬 자체는 그대로 둔다
            except Exception:
                pass


def post_deck(deck: str, dry_run: bool = False) -> dict:
    imgs, caption, alts = deck_files(deck)
    log(f"덱 {deck}: {len(imgs)}장 · 캡션 {len(caption)}자{' · 점검만' if dry_run else ''}")
    data = browser_post(deck, imgs, caption, alts, dry_run)
    if not dry_run:
        record(deck, data)
        notify(f"게시 완료 {deck}")
    return data


# ── 명령 ─────────────────────────────────────────────────────────────
def resolve(target: str) -> tuple[str, dict]:
    queue = load_yaml(QUEUE)
    if target in queue:
        return target, queue[target]
    for day, item in queue.items():
        if item.get("deck") == target:
            return day, item
    if (DOCS / target).is_dir():
        return "", {"deck": target, "approved": True}
    raise SystemExit(f"queue.yaml 에 없음: {target}")


def cmd_due(wait_until: str | None, dry_run: bool) -> int:
    now = datetime.now(KST)
    today = now.date().isoformat()
    item = load_yaml(QUEUE).get(today)
    if not item:
        log(f"{today}: 올릴 덱 없음")
        return 0
    deck = item["deck"]
    if deck in load_yaml(POSTED):
        log(f"{today}: {deck} 은 이미 게시됨")
        return 0
    if not item.get("approved") and not dry_run:     # 점검(dry-run)은 승인 전에도 해 볼 수 있게
        notify(f"{today}: {deck} 이 승인되지 않아 오늘은 건너뜀 (queue.yaml 에서 approved: true)")
        return 0
    if wait_until and not dry_run:                    # 예약 실행은 몇 분 일찍 시작해 정시까지 기다린다
        h, m = map(int, wait_until.split(":"))
        at = now.replace(hour=h, minute=m, second=0, microsecond=0)
        if 0 < (at - now).total_seconds() < 3600:
            log(f"{wait_until}(KST)까지 대기")
            time.sleep((at - now).total_seconds())
    try:
        post_deck(deck, dry_run)
    except PostError as e:
        notify(f"게시 실패 {deck}: {e}")
        return 1
    return 0


def cmd_post(target: str, dry_run: bool, force: bool) -> int:
    _, item = resolve(target)
    deck = item["deck"]
    if deck in load_yaml(POSTED) and not force:
        log(f"{deck} 은 이미 게시됨 (다시 올리려면 --force)")
        return 0
    if not item.get("approved") and not (force or dry_run):
        log(f"{deck} 은 승인되지 않음 (queue.yaml approved: true, 또는 --force)")
        return 1
    try:
        post_deck(deck, dry_run)
    except PostError as e:
        notify(f"게시 실패 {deck}: {e}")
        return 1
    return 0


def cmd_check() -> int:
    from playwright.sync_api import sync_playwright
    cfg = settings()
    try:
        ensure_chrome(cfg)
    except PostError as e:
        log(str(e))
        return 1
    with sync_playwright() as p:
        browser = p.chromium.connect_over_cdp(cfg["cdp"])
        ctx = browser.contexts[0] if browser.contexts else browser.new_context()
        page = ctx.new_page()
        try:
            page.goto(WEB, wait_until="domcontentloaded")
            page.wait_for_timeout(4000)
            ok = not page.locator("input[name='username']").count()
            log(f"크롬 연결됨({cfg['cdp']}) · 인스타그램 {'로그인됨' if ok else '로그인 필요'}")
            shot(page, "check")
            return 0 if ok else 1
        finally:
            page.close()


def main() -> int:
    ap = argparse.ArgumentParser(prog="cdp_post.py", description=__doc__.split("\n")[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    d = sub.add_parser("due"); d.add_argument("--wait-until"); d.add_argument("--dry-run", action="store_true")
    p = sub.add_parser("post"); p.add_argument("target"); p.add_argument("--dry-run", action="store_true")
    p.add_argument("--force", action="store_true")
    sub.add_parser("check")
    a = ap.parse_args()
    if a.cmd == "due":
        return cmd_due(a.wait_until, a.dry_run)
    if a.cmd == "post":
        return cmd_post(a.target, a.dry_run, a.force)
    return cmd_check()


if __name__ == "__main__":
    sys.exit(main())
