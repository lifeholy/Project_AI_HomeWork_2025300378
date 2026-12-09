# Project_AI_HomeWork1

인공지능특론세미나 (01반) 기말과제

- **학교:** 한양사이버대학교 일반대학원 기계IT융합공학과
- **학번 / 이름:** 2025300378 / 이민호

Windows 현장 장비와 서버를 감시하는 관제 프로그램 다섯 개를 담고 있습니다. A·B는 Python으로, C·D·E는 Rust로 구현했습니다. E는 B를 Rust로 옮기면서 프로세스맵, 작업 스케줄러, 네트워크, 핑 탭과 스크립트 편집 기능을 추가한 확장판입니다. 배포는 Python 또는 Rust로 만든 단일 exe 파일로 합니다.

## 구성

| 모듈 | 대상 | 언어 / GUI | 배포 실행 파일 | 상태 | 상세 문서 |
|---|---|---|---|---|---|
| A. 유량계 관제 (Python) | 설치형 초음파 유량계 FSC400 | Python / ttkbootstrap | `module_A_FSC400/배포용/fsc400_dashboard.exe` | 빌드·실행 확인 | [module_A_FSC400/README.md](module_A_FSC400/README.md) |
| B. 서버 관제 (Python) | Windows 서버 AIRBOOK-FAS | Python / PyQt6 | `module_B_AIRBOOK-FAS/배포용/checkserver.exe` | 빌드·실행 확인 | [module_B_AIRBOOK-FAS/README.md](module_B_AIRBOOK-FAS/README.md) |
| C. 유량계 관제 (Rust) | 설치형 초음파 유량계 FSC400 | Rust / egui | `module_C_FSC400/배포용/fsc400_dashboard.exe` (빌드 대기) | 소스 작성, 문법 검사 통과 | [module_C_FSC400/README.md](module_C_FSC400/README.md) |
| D. 서버 관제 (Rust) | Windows 서버 AIRBOOK-FAS | Rust / egui | `module_D_AIRBOOK-FAS/배포용/checkserver.exe` (빌드 대기) | 소스 작성, 문법 검사 통과 | [module_D_AIRBOOK-FAS/README.md](module_D_AIRBOOK-FAS/README.md) |
| E. 서버 관제 확장 (Rust) | Windows 서버 AIRBOOK-FAS | Rust / egui | `module_E_CheckServer_Rust/checkserver.exe` (배포용 폴더 없음, 빌드 시 `assets/` 파일 필요) | 소스 작성, `cargo check` 통과 | [module_E_CheckServer_Rust/README.md](module_E_CheckServer_Rust/README.md) |

- A·B는 기존 Python 버전이며, C·D는 같은 기능을 Rust로 다시 작성한 버전입니다.
- E는 B의 Python 원본(`python/CheckServer.py`)을 Rust로 옮기고 기능을 넓힌 버전입니다. D와 달리 창 크기는 400×400이며 탭은 11개입니다.
- C·D 폴더에는 Python 원본(A·B와 같은 코드)이 `basecode/` 하위에 보관되어 있습니다. E는 `python/` 하위에 보관되어 있습니다.

## 배포용 실행 파일

### A. fsc400_dashboard.exe (유량계 관제, Python)

- **포함 파일:** `fsc400_dashboard.exe`(약 66 MB), `사용설명.txt`
- **실행:** 더블클릭하면 창이 계속 떠 있으며 데이터를 수신합니다.
- **데이터 소스:** `MODBUS-RTU`(매뉴얼 부록 A, 기본값), `ASCII 라인`(samplecode 방식), `시뮬레이션`
- **화면:** 수치 카드, 실시간 차트, 최신순 목록
- **과거 기록:** 달력에서 날짜를 고르면 하루치 차트와 목록을 보고, 차트 클릭으로 목록 행을 찾습니다.
- **생성 파일** (exe와 같은 폴더): `data\flow_log_YYYY-MM-DD.csv`, `settings.json`

### B. checkserver.exe (서버 관제, Python)

