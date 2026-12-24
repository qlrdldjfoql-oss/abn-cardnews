"""51개 레이아웃 갤러리: 샘플 내용(실제 기사 아님)으로 전부 렌더링하고 텍스트 넘침을 검사한다.
    python scripts/gallery.py   →  output/_gallery/<ID>.png + sheet_N.png + GALLERY.md"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from abn import config, layouts as LY, render as R

cfg = config.load()
ITEMS = [{"publisher": "Sample Lab", "url": "https://example.com/a", "title": "t", "summary": "s", "published_at": "2026-10-12", "trust": 5}]
LR = {"label": "기존 방식", "word": "Manual", "desc": "반복 문의와 수작업 응대에 하루가 쪼개지는 운영"}
RR = {"label": "AI 활용", "word": "Assisted", "desc": "반복은 맡기고 단골과 상품에 집중하는 운영"}
IT = [{"head": "문의 응대", "text": "자주 묻는 질문 초안을 AI가 먼저 써요"}, {"head": "상품 설명", "text": "사진 한 장으로 설명문을 만들어요"},
      {"head": "재고 예측", "text": "지난 판매 흐름으로 발주량을 가늠해요"}, {"head": "리뷰 분석", "text": "불만 키워드를 한눈에 모아요"}]
NODES = ["고객 문의 응대", "상품 설명 작성", "재고·발주 예측", "리뷰 분석", "프로모션 기획"]
STEPS = ["자주 받는 문의 10개를 적어요", "AI에게 답변 초안을 맡겨요", "일주일 써 보고 틀린 답을 고쳐요", "잘 된 답만 템플릿으로 저장해요"]
BASE = {"title": "AI 가 바꾸는 소매 현장", "kicker": "KEY POINT", "body": "상점 운영자가 **고객 질문에 답하는 AI 도우미**를 직접 붙일 수 있게 됐어요.\n결제 단계 자동화도 함께 지원돼서, 작은 가게도 바로 써볼 수 있어요.",
        "keyword": "retail ai", "left": LR, "right": RR, "center": "소매·커머스\n핵심 업무", "nodes": NODES, "steps": STEPS[:3], "items": IT,
        "stats": [{"value": "3배", "label": "응답 속도 (샘플)", "pct": 72}, {"value": "42%", "label": "자동 처리 비율", "pct": 42}, {"value": "12분", "label": "평균 대기", "pct": 20}],
        "cells": ["빠르게 시작\n효과 큼", "천천히 시작\n효과 큼", "빠르게 시작\n효과 작음", "천천히 시작\n효과 작음"],
        "axis_x": "도입 난이도", "axis_y": "사업 효과", "pct": 68, "impact": "반복 문의가 많은 소규모 상점은 응대 시간을 줄일 수 있어요.", "action": "가장 자주 받는 질문 1개의 답변을 AI로 다듬어 보세요.",
        "bullets": ["무료 구독하기"]}
OVR = {
 "Q01": {"title": "작은 가게일수록 반복 업무가 가장 큰 적이에요", "body": "— 샘플 인터뷰 / 소매업 대표"},
 "Q02": {"title": "AI 에이전트", "body": "사람이 시킨 목표를 스스로 여러 단계로 나눠 **끝까지 처리**하는 프로그램이에요."},
 "Q03": {"title": "작은 가게도 AI 도입이 가능할까요?", "body": "네, **문의 응대처럼 작은 업무 하나**부터 시작하면 부담이 적어요."},
 "P04": {"left": {"label": "기회", "desc": "응대 시간이 줄어요|야간 문의도 받아요|사람은 상담에 집중해요"}, "right": {"label": "주의", "desc": "틀린 답변 위험|개인정보 입력 금지|초기 세팅 시간"}},
 "P05": {"left": {"label": "수작업"}, "right": {"label": "AI 활용"}, "items": [{"head": "응대", "text": "하루 2시간|20분"}, {"head": "설명문", "text": "건당 15분|건당 3분"}, {"head": "재고", "text": "감으로 발주|판매 흐름 반영"}]},
 "R03": {"nodes": ["고객 데이터", "AI 기술", "현장 경험"], "center": "우리 가게\n기회"},
 "R04": {"nodes": ["문의 응대", "상품 등록", "재고·발주", "마케팅"], "center": ""},
 "F02": {"steps": ["문의 정리", "초안 생성", "검수", "게시"]},
 "F04": {"steps": STEPS},
 "F05": {"steps": ["고객 질문 수집", "AI 초안 작성", "사람이 최종 확인", "고객에게 답변"]},
 "L03": {"items": IT}, "L04": {"items": IT[:3]},
 "N03": {"items": [{"head": "기업용 에이전트 API 공개", "text": "반복 업무를 이어서 처리"}, {"head": "쇼핑 도우미 출시", "text": "상점이 직접 설정 가능"}, {"head": "물류 로봇 플랫폼 발표", "text": "창고 자동화 확대"}]},
 "N04": {"items": [{"head": "10.12", "text": "에이전트 API 발표"}, {"head": "10.13", "text": "쇼핑 도우미 공개"}, {"head": "10.15", "text": "물류 로봇 플랫폼 공개"}]},
 "M03": {"items": [{"head": "목표"}, {"head": "전략"}, {"head": "실행 과제"}, {"head": "일일 업무"}]},
 "M04": {"items": [{"head": "방문 1,000"}, {"head": "문의 300"}, {"head": "구매 90"}, {"head": "재구매 30"}]},
 "M02": {"left": {"word": "수작업"}, "right": {"word": "완전 자동"}, "title": "지금 우리 가게는 어디쯤?"},
 "X02": {"title": "다음 주에도 중요한 변화만 골라 드릴게요", "body": "화·금 아침, 사업에 쓸 수 있는 AI 소식", "bullets": ["무료 구독하기"]},
 "X04": {"title": "당신이 한 말이,\n당신에게 돌아옵니다."},
 "T06": {"title": "ABN-i", "body": "AI 는 일을 없애기보다 **내가 집중할 일을 남기는** 도구에 가까워요."},
 "G01": {"title": "이번 주 AI 흐름", "items": [{"head": "10.12 월", "text": "자체 AI 칩 공개"}, {"head": "10.13 화", "text": "새 모델 정식 출시"}, {"head": "10.13 화", "text": "정부 예산안 확대"}, {"head": "10.14 수", "text": "주 정부 소송 제기"}], "focus": 3, "body": ""},
 "G02": {"title": "새 모델 한눈에", "kicker": "SPEC", "items": [{"head": "출시", "text": "10월 13일 정식 제공"}, {"head": "대상", "text": "유료 API 이용자"}, {"head": "가격", "text": "입력 $2 · 출력 $10 (할인가)"}, {"head": "강점", "text": "긴 작업 — 코드 이전·리서치"}], "focus": 2, "body": "**할인 기간**에 시험해 보는 게 비용 부담이 가장 적어요."},
 "G03": {"title": "8개 주가 소송", "stats": [{"value": "8", "label": "각 주 법원에 따로 제기"}], "bullets": ["아이오와", "캔자스", "네브래스카", "웨스트버지니아", "아칸소", "애리조나", "아이다호", "몬태나"], "body": "핵심 주장은 **미성년자 보호** 소홀이에요."},
 "G04": {"title": "작은 모델 가격, 10분의 1", "stats": [{"value": "$1", "label": "이전 모델 입력"}, {"value": "$0.10", "label": "새 모델 입력"}], "pct": 10, "body": "출력도 **$5 → $0.50** 으로 내려갔어요."},
 "G05": {"title": "새 돈줄: 이미지 광고", "kicker": "BUSINESS MODEL", "nodes": ["광고주", "AI 서비스", "사용자"], "steps": ["광고비", "무료 이미지 + 광고"], "body": "무료 사용자를 **광고로 수익화**하는 구조예요."},
 "G06": {"title": "AI 가 끼어드는 쇼핑 흐름", "kicker": "JOURNEY", "left": {"label": "손님"}, "right": {"label": "AI"}, "items": [{"head": "원하는 걸 말해요", "text": "조건에 맞는 상품 찾기"}, {"head": "입어 보고 싶어요", "text": "사진으로 가상 착용"}, {"head": "찜해 둘게요", "text": "관심 상품 저장"}, {"head": "살게요", "text": "대화 안에서 결제"}], "focus": 1, "body": ""},
 "G07": {"title": "가게 업무, AI 영향 지도", "kicker": "WORK MAP", "items": [{"head": "상품 등록", "text": "사진·설명 정리", "level": 3}, {"head": "고객 문의", "text": "반복 질문 초안", "level": 3}, {"head": "가게 디자인", "text": "말로 화면 수정", "level": 2}, {"head": "광고 소재", "text": "사진 → 영상", "level": 2}, {"head": "배송·재고", "text": "아직 사람 몫", "level": 1}], "body": ""},
}
LABELS = {"title": "AI 가 바꾸는 소매 현장"}
ids = list(LY.L)
out = Path("output/_gallery"); out.mkdir(parents=True, exist_ok=True)
slides = []
for i in ids:
    if i.startswith("C") or i == "X03":
        continue
    d = {**BASE, **OVR.get(i, {}), "layout": i, "type": "story"}
    if i in ("D02",): d["stats"] = BASE["stats"][:2]
    if i in ("D01", "D04"): d["stats"] = BASE["stats"][:1]
    if i == "D03": d["stats"] = [{"value": f"{p}%", "label": l, "pct": p} for l, p in (("A 사", 72), ("B 사", 55), ("C 사", 31), ("D 사", 18))]
    slides.append(d)
deck = {"title": "소매·커머스, AI 가 바꾸는 한 주", "subtitle": "작은 가게도 오늘 시작할 수 있는 3가지", "caption": "", "slides": slides, "tags": ["소매", "자동화", "AI"]}
bad = []
total = 0
# 표지 6종은 각각 따로 렌더, 본문 레이아웃은 한 덱으로 렌더
for c in LY.COVERS:
    html = R.render_html({**deck, "slides": []}, ITEMS, "도메인 인사이트 · 소매·커머스", "dark", "2026W42", cfg, cover=c)
    files, over = R.render_png(html, out / f"_c_{c}")
    (out / f"{c}.png").write_bytes(files[0].read_bytes()); total += 1
html = R.render_html(deck, ITEMS, "도메인 인사이트 · 소매·커머스", "dark", "2026W42", cfg)
files, over = R.render_png(html, out / "_body")
for n, d in enumerate(slides, 1):   # files[0] 은 표지
    (out / f"{d['layout']}.png").write_bytes(files[n].read_bytes()); total += 1
    if n + 1 in over: bad.append(d["layout"])
(out / "X03.png").write_bytes(files[-1].read_bytes()); total += 1
print("rendered", total, "| overflow:", bad)
