"""디자인 확인용: LLM 없이 손으로 쓴 샘플 덱을 렌더링한다. (실제 기사 아님)"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from abn import config, render as R

cfg = config.load()
items = [{"publisher": "Sample Lab", "url": "https://example.com/a", "title": "t", "summary": "s", "published_at": "2026-10-12", "trust": 5},
         {"publisher": "Sample Corp", "url": "https://example.com/b", "title": "t", "summary": "s", "published_at": "2026-10-13", "trust": 5}]
insight = {"title": "소매·커머스, AI 가 바꾸는 한 주", "subtitle": "작은 가게도 오늘 시작할 수 있는 3가지", "caption": "", "slides": [
  {"type": "story", "kicker": "FACT", "title": "AI 쇼핑 도우미가 상점에 들어왔어요", "body": "상점 운영자가 **고객 질문에 답하는 AI 도우미**를 직접 붙일 수 있게 됐어요. 결제 단계 자동화도 함께 지원돼요.", "source": 0, "keyword": "commerce"},
  {"type": "compare", "title": "‘Manual Retail’", "left": {"label": "live by default", "word": "Noise", "desc": "반복 문의와 수작업 응대에 하루가 쪼개지는 운영"}, "right": {"label": "run with AI", "word": "Signal", "desc": "반복은 맡기고 단골과 상품에 집중하는 운영"}, "body": "AI 는 일을 없애기보다 **내가 집중할 일을 남기는** 도구에 가까워요.", "keyword": "intentional retail"},
  {"type": "cycle", "title": "AI 가 바꾸는 소매 업무 영역", "kicker": "5가지 접점", "center": "소매·커머스\n핵심 업무", "nodes": ["고객 문의 응대", "상품 설명 작성", "재고·발주 예측", "리뷰 분석", "프로모션 기획"], "keyword": "touchpoints"},
  {"type": "point", "kicker": "주의할 점", "title": "자동화 전에 이것부터 확인해요", "body": "AI 응답이 **잘못된 가격·정책**을 말하면 신뢰를 잃어요. 처음엔 사람이 확인하는 단계를 남겨두세요.", "bullets": ["환불·가격 안내는 직접 검수", "고객 개인정보 입력 금지"], "keyword": "caution"},
  {"type": "flow", "title": "이번 주 시작하는 3단계", "steps": ["자주 받는 문의 10개를 적어요", "AI 도우미에 답변 초안을 만들게 해요", "일주일 써 보고 틀린 답을 고쳐요"], "keyword": "start small"},
  {"type": "action", "kicker": "ACTION", "title": "오늘 해볼 한 가지", "body": "지난 한 달 고객 문의 중 **가장 많이 반복된 질문 1개**의 답변을 AI 로 다듬어 보세요.", "keyword": "action"}]}
bignews = {"title": "이번 주 AI 빅뉴스 3", "subtitle": "사업가가 알아야 할 변화만 골랐어요", "caption": "", "slides": [
  {"type": "story", "kicker": "FACT", "title": "기업용 워크플로 에이전트 공개", "body": "여러 단계의 업무를 **스스로 이어서 처리**하는 에이전트 API 가 기업 고객에게 열렸어요.", "source": 0, "keyword": "agents"},
  {"type": "point", "kicker": "사업 의미", "title": "반복 업무를 가진 팀부터 영향", "body": "견적·정산처럼 **순서가 정해진 업무**가 많은 중소기업이 먼저 효과를 볼 수 있어요.", "source": 0, "keyword": "impact"},
  {"type": "action", "kicker": "ACTION", "title": "이번 주 해볼 한 가지", "body": "팀에서 **매주 반복되는 업무 1개**를 골라 단계를 글로 적어 보세요.", "keyword": "action"}]}
for name, deck, theme, label in (("insight", insight, "dark", "도메인 인사이트 · 소매·커머스"), ("bignews", bignews, "dark", "AI 빅뉴스")):
    html = R.render_html(deck, items, label, theme, "2026W42", cfg)
    files, over = R.render_png(html, Path("output") / f"_demo_{name}")
    print(name, len(files), "overflow:", over)
