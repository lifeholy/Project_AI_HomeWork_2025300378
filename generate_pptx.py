"""기말과제 발표자료(16:9, 9장) 생성 스크립트.

실행: python generate_pptx.py
결과: 이 스크립트가 있는 폴더(저장소 루트)의 Project_AI_HomeWork_2025300378_발표자료.pptx

- 저장소 안의 실행 스크린샷(.png/.jpg)을 자동으로 찾아 캡처 자리에 비율을 유지해 넣는다.
- 찾지 못한 자리는 연회색 플레이스홀더 카드로 표시한다.
"""
import sys
from pathlib import Path

try:
    from PIL import Image
    from pptx import Presentation
    from pptx.dml.color import RGBColor
    from pptx.enum.shapes import MSO_SHAPE
    from pptx.enum.text import MSO_ANCHOR, PP_ALIGN
    from pptx.util import Inches, Pt
except ImportError:
    print("Error: python-pptx(및 Pillow)가 설치되어 있지 않습니다.")
    print("pip install python-pptx Pillow")
    sys.exit(1)

ROOT = Path(__file__).resolve().parent
OUTPUT_PATH = ROOT / "Project_AI_HomeWork_2025300378_발표자료.pptx"
SCREENSHOT_DIRS = ["module_A_FSC400", "module_B_AIRBOOK-FAS", "module_C_FSC400",
                   "module_D_AIRBOOK-FAS", "module_E_CheckServer_Rust", "docs"]

# ---- 디자인 상수 -------------------------------------------------------
FONT = "맑은 고딕"
BG = RGBColor(0xF8, 0xFA, 0xFC)
NAVY = RGBColor(0x0F, 0x17, 0x2A)
BLUE = RGBColor(0x25, 0x63, 0xEB)
ORANGE = RGBColor(0xEA, 0x58, 0x0C)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
BORDER = RGBColor(0xCB, 0xD5, 0xE1)
TEXT = RGBColor(0x1E, 0x29, 0x3B)
MUTED = RGBColor(0x64, 0x74, 0x8B)
PLACEHOLDER = RGBColor(0xE2, 0xE8, 0xF0)
LIGHT_BLUE = RGBColor(0xBF, 0xDB, 0xFE)

SLIDE_W, SLIDE_H = 13.333, 7.5
MIN_TEXT_W = 3.5  # 텍스트 박스 최소 너비(세로 꺾임 방지)


# ---- 공용 도우미 -------------------------------------------------------
def set_font(run_or_font, size, bold=False, color=TEXT):
    font = run_or_font.font if hasattr(run_or_font, "font") else run_or_font
    font.name = FONT
    font.size = Pt(size)
    font.bold = bold
    font.color.rgb = color


def add_text(slide, x, y, w, h, paragraphs, size=13, bold=False, color=TEXT,
             align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP):
    """텍스트 상자. paragraphs는 문자열 또는 문자열 목록."""
    w = max(w, MIN_TEXT_W)
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = tf.margin_right = Inches(0.05)
    items = [paragraphs] if isinstance(paragraphs, str) else paragraphs
    for i, line in enumerate(items):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = align
        para.space_after = Pt(4)
        run = para.add_run()
        run.text = line
        set_font(run, size, bold, color)
    return box


def add_card(slide, x, y, w, h, fill=WHITE, line=BORDER, shape=MSO_SHAPE.ROUNDED_RECTANGLE):
    card = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    card.fill.solid()
    card.fill.fore_color.rgb = fill
    card.line.color.rgb = line
    card.line.width = Pt(1)
    if shape == MSO_SHAPE.ROUNDED_RECTANGLE:
        card.adjustments[0] = 0.06
    card.shadow.inherit = False
    return card


def add_shape_label(shape, text, size=13, bold=True, color=WHITE):
    tf = shape.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    tf.margin_left = tf.margin_right = Inches(0.08)
    lines = text.split("\n")
    for i, line in enumerate(lines):
        para = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        para.alignment = PP_ALIGN.CENTER
        run = para.add_run()
        run.text = line
        set_font(run, size, bold, color)


