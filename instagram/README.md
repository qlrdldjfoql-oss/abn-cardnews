# ABN-i 인스타그램 자동 게시 (포근이 CDP)

API·토큰 없이, **PC의 포근이 크롬(원격 디버깅 9222, 인스타 로그인 상태)**에 붙어 instagram.com 화면에서 사람이 올리는 순서 그대로 올립니다.
`queue.yaml`에서 **승인(`approved: true`)한 덱만 그날 오전 8시**에 올라가고, 개인 계정 그대로 됩니다.

```
queue.yaml        게시 대기열 (날짜 → 덱, 승인 여부)
docs/<덱>/        01.jpg … 08.jpg · caption.txt · alt.txt
posted.yaml       게시 기록 (같은 덱은 두 번 안 올라감)
cdp_post.py       게시 스크립트 (Playwright connect_over_cdp)
install_task.ps1  작업 스케줄러 등록 (매일 07:50 시작 → 08:00 게시)
cdp.json          (선택) CDP 주소·크롬 실행 명령 — cdp.json.example 참고
logs/             실행 기록과 화면 캡처(공유 직전·완료·오류)
```

## 처음 한 번 (PC)
1. 이 폴더를 PC에 둡니다. 예: `C:\Users\admin\abni_instagram`
2. 필요한 것: Python 3.12(`py -3.12`), `py -3.12 -m pip install playwright pyyaml` (브라우저는 포근이 크롬을 쓰므로 `playwright install` 불필요)
3. 포근이 크롬이 켜져 있지 않을 때 자동으로 띄우려면 `cdp.json.example`을 `cdp.json`으로 복사하고 `launch`에 포근이 크롬 실행 명령을 넣습니다.
4. 포근이 크롬에서 instagram.com 에 한 번 로그인해 둡니다.
5. 점검:
   - `py -3.12 cdp_post.py check` → "크롬 연결됨 · 인스타그램 로그인됨"
   - `py -3.12 cdp_post.py post 2026-10-18 --dry-run` → 사진 8장 선택·4:5·문구·대체 텍스트까지 넣고 **공유하기 직전에 멈춘 뒤 버립니다.** `logs/`의 `…-before-share.png`로 화면을 확인하세요.
6. 등록: `powershell -ExecutionPolicy Bypass -File .\install_task.ps1`

## 매일
- 덱을 확인했으면 `queue.yaml`에서 그 날짜를 `approved: true`로. 승인 안 된 날은 건너뜁니다.
- 08:00에 **PC가 켜져 있고 로그인돼 있어야** 합니다(절전이면 깨워서 실행: `-WakeToRun`). 꺼져 있었다면 켜지는 대로 실행됩니다(`StartWhenAvailable`).
- 바로 올리기: `py -3.12 cdp_post.py post 2026-10-18`
- 결과는 `logs/post.log`와 `posted.yaml`. 실패하면 그 순간 화면이 `logs/…-error.png`로 남습니다.

## 주의
- 인스타그램 화면 구조가 바뀌면 버튼을 못 찾을 수 있습니다(한국어·영어 화면 문구 둘 다 찾음). 그때는 `logs/`의 오류 화면을 보고 `cdp_post.py` 맨 위 화면 문구(T_…)를 고치면 됩니다.
- 자동화 도구로 올리는 건 인스타그램 이용약관상 자동화에 해당할 수 있어요. 하루 한 번, 사람 손 속도(단계마다 1~2초 쉼)로만 올리게 해 두었습니다.
- 대체 텍스트 칸(접근성)이 안 보이면 대체 텍스트 없이 올리고 로그에 남깁니다.
