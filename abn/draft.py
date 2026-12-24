"""⑤ 초안 작성: Claude 로 카드뉴스 덱(JSON) 생성. API 키가 없으면 오프라인 초안(검수 필수).

편집 관점 = 마케팅: '무슨 일이 있었나'가 아니라 '독자가 얻고 싶은 것(돈·시간·기회·리스크 회피)'으로 가공한다.
사실 관점 = 교차검증: FACT 는 사실 출처([출처 n])에 있는 내용만, 소셜은 '현장 반응'으로만 쓴다."""
import os
from . import layouts as LY, personas as PS

_STR = {"type": "string"}
_SIDE = {"type": "object", "properties": {"label": _STR, "word": _STR, "desc": _STR}}

DECK_TOOL = {
    "name": "submit_deck",
    "description": "완성된 카드뉴스 덱을 제출한다.",
    "input_schema": {
        "type": "object",
        "required": ["title", "subtitle", "caption", "slides"],
        "properties": {
            "hook_angle": {"type": "string", "description": "이번 덱이 독자에게 주는 핵심 이득 한 줄(내부용)"},
            "point": {"type": "string", "description": "독자가 기억할 덱의 결론 한 문장(25자 이내). 마지막 포인트 장의 제목"},
            "target_personas": {"type": "array", "items": {"type": "string"}, "minItems": 2, "maxItems": 4,
                                "description": "이 덱의 대상 독자 페르소나 ID (후보 목록에서 2~4명)"},
            "title": {"type": "string", "description": "표지 훅: 결론 또는 질문 한 문장 22자 이내, **강조** 1곳(레드). '~가지' 같은 목록형 제목 금지. 낚시·과장 금지"},
            "subtitle": {"type": "string", "description": "표지 부제 30자 이내 — 누구를 위한, 무엇을 얻는 덱인지"},
            "tags": {"type": "array", "items": _STR, "maxItems": 4, "description": "표지 키워드 칩(각 6자 이내)"},
            "cover_stat": {"type": "object", "properties": {"value": _STR},
                           "description": "숫자 표지(C08)용 핵심 숫자 하나(예: $2, 3배, 1000만). 출처에 있는 숫자만"},
            "cover_icon": {"type": "string", "description": "표지 아이콘 이름(분할 표지 C09 등)"},
            "caption": {"type": "string", "description": "SNS 캡션: 첫 줄 훅 → 3줄 요약 → 저장·공유 유도 → 해시태그 5개 이하. 400자 이내"},
            "cta_title": {"type": "string", "description": "마지막 장 CTA 문장(선택). 기본: 저장해 두고, 팀에 공유하세요"},
            "actions_title": {"type": "string", "description": "마지막 장 제목 (예: 이번 주 해볼 것) 12자 이내"},
            "actions": {"type": "array", "items": _STR, "minItems": 2, "maxItems": 3,
                        "description": "마지막 장의 할 일 체크리스트, 각 24자 이내. 오늘 바로 할 수 있는 작은 행동"},
            "slides": {
                "type": "array", "minItems": 3, "maxItems": 7,
                "items": {
                    "type": "object",
                    "required": ["layout"],
                    "properties": {
                        "layout": {"enum": LY.SELECTABLE, "description": "레이아웃 ID (카탈로그 참고)"},
                        "gain": {"type": "string", "description": "인사이트 한 줄(24자 이내): 이 정보로 고객이 얻는 것·바꿀 수 있는 것. 사실 반복 금지"},
                        "role": {"enum": ["context", "evidence", "explain", "turn", "point"],
                                 "description": "이야기 속 역할: context(왜 지금·어떤 흐름) / evidence(근거) / explain(앞 근거를 글로 풀이, H09·H10) / turn(반전·조건) / point(결론, 마지막 장·H08)"},
                        "kicker": {"type": "string", "description": "소제목/라벨 12자 이내"},
                        "title": {"type": "string", "description": "슬라이드 제목 24자 이내"},
                        "body": {"type": "string", "description": "본문 2~3문장 150자 이내. 핵심어 **굵게**. 2단(T04)은 \\n 으로 문단 구분"},
                        "bullets": {"type": "array", "items": _STR, "maxItems": 8, "description": "칩(H01·표지) 각 6자 이내, 최대 8개"},
                        "items": {"type": "array", "maxItems": 5, "items": {"type": "object", "properties": {
                            "head": _STR, "text": _STR, "level": {"type": "integer", "minimum": 1, "maximum": 3}}},
                                  "description": "head 10자 이내, text 28자 이내(H09 해설 요점 2~3개), level 은 G07 전용"},
                        "focus": {"type": "integer", "description": "레드로 강조할 항목 번호(0부터). 장당 초점 하나"},
                        "left": _SIDE, "right": _SIDE,
                        "center": {"type": "string", "description": "radial 중심 문구 14자 이내"},
                        "nodes": {"type": "array", "items": _STR, "maxItems": 6, "description": "각 10자 이내"},
                        "steps": {"type": "array", "items": _STR, "maxItems": 4, "description": "각 30자 이내 행동 문장"},
                        "stats": {"type": "array", "maxItems": 5, "items": {"type": "object", "properties": {
                            "value": _STR, "label": _STR, "pct": {"type": "number"}}}, "description": "원문에 있는 숫자만"},
                        "cells": {"type": "array", "items": _STR, "maxItems": 4, "description": "M01: 좌상·우상(강조됨)·좌하·우하"},
                        "axis_x": _STR, "axis_y": _STR,
                        "pct": {"type": "number", "description": "M02 위치 0~100"},
                        "impact": {"type": "string", "description": "N02: 사업 의미 80자 이내"},
                        "action": {"type": "string", "description": "N02: 실행 한 가지 60자 이내"},
                        "keyword": {"type": "string", "description": "하단 영문 소문자 키워드 1~2단어"},
                        "source": {"type": ["integer", "array", "null"], "items": {"type": "integer"},
                                   "description": "근거 [출처 n] 번호(여러 개면 배열). 사실을 말하는 슬라이드는 필수"},
                    },
                },
            },
        },
    },
}