def new_slide(prs, title, number):
    slide = prs.slides.add_slide(prs.slide_layouts[6])  # 빈 레이아웃
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = BG
    bar = add_card(slide, 0, 0, SLIDE_W, 1.1, fill=NAVY, line=NAVY, shape=MSO_SHAPE.RECTANGLE)
    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, Inches(1.1), Inches(SLIDE_W), Inches(0.06))
    accent.fill.solid()
    accent.fill.fore_color.rgb = BLUE
    accent.line.fill.background()
    add_text(slide, 0.5, 0.2, 11.5, 0.75, title, size=26, bold=True, color=WHITE,
             anchor=MSO_ANCHOR.MIDDLE)
    add_text(slide, 11.8, 0.2, 1.2, 0.75, f"{number} / 9", size=13, color=LIGHT_BLUE,
             align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
    add_text(slide, 0.5, 7.05, 12.3, 0.3,
             "한양사이버대학교 일반대학원 기계IT융합공학과 | 2025300378 이민호",
             size=10, color=MUTED)
    return slide


def add_badge(slide, x, y, w, text, color=ORANGE):
    badge = add_card(slide, x, y, w, 0.36, fill=color, line=color)
    add_shape_label(badge, text, size=12, bold=True, color=WHITE)
    return badge


def find_screenshot(keywords):
    """저장소 안에서 키워드가 파일명에 포함된 이미지를 찾는다."""
    candidates = []
    for d in SCREENSHOT_DIRS:
        base = ROOT / d
        if not base.exists():
            continue
        for ext in ("*.png", "*.jpg", "*.jpeg"):
            for path in base.rglob(ext):
                if any(part in ("build", "target", ".git") for part in path.parts):
                    continue
                candidates.append(path)
    for path in candidates:
        name = path.name.lower()
        if any(k in name for k in keywords):
            return path
    return None


def place_capture_area(slide, x, y, w, h, keywords, caption):
    """캡처 자리: 이미지가 있으면 비율 유지 삽입, 없으면 플레이스홀더 카드."""
    img_path = find_screenshot(keywords)
    if img_path:
        with Image.open(img_path) as im:
            iw, ih = im.size
        scale = min(w / iw, h / ih)
        pw, ph = iw * scale, ih * scale
        px, py = x + (w - pw) / 2, y + (h - ph) / 2
        slide.shapes.add_picture(str(img_path), Inches(px), Inches(py), Inches(pw), Inches(ph))
        add_text(slide, x, y + h + 0.05, w, 0.35, f"그림: {img_path.name}", size=10, color=MUTED)
        return
    card = add_card(slide, x, y, w, h, fill=PLACEHOLDER, line=BORDER)
    add_shape_label(card, f"[캡처 자리]\n{caption}\n(실행 화면 PNG/JPG를 저장소에 넣고 재실행하면 자동 삽입)",
                    size=13, bold=False, color=MUTED)


# ---- 슬라이드별 구성 ----------------------------------------------------
def slide_1_cover(prs):
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    slide.background.fill.solid()
    slide.background.fill.fore_color.rgb = NAVY
    accent = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(2.0), Inches(0.12), Inches(2.2))
    accent.fill.solid()
    accent.fill.fore_color.rgb = ORANGE
    accent.line.fill.background()
    add_text(slide, 1.2, 1.9, 11.0, 1.6,
             "현장 계측기 및 서버 통합 관제 시스템: Python에서 Rust로의 전환",
             size=28, bold=True, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)
    add_text(slide, 1.2, 3.55, 11.0, 0.6,
             "LLM 코딩 에이전트(Claude Code · Gemini CLI) 기반 실무 자동화 프로젝트",
             size=16, color=LIGHT_BLUE)
    add_text(slide, 1.2, 6.2, 11.0, 0.5,
             "한양사이버대학교 일반대학원 기계IT융합공학과 | 2025300378 이민호 | 2026.12",
             size=13, color=WHITE)
    return slide


