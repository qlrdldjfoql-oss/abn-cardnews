"""⑥ 사실 검증 + 승인 판정. 의심스러우면 needs_review (기획서: 낮은 신뢰는 승인 대기)."""
import re
from . import layouts as LY

NUM = re.compile(r"\d[\d,.]*")


def _digits(s: str) -> set[str]:
    out = set()
    for m in NUM.findall(s):
        t = m.rstrip(".,").replace(",", "")
        parts = t.split(".")
        is_date = (len(parts) > 1 and all(len(p) <= 2 for p in parts)) or \
                  (len(parts) == 2 and len(parts[0]) == 4 and len(parts[1]) <= 2)     # 10.12 · 2027.4 같은 날짜
        if is_date:
            out.update(parts)
        else:
            out.add(t)
    return out


def slide_text(s: dict) -> str:
    parts = [s.get("title", ""), s.get("body", ""), s.get("gain", ""), s.get("center", ""), s.get("impact", ""), s.get("action", ""),
             *s.get("bullets", []), *s.get("nodes", []), *s.get("steps", []), *s.get("cells", [])]
    parts += [f"{i.get('head', '')} {i.get('text', '')}" for i in s.get("items", []) if isinstance(i, dict)]
    parts += [f"{x.get('value', '')} {x.get('label', '')}" for x in s.get("stats", [])]
    for side in (s.get("left"), s.get("right")):
        parts += [str((side or {}).get(k, "")) for k in ("label", "word", "desc")]
    return " ".join(p for p in parts if p)


HUMAN_ONLY = ("교차검증 미달", "위험 키워드", "오프라인 초안")


def fixable(issues: list[str]) -> list[str]:
    """LLM 이 스스로 고칠 수 있는 문제 (사람 판단이 필요한 것 제외)."""
    return [i for i in issues if not i.startswith(HUMAN_ONLY)]


