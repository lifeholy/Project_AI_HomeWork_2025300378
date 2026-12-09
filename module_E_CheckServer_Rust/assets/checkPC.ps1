#requires -Version 5.1
# checkPC.ps1 - 표준 Windows 점검용 샘플 스크립트 (PC 상태 수집)
# checkserver.exe 가 COMPANIONS 로 함께 추출/실행하는 보조 스크립트입니다.
# 읽기 전용 점검만 수행하며 시스템 설정을 변경하지 않습니다.

$ErrorActionPreference = 'Continue'

Write-Host '[*] PC Health Check (Sample PowerShell Script)'
Write-Host ("Date: {0}" -f (Get-Date -Format 'yyyy-MM-dd HH:mm:ss'))

# OS 정보
$os = Get-CimInstance -ClassName Win32_OperatingSystem
Write-Host ("OS: {0} (Build {1})" -f $os.Caption, $os.BuildNumber)

# CPU 부하 (평균 LoadPercentage, %)
$cpuLoad = (Get-CimInstance -ClassName Win32_Processor |
            Measure-Object -Property LoadPercentage -Average).Average
Write-Host ("CPU Load: {0:N1} %" -f $cpuLoad)

# RAM 사용률
$totalMemGB = [math]::Round($os.TotalVisibleMemorySize / 1MB, 1)
$freeMemGB  = [math]::Round($os.FreePhysicalMemory / 1MB, 1)
$usedMemPct = [math]::Round((1 - ($os.FreePhysicalMemory / $os.TotalVisibleMemorySize)) * 100, 1)
Write-Host ("RAM: {0} GB used of {1} GB ({2} %)" -f ($totalMemGB - $freeMemGB), $totalMemGB, $usedMemPct)

# C: 드라이브 사용률
$disk = Get-CimInstance -ClassName Win32_LogicalDisk -Filter "DeviceID='C:'"
if ($disk) {
    $diskUsedPct = [math]::Round((1 - ($disk.FreeSpace / $disk.Size)) * 100, 1)
    Write-Host ("DISK (C:): {0} % used" -f $diskUsedPct)
}

Write-Host 'Status: NORMAL'
exit 0
