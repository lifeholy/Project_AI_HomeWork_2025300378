\# 한양사이버대학원 인공지능특론세미나 기말과제 보충 작업 지시서



\## 1. 작업 목표 및 원칙

현재 프로젝트(`F:\\GitHub\\Project\_AI\_HomeWork\_2025300378`)의 기존 소스 코드와 구조를 훼손하지 않으면서, 기말시험 프로젝트 공지의 필수 제출 요건(샘플 데이터, 의존성 목록, 루트 README.md 보강, 발표자료 초안, 보안 마스킹, LMS 제출용 텍스트 파일)을 완벽히 보충한다.



\- \*\*주의사항:\*\* 기존 Python/Rust 소스 코드의 핵심 로직은 임의로 삭제하거나 축약하지 말 것.

\- \*\*경로 기준:\*\* 모든 작업은 현재 저장소 루트(`F:\\GitHub\\Project\_AI\_HomeWork\_2025300378`) 기준으로 수행할 것.



\---



\## 2. 세부 보충 작업 목록 (순서대로 실행)



\### 작업 1: 보안 점검 및 내부 IP 마스킹

\- `module\_B\_AIRBOOK-FAS/`, `module\_D\_AIRBOOK-FAS/`, `module\_E\_CheckServer\_Rust/` 내의 `userset.json`, `F100-\*.bat`, 소스 코드 내에 실제 사내/현장 내부 IP 주소나 민감한 호스트명이 있다면 `192.168.10.101`, `10.0.0.11` 등의 사설 더미 IP로 일괄 마스킹 처리할 것.

\- 마스킹 변경 내역은 작업 완료 후 요약 보고할 것.



\### 작업 2: 모듈 E 빌드 무결성 확보 (`assets/` 더미 생성)

\- `module\_E\_CheckServer\_Rust/src/main.rs`가 컴파일 시 `assets/checkPC.bat` 및 `assets/checkPC.ps1`을 참조하므로, 해당 파일이 없다면 `module\_E\_CheckServer\_Rust/assets/` 폴더를 생성하고 정상 동작 가능한 표준 Windows 점검용 샘플 스크립트(`checkPC.bat`, `checkPC.ps1`)를 작성해 넣을 것.



\### 작업 3: 즉시 테스트 가능한 샘플 데이터 및 루트 의존성 파일 생성

\- 저장소 루트에 `requirements.txt`를 생성하여 Module A, B 실행에 필요한 모든 Python 패키지(`ttkbootstrap`, `matplotlib`, `pyserial`, `PyQt6`, `psutil`)와 버전을 명시할 것.

\- 저장소 루트에 `sample\_data/` 폴더를 생성하고 타인이 즉시 실행해 볼 수 있는 샘플 입력 파일을 추가할 것:

&#x20; 1. `sample\_data/fsc400\_flow\_sample.csv`: FSC400 초음파 유량계 일일 유량/적산유량/온도/상태 시계열 샘플 CSV (20행 이상)

&#x20; 2. `sample\_data/fsc400\_modbus\_raw.txt`: MODBUS-RTU 요청/응답 헥사(Hex) 프레임 샘플 로그

&#x20; 3. `sample\_data/fas\_server\_sample.log`: Windows 서버 CPU/RAM/DISK 및 서비스 점검 샘플 로그



\### 작업 4: 루트 `README.md` 보강 (과제 평가 기준 반영)

기존 루트 `README.md`의 모든 내용을 유지한 상태에서, 아래 섹션들을 명확하게 추가·보완할 것:

1\. \*\*프로젝트 기획 의도 및 배경:\*\* 현장 초음파 유량계(FSC400) 및 FAS 서버 점검 자동화 필요성, Python 프로토타입(A, B)에서 단일 바이너리 경량화·성능 향상을 위한 Rust(C, D, E) 전환 이유

2\. \*\*빠른 시작 가이드 (Quick Start):\*\* 루트 `requirements.txt` 설치 방법, `sample\_data/`를 활용한 시뮬레이션 및 테스트 방법

3\. \*\*LLM 코딩 에이전트 활용 및 핵심 프롬프트 요약:\*\*

&#x20;  - 사용 도구: Claude Code, Gemini CLI

&#x20;  - 단계별 프롬프트 전략 예시 3가지 이상 (① MODBUS-RTU 프로토콜 파서 및 워드 순서 디코딩 구현 프롬프트, ② PyQt6 관제 UI를 Rust `egui` 11개 탭 구조로 포팅한 프롬프트, ③ Windows 배치/PowerShell 연동 및 로그 파싱 자동화 프롬프트)

4\. \*\*주요 트러블슈팅 및 디버깅 해결 과정:\*\*

&#x20;  - MODBUS-RTU 워드 순서(Endian) 불일치 해결 과정

&#x20;  - GUI 메인 스레드 블로킹 방지를 위한 비동기/스레드 분리 처리

&#x20;  - Rust Windows 빌드 시 Windows SDK(`kernel32.lib`) 링커 의존성 및 `assets/` 임베딩 이슈 해결



\### 작업 5: 발표 자료(8장 분량) 생성 (`docs/presentation\_slides.md` 및 PPTX/PDF 변환용 스크립트)

\- 과제 요구사항(5\~10장 내외: 기획 의도, 시스템 구조, LLM 활용/디버깅 과정, 실행 결과 화면 구성 안내)에 맞춘 \*\*8장 슬라이드 상세 발표 대본 및 구성안\*\*을 `docs/presentation\_slides.md`로 작성할 것.

\- 또한 `python-pptx`를 활용해 실제 발표 파일 `Project\_AI\_HomeWork\_2025300378\_발표자료.pptx`를 루트 경로에 자동 생성할 것 (캡처 이미지가 들어갈 영역은 명확한 안내 박스로 배치).



\### 작업 6: `.gitignore` 정리 및 LMS 제출용 텍스트 파일 생성

\- 루트 `.gitignore`를 점검하여 불필요한 임시 빌드 캐시(`target/`, `\_\_pycache\_\_/`, `\*.spec`)는 제외하되, 필수 제출물(`README.md`, `requirements.txt`, `sample\_data/`, `\*.pptx`, `\*.pdf`, 소스 코드)은 정상 추적되도록 설정할 것.

\- 루트 경로에 LMS 업로드용 제출 파일 `Project\_AI\_HomeWork\_2025300378.txt`를 아래 내용으로 생성할 것:

&#x20; - 학교: 한양사이버대학교 일반대학원 기계IT융합공학과

&#x20; - 과목: 인공지능특론세미나 (01반)

&#x20; - 학번: 2025300378

&#x20; - 이름: 이민호

&#x20; - GitHub 저장소 URL: https://github.com/lifeholy/Project\_AI\_HomeWork\_2025300378