- **포함 파일:** `checkserver.exe`(약 35 MB), `userset.json`(exe와 같은 폴더에 있어야 함), `사용설명.txt`
- **실행:** 더블클릭. 일부 기능(서비스 조회, 프로세스 상세)은 관리자 권한이 필요할 수 있습니다.
- **기능:** CPU·RAM·DISK·프로세스 게이지, 임계치 경보와 경고음, 프로세스 탭, 점검 배치 실행, 결과 조회, 로그, 설정
- **생성 파일:** `C:\checkPMI\` 아래 점검 배치, 실행 결과(`logs\<시각>\`), 누적 로그(`logs\system_accumulated.log`)

### C. fsc400_dashboard.exe (유량계 관제, Rust) — 빌드 대기

- A와 같은 기능과 화면입니다. 설정 파일과 CSV 형식도 같습니다.
- 빌드 전에 Windows SDK 설치가 필요합니다. 자세한 방법은 `module_C_FSC400/README.md`를 보세요.

### D. checkserver.exe (서버 관제, Rust) — 빌드 대기

- B와 같은 기능과 탭 구성입니다. `userset.json` 스키마도 같습니다.
- 빌드 전에 Windows SDK 설치가 필요합니다. 자세한 방법은 `module_D_AIRBOOK-FAS/README.md`를 보세요.

### E. checkserver.exe (서버 관제 확장, Rust) — `cargo check` 통과

- B의 기능에 프로세스맵, 작업 스케줄러, 네트워크, 핑 탭과 스크립트 편집을 더했습니다. 탭은 11개입니다.
- 루트의 `checkserver.exe`는 빌드 산출물로 남아 있습니다. 배포용 폴더와 사용설명서는 아직 없습니다.
- 소스만으로는 빌드되지 않습니다. `module_E_CheckServer_Rust/assets/`에 `checkPC.bat`, `checkPC.ps1`이 있어야 합니다. 자세한 내용은 `module_E_CheckServer_Rust/README.md`를 보세요.

## 개발 환경 실행

```
# Python 버전 (A, B)
pip install ttkbootstrap matplotlib pyserial          # A
pip install PyQt6 psutil                              # B
python module_A_FSC400/src/fsc400_dashboard.py
python module_B_AIRBOOK-FAS/src/CheckServer.py

# Rust 버전 (C, D, E) — 최신 stable Rust, Windows SDK 필요
cd module_C_FSC400 && cargo run --release
cd module_D_AIRBOOK-FAS && cargo run --release
cd module_E_CheckServer_Rust && cargo run --release   # assets/checkPC.* 필요
```

## exe 빌드

### Python (A, B)

```
pyinstaller --noconfirm --clean --onefile --windowed --name fsc400_dashboard ^
  --distpath 배포용 --workpath %TEMP%\pyi_a --specpath %TEMP%\pyi_a src\fsc400_dashboard.py

pyinstaller --noconfirm --clean --onefile --windowed --name checkserver ^
  --distpath 배포용 --workpath %TEMP%\pyi_b --specpath %TEMP%\pyi_b src\CheckServer.py