def verify(deck: dict, sources: list[dict], cfg: dict, overflow: list[int] | None = None,
           stories: list[dict] | None = None, extra_source_text: str = "", font_sizes: dict | None = None,
           orphans: dict | None = None, segment: str | None = None, off_colors: dict | None = None) -> dict:
    """sources = 사실 출처(role=fact)만. 소셜은 숫자 근거로 인정하지 않는다."""
    issues: list[str] = []
    src_blob = " ".join(f"{it['title']} {it.get('summary', '')} {it.get('published_at', '')} {it.get('notes', '')}" for it in sources)
    src_blob += " " + extra_source_text   # 운영자 업종 노트(knowledge/*.md)
    src_nums = _digits(src_blob)

    from . import personas as PS
    known = PS.by_id()
    if known and not deck.get("_offline"):
        tp = deck.get("target_personas") or []
        if len(tp) < 2:
            issues.append("대상 페르소나(target_personas) 2명 이상 지정 필요")
        bad = [x for x in tp if x not in known]
        if bad:
            issues.append(f"없는 페르소나 ID: {bad}")
        if segment:                       # 판 덱은 그 판 독자만 겨냥 (타게팅이 섞이지 않게)
            off = [x for x in tp if x in known and known[x].get("segment") != segment]
            if off:
                seg_name = PS.segments().get(segment, {}).get("name", segment)
                issues.append(f"{seg_name} 덱인데 다른 판 독자를 겨냥: {off}")

    if deck.get("_offline"):
        issues.append("오프라인 초안(LLM 미사용) — 번역·분석 직접 작성 필요")

    for st in stories or []:
        if st["confidence"] != "verified":
            t = st.get("title") or (st["facts"][0]["title"] if st.get("facts") else st["id"])
            issues.append(f"교차검증 미달: '{t[:30]}' — {st['confidence']} (독립 매체 {len(st['publishers'])}곳)")

    if cfg["review"].get("narrative") and not deck.get("_offline"):
        roles = [x.get("role") for x in deck["slides"]]
        if "context" not in roles:
            issues.append("맥락(role=context) 장 없음 — 왜 지금 이 이야기인지 설명 필요")
        if not roles or roles[-1] != "point" or deck["slides"][-1].get("layout") != "H08":
            issues.append("마지막 장이 포인트(role=point, H08)가 아님 — 결론이 없음")
        for k, x in enumerate(deck["slides"], 2):
            if x.get("role") in ("context", "evidence", "turn") and not x.get("gain"):
                issues.append(f"슬라이드 {k}: 인사이트 줄(gain) 없음 — 고객이 얻는 것·바꿀 것 한 줄")
        if deck["slides"] and deck["slides"][-1].get("layout") == "H08" and \
                not all("|" in t for t in deck["slides"][-1].get("steps", [])):
            issues.append("포인트 장: '얻는 것|…', '바꿀 것|…' 형식 필요")
        if not deck.get("point"):
            issues.append("덱 결론(point) 한 문장 없음")
        need = cfg["review"].get("min_text_pages", 0)
        n_text = sum(1 for x in deck["slides"] if x.get("layout") in LY.TEXT)
        if need and len(deck["slides"]) >= 6 and n_text < need:
            issues.append(f"해설 장(H09·H10) {n_text}장 < {need} — 숫자·그림 장 뒤에 글로 뒷받침하는 장 필요")
        if deck.get("cover_stat") and len(deck.get("subtitle", "")) < 8:
            issues.append("표지 숫자의 맥락(부제) 부족")

    cap = (deck.get("caption") or "").split("#")[0]
    bad_cap = {d for d in _digits(cap) if len(d) >= 2 and d not in src_nums}
    if bad_cap:
        issues.append(f"캡션: 원문(사실 출처)에 없는 숫자 {sorted(bad_cap)}")
    if orphans:
        for k, txt in sorted(orphans.items()):
            issues.append(f"슬라이드 {k}: 외톨이 줄(…{txt[0]}) — 줄바꿈이 어색함, 문장 길이 조정")

    cs = (deck.get("cover_stat") or {}).get("value", "")
    bad_cover = {d for d in _digits(cs + " " + deck.get("title", "")) if len(d) >= 2 and d not in src_nums}
    if bad_cover:
        issues.append(f"표지: 원문(사실 출처)에 없는 숫자 {sorted(bad_cover)}")

    prev = None
    for n, s in enumerate(deck["slides"], 2):   # 1장은 표지
        text = slide_text(s)
        extra = {d for d in _digits(text) if len(d) >= 2 and d not in src_nums}
        if extra:
            issues.append(f"슬라이드 {n}: 원문(사실 출처)에 없는 숫자 {sorted(extra)}")
        idx = s.get("source")
        idx = [idx] if isinstance(idx, int) else (idx or [])
        if any(not (0 <= i < len(sources)) for i in idx):
            issues.append(f"슬라이드 {n}: 잘못된 출처 번호")
        if s.get("layout", "").startswith("D") and not s.get("stats"):
            issues.append(f"슬라이드 {n}: 수치 레이아웃인데 수치 없음")
        if re.search(r"(수익|매출).{0,6}(보장|확실)|무조건|100%\s*성공|대박|역대급", text):
            issues.append(f"슬라이드 {n}: 과장·수익 보장 표현")
        limit = cfg["review"].get("max_chars_text" if s.get("layout") in LY.TEXT else "max_chars_per_slide")
        chars = len(re.sub(r"\s|\*", "", text))
        if limit and chars > limit:
            issues.append(f"슬라이드 {n}: 글이 많음 ({chars}자 > {limit}) — 한 장 한 메시지")
        if cfg["review"].get("no_action_pages") and s.get("layout") in ("H06", "X01", "X02", "H07"):
            issues.append(f"슬라이드 {n}: 할 일·CTA 장 금지 — 고객이 관심 가질 정보로 교체")
        if cfg["review"].get("no_kicker") and s.get("kicker"):
            issues.append(f"슬라이드 {n}: 작은 라벨(kicker) 사용 — 삭제")
        if prev and s.get("layout") == prev:
            issues.append(f"슬라이드 {n}: 같은 레이아웃 연속({prev}) — 단조로움")
        prev = s.get("layout")
    cov = str((deck.get("cover_stat") or {}).get("value") or "").strip()
    if cov:                                   # DESIGN 0-3: 표지 숫자를 속지 제목에서 되풀이하지 않는다
        again = [n for n, s in enumerate(deck.get("slides", []), 2) if cov in str(s.get("title", "")).replace("**", "")]
        if again:
            issues.append(f"표지 숫자 '{cov}'를 슬라이드 {again} 제목에서 반복 — 새 정보로 교체")

    blob = src_blob.lower()
    risky = [k for k in cfg["risk_keywords"]
             if re.search(rf"\b{re.escape(k.lower())}" if k.isascii() else re.escape(k), blob)]
    if risky:
        issues.append(f"위험 키워드 포함 출처: {risky}")
    low_trust = sorted({it["publisher"] for it in sources if it["trust"] < 4})
    if overflow:
        issues.append(f"텍스트 넘침(슬라이드 {overflow}) — 문장 줄이기 필요")
    min_px = cfg["review"].get("min_font_px")
    if min_px and font_sizes:
        small = sorted(k for k, v in font_sizes.items() if v < min_px)
        if small:
            issues.append(f"작은 글씨({min_px}px 미만) 슬라이드 {small} — 자잘한 텍스트 삭제")

    if off_colors:                            # DESIGN.md 0-2: 색은 브랜드 팔레트 9색만
        issues.append("브랜드 팔레트 밖 색 " + ", ".join(f"슬라이드 {k}: {v}" for k, v in sorted(off_colors.items()))
                      + " — 역할 토큰(--fg·--sub·--surface 등)으로 교체")
    auto_ok = (cfg["review"]["approve_mode"] == "auto_low_risk" and not issues and not low_trust)
    return {"issues": issues, "status": "approved" if auto_ok else "needs_review",
            "low_trust_sources": low_trust}
