@echo off
rem checkPC.bat - 표준 Windows 점검용 샘플 스크립트 (PC 상태 수집)
rem 읽기 전용 점검만 수행합니다. 보조 스크립트 checkPC.ps1 과 함께 배포됩니다.
setlocal

echo [*] PC Status Check (Sample Script)
echo Date: %DATE% %TIME%
echo OS: Windows %PROCESSOR_ARCHITECTURE% / %OS%
echo Computer: %COMPUTERNAME%
echo User: %USERNAME%

rem 실제 수치는 checkPC.ps1 에서 수집합니다. 존재 여부만 확인합니다.
if exist "%~dp0checkPC.ps1" (
    echo Companion: checkPC.ps1 found
) else (
    echo Companion: checkPC.ps1 not found
)

echo Status: NORMAL
endlocal
exit /b 0