def slide_2_intent(prs):
    slide = new_slide(prs, "기획 의도 및 현업 문제 정의", 2)
    # AS-IS 카드
    left = add_card(slide, 0.6, 1.6, 5.4, 5.1)
    add_badge(slide, 0.85, 1.85, 2.0, "AS-IS (현업 한계)", color=MUTED)
    add_text(slide, 0.85, 2.4, 4.9, 0.5, "수동 점검의 한계", size=16, bold=True, color=NAVY)
    add_text(slide, 0.85, 2.95, 4.9, 3.6, [
        "• 유량계 값과 서버 상태를 사람이 직접 확인·기록 → 인적 오류 발생",
        "• Python 단일 실행 파일이 약 36~70 MB로 크고, 실행 시 런타임 의존성 필요",
        "• 점검 배치를 장비마다 수동 실행 → 결과 취합에 시간 소요",
    ], size=13)
    # 화살표
    arrow = slide.shapes.add_shape(MSO_SHAPE.RIGHT_ARROW, Inches(6.2), Inches(3.9), Inches(0.9), Inches(0.9))
    arrow.fill.solid()
    arrow.fill.fore_color.rgb = BLUE
    arrow.line.fill.background()
    # TO-BE 카드
    add_card(slide, 7.3, 1.6, 5.4, 5.1, line=BLUE)
    add_badge(slide, 7.55, 1.85, 2.0, "TO-BE (해결 목표)", color=BLUE)
    add_text(slide, 7.55, 2.4, 4.9, 0.5, "자동화와 경량화", size=16, bold=True, color=NAVY)
    add_text(slide, 7.55, 2.95, 4.9, 3.6, [
        "• MODBUS-RTU 수집과 서버 점검을 GUI 한 곳에서 자동화",
        "• Rust 전환으로 단일 바이너리 경량화 (E 기준 약 15 MB)",
        "• 점검 배치 자동 실행, 결과 CSV·로그 자동 기록",
    ], size=13)


def slide_3_architecture(prs):
    slide = new_slide(prs, "전체 시스템 아키텍처 및 5개 모듈 구성", 3)
    headers = ["모듈", "대상 시스템", "언어 / GUI", "배포 파일", "핵심 상태"]
    rows = [
        ["A. 유량계 관제", "초음파 유량계 FSC400", "Python / ttkbootstrap", "fsc400_dashboard.exe", "빌드·실행 확인"],
        ["B. 서버 관제", "Windows 서버 AIRBOOK-FAS", "Python / PyQt6", "checkserver.exe", "빌드·실행 확인"],
        ["C. 유량계 관제", "초음파 유량계 FSC400", "Rust / egui", "fsc400_dashboard.exe", "소스 작성, 문법 검사 통과"],
        ["D. 서버 관제", "Windows 서버 AIRBOOK-FAS", "Rust / egui", "checkserver.exe", "소스 작성, 문법 검사 통과"],
        ["E. 서버 관제 확장", "Windows 서버 AIRBOOK-FAS", "Rust / egui (탭 11개)", "checkserver.exe", "cargo check 통과"],
    ]
    col_w = [2.3, 3.0, 2.8, 2.6, 1.6]
    tbl_shape = slide.shapes.add_table(len(rows) + 1, len(headers),
                                       Inches(0.6), Inches(1.5), Inches(sum(col_w)), Inches(3.6))
    table = tbl_shape.table
    for c, w in enumerate(col_w):
        table.columns[c].width = Inches(w)
    for r, data in enumerate([headers] + rows):
        for c, val in enumerate(data):
            cell = table.cell(r, c)
            cell.text = ""
            cell.fill.solid()
            cell.fill.fore_color.rgb = NAVY if r == 0 else (WHITE if r % 2 else RGBColor(0xEF, 0xF6, 0xFF))
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.word_wrap = True
            para = cell.text_frame.paragraphs[0]
            run = para.add_run()
            run.text = val
            set_font(run, 13, bold=(r == 0 or c == 0), color=WHITE if r == 0 else TEXT)

    # 프로세스 플로우 도형
    stages = [("Python 프로토타이핑", "A, B", BLUE),
              ("Rust 고성능 전환", "C, D", ORANGE),
              ("11탭 기능 확장", "E", NAVY)]
    x = 0.6
    for i, (name, mods, color) in enumerate(stages):
        shape = add_card(slide, x, 5.5, 3.9, 1.2, fill=color, line=color, shape=MSO_SHAPE.CHEVRON if i else MSO_SHAPE.PENTAGON)
        add_shape_label(shape, f"{name}\n({mods})", size=15, bold=True, color=WHITE)
        x += 4.2