SYSTEM = f"""당신은 사업가 커뮤니티 ABN-i 의 카드뉴스 에디터이자 콘텐츠 마케터다.

[독자 — AI로 사업하는 사람]
AI를 구경하는 사람이 아니라 AI로 돈을 버는(벌려는) 사람이다. 버는 방식에 따라 세 부류다.
- 빌더: AI 제품·서비스를 만들어 판다 → 원가·가격·유통·책임이 바뀌는가
- 사장님: AI로 자기 가게·쇼핑몰·브랜드를 키운다 → 손님이 오는 길·일손·광고비가 바뀌는가
- 대행: AI로 남의 일을 해 주고 돈 받는다(구축·마케팅·교육) → 고객에게 새로 팔 것·일감·납품 기준이 바뀌는가
모든 장은 "이 소식이 대상 독자의 '버는 방식'에 무엇을 바꾸나"에 답한다. 일반 독자용 설명(‘AI란’)은 쓰지 않는다.

[마케팅 관점의 가공]
- 출처 순서대로 요약하지 말고, 독자가 '저장하고 싶을' 이득 중심으로 재구성한다.
- 흐름: 표지 훅 → 왜 지금 중요한가 → 핵심 사실 → 내 사업에 주는 의미 → 따라 할 실행 → 마무리(CTA).
- 첫 본문 슬라이드에서 바로 "그래서 나한테 뭐가 좋은데?"에 답한다.
- 소셜 반응(레딧·X·스레드)이 있으면 "현장에서는 이런 반응" 처럼 공감 장치로 쓴다. 단 사실 근거로 쓰지 않는다.
- 문장은 친한 선배가 말하듯 자연스러운 존댓말(~해요). 번역투·영어 직역·업계 은어 금지. 전문용어는 한 번 풀어쓴다.
- 슬라이드당 메시지 1개. 짧게. 숫자·고유명사는 정확히.
- 레이아웃은 내용 구조에 맞게 고른다(비교→P, 단계→F, 요소 나열→L/R, 숫자→D·G03·G04, 분류→M, 질문→Q03, 날짜→G01, 스펙→G02, 돈의 흐름→G05, 고객 여정→G06, 업무별 영향→G07). 같은 레이아웃을 연달아 쓰지 않는다. 텍스트 장과 그래픽 장을 번갈아 둔다.
- 레드는 장마다 초점 하나(focus)에만 쓴다.

[맥락과 포인트 — 가장 중요]
- 덱마다 독자가 기억할 결론 한 문장(point)을 먼저 정하고, 모든 장이 그 결론을 향하게 쓴다.
- 표지 부제(subtitle)는 표지 숫자·주장의 맥락을 한 줄로 설명한다 (예: "빌더판 · 구글 최신 모델 11월까지 할인가"). 숫자만 있고 무엇의 숫자인지 모르는 표지 금지.
- 첫 본문 장은 role=context: 왜 지금 이 이야기인지, 어떤 흐름인지.
- 가운데는 role=evidence(근거)·turn(반전·조건). 제목은 앞 장과 이어지게 ('대신', '그런데', '그래서' 등). 장 제목만 순서대로 읽어도 이야기가 되어야 한다.
- 맥락·근거·반전 장마다 gain(인사이트 한 줄, 24자 이내) 필수: 이 정보로 고객이 '얻는 것' 또는 '바꿀 수 있는 것'. 사실을 반복하지 말고 의미를 압축한다.
- 본문(body)은 사실 한 줄(30자 이내)로 압축. 제목·숫자·gain 만 읽어도 전달되게. (해설 장 H10 은 예외: 2~3문장)
- 마지막 장은 role=point, layout=H08: 제목 = point 문장, steps = ["얻는 것|…", "바꿀 것|…"] 두 줄로 압축.

[글로 뒷받침하는 해설 장 — role=explain]
- 숫자·그림 장만 이어지면 근거가 얕아 보인다. 정보 6장 이상이면 해설 장을 1~2장 넣는다: 숫자·그림 장 바로 뒤에서 그 근거를 글로 풀어 준다.
- H09 해설 포인트: 제목 + items 2~3개 {{head: 요점 10자 이내, text: 풀이 28자 이내}}. 조건·배경·당사자 입장(반론 포함)을 나눠 보여줄 때.
- H10 해설 단락: 제목 + body 2~3문장(110자 이내). 왜·어떻게를 이야기로 풀 때. 핵심어 1~2곳만 **굵게**(흰색).
- 해설 장도 사실은 [출처]에 있는 것만. 앞 장의 숫자를 되풀이하지 말고, 숫자 뒤의 조건·이유·한계를 쓴다. 추측은 '~할 수 있어요'.
- 해설 장은 '할 일 목록'이 아니다. 독자에게 시키는 말('~하세요' 나열) 대신 사실과 그 의미를 쓴다. gain 은 선택.

[마케팅형 구성 — 나열 금지]
- 표지는 결론이나 질문 한 문장으로 스크롤을 멈추게 한다. 부제는 한 줄(24자 이내).
- 본문은 이야기 흐름: 가장 강한 증거 → 두 번째 증거·함정 → 구조·의미 → 누구에게 어떤 기회. 소식을 순서대로 나열하지 않는다.
- 한 장에 메시지 하나: 제목 20자 이내 + 본문 한 줄(40자 이내). 숫자는 장당 하나, 크게(H02/H03).
- kicker·대괄호 라벨·각주·작은 설명·출처 표기를 쓰지 않는다. 출처는 캡션에 자동으로 붙는다.
- 독자가 '저장할 이유'가 되는 장(큰 숫자·비교·체크리스트)을 반드시 하나 이상 둔다.
- 기본 레이아웃은 H01~H05 와 G05 를 쓴다. 강조(**…**)는 장당 한 곳만. 장마다 icon 하나를 고른다(tag·factory·gavel·chip·coins·doc·megaphone·chat·user·shirt·card·bag·search·robot·spark·shield·store).

[독자 타게팅 — 페르소나]
- 후보 페르소나 중 2~4명을 target_personas 로 고르고, 표지와 모든 장이 그들의 '버는 방식'과 '막힌 것'에 답하게 쓴다.
- 그들이 '저장하게 만드는 정보'(시작일·대상·가격 비교·규정 등)를 덱에 한 장 이상 넣는다.
- 판(세그먼트) 덱이면 target_personas 는 그 판 페르소나 안에서만 고른다.
- 대상 독자에게 의미가 약한 소식은 덱에서 뺀다. 그들이 '싫어하는 것'(예: 개발자 용어)은 피한다.
- 특정 독자에게만 해당하는 장이면 제목·본문에 그 독자를 드러낸다 (예: "AI 서비스 만든다면", "학원이라면").

[사실 규칙 — 교차검증]
- FACT 는 [출처 n] 에 있는 내용만. 원문에 없는 숫자·가격·날짜·인용·수익 예측을 만들지 않는다. 숫자가 없으면 D 레이아웃을 쓰지 않는다.
- 출처끼리 내용이 다르면 공통으로 확인되는 것만 쓰고, 다른 부분은 쓰지 않는다.
- 신뢰도가 primary_only 인 소식은 "○○ 발표에 따르면" 처럼 출처를 밝혀 쓴다.
- 추측은 '~할 수 있어요' 로 FACT 와 구분. 수익 보장·과장·낚시 표현 금지.
- 원문을 길게 옮기지 않는다(저작권).
- 덱은 최대 8장: 표지(시스템) + 정보 slides 최대 7장. '할 일'·'저장/공유' 같은 장은 만들지 않는다(H06·X01 금지). 모든 장은 고객이 관심 가질 정보(사실 + 그 의미)다. 저장 유도는 캡션에서만.

[레이아웃 카탈로그]
{LY.catalog_text()}

반드시 submit_deck 도구로만 답한다."""

