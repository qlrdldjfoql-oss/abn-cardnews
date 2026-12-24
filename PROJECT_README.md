# ABN-i 카드뉴스 자동 발행

1080×1350 카드뉴스를 발행한다. **AI 뉴스는 매일 1덱**이고, 판이 하루씩 돌아간다(빌더판 → 사장님판 → 대행판, 판마다 3일 주기).
**AI 비즈니스 인사이트**와 **AI × 도메인 지식**은 2일마다 번갈아 1덱이다(종류마다 4일 주기). 수집은 매일 한다. `python -m abn schedule`로 다가오는 일정을 볼 수 있다.

| 날짜(예) | 금 16 | 토 17 | 일 18 | 월 19 | 화 20 | 수 21 | 목 22 |
|---|---|---|---|---|---|---|---|
| AI 뉴스 | 빌더판 | 사장님판 | 대행판 | 빌더판 | 사장님판 | 대행판 | 빌더판 |
| 인사이트 | 비즈니스 | | 도메인 | | 비즈니스 | | 도메인 |
디자인은 블랙 배경 · 화이트 텍스트 · 레드 포인트이고, 레이아웃은 74종, 시안은 base·A(HUD)·B(Orbit)·C(Editorial)이다. 규칙은 `DESIGN.md`에 있다.
덱은 **최대 8장**(표지 + 정보 7)이다. 숫자·그림 장 뒤에는 글로 뒷받침하는 해설 장(H09·H10)이 들어간다. 할 일·CTA 장은 없고, 저장 유도와 출처는 캡션에 있다. 빌드할 때마다 `output/<id>/preview.png` 미리보기가 생긴다.
독자는 **AI로 사업하는 사람** 10명이고, AI로 돈을 버는 방식에 따라 세 판으로 나눈다(`personas.yaml`).
**빌더판**은 AI 제품을 만들어 파는 사람, **사장님판**은 AI로 자기 가게·쇼핑몰·브랜드를 키우는 사람, **대행판**은 AI로 남의 일(구축·마케팅·교육)을 해 주고 돈 버는 사람이다.
AI 뉴스는 세 판을 하루씩 돌아가며 발행한다(`series.news.rotate_editions`, 끄면 매일 세 판 모두).

| 종류 | 목적 | 범위 | 선별 가중치 | 교차검증 |
|---|---|---|---|---|
| AI 뉴스 (매일) | 놓치면 안 될 변화를 빠르게 | 3일 안의 새 소식, 1~3건 (교차확인은 7일 창) | 최신성·화제성·교차보도·판 독자 | 매체 2곳+ (공식 단독은 검수) |
| AI 비즈니스 인사이트 | 돈의 흐름·비즈니스 모델 | 14일, 1~2건 깊게 | 투자·가격·매출 키워드 | 동일 + 숫자는 원문만 |
| AI × 도메인 지식 | 업종 언어로 AI 활용 | 30일, 업종 순환 | 해당 업종 관련도 | 단일 출처 허용(검수), 업종 노트 활용 |

## 흐름
1. **수집** — 공식 블로그 RSS + 구글 뉴스(다양한 매체) = 사실 출처 / 레딧·X·스레드 = 화제성 신호
2. **교차검증** — 같은 소식을 스토리로 묶어 등급화
   `verified`(독립 매체 2곳+) · `primary_only`(공식 1차 출처만, 검수 표시) · `single`(제외) · `rumor`(소셜만, 항상 제외)
3. **선별** — 점수 = 출처 신뢰·최근성·사업 키워드 + 교차 매체 수 + 소셜 화제성
4. **초안(Claude)** — 마케팅 관점: 훅 → 왜 중요 → 핵심 → 내게 의미 → 실행 → CTA. 내용에 맞는 레이아웃을 51종 중 선택
5. **검증** — 사실 출처에 없는 숫자, 과장 표현, 같은 레이아웃 연속, 교차검증 미달, 텍스트 넘침 → `needs_review`
6. **승인 → 발행** — `output/<id>/01.png…`, `caption.txt`, `meta.json` → `site/` 아카이브

## 사용
    pip install -r requirements.txt
    export ANTHROPIC_API_KEY=...       # 없으면 오프라인 초안(검수 필수)
    python -m abn run                  # auto: 오늘 순번의 뉴스 판 + (2일마다) 비즈니스/도메인
    python -m abn run --series news --segment S2   # 판 지정
    python -m abn run --series business --force
    python -m abn build issues/2026-10-16-news-s1.json   # 리서치 덱 빌드 (issues/README.md)
    python -m abn schedule -n 7        # 7일치 일정
    python -m abn list
    python -m abn approve <id> && python -m abn publish <id>
    python -m abn unpublish <id>       # 롤백
    python -m abn ig-queue ../abn-instagram <id>… [--approve]   # 인스타 게시 대기열로(JPEG·캡션·대체 텍스트) — instagram/README.md

## 소셜 API (선택, 없으면 해당 출처만 건너뜀)
| 출처 | 환경변수 | 비고 |
|---|---|---|
| Reddit | REDDIT_CLIENT_ID / SECRET | 없으면 공개 RSS(추천수 없음) |
| X | X_BEARER_TOKEN | API v2 recent search, 유료 플랜 |
| Threads | THREADS_ACCESS_TOKEN | Meta 앱 심사 + keyword_search 권한 |
스크래핑은 하지 않음(약관·차단 위험). 소셜 글은 사실 근거로 쓰지 않고 "현장 반응"으로만 사용.

## 이번 주 발행분 (2026-10-16, No.01)
`issues/2026-10-16-*.json` → `output/news-s1|news-s2|news-s3|business|domain-20261016/`
시안 비교: `python scripts/concepts.py issues/2026-10-16-business.json` → `output/_concepts/`

## 메인 레이아웃 10
C01 중앙 바 표지 · T02 번호 배지+본문 · N02 FACT·IMPACT·ACTION · P01 A/B 박스 비교 · R01 원형 배치 ·
F01 세로 단계 · L03 2×2 카드 · D01 거대 수치 · M01 2×2 매트릭스 · X01 액션 체크
전체 목록: `abn/layouts.py`