def feature_cards(slide, items, x0=0.6, y0=1.6, w=6.0, h=1.6, gap=0.2):
    for i, (title, body) in enumerate(items):
        y = y0 + i * (h + gap)
        add_card(slide, x0, y, w, h)
        add_text(slide, x0 + 0.25, y + 0.15, w - 0.5, 0.45, title, size=16, bold=True, color=NAVY)
        add_text(slide, x0 + 0.25, y + 0.62, w - 0.5, h - 0.7, body, size=13)


def slide_4_fsc400(prs):
    slide = new_slide(prs, "Module A & C: 초음파 유량계 FSC400 관제", 4)
    feature_cards(slide, [
        ("MODBUS-RTU / ASCII 다중 통신",
         "매뉴얼 부록 A 기준 MODBUS-RTU(CDAB 워드 순서) 수신, ASCII 라인·시뮬레이션 소스 지원"),
        ("실시간 수치와 트렌드 차트",
         "유량·적산·유속 수치 카드와 matplotlib 실시간 차트, 최신순 목록 표시"),
        ("캘린더 기반 CSV 이력 역추적",
         "날짜별 flow_log CSV를 달력으로 선택해 하루치 차트 확인, 차트 클릭으로 목록 연동"),
    ], w=5.9)
    place_capture_area(slide, 6.9, 1.6, 5.8, 5.0,
                       keywords=["fsc", "dash", "flow", "유량"],
                       caption="유량계 대시보드 실행 화면")


def slide_5_airbook(prs):
    slide = new_slide(prs, "Module B & D: Windows 서버 AIRBOOK-FAS 관제", 5)
    feature_cards(slide, [
        ("CPU·RAM·DISK 실시간 게이지",
         "자원 사용률을 게이지로 표시하고, 임계치 초과 시 경고 표시와 경고음 발생"),
        ("점검 배치 자동 실행",
         "C:\\checkPMI\\ 아래 점검 배치(F100 계열)를 실행하고 결과 CSV·TXT를 logs\\ 에 저장"),
        ("누적 로그 파싱과 조회",
         "system_accumulated.log를 읽어 최근 항목을 보여주고, 키워드 검색 지원"),
    ], w=5.9)
    place_capture_area(slide, 6.9, 1.6, 5.8, 5.0,
                       keywords=["server", "checkserver", "airbook", "fas", "서버", "monitor"],
                       caption="서버 관제 GUI 실행 화면")