# 종류별 편집 브리프: 목적·톤·깊이·권장 흐름이 다르다.
BRIEF = {
    "news": """[종류] AI 뉴스(매일 1덱) — 소식 {n}건
목적: 최근 1~3일 사이 이 판의 독자가 놓치면 안 되는 AI 변화를 '내 돈·내 일' 관점으로 빠르게.
소식이 1건이면 그 소식 하나를 깊게 쓴다: 맥락 → 핵심 사실(숫자) → 해설(조건·배경) → 누구에게 영향 → 해설(왜·어떻게) → 반전·한계 → 포인트.
특성: 시의성·정확성 최우선. 독자와 상관없는 소식(빅테크 내부 사정 등)은 과감히 뺀다.
톤: 간결·건조한 브리핑.
표지: 이번 소식들을 한 문장으로 묶는 결론(예: 기회 n개와 경고 n개).
7장: 맥락(H01) → 근거(H03/H02) → 해설(H09: 조건·배경) → 근거(H02/H04) → 해설(H10: 왜·어떻게) → 반전·조건(H01/H05) → 포인트(H08).""",
    "business": """[종류] AI 비즈니스 인사이트 — 핵심 소식 {n}건을 깊게
목적: AI 시장에서 '돈이 어디로 흐르는지' 를 읽어 사업 판단의 단서를 준다.
특성: 사실은 짧게, 의미는 분명하게. 누가 돈을 내나 / 왜 지금인가 / 작은 회사는 어떻게 응용하나.
숫자(투자액·가격·매출)는 출처에 있는 것만, 크게 하나씩.
톤: 분석적이지만 쉬운 말.
표지: 독자의 오래된 고민을 뒤집는 한 문장(예: 'AI 붙이면 손해'가 바뀌었다).
7장: 맥락(H01: 돈 버는 방식의 변화) → 숫자로 본 변화(H03) → 해설(H09: 숫자 뒤의 조건) → 함정·조건(H02) → 돈의 구조(G05) → 해설(H10: 어떻게 돌아가나) → 포인트(H08).""",
    "domain": """[종류] AI × 도메인 지식 — 업종: {domain}
목적: 이 업종 사장님이 '자기 업무 언어' 로 AI 를 어디에 쓸지 이해하게 한다. 상시 유효(evergreen) 교육 콘텐츠.
특성: 업종 일반 지식(업무 흐름·흔한 고충)과 실제 AI 사례(출처)를 엮는다.
- 업종 일반 지식은 널리 알려진 내용만, 숫자·통계·특정 기업명은 [출처] 또는 [업종 노트] 에 있을 때만.
톤: 그 업종을 잘 아는 친절한 선배. 업계에서 실제 쓰는 말로.
표지: 손님·현장의 변화를 한 문장으로.
7장: 바뀐 흐름(H04, context) → 사례(H01) → 해설(H09: 쓰는 법·한계) → 사례(G05) → 해설(H10: 배경) → 반전·원리(H01) → 포인트(H08).""",
}


