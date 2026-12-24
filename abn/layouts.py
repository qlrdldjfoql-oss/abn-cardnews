"""레이아웃 카탈로그: 기본 52종 + 그래픽 7종 + 마케팅형 25종(C07~C17·H01~H15) = 85종 (DESIGN.md). 슬라이드 JSON 의 `layout` 에 ID 를 넣으면 된다.
필드 이름은 계열마다 달라도 공통 어휘(title/kicker/body/bullets/items/left/right/center/nodes/steps/stats/cells)만 쓴다."""

# id: (family, 이름, 언제 쓰나, 필요한 필드)
L = {
 # ── COVER (표지: 시스템이 주차별로 순환 배정)
 "C01": ("cover", "중앙 바 표지", "기본 표지", "title, body"),
 "C02": ("cover", "좌하단 큰 제목", "강한 메시지 표지", "title, body"),
 "C03": ("cover", "거대 호수 표지", "시리즈·회차 강조", "title, body"),
 "C04": ("cover", "박스 프레임 표지", "정리·리포트 느낌", "title, body"),
 "C05": ("cover", "분할 + 태그 표지", "주제 키워드 여러 개", "title, body, bullets(태그)"),
 "C06": ("cover", "원형 표지", "부드러운 인상", "title, body"),
 "C07": ("cover", "훅 표지", "결론·질문 한 문장으로 시선 잡기 (마케팅형 기본)", "title(**강조 1곳**), body(한 줄)"),
 "C08": ("cover", "숫자 표지", "핵심 숫자 하나로 시선 (AI 뉴스 기본)", "cover_stat{value}, title, body"),
 "C09": ("cover", "분할 표지", "위 절반 디더링 텍스처/사진 + 아래 제목", "title, body, cover_icon, cover_photo(선택)"),
 "C10": ("cover", "타이포 표지", "화면을 채우는 큰 제목 + 모서리 구체 (비즈니스 기본)", "title, body"),
 "C11": ("cover", "말풍선 표지", "질문·대화형 제목 (도메인 기본)", "title, body"),
 "C12": ("cover", "계단 블록 표지", "실버·검정·레드 블록이 계단처럼 오르고 레드 블록에 핵심 숫자", "cover_stat{value}, title, body"),
 "C13": ("cover", "세로 단어 표지", "검정 2/3 + 레드 띠에 세로 영문 단어", "cover_word, cover_stat{value}, title, body"),
 "C14": ("cover", "반쪽 사진 표지", "위 절반 듀오톤 사진 + 경계를 가로지르는 큰 영문 단어", "cover_word, title, body (사진은 라이브러리 자동)"),
 "C15": ("cover", "섹션 번호 표지", "오른쪽 위 큰 영문 단어 + (.호수), 아래 제목과 두 줄 라벨", "cover_word, title, body"),
 "C16": ("cover", "레드 면 표지", "레드 전면 + 큰 제목 + 아래 큰 흰 숫자(강조는 검정)", "cover_stat{value}, title, body"),
 "C17": ("cover", "가격표 표지", "제목 + 가격표 카드(새 줄 하나만 레드) + 부제", "cover_rows[{label, value, tag?, on?}], cover_rows_cap[2], title, body"),
 # ── TEXT (문장 중심)
 "T01": ("text", "중앙 선언문", "한 문장 핵심 메시지", "title, body"),
 "T02": ("text", "번호 배지 + 본문", "사실 설명(FACT)", "title, body, kicker"),
 "T03": ("text", "좌측 큰 헤드라인", "주장·결론", "title, body"),
 "T04": ("text", "2단 문단", "설명이 두 갈래일 때(body 를 줄바꿈으로 분리)", "title, body(2문단)"),
 "T05": ("text", "거대 번호 + 본문", "순서형 포인트", "title, body"),
 "T06": ("text", "강조 중앙 문단", "핵심어 강조", "body(**굵게**)"),
 # ── QUOTE
 "Q01": ("quote", "인용문", "발표 문구·핵심 인용", "title(인용), body(화자·맥락)"),
 "Q02": ("quote", "용어 정의", "새 개념 설명", "title(용어), body(뜻)"),
 "Q03": ("quote", "Q&A", "독자 질문에 답할 때", "title(질문), body(답)"),
 # ── COMPARE
 "P01": ("compare", "A/B 박스 비교", "기존 vs 새 방식", "left/right{label,word,desc}"),
 "P02": ("compare", "위아래 VS", "두 선택지 대결", "left/right{label,word,desc}"),
 "P03": ("compare", "Before → After", "변화 전후", "left/right{label,word,desc}"),
 "P04": ("compare", "장단점 2열", "장점/단점·기회/리스크", "left/right{label,desc('|' 로 항목 구분)}"),
 "P05": ("compare", "비교 표", "항목별 A/B", "left/right{label}, items[{head,text('A|B')}]"),
 # ── RADIAL
 "R01": ("radial", "원형 배치", "업무 영역·접점 4~6개", "center, nodes"),
 "R02": ("radial", "허브 & 스포크", "중심 개념에서 뻗는 요소", "center, nodes"),
 "R03": ("radial", "벤 다이어그램", "3요소의 교집합", "center, nodes(3)"),
 "R04": ("radial", "동심원", "단계적 확장·층위", "nodes(안→밖)"),
 # ── FLOW
 "F01": ("flow", "세로 단계", "실행 3~4단계", "steps"),
 "F02": ("flow", "가로 원 단계", "짧은 프로세스", "steps(3~4, 각 18자 이내)"),
 "F03": ("flow", "지그재그 타임라인", "시간순 전개", "steps"),
 "F04": ("flow", "계단형 성장", "단계적 상승", "steps"),
 "F05": ("flow", "화살표 카드 흐름", "입력→처리→결과", "steps"),
 # ── LIST
 "L01": ("list", "번호 리스트", "순위·요점 3~5개", "items{head,text}"),
 "L02": ("list", "체크리스트", "점검 항목", "items{head,text}"),
 "L03": ("list", "2×2 카드", "4가지 요소", "items(4){head,text}"),
 "L04": ("list", "3열 카드", "3가지 요소", "items(3){head,text}"),
 "L05": ("list", "아코디언 행", "항목+부연", "items{head,text}"),
 # ── DATA (숫자는 원문에 있는 것만!)
 "D01": ("data", "거대 수치", "핵심 숫자 1개", "stats[{value,label}], body"),
 "D02": ("data", "수치 2개 대비", "숫자 2개", "stats(2)"),
 "D03": ("data", "가로 막대", "상대 크기 비교", "stats[{value,label,pct}]"),
 "D04": ("data", "도넛 퍼센트", "비율 1개", "stats[{value,label,pct}]"),
 "D05": ("data", "수치 3열", "숫자 3개", "stats(3)"),
 # ── NEWS
 "N01": ("news", "헤드라인 카드", "뉴스 1건 소개", "title, body, kicker"),
 "N02": ("news", "FACT·IMPACT·ACTION", "뉴스 + 사업 의미 + 실행 한 장", "body(FACT), impact, action"),
 "N03": ("news", "헤드라인 3줄", "이번 주 뉴스 요약", "items(3){head,text}"),
 "N04": ("news", "날짜 타임라인", "경과·일정", "items{head(날짜),text}"),
 "N05": ("news", "뉴스 2분할", "소식 두 개를 한 장에 (6장 제한)", "left/right{label(라벨),word(제목),desc(본문)}, stats(0~2), focus"),
 # ── MATRIX
 "M01": ("matrix", "2×2 매트릭스", "유형 분류", "axis_x, axis_y, cells(4)"),
 "M02": ("matrix", "스펙트럼", "양극 사이 위치", "left/right{word}, pct, body"),
 "M03": ("matrix", "피라미드", "위계·우선순위", "items{head}"),
 "M04": ("matrix", "깔때기", "단계별 좁아지는 흐름", "items{head}"),
 # ── CLOSE
 "X01": ("close", "액션 체크", "오늘 해볼 실행", "title, steps 또는 body"),
 "X02": ("close", "구독 CTA", "마무리 행동 유도", "title, body, bullets[0](버튼 문구)"),
 "X03": ("close", "출처 + 슬로건", "마지막 장(시스템 자동)", "-"),
 "X04": ("close", "슬로건 단독", "브랜드 마무리", "title"),
 # ── HERO (마케팅형: 한 장 한 메시지, 본문 34px 이상, 라벨·각주 없음)
 "H01": ("hero", "큰 문장", "핵심 주장 한 문장", "title(**강조**), body(한 줄)"),
 "H02": ("hero", "큰 숫자", "숫자 하나로 시선", "stats[0].value, title, body(한 줄)"),
 "H03": ("hero", "큰 변화", "이전 → 이후 (가격 등)", "stats[2]{value,label}, title, body"),
 "H04": ("hero", "3단계 그림", "흐름·과정 3단계", "steps(3, 각 8자 이내), title, body"),
 "H05": ("hero", "큰 대비", "A vs B 두 줄 비교", "left/right{label, desc('|' 2~3개)}, title"),
 "H06": ("hero", "할 일 체크", "오늘 할 일 3개", "steps(3, 각 16자 이내), title"),
 "H07": ("hero", "저장·공유 CTA", "마지막 장(시스템 자동)", "title, body"),
 "H08": ("hero", "포인트 장", "덱의 결론 — 마지막 장, 레드 면 (role=point)", "title(포인트 한 문장), steps(그 결과 2~3줄)"),
 # ── TEXT (글로 뒷받침하는 해설 장: 앞 장의 숫자·그림을 글로 풀어 준다, role=explain)
 "H09": ("hero", "해설 포인트", "앞 장의 근거를 2~3개 요점으로 풀이 (조건·배경·입장)", "title, items[{head(10자 이내), text(28자 이내)}] 2~3"),
 "H10": ("hero", "해설 단락", "앞 장의 근거를 짧은 글 한 단락으로 (왜·어떻게)", "title, body(2~3문장 110자 이내, 핵심어 **굵게**=흰색)"),
 "H11": ("hero", "스펙 표", "조건·스펙·규정을 표로 (왼쪽 정렬)", "title, items[{head(8자 이내), text(20자 이내)}] 3~4, focus, gain"),
 "H12": ("hero", "숫자 3열", "숫자 3개를 세로선 위에 계단처럼", "title, stats(3){value,label}, focus, gain"),
 "H13": ("hero", "계단 블록", "3단계·3요소를 실버·검정·레드 블록으로", "title, items(3){head(8자 이내), text(16자 이내)}, gain"),
 "H14": ("hero", "인용", "발표·인터뷰 한마디를 크게 (왼쪽 정렬)", "title(인용문, **강조**), body(누가·어디서)"),
 "H15": ("hero", "막대 비교", "수치 2~4개를 막대 높이로", "title, stats[{value,label,pct(0~100 높이)}], focus, body, gain"),
 # ── GRAPHIC (디자인 규칙 v1 기반 그래픽 레이아웃, DESIGN.md)
 "G01": ("graphic", "주간 눈금", "이번 주 소식을 날짜 위에", "items[{head(날짜),text}] 3~5, focus"),
 "G02": ("graphic", "스펙 시트", "제품·모델 핵심 정보 표", "items[{head(항목),text(값)}] 3~5, focus, body"),
 "G03": ("graphic", "숫자 + 태그", "개수와 그 목록(예: 8개 주)", "stats[0], bullets(태그), body"),
 "G04": ("graphic", "가격 비교", "이전→이후 가격·수치 변화", "stats[2](이전,이후), pct(이후/이전 %), body"),
 "G05": ("graphic", "돈의 흐름", "주체 사이 돈·서비스 이동", "nodes(2~4 주체), steps(화살표 라벨), focus, body"),
 "G06": ("graphic", "두 줄 여정", "손님 행동과 AI 역할 나란히", "left.label, right.label, items[{head(손님),text(AI)}] 3~4"),
 "G07": ("graphic", "업무 지도", "업무별 AI 영향 정도", "items[{head,text,level(1~3)}] 3~5"),
}
FAMILY = {k: v[0] for k, v in L.items()}
LEGACY = {"cover": "C01", "story": "T02", "point": "T03", "action": "X01", "compare": "P01",
          "cycle": "R01", "flow": "F01", "outro": "X03"}
COVERS = [k for k in L if k.startswith("C")]
HERO = [k for k in L if k.startswith("H")]
# 핵심 10종 (가장 자주 쓰는 메인 레이아웃)
MAIN10 = ["C01", "T02", "N02", "P01", "R01", "F01", "L03", "D01", "M01", "X01"]
GRAPHIC = [k for k in L if k.startswith("G")]
TEXT = ("H09", "H10")                                                              # 글로 뒷받침하는 해설 장
SELECTABLE = [k for k in L if not k.startswith("C") and k not in ("X03", "H07")]   # LLM 이 고를 수 있는 것


def catalog_text() -> str:
    return "\n".join(f"- {k} {v[1]}: {v[2]} (필드: {v[3]})" for k, v in L.items() if k in SELECTABLE)