def slide_6_module_e(prs):
    slide = new_slide(prs, "Module E: Rust 기반 11개 탭 확장 관제 아키텍처", 6)
    add_card(slide, 0.6, 1.4, 12.1, 0.8, fill=NAVY, line=NAVY)
    add_text(slide, 0.85, 1.5, 11.6, 0.6,
             "B의 Python 원본을 Rust(egui 단일 파일)로 옮기고, 프로세스맵·스케줄러·네트워크·핑·스크립트 편집을 추가",
             size=15, bold=True, color=WHITE, anchor=MSO_ANCHOR.MIDDLE)
    tabs = ["① 대시보드", "② 프로세스", "③ 프로세스맵", "④ 작업 스케줄러",
            "⑤ 네트워크", "⑥ 핑(Ping)", "⑦ 점검 실행", "⑧ 결과 조회",
            "⑨ 로그", "⑩ 스크립트 편집", "⑪ 설정"]
    cols, rows = 3, 4  # 4행 × 3열 그리드
    card_w, card_h, gap_x, gap_y = 3.9, 1.2, 0.2, 0.2
    for i, tab in enumerate(tabs):
        r, c = divmod(i, cols)
        x = 0.6 + c * (card_w + gap_x)
        y = 2.5 + r * (card_h + gap_y)
        card = add_card(slide, x, y, card_w, card_h, line=BLUE)
        add_shape_label(card, tab, size=16, bold=True, color=NAVY)
    # 마지막 칸(12번째)은 요약 카드
    x = 0.6 + 2 * (card_w + gap_x)
    y = 2.5 + 3 * (card_h + gap_y)
    summary = add_card(slide, x, y, card_w, card_h, fill=ORANGE, line=ORANGE)
    add_shape_label(summary, "탭 11개 · 단일 exe", size=15, bold=True, color=WHITE)


def slide_7_llm(prs):
    slide = new_slide(prs, "LLM 코딩 에이전트 활용 전략 및 핵심 프롬프트", 7)
    phases = [
        ("Phase 1", "프로토콜 명세 파싱\n& Python 구현", BLUE),
        ("Phase 2", "PyQt6 UI를 Rust egui로\n구조 포팅", ORANGE),
        ("Phase 3", "배치·PowerShell 연동\n& 보안 마스킹 자동화", NAVY),
    ]
    x = 0.6
    for i, (tag, desc, color) in enumerate(phases):
        shape = add_card(slide, x, 1.6, 3.95, 1.9, fill=color, line=color,
                         shape=MSO_SHAPE.CHEVRON if i else MSO_SHAPE.PENTAGON)
        add_shape_label(shape, f"{tag}\n{desc}", size=15, bold=True, color=WHITE)
        x += 4.1
    add_card(slide, 0.6, 3.8, 12.1, 3.0)
    add_text(slide, 0.9, 3.95, 11.5, 0.5, "실제 사용한 핵심 프롬프트 (요약)", size=16, bold=True, color=NAVY)
    add_text(slide, 0.9, 4.5, 11.5, 2.3, [
        "① \"FSC400 매뉴얼의 MODBUS-RTU 응답 헥사 프레임을 분석하고, 2워드 float의 워드 순서(CDAB)를 처리하는 파서를 작성해줘.\"",
        "② \"기존 PyQt6 서버 관제 UI의 11개 탭 구조와 로직을 Rust egui로 옮겨줘. 비동기 감시와 차트 렌더링을 중점적으로.\"",
        "③ \"배치(.bat)와 PowerShell(.ps1)을 연동해 CPU·RAM·DISK를 점검하고 결과를 CSV로 파싱해 GUI에 반영하는 로직을 작성해줘.\"",
    ], size=13)


