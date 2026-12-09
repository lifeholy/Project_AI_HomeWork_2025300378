"""기말과제 발표자료(8장) 생성 스크립트.

실행: python generate_pptx.py
결과: 저장소 루트의 Project_AI_HomeWork_2025300378_발표자료.pptx
내용은 docs/presentation_slides.md 의 구성안과 같습니다.
캡처 이미지가 들어갈 자리는 빨간 점선 안내 박스로 표시되어 있습니다.
"""
import sys

try:
    from pptx import Presentation
    from pptx.util import Inches, Pt
    from pptx.dml.color import RGBColor
    from pptx.enum.shapes import MSO_SHAPE
    from pptx.enum.dml import MSO_LINE_DASH_STYLE
except ImportError:
    print("Error: python-pptx library is not installed.")
    print("Please install it using: pip install python-pptx")
    sys.exit(1)

OUTPUT_PATH = "Project_AI_HomeWork_2025300378_발표자료.pptx"
RED = RGBColor(0xC0, 0x00, 0x00)

# (슬라이드 제목, 본문 항목, 캡처 안내 문구 또는 None)
SLIDES = [
    ("1. 프로젝트 개요 및 기획 의도", [
        "산업 현장 유량계(FSC400) 데이터 수집과 Windows 서버(FAS) 점검의 수동 작업 자동화",
        "한양사이버대학교 일반대학원 기계IT융합공학과 / 2025300378 이민호",
        "목표: 수동 점검의 인적 오류 감소, 실시간 상태 확인",
    ], None),
    ("2. 시스템 구조 (Python vs Rust)", [
        "Module A/B (Python): 프로토타입. A는 ttkbootstrap, B는 PyQt6",
        "Module C/D/E (Rust): egui 기반 단일 exe. E는 B 기능을 확장(탭 11개)",
        "통신·연동: MODBUS-RTU(FSC400), Windows 배치·PowerShell(서버 점검)",
        "Python으로 기능을 검증한 뒤 Rust로 옮겨 경량화와 배포 편의성 확보",
    ], None),
    ("3. 유량계 관제 모듈 (FSC400)", [
        "데이터 소스: MODBUS-RTU / ASCII 라인 / 시뮬레이션",
        "수치 카드, matplotlib 실시간 차트, 최신순 목록",
        "날짜별 CSV 자동 기록, 달력으로 하루치 이력 조회",
    ], "[캡처 자리] 유량계 대시보드 실행 화면 (실시간 탭 + 이력 탭)"),
    ("4. 서버 관제 모듈 (AIRBOOK-FAS)", [
        "CPU·RAM·DISK 게이지, 임계치 초과 시 경보와 경고음",
        "서비스·프로세스 상태 감시, 점검 배치 실행과 결과(CSV/TXT) 조회",
        "E 확장: 프로세스맵, 작업 스케줄러, 네트워크, 핑 탭",
    ], "[캡처 자리] 서버 관제 GUI 실행 화면 (메인 게이지 + 점검 결과 탭)"),
    ("5. LLM 코딩 에이전트 활용 (1)", [
        "사용 도구: Claude Code, Gemini CLI",
        "프롬프트 ① MODBUS-RTU 응답 프레임 파서와 CDAB 워드 순서 디코딩 구현",
        "프롬프트 ② PyQt6 관제 UI를 Rust egui 11개 탭 구조로 포팅",
        "프롬프트 ③ 배치·PowerShell 연동, 점검 로그 파싱 자동화",
    ], None),
    ("6. LLM 코딩 에이전트 활용 (2): 디버깅", [
        "MODBUS 워드 순서(Endian) 불일치: 매뉴얼 예제로 CDAB 규칙을 재계산해 확정",
        "GUI 블로킹 방지: Python은 threading, Rust는 std::thread + mpsc로 작업과 화면을 분리",
        "Rust 빌드: Windows SDK(kernel32.lib) 전제 조건 명시, assets/ 점검 스크립트를 바이너리에 내장",
    ], None),
    ("7. 실행 결과 및 성과", [
        "단일 exe 배포 구조: 설치 없이 실행, B/D는 userset.json을 함께 둠",
        "샘플 데이터(sample_data/)로 장비 없이 기능 시연 가능",
        "사설 IP 마스킹 적용 후 소스 공개",
    ], "[캡처 자리] 샘플 CSV 이력 조회 화면 또는 MODBUS 프레임 디코딩 결과"),
    ("8. 결론 및 향후 계획", [
        "LLM 에이전트로 프로토콜 분석과 포팅 작업을 크게 줄일 수 있었음",
        "향후: 유량 이력 기반 이상 징후 탐지 모델 추가 검토",
        "향후: 여러 장비를 한 화면에서 보는 웹 관제 확장 검토",
        "감사합니다",
    ], None),
]


def add_capture_box(slide, text):
    """캡처 이미지가 들어갈 자리를 빨간 점선 박스로 표시한다."""
    left, top, width, height = Inches(0.6), Inches(5.0), Inches(8.8), Inches(1.9)
    box = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    box.fill.background()  # 채우기 없음
    box.line.color.rgb = RED
    box.line.width = Pt(2)
    box.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    tf = box.text_frame
    tf.word_wrap = True
    tf.text = text
    para = tf.paragraphs[0]
    para.font.size = Pt(16)
    para.font.bold = True
    para.font.color.rgb = RED


def create_presentation():
    prs = Presentation()  # 기본 4:3 (10 x 7.5 in)

    for title_text, bullets, capture_text in SLIDES:
        slide = prs.slides.add_slide(prs.slide_layouts[1])  # 제목 + 본문
        slide.shapes.title.text = title_text

        body = slide.placeholders[1]
        if capture_text:
            # 캡처 박스 자리를 남기도록 본문 영역을 위쪽으로 줄인다.
            body.top = Inches(1.6)
            body.height = Inches(3.2)

        tf = body.text_frame
        tf.text = bullets[0]
        for point in bullets[1:]:
            tf.add_paragraph().text = point
        for para in tf.paragraphs:
            para.font.size = Pt(20)

        if capture_text:
            add_capture_box(slide, capture_text)

    prs.save(OUTPUT_PATH)
    print(f"Presentation saved to {OUTPUT_PATH} ({len(SLIDES)} slides)")


if __name__ == "__main__":
    create_presentation()