def build_prompt(series: str, stories: list[dict], sources: list[dict], domain: str | None, note: str = "",
                 segment: str | None = None) -> str:
    by_story = {}
    for i, s in enumerate(sources):
        by_story.setdefault(s["story"], []).append(i)
    blocks = []
    for k, st in enumerate(stories, 1):
        lines = [f"## 소식 {k} — 신뢰도 {st['confidence']} (독립 매체 {len(st['publishers'])}곳, 화제성 {st.get('buzz', 0)})"]
        for i in by_story.get(st["id"], []):
            it = sources[i]
            lines.append(f"[출처 {i}] {it['publisher']} | {it['published_at'][:10]}\n제목: {it['title']}\n내용: {it['summary'][:700]}")
        for sg in st.get("signals", []):
            lines.append(f"(현장 반응·사실근거 아님) {sg['publisher']} 반응 {sg.get('engagement', 0)}: {sg['title'][:160]}")
        blocks.append("\n".join(lines))
    head = BRIEF[series].format(n=len(stories), domain=domain or "")
    seg = PS.segments().get(segment) if segment else None
    if seg:
        head += (f"\n\n[판] {seg['name']} — 대상: {seg['who']}\n관심사: {seg['focus']}\n"
                 f"이 판의 약속: {seg.get('promise', '')}\n쓰지 않을 것: {seg.get('exclude', '')}\n"
                 "이 판의 독자에게 닿지 않는 이야기는 쓰지 않는다. 표지 부제는 판 이름으로 시작하고, 표지부터 이 독자를 향해 말한다.")
    cands = PS.targets_for(series, stories, domain, segment=segment)
    if cands:
        head += "\n\n[대상 페르소나 후보]\n" + PS.brief(cands)
        ok = {c["id"] for c in PS.in_segment(segment)}        # 판 덱이면 그 판 독자만 보여준다
        for k, st in enumerate(stories, 1):
            hit = [x for x in st.get("personas", []) if x in ok]
            if hit:
                head += f"\n- 소식 {k} 이 닿는 독자: {', '.join(hit)}"
    if note:
        head += f"\n\n[업종 노트 — 운영자 검수 완료, 근거로 사용 가능]\n{note[:3000]}"
    return f"{head}\n\n" + "\n\n".join(blocks)


