# ABN-i 작업 저장소 — Claude Code 안내

ABN(AI Business Network, 사장님들의 AI 모임)의 콘텐츠를 만드는 코드다. 여러 사람이 Claude Code로 번갈아 고친다.
이 파일은 Claude가 세션을 열 때마다 읽는다. 사람용 설명은 README.md.

## 만드는 것과 고치는 곳

| 결과물 | 내용(글)을 고치는 곳 | 모양을 고치는 곳 | 만드는 명령 | 나오는 곳 |
|---|---|---|---|---|
| 주간 AI 인사이트 PDF (16:9, 11쪽) | `report/weekly/<발행일>.yaml` (+ 같은 이름 폴더의 장별 yaml) | `report/templates/read.html.j2` | `python report/build.py report/weekly/<발행일>.yaml` | `output/_report/<발행일>/report.pdf` |
| 주간 PDF 발행본 | — | — | 빌드 뒤 `python report/publish.py report/weekly/<발행일>.yaml` | `output/발행/<연.월_N주>/` |
| 카드뉴스 덱 (1080×1350, 최대 8장) | `issues/<날짜>-<종류>.json` | `templates/`, `abn/layouts.py`, `abn/render.py` | `python -m abn build issues/<파일>.json` | `output/<덱 id>/01.png…`, `preview.png` |
| 명함 (재단 90×50mm) | `namecard/build.py` 의 `PERSON`(백홍규) · `HYESOO`(심혜수) | 같은 파일의 `front1` · `back1` · `CSS` | `python namecard/build.py 최종` | `output/명함/최종_<이름>/` + `output/명함/ABN_명함_<이름>.zip` |
| 홈페이지 주간 PDF 영역 | `output/abnclub/insight-section.html` | 같은 파일 | `python report/archive.py --public` (지난 호 모음 폴더) | `output/archive_public/` |
| 홈페이지 원데이클래스 (1/9 웹사이트) | `output/abnclub/oneday/classData.json` | `output/abnclub/oneday/index.html`, `website/index.html` | 정적 HTML (이식 안내: `output/abnclub/oneday/넣는법.md`) | `output/abnclub/oneday/` |
| **ABN 홈페이지 사본** (https://qlrdldjfoql-oss.github.io/abn-cardnews/) | `gh-pages` 가지 전체 — 그 가지의 `CLAUDE.md` 를 따른다 | 같은 가지 | 빌드 없음: `gh-pages` 에 푸시하면 1~2분 뒤 반영 | 위 주소 |

자세한 규칙: 주간 PDF는 `report/WEEKLY.md`, 카드뉴스는 `DESIGN.md`, 프로젝트 전체는 `PROJECT_README.md`.

## 처음 한 번 (세션마다 확인)

```
python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
```
PDF·PNG는 Playwright의 Chromium으로 그린다.
- Claude Code 웹(클라우드): 이미 깔린 Chromium을 쓴다 — `export CHROMIUM_PATH=$(ls -d /opt/pw-browsers/chromium-*/chrome-linux*/chrome | head -1)`
- 자기 컴퓨터: `.venv/bin/playwright install chromium` 한 번 (CHROMIUM_PATH 필요 없음). PDF 합치기는 poppler의 `pdfunite`(맥 `brew install poppler`).

시험: `.venv/bin/pip install pytest && .venv/bin/python -m pytest -q` (사진 묶음이 없어 1개는 건너뜀).

## 지킬 것

- **색**: `config.yaml` 의 brand.colors 9색만 쓴다. 바탕 블랙 · 글자 화이트 · 레드(#E70101)는 한 화면에 한 곳 포인트.
- **폰트**: `assets/fonts/` 에 있는 것만. 새 폰트는 상업 이용 무료(OFL 등)만 넣고 `assets/fonts/LICENSES.md` 에 한 줄 적는다.
- **사실**: 숫자 · 날짜 · 회사 발표는 출처를 확인한 것만 쓰고, 원고 yaml 머리 주석에 출처를 남긴다.
- **명함 인쇄**: 글자는 재단선에서 5mm 안, 가장 작은 글자 5pt 이상. 고친 뒤 `pdfinfo -box` 로 92×52mm · TrimBox 확인, `pdffonts` 에 Type 3 이 없어야 한다.
- **눈으로 확인**: 만든 뒤 미리보기 PNG를 직접 열어 보고, 넘친 글자 · 겹침이 없을 때만 "됐다"고 말한다.
- **배경 사진**: 카드뉴스 배경 사진 묶음은 저장소에 없다. 없는 사진은 어두운 빈 판으로 그려지고 `[사진 없음]` 으로 알린다. 사진을 쓰려면 `assets/photos/` 에 넣는다.

## 함께 고치는 방식 (Git)

- 저장소는 `qlrdldjfoql-oss/abn-cardnews` 하나. 콘텐츠 코드는 `main`, 홈페이지 사본은 `gh-pages` 가지다. 함께 고치는 사람은 모두 쓰기 권한이 있어 **`main` 에 바로 커밋하고 푸시한다. 풀 리퀘스트를 만들지 않는다.**
- 고치기 전에 `git pull --rebase origin main` 으로 최신을 받고, 올리기 전에도 한 번 더 받는다. 충돌이 나면 남이 고친 것을 지우지 말고 양쪽을 살려 합친다. 강제 푸시(`--force`)는 하지 않는다.
- 결과물 폴더 `output/` 은 `.gitignore` 가 막는다. 발행본 · 최종 명함처럼 남길 것만 `git add -f output/...` 로 올린다.
- 올리지 않는 것: `.venv`, 10MB 넘는 파일, 비밀값(`.env`, API 키 · 토큰). 카드뉴스 자동 초안(`python -m abn run`)만 `ANTHROPIC_API_KEY` 가 필요하고, 키는 각자 환경에만 둔다.
- 커밋 메시지는 한국어로, 무엇을 왜 바꿨는지 한 줄.
