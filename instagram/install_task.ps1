# ABN-i 인스타 게시 — Windows 작업 스케줄러에 등록 (매일 07:50 시작 → 08:00 게시)
# 이 폴더에서: powershell -ExecutionPolicy Bypass -File .\install_task.ps1
# 지우기: Unregister-ScheduledTask -TaskName "ABN-i 인스타 게시" -Confirm:$false
$here = Split-Path -Parent $MyInvocation.MyCommand.Path
$py = (Get-Command py -ErrorAction SilentlyContinue).Source
if (-not $py) { throw "py 런처가 없습니다 — Python 3.12 를 설치해 주세요" }
$action = New-ScheduledTaskAction -Execute $py -Argument "-3.12 `"$here\cdp_post.py`" due --wait-until 08:00" -WorkingDirectory $here
$trigger = New-ScheduledTaskTrigger -Daily -At 7:50am
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -WakeToRun -ExecutionTimeLimit (New-TimeSpan -Hours 1) -MultipleInstances IgnoreNew
Register-ScheduledTask -TaskName "ABN-i 인스타 게시" -Action $action -Trigger $trigger -Settings $settings `
  -Description "queue.yaml 에서 오늘 날짜의 승인된 덱을 포근이 크롬(CDP)으로 instagram.com 에 게시" -Force | Out-Null
Write-Host "등록됨: 매일 07:50 시작, 08:00 게시 (로그: $here\logs\post.log)"