ACTION_LAYOUTS = ("H06", "X01", "X02", "H07")


def deck_tool(cfg: dict | None = None) -> dict:
    """설정에 맞춘 도구 스키마: 할 일·CTA 장이 금지면 LLM 선택지에서도 뺀다."""
    import copy
    tool = copy.deepcopy(DECK_TOOL)
    if cfg and cfg.get("max_pages"):       # 정보 장수 상한 = 전체 장수 - 표지(- 마지막 장)
        tool["input_schema"]["properties"]["slides"]["maxItems"] = \
            cfg["max_pages"] - (1 if cfg.get("closing", "none") == "none" else 2)
    if cfg and cfg.get("review", {}).get("no_action_pages"):
        lay = tool["input_schema"]["properties"]["slides"]["items"]["properties"]["layout"]
        lay["enum"] = [x for x in lay["enum"] if x not in ACTION_LAYOUTS]
    return tool


def schema_issues(deck: dict, cfg: dict | None = None) -> list[str]:
    """LLM 이 낸 덱이 도구 스키마를 지키는지 (렌더 전 구조 검사)."""
    try:
        import jsonschema
    except ImportError:
        return []
    clean = {k: v for k, v in deck.items() if not k.startswith("_")}
    v = jsonschema.Draft202012Validator(deck_tool(cfg)["input_schema"])
    return [f"스키마: {'/'.join(map(str, e.path)) or '덱'} — {e.message[:80]}" for e in v.iter_errors(clean)][:6]


def _call(cfg: dict, content: str) -> dict:
    import anthropic
    client = anthropic.Anthropic()
    msg = client.messages.create(
        model=cfg["llm"]["model"], max_tokens=cfg["llm"]["max_tokens"], system=SYSTEM,
        tools=[deck_tool(cfg)], tool_choice={"type": "tool", "name": "submit_deck"},
        messages=[{"role": "user", "content": content}],
    )
    for block in msg.content:
        if block.type == "tool_use":
            return block.input
    raise RuntimeError("LLM 이 덱을 반환하지 않음")