def slide_8_troubleshooting(prs):
    slide = new_slide(prs, "주요 트러블슈팅 및 디버깅 해결 과정", 8)
    headers = ["발생 이슈", "원인 분석", "LLM 협업 해결 결과"]
    rows = [
        ["MODBUS 워드 순서(Endian) 오차",
         "FSC400 응답의 2워드 float 순서가 표준 ABCD와 달라 값이 튐",
         "매뉴얼 예제 바이트를 재계산해 CDAB 규칙 확정, 디코더에 워드 스와핑 로직 추가"],
        ["GUI 메인 스레드 블로킹",
         "로그 파싱·네트워크 핑 등 긴 작업이 UI 루프에서 실행되어 화면 멈춤",
         "Python은 threading, Rust는 std::thread + mpsc 채널로 수집과 UI 분리"],
        ["Windows SDK kernel32.lib 링커 및 assets/ 임베딩",
         "SDK 미설치 시 링크 실패, assets/ 파일이 없으면 include_bytes! 컴파일 실패",
         "Windows SDK를 빌드 전제 조건으로 명시, checkPC.bat·ps1 샘플을 보충해 cargo check 통과"],
    ]
    col_w = [3.4, 4.2, 4.5]
    tbl = slide.shapes.add_table(4, 3, Inches(0.6), Inches(1.5), Inches(sum(col_w)), Inches(5.2)).table
    for c, w in enumerate(col_w):
        tbl.columns[c].width = Inches(w)
    for r, data in enumerate([headers] + rows):
        for c, val in enumerate(data):
            cell = tbl.cell(r, c)
            cell.text = ""
            cell.fill.solid()
            cell.fill.fore_color.rgb = NAVY if r == 0 else (WHITE if r % 2 else RGBColor(0xEF, 0xF6, 0xFF))
            cell.vertical_anchor = MSO_ANCHOR.MIDDLE
            cell.word_wrap = True
            run = cell.text_frame.paragraphs[0].add_run()
            run.text = val
            set_font(run, 14 if r == 0 else 13, bold=(r == 0 or c == 0),
                     color=WHITE if r == 0 else TEXT)


def slide_9_results(prs):
    slide = new_slide(prs, "실행 검증 결과 및 기대 효과", 9)
    kpis = [
        ("36~70 MB → 15 MB", "Python 단일 exe 대비 Rust(E) 단일 exe 크기\n(실측: A 69.6 MB, B 36.4 MB, E 15.3 MB)", ORANGE),
        ("11개 기능 통합", "관제 기능을 단일 checkserver.exe(탭 11개)로 통합", BLUE),
        ("마스킹 · 샘플 검증", "사설 IP 마스킹, sample_data/로 장비 없이 시연 가능", NAVY),
    ]
    for i, (big, small, color) in enumerate(kpis):
        x = 0.6 + i * 4.1
        add_card(slide, x, 1.5, 3.9, 2.3, line=color)
        add_card(slide, x, 1.5, 3.9, 0.12, fill=color, line=color, shape=MSO_SHAPE.RECTANGLE)
        add_text(slide, x + 0.2, 1.8, 3.5, 0.7, big, size=22, bold=True, color=color)
        add_text(slide, x + 0.2, 2.6, 3.5, 1.1, small, size=12, color=TEXT)
    add_card(slide, 0.6, 4.1, 12.1, 2.8)
    add_text(slide, 0.9, 4.25, 11.5, 0.5, "검증 현황 및 향후 계획", size=16, bold=True, color=NAVY)
    add_text(slide, 0.9, 4.8, 11.5, 2.0, [
        "• A(Python): 시뮬레이션 수신·CSV 기록 확인 / B(Python): 기본 UI 동작 확인",
        "• C·D·E(Rust): cargo check 통과 (E는 경고 없음), 실행 파일 빌드와 실장비 연동은 미완",
        "• 샘플 CSV는 A의 이력 파서로 21행 읽힘을 확인, MODBUS 샘플 프레임은 CRC 검증 완료",
        "• 향후: 실장비(FSC400, FAS 서버) 연동 테스트와 Rust 릴리스 빌드 배포",
    ], size=13)


def create_presentation():
    prs = Presentation()
    prs.slide_width = Inches(SLIDE_W)
    prs.slide_height = Inches(SLIDE_H)
    slide_1_cover(prs)
    slide_2_intent(prs)
    slide_3_architecture(prs)
    slide_4_fsc400(prs)
    slide_5_airbook(prs)
    slide_6_module_e(prs)
    slide_7_llm(prs)
    slide_8_troubleshooting(prs)
    slide_9_results(prs)
    prs.save(str(OUTPUT_PATH))
    print(f"Presentation saved to {OUTPUT_PATH} ({len(prs.slides)} slides)")


if __name__ == "__main__":
    create_presentation()
