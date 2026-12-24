# 리서치 덱 (수동·외부 초안)

자동 수집 대신 사람이나 Claude 세션이 직접 리서치·작성한 덱을 같은 렌더·검증 파이프라인으로 빌드한다.

    python -m abn build issues/2026-10-17-news-s2.json

## 형식
```json
{
  "series": "news | business | domain",
  "date": "YYYY-MM-DD",            // 발행일 → deck_id = {series}[-{판}]-{YYYYMMDD}, 호수 자동 (뉴스 판은 `python -m abn schedule`의 순번에 맞춘다)
  "segment": "S1 | S2 | S3",        // news 종류만 — 판(빌더·사장님·조직)
  "domain": "소매·커머스",          // domain 종류만
  "stories": [{"id": "s1", "title": "소식 이름"}],
  "sources": [{"story": "s1", "publisher": "매체", "trust": 1-5, "published_at": "YYYY-MM-DD",
               "url": "...", "title": "원문 제목", "summary": "확인한 사실 요약(숫자 포함)"}],
  "deck": {"title": "...", "subtitle": "...", "tags": [], "caption": "...", "slides": [ ... ]}
}
```
- 소식 하나에 서로 다른 매체가 2곳 이상이면 `verified`, 공식 출처(trust 5) 1곳뿐이면 `primary_only`, 그 밖에는 `single`로 자동 판정한다.
- 슬라이드의 숫자는 `sources[].summary` 안에 있어야 검증을 통과한다. 요약에는 확인한 내용만 쓴다.
- 슬라이드 필드는 `abn/layouts.py`(58종)와 `abn/draft.py`의 `DECK_TOOL` 스키마를 따른다.
