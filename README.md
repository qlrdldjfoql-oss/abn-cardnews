# ABN-i 작업 저장소

ABN(AI Business Network) 모임의 콘텐츠를 만드는 코드와 결과물이에요.

- **주간 AI 인사이트 PDF**: 매주 금요일 나가는 11쪽짜리 PDF (`output/발행/`)
- **카드뉴스 덱**: 인스타용 1080×1350 카드 (`output/news-*`)
- **명함**: 백홍규 · 심혜수 명함 인쇄 파일 (`output/명함/`)
- **홈페이지 PDF 영역**: abnclub.pages.dev 에 넣을 "주간 AI 인사이트" 다운로드 칸 (`output/abnclub/`)
- **홈페이지 원데이클래스**: abnclub.pages.dev 에 넣을 원데이클래스 허브 & 1/9 웹사이트 만들기 페이지 (`output/abnclub/oneday/`)

## Claude Code로 고치는 법

코드를 몰라도 돼요. Claude에게 말로 부탁하면, Claude가 이 저장소의 `CLAUDE.md` 를 읽고 규칙대로 고쳐요.

1. **초대 수락**: 저장소 주인이 보낸 GitHub 초대(메일 또는 GitHub 알림)를 수락해요. 한 번만 하면 돼요.
2. **Claude Code 열기** (둘 중 편한 것)
   - 웹: https://claude.ai/code 에서 GitHub를 연결하고, 이 저장소(abn-cardnews)를 골라 새 세션을 열어요.
   - 내 컴퓨터: 이 저장소를 내려받은(clone) 폴더에서 Claude Code를 열어요.
3. **말로 부탁하기**, 예를 들면
   - "심혜수 명함 전화번호를 010-0000-0000으로 바꾸고 인쇄용 PDF 다시 만들어줘"
   - "10월 4주 인사이트 PDF 3쪽 제목을 더 짧게 고쳐줘"
   - "다음 주 인사이트 PDF 원고를 이번 주 형식으로 새로 만들어줘"
4. **확인하고 올리기**: Claude가 보여 주는 미리보기를 보고 괜찮으면 "올려줘"라고 해요. 바로 반영돼요(따로 승인 없음).

## 알아 둘 것

- 카드뉴스 배경 사진 묶음은 이 저장소에 없어요. 사진이 필요한 덱은 사진 자리가 어두운 빈 판으로 나와요.
- 이 저장소는 공개예요. 명함 파일의 연락처도 누구나 볼 수 있어요.
- 폰트는 모두 무료 상업용이에요. 출처와 라이선스는 `assets/fonts/LICENSES.md` 에 있어요.

## ABN 홈페이지 고치기

홈페이지 사본은 같은 저장소의 `gh-pages` 가지에 있어요. 주소는 https://qlrdldjfoql-oss.github.io/abn-cardnews/ 이고, 그 가지에서 고쳐 올리면 1~2분 뒤 반영돼요. 원래 주소(abnclub.pages.dev)는 그대로예요.