copy src\userset.json 배포용\
```

### Rust (C, D)

```
cargo build --release
copy target\release\fsc400_dashboard.exe 배포용\    # C
copy target\release\checkserver.exe 배포용\          # D
copy target\release\checkserver.exe .\               # E (배포용 폴더 생성 후 복사 권장)
```

## 폴더 구조

```
Project_AI_HomeWork_2025300378/
├── README.md, ADD.md, requirements.txt, .gitignore
├── Project_AI_HomeWork_2025300378.txt   # LMS 제출용 텍스트
├── Project_AI_HomeWork_2025300378_발표자료.pptx  # 발표자료 (generate_pptx.py로 생성)
├── docs/presentation_slides.md    # 발표 대본 및 슬라이드 구성안
├── sample_data/                   # 시뮬레이션용 샘플 입력 (CSV, MODBUS 프레임, 서버 로그)
├── module_A_FSC400/               # 유량계 관제 (Python)
│   ├── README.md
│   ├── src/fsc400_dashboard.py
│   ├── docs/protocol_FSC400.md
│   ├── samplecode/
│   ├── 배포용/                     # fsc400_dashboard.exe, 사용설명.txt
│   └── _archive_cli/              # 이전 CLI 수집기 (보관용)
├── module_B_AIRBOOK-FAS/          # 서버 관제 (Python)
│   ├── README.md
│   ├── src/CheckServer.py, userset.json
│   ├── samplecode/
│   ├── 배포용/                     # checkserver.exe, userset.json, 사용설명.txt
│   └── _archive_cli/              # 이전 CLI 진단기 (보관용)
├── module_C_FSC400/               # 유량계 관제 (Rust)
│   ├── README.md, Cargo.toml, .gitignore
│   ├── src/                       # main, app, sources, protocol, storage
│   ├── docs/                      # 프로토콜 정리, 매뉴얼 PDF
│   ├── 배포용/                     # 빌드 후 fsc400_dashboard.exe, 사용설명.txt
│   └── basecode/                  # 모듈 A Python 원본 (src, samplecode, 배포용)
├── module_D_AIRBOOK-FAS/          # 서버 관제 (Rust)
│   ├── README.md, Cargo.toml, .gitignore
│   ├── src/                       # main, app, monitor, config, batch, logs, bat/
│   ├── 배포용/                     # 빌드 후 checkserver.exe, userset.json, 사용설명.txt
│   └── basecode/                  # 모듈 B Python 원본 (src, samplecode, 배포용)
└── module_E_CheckServer_Rust/     # 서버 관제 확장 (Rust)
    ├── README.md, Cargo.toml, userset.json
    ├── src/main.rs                # 단일 파일 GUI (탭 11개)
    ├── F100-*.bat                 # 내장 점검 스크립트 원본
    ├── assets/                    # checkPC.bat, checkPC.ps1 (빌드에 필요)
    ├── python/CheckServer.py      # 모듈 B Python 원본
    ├── build/                     # PyInstaller 중간 산출물
    └── checkserver.exe            # 빌드 산출물
