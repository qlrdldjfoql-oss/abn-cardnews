# ABN 홈페이지 사본 — 고치는 법 (Claude Code용)

이 가지(`gh-pages`)가 곧 홈페이지다. 고치고 푸시하면 1~2분 뒤 **https://qlrdldjfoql-oss.github.io/abn-cardnews/** 에 반영된다.
원래 주소 `abnclub.pages.dev` 는 그대로 있다(원본 코드는 이 저장소에 없다). 이 사본은 2026-12-24 원래 사이트의 완성본을 그대로 옮기고, 원데이클래스를 더한 것이다.

## 어디를 고치나

| 고칠 것 | 파일 | 비고 |
|---|---|---|
| 원데이클래스 허브 · 상세 | `oneday/index.html`, `oneday/website/index.html` | 평범한 HTML·CSS. 사진은 `oneday/assets/` |
| 원데이클래스 데이터(정리본) | `oneday/classData.json` | 참고용. 화면은 위 HTML이 정본 |
| 상단 「원데이클래스」 메뉴, `/classes/` 추천 카드 | `site-extra.js` | 화면이 그려진 뒤 붙인다. 메뉴를 더하거나 카드 문구를 바꾸려면 여기 |
| 모임·강의 일정 목록 | `api/programs` (JSON, 확장자 없음) | 홈 「이번 주 모임」, `/classes/` 「예정된 클래스」, `/program/?id=` 가 이 파일을 읽는다 |
| 격주 모임 날짜 규칙 | `api/meeting-schedule` (JSON) | 기준일·간격(14일)·시작 시각 |
| 그 밖의 페이지 글자 | `assets/*.js` 안의 한국어 문장 | 완성본이라 한 줄로 이어져 있다. 문장을 찾아 그대로 바꾸는 것까지만 한다 |
| 사이트 지도 | `sitemap.xml` | |

## 지킬 것

- **사이트 안 주소는 앞에 `/abn-cardnews/` 가 붙는다.** 새 링크·사진도 `/abn-cardnews/...` 로 쓴다.
- **정본 숫자(원데이클래스)는 바꾸지 않는다**: 50,000원 (VAT 포함 · 프롬프트 템플릿 PDF 포함) · 신청 구글폼 `https://docs.google.com/forms/d/e/1FAIpQLSebFfFDEHMDMLAbzmNW-PLW52kWGZmPqjP1axweNATM9bCTaw/viewform` · 2027년 1월 9일 토요일 오전 11:00~오후 1:00 · 강남 리네트워크 (서울 강남구 테헤란로6길 47 5층) · 선착순 15명 · 백홍규 직강 · 환불 규정(7일 전까지 전액, 7일 이내~전날 30% 수수료 제외, 당일 시작 이후 불가). 바꿀 일이 생기면 사람에게 먼저 확인한다.
- 색은 ABN 9색(#000000 #FFFFFF #E70101 #7E0D12 #131313 #2E2E2E #8C8C8C #D9D9D9 #F2F2F2)만.
- 고친 뒤 브라우저로 그 페이지를 열어 글자 넘침·깨진 사진이 없을 때만 됐다고 말한다.

## 이 사본에서 안 되는 것

- `/classes/food-design/apply/` 사전 신청 보내기, 관리자 화면 — 서버가 필요해서 원래 주소에서만 된다.
- 화면 구조를 크게 바꾸는 일 — 원본 코드(React)가 필요하다.

## 함께 고치는 방식 (Git)

- 이 가지 `gh-pages` 에 바로 커밋하고 푸시한다. 풀 리퀘스트는 만들지 않는다. 고치기 전·올리기 전에 `git pull --rebase origin gh-pages`.
- 강제 푸시 금지. 비밀값·10MB 넘는 파일은 올리지 않는다. 커밋 메시지는 한국어 한 줄.
- 카드뉴스·명함·주간 PDF 코드는 `main` 가지에 있다(그쪽 CLAUDE.md).