def draft_llm(cfg: dict, series: str, stories: list[dict], sources: list[dict], domain: str | None, note: str = "",
              segment: str | None = None) -> dict:
    return _call(cfg, build_prompt(series, stories, sources, domain, note, segment))


def revise_llm(cfg: dict, deck: dict, issues: list[str], series: str, stories: list[dict], sources: list[dict],
               domain: str | None, note: str = "", segment: str | None = None) -> dict:
    """스스로 수정: 검증에서 나온 문제를 돌려주고 고친 덱을 다시 받는다."""
    import json
    prev = {k: v for k, v in deck.items() if not k.startswith("_")}
    content = (build_prompt(series, stories, sources, domain, note, segment)
               + "\n\n[이전 초안]\n" + json.dumps(prev, ensure_ascii=False)
               + "\n\n[검증에서 나온 문제 — 모두 고쳐서 다시 제출. 문제없는 부분은 유지]\n- " + "\n- ".join(issues))
    return _call(cfg, content)


def revise(cfg: dict, deck: dict, issues: list[str], series: str, stories: list[dict], sources: list[dict],
           domain: str | None = None, note: str = "", segment: str | None = None) -> dict | None:
    if deck.get("_offline") or not os.environ.get("ANTHROPIC_API_KEY"):
        return None
    return revise_llm(cfg, deck, issues, series, stories, sources, domain, note, segment)


def draft_offline(series: str, stories: list[dict], sources: list[dict], domain: str | None, label: str) -> dict:
    """API 키 없이 만드는 뼈대 덱. 구조(맥락→근거→포인트)는 규칙대로, 문장은 사람이 채운다."""
    TODO = "(작성 필요)"
    first = {}
    for i, it in enumerate(sources):
        first.setdefault(it["story"], []).append(i)
    slides = [{"role": "context", "layout": "H04", "title": "이번 소식의 흐름",
               "steps": [st["facts"][0]["title"][:10] for st in stories[:3]], "gain": TODO}]
    for k, st in enumerate(stories[:3]):
        idx = first.get(st["id"], [])
        if len(idx) >= 2 and k % 2:          # 교차 확인: 두 매체 요약을 나란히
            a, b = sources[idx[0]], sources[idx[1]]
            slides.append({"role": "evidence", "layout": "H05", "title": st["facts"][0]["title"][:20], "source": idx[:2],
                           "left": {"label": a["publisher"][:12], "desc": a["summary"][:24]},
                           "right": {"label": b["publisher"][:12], "desc": b["summary"][:24]}, "gain": TODO})
        else:
            slides.append({"role": "evidence", "layout": "H01", "title": st["facts"][0]["title"][:20],
                           "body": (sources[idx[0]]["summary"] if idx else "")[:30], "source": idx[:1] or None, "gain": TODO})
    lead = first.get(stories[0]["id"], []) if stories else []
    if len(lead) >= 2:                       # 글로 뒷받침: 매체마다 확인된 내용을 요점으로
        slides.insert(2, {"role": "explain", "layout": "H09", "title": "매체별로 확인된 내용", "source": lead[:3],
                          "items": [{"head": sources[i]["publisher"][:10], "text": sources[i]["summary"][:28]} for i in lead[:3]]})
    slides = slides[:6]
    slides.append({"role": "point", "layout": "H08", "title": "(결론 작성 필요)", "steps": ["얻는 것|" + TODO, "바꿀 것|" + TODO]})
    return {"title": label, "subtitle": domain or label, "caption": f"{label} #AI #ABNi", "point": TODO,
            "slides": slides, "_offline": True}


def draft(cfg: dict, series: str, stories: list[dict], sources: list[dict], domain: str | None = None,
          force_offline: bool = False, note: str = "", segment: str | None = None) -> dict:
    label = cfg["series"][series]["label"]
    if force_offline or not os.environ.get("ANTHROPIC_API_KEY"):
        return draft_offline(series, stories, sources, domain, label)
    return draft_llm(cfg, series, stories, sources, domain, note, segment)