```

## 1. 프로젝트 기획 의도 및 배경
본 프로젝트는 산업 현장의 **초음파 유량계(FSC400)**와 인프라 운영의 핵심인 **Windows 서버(FAS)**의 상태 관리를 자동화하기 위해 기획되었습니다. 
- **자동화 필요성:** 매번 수동으로 수행하던 MODBUS 데이터 수집 및 Windows 점검 배치 실행을 GUI 기반 도구로 통합하여 인적 오류를 줄이고 실시간 대응 능력을 확보하고자 했습니다.
- **Python에서 Rust로의 전환:** 초기 프로토타입(모듈 A, B)은 개발 속도가 빠른 Python으로 구현했으나, 현장의 저사양 PC에서도 가볍게 동작하고 단일 바이너리 배포가 용이하며 메모리 안정성이 높은 **Rust(모듈 C, D, E)** 버전으로의 고도화를 추진했습니다.

## 2. 빠른 시작 가이드 (Quick Start)
### 환경 설치
루트 경로에서 아래 명령어로 필요한 Python 패키지를 한 번에 설치할 수 있습니다.
```bash
pip install -r requirements.txt
```

### 샘플 데이터를 활용한 테스트
실제 장비나 서버 환경이 없어도 `sample_data/` 폴더의 파일을 활용해 기능을 시뮬레이션할 수 있습니다.

1. **유량계 관제 (A 이력 조회):** 대시보드는 `module_A_FSC400/data/flow_log_YYYY-MM-DD.csv` 파일을 날짜별 이력으로 읽습니다. 샘플을 아래처럼 복사한 뒤 프로그램을 실행하고, 달력에서 **2026-11-16**을 선택하면 하루치 차트와 목록이 나옵니다.
   ```
   mkdir module_A_FSC400\data
   copy sample_data\fsc400_flow_sample.csv module_A_FSC400\data\flow_log_2026-11-16.csv
   python module_A_FSC400\src\fsc400_dashboard.py
   ```
   - 샘플 CSV는 A가 실제로 기록하는 열 구성(`Timestamp, Header, Flow_Rate, Total_Flow, Velocity, Error_Code`)을 따르며, 온도는 마지막 열(`Temperature(C)`)에 추가했습니다. A의 읽기 코드는 앞 6개 열만 사용합니다.
2. **MODBUS-RTU 프레임:** `sample_data/fsc400_modbus_raw.txt`는 FSC400 응답 프레임 예시입니다(기능 코드 0x04, CDAB 워드 순서, CRC-16 검증 완료). 프레임을 파서 함수(A의 `decode_cdab_float`, C의 `protocol.rs`)에 넣어 값이 13.4 m³/h, 4696.9 m³, 24.7 ℃로 나오는지 확인하는 용도로 쓸 수 있습니다.
3. **서버 점검 로그:** B의 로그 탭은 `C:\checkPMI\logs\system_accumulated.log`를 읽습니다. 로그 탭은 텍스트 줄을 그대로 보여주므로, `sample_data/fas_server_sample.log`를 같은 방식으로 넣어 화면을 확인할 수 있습니다. 실제 PC에서 테스트할 때는 기존 로그 파일을 백업한 뒤 복사하세요.

## 3. LLM 코딩 에이전트 활용 및 핵심 프롬프트 요약
본 프로젝트는 **Claude Code** 및 **Gemini CLI**와 같은 LLM 에이전트를 적극 활용하여 개발되었습니다.

### 주요 프롬프트 전략 예시
1. **MODBUS-RTU 파서 구현:** "FSC400 매뉴얼의 MODBUS-RTU 응답 헥사 프레임을 분석하고, 2워드(4바이트) 부동소수점 데이터의 워드 순서(Endian)를 처리하는 Python/Rust 파서 코드를 작성해줘."
2. **PyQt6에서 Rust egui로 포팅:** "기존 PyQt6 기반 서버 관제 UI의 11개 탭 구조와 로직을 Rust의 `egui` 프레임워크로 옮겨줘. 특히 비동기 프로세스 감시와 차트 렌더링 부분을 중점적으로 변환해줘."
3. **Windows 관리 자동화:** "Windows 배치 파일(.bat)과 PowerShell(.ps1)을 연동하여 시스템 상태(CPU, RAM, DISK)를 점검하고 그 결과를 JSON/CSV로 파싱하여 GUI에 업데이트하는 로직을 작성해줘."

## 4. 주요 트러블슈팅 및 디버깅 해결 과정
- **MODBUS-RTU 워드 순서(Endian) 불일치:** 현장 장비(FSC400)의 상위/하위 워드 순서가 표준과 달라 값이 비정상적으로 튀는 현상을 발견, 에이전트와의 디버깅을 통해 수동 바이트 스와핑(Swapping) 로직을 추가하여 해결했습니다.
- **GUI 메인 스레드 블로킹 방지:** 대량의 로그 파싱이나 네트워크 핑 수행 시 GUI가 멈추는 현상을 해결하기 위해, Python에서는 `threading`을, Rust에서는 `std::thread`와 `mpsc` 채널을 사용하여 수집·실행 작업과 UI 렌더링을 분리했습니다. (C·D·E 모두 `tokio`는 쓰지 않았습니다.)
- **Rust Windows 빌드 및 자원 임베딩:** Windows SDK가 없으면 MSVC 링커가 `kernel32.lib`를 찾지 못해 링크가 실패하므로, Windows SDK 설치를 Rust 빌드의 전제 조건으로 명시했습니다. 점검 배치는 `include_str!`(D) 또는 `include_bytes!`(E) 매크로로 바이너리에 내장했으므로, E는 빌드 시 `assets/checkPC.bat`, `assets/checkPC.ps1` 파일이 반드시 있어야 합니다.

## 검증 현황

- **A (Python):** 완료. 시뮬레이션 수신, CSV 기록 등 모든 기능 확인.
- **B (Python):** 완료. 보안 IP 마스킹 적용 및 기본 UI 동작 확인.
- **C, D (Rust):** 소스 완성. 문법 검사 통과. (Windows SDK 환경에서 빌드 권장)
- **E (Rust 확장):** **개선 완료.** `assets/` 내 필수 샘플 스크립트(`checkPC.bat`, `checkPC.ps1`)를 보충했고, `cargo check`가 경고 없이 통과합니다. 실행 파일 빌드(`cargo build --release`)는 아직 하지 않았습니다.

## 참고 (보안 및 정리)
- **보안 마스킹 완료:** 모듈 B, D, E의 소스 코드, 설정 파일(`userset.json`), 점검 스크립트에 있던 사내 IP 주소를 사설 더미 IP(`10.0.0.x`, 예: `192.168.10.101`)로 바꿨습니다.
- **의존성 관리:** 루트의 `requirements.txt` 및 각 모듈의 `Cargo.toml`을 통해 의존성을 관리합니다.
