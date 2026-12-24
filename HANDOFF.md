# 로컬(내 PC)에서 이어 하기

클라우드 세션에서 만든 ABN-i 카드뉴스·PDF 프로젝트 전체입니다. 이 폴더를 PC에 풀고, 그 폴더에서 Claude 세션을 열면(Claude 데스크톱 앱, 또는 터미널에서 `claude remote-control`) 포근이 CDP로 힉스필드 사진을 바로 만들어 넣을 수 있습니다.

## 1. 처음 한 번 — 실행 환경
```
python -m venv .venv
.venv\Scripts\activate            (macOS/Linux: source .venv/bin/activate)
pip install -r requirements.txt
playwright install chromium
```
폰트(Pretendard·Inter)는 assets/fonts 에 들어 있습니다.

## 2. 남은 일 — 배경 사진 30장 (포근이 CDP · 힉스필드)
1. 포근이 CDP(로그인된 크롬 원격 디버깅)로 힉스필드 **Seedream 5.0 Lite (언리미티드)** 를 엽니다. 생성 전에 크레딧이 차감되지 않는지 확인합니다.
2. `assets/photos/gen/prompts.json` 의 30개 프롬프트를 하나씩 생성합니다. 비율 4:5 세로, 프롬프트마다 1~2장.
   - 모든 프롬프트 뒤에 `prompts.json` 의 공통 스타일(흑백 다큐 사진, 가운데 어두운 여백, 글자·로고 없음)을 붙입니다.
   - 얼굴이 크게 나오거나 글자·상표가 보이는 컷은 다시 뽑습니다.
3. 파일 이름을 id 로 저장해서 `assets/photos/gen/` 에 넣습니다. 예: `store_counter.jpg`, 두 번째 장은 `store_counter_2.jpg`.
4. 라이브러리에 등록합니다.
   ```
   python scripts/import_photos.py --source "AI 생성 · Higgsfield Seedream 5.0 Lite"
   ```
5. 사진을 쓰는 덱을 다시 만듭니다(사진은 덱당 1~3장, 레드 듀오톤으로 자동 처리).
   ```
   python -m abn build issues/2026-10-18-news-s3.json
   python -m abn build issues/2026-10-19-news-s1.json
   python -m abn build issues/2026-10-24-news-s3.json
   ```
   결과: `output/<덱>/01.png …` 와 `preview.png`.

## 3. 규칙 (DESIGN.md 요약)
- 모든 장 가운데 정렬. 표지 5종(C08·C15·C16·C13·C14)을 날마다 돌립니다.
- 색은 브랜드 팔레트 9색만 씁니다(`config.yaml` brand.colors). 템플릿은 색 코드 대신 역할 토큰(`--fg` `--sub` `--surface` …)만 씁니다. 표는 DESIGN.md 0-2에 있습니다.
- 빌드 결과의 `meta.json` 검수 항목(넘침·작은 글씨·팔레트 밖 색·위험 키워드)을 확인하고 올립니다. 10/21·10/24 는 출처의 '금지' 단어 때문에 사람 확인 표시가 붙어 있습니다.

## 4. 16:9 인사이트 PDF
- 내용: `report/sample.yaml` (지금은 임시 AI 뉴스). 녹음에서 뽑은 인사이트로 바꾼 뒤 `python report/build.py report/sample.yaml` → `output/_report/sample/report.pdf`.
- 브랜드 컬러 가이드: `python report/build.py report/brand.yaml`.
