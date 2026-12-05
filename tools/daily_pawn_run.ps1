# 매일 새벽 6시 윈도우 작업 스케줄러가 실행: 전당포 쇼츠 1개 제작 + 유튜브 예약 업로드
# (Claude 데스크톱 앱 예약 기능이 멈춰도 돌도록 2026-12-05 추가)
$ErrorActionPreference = "Continue"
$root = "C:\Users\tmd39\Desktop\youtube_jonggo"
$skill = "C:\Users\tmd39\.claude\scheduled-tasks\daily-pawn-short\SKILL.md"
$logDir = Join-Path $root "60SEC_YOUTUBE_AUTO_SHORT\jobs\_daily_logs"
New-Item -ItemType Directory -Force $logDir | Out-Null
$stamp = Get-Date -Format "yyyy-MM-dd_HHmm"
$log = Join-Path $logDir "$stamp.log"

# 같은 작업이 이미 돌고 있으면 건너뜀 (6시간 넘은 잠금은 무시)
$lock = Join-Path $logDir "running.lock"
if ((Test-Path $lock) -and ((Get-Date) - (Get-Item $lock).LastWriteTime).TotalHours -lt 6) {
    "이미 실행 중이라 건너뜀 $(Get-Date)" | Out-File -Append -Encoding utf8 $log
    exit 0
}
"start $(Get-Date)" | Out-File -Encoding utf8 $lock

try {
    $body = (Get-Content -Raw -Encoding utf8 $skill) -replace '(?s)^---.*?---\s*', ''
    $prompt = "이것은 윈도우 작업 스케줄러가 매일 새벽 6시에 자동으로 실행한 daily-pawn-short 작업이다. 사용자는 지금 자리에 없으니 묻지 말고 아래 지침대로 끝까지 진행하고, 마지막에 쉬운 한국어로 결과를 보고한다.`n`n" + $body
    $env:PYTHONUTF8 = "1"
    Set-Location $root
    "=== $(Get-Date) 시작 ===" | Out-File -Append -Encoding utf8 $log
    $prompt | & "C:\Users\tmd39\.local\bin\claude.exe" -p --permission-mode auto --output-format text 2>&1 |
        Out-File -Append -Encoding utf8 $log
    "=== $(Get-Date) 끝 (종료 코드 $LASTEXITCODE) ===" | Out-File -Append -Encoding utf8 $log
}
finally {
    Remove-Item -Force $lock -ErrorAction SilentlyContinue
}
