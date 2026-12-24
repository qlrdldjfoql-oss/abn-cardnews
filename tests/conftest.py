import os
# 샌드박스처럼 Playwright 버전과 설치된 Chromium 이 어긋나는 환경 대비
if os.path.exists("/opt/pw-browsers/chromium"):
    os.environ.setdefault("CHROMIUM_PATH", "/opt/pw-browsers/chromium")
