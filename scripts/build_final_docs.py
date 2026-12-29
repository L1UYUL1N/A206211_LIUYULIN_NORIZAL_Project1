from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(r"E:\TTTM2213\A206211_LIUYULIN_NORIZAL_Project1")
INK = RGBColor(0x11, 0x11, 0x14)
BODY = RGBColor(0x33, 0x33, 0x38)
MUTED = RGBColor(0x6B, 0x6B, 0x74)
ORANGE = RGBColor(0xE8, 0x62, 0x24)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)


def shade(cell, hex_fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    tcPr.append(shd)


def no_borders(table):
    tblPr = table._tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "nil")
        borders.append(el)
    tblPr.append(borders)


def cell_margins(table, top=70, bottom=70, left=110, right=110):
    tblPr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for side, value in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")
        mar.append(node)
    tblPr.append(mar)


def para(doc, text="", size=10.5, color=BODY, bold=False, italic=False,
         before=0, after=6, line=1.16, align=None):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = line
    if align is not None:
        p.alignment = align
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.font.color.rgb = color
    r.bold = bold
    r.italic = italic
    r.font.name = "Segoe UI"
    return p


def lead(doc, label, text, size=10.5):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(1)
    p.paragraph_format.space_after = Pt(7)
    p.paragraph_format.line_spacing = 1.16
    r = p.add_run(label)
    r.bold = True
    r.font.size = Pt(size)
    r.font.color.rgb = ORANGE
    r.font.name = "Segoe UI"
    r = p.add_run(text)
    r.font.size = Pt(size)
    r.font.color.rgb = BODY
    r.font.name = "Segoe UI"
    return p


def heading(doc, text, size=13, before=10, after=3):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(size)
    r.font.color.rgb = ORANGE
    r.font.name = "Segoe UI"
    return p


def code(doc, text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.1)
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.0
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), "F2F2F5")
    pPr.append(shd)
    r = p.add_run(text)
    r.font.name = "Consolas"
    r.font.size = Pt(8)
    r.font.color.rgb = RGBColor(0x24, 0x24, 0x2A)


def banner(doc, title, subtitle):
    table = doc.add_table(rows=1, cols=1)
    no_borders(table)
    c = table.rows[0].cells[0]
    shade(c, "111114")
    p = c.paragraphs[0]
    p.paragraph_format.space_before = Pt(12)
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(title)
    r.bold = True
    r.font.size = Pt(24)
    r.font.color.rgb = WHITE
    r.font.name = "Segoe UI"
    p2 = c.add_paragraph()
    p2.paragraph_format.space_after = Pt(11)
    r = p2.add_run(subtitle)
    r.font.size = Pt(10.5)
    r.font.color.rgb = RGBColor(0xC9, 0xC9, 0xD2)
    r.font.name = "Segoe UI"


def footer(doc):
    p = doc.sections[0].footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    r = p.add_run("Huawei Health · A206211 · LIUYULIN · NORIZAL")
    r.font.size = Pt(8)
    r.font.color.rgb = MUTED
    r.font.name = "Segoe UI"


def base():
    doc = Document()
    s = doc.sections[0]
    s.page_width = Inches(8.27)
    s.page_height = Inches(11.69)
    s.top_margin = Inches(0.7)
    s.bottom_margin = Inches(0.7)
    s.left_margin = Inches(0.75)
    s.right_margin = Inches(0.75)
    style = doc.styles["Normal"]
    style.font.name = "Segoe UI"
    style.font.size = Pt(10.5)
    style.font.color.rgb = BODY
    footer(doc)
    return doc


# ---------------------------------------------------------------------
# Problem statement — concise, roughly the length of the provided template
# ---------------------------------------------------------------------
doc = base()
banner(doc, "HUAWEI HEALTH", "Problem Statement · TTTM2213 Project 1 · SDG 3, Malaysia")
para(doc, "Student: LIUYULIN    ·    Matric: A206211    ·    Instructor: NORIZAL",
     9.5, INK, True, before=10, after=8)

box = doc.add_table(rows=1, cols=1)
no_borders(box)
cell_margins(box, 80, 80, 120, 120)
c = box.rows[0].cells[0]
shade(c, "FFF1E9")
p = c.paragraphs[0]
p.paragraph_format.space_after = Pt(0)
r = p.add_run("Selected SDG: ")
r.bold = True
r.font.size = Pt(10)
r.font.color.rgb = ORANGE
r.font.name = "Segoe UI"
r = p.add_run("SDG 3 – Good Health and Well-being (Malaysia)")
r.font.size = Pt(10)
r.font.color.rgb = INK
r.font.name = "Segoe UI"

heading(doc, "Problem Statement & Why It Matters", 15, 10, 2)
lead(doc, "WHY: ",
     "Malaysia faces a growing but preventable health burden. NHMS 2023 found that 54.4% of "
     "Malaysian adults were overweight or obese (Institute for Public Health, 2024), and WHO "
     "estimates that 31% of adults worldwide were insufficiently active in 2022 (World Health "
     "Organization, 2024). The pattern starts early: 56.3% of 263 pharmacy undergraduates at "
     "Universiti Malaya were physically inactive (Saleem et al., 2026), while 60.2% of 384 "
     "Malaysian university students had poor sleep quality (Vijayan et al., 2025). Yet many health "
     "apps are cluttered, track only one habit, or require an account, so students cannot see how "
     "sleep, movement and food combine. This matters because these behaviours affect "
     "non-communicable disease risk, mood, concentration and academic performance, and directly "
     "support SDG 3 target 3.4 on prevention and mental well-being.")

heading(doc, "Proposed Solution: Huawei Health", 13, 7, 2)
lead(doc, "WHO: ",
     "Huawei Health is designed for Malaysian university students and young working adults aged "
     "18–30, especially beginners who need a low-pressure, private and affordable way to start.")

lead(doc, "WHAT: ",
     "Huawei Health is a six-screen Jetpack Compose app with five bottom tabs: Today, History, "
     "Add, Insights and Profile. Users log workouts, sleep, meals and weight; the app turns the "
     "entries into a daily Wellness Score (40% movement, 35% sleep, 25% nutrition), weekly charts, "
     "a filterable history, detailed records and editable goals. One shared ViewModel updates every "
     "screen immediately, and the app is completely offline and account-free.")

heading(doc, "References", 11, 9, 2)
refs = [
    "Institute for Public Health (IKU), Ministry of Health Malaysia. (2024). National Health and "
    "Morbidity Survey (NHMS) 2023: Non-communicable diseases and healthcare demand — Key findings. "
    "https://iku.nih.gov.my/images/nhms2023/key-findings-nhms-2023.pdf",
    "World Health Organization. (2024, June 26). Nearly 1.8 billion adults at risk of disease from "
    "not doing enough physical activity. https://www.who.int/news/item/26-06-2024-nearly-1-8-billion-"
    "adults-at-risk-of-disease-from-not-doing-enough-physical-activity",
    "Saleem, F., Teng, L. L., Shabaruddin, F. H., Ibrahim, B., Rehman, I. U., Godman, B., & Bashaar, "
    "M. (2026). Barriers to physical activity among pharmacy undergraduates at Universiti Malaya, "
    "Malaysia: Profiles and associated factors from a cross-sectional study. BMC Public Health, 26, "
    "1837. https://doi.org/10.1186/s12889-026-27577-w",
    "Vijayan, L. S., Raja, S., Yong Khang, Y., & Harbaksh Singh, A.-S. (2025). Sleep quality, sleep "
    "hygiene practices and their influencing factors among Malaysian university students: A "
    "cross-sectional study. Malaysian Family Physician, 20, 22. "
    "https://e-mfp.org/article/sleep-quality-sleep-hygiene-practices-and-their-influencing-factors-"
    "among-malaysian-university-students-a-cross-sectional-study/",
    "United Nations. (n.d.). Goal 3: Ensure healthy lives and promote well-being for all at all ages. "
    "https://www.un.org/sustainabledevelopment/health/",
]
for i, ref in enumerate(refs, 1):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(0.2)
    p.paragraph_format.first_line_indent = Inches(-0.2)
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.05
    r = p.add_run(f"[{i}] ")
    r.bold = True
    r.font.size = Pt(8.5)
    r.font.color.rgb = ORANGE
    r.font.name = "Segoe UI"
    r = p.add_run(ref)
    r.font.size = Pt(8.5)
    r.font.color.rgb = BODY
    r.font.name = "Segoe UI"

para(doc, "Prepared for TTTM2213 Project 1 · Individual work · 2026",
     8.5, MUTED, italic=True, before=7, after=0)
out1 = ROOT / "A206211_LIUYULIN_NORIZAL_Project1_ProblemStatement.docx"
doc.save(out1)
print("saved", out1)


# ---------------------------------------------------------------------
# Video script — fully English version
# ---------------------------------------------------------------------
doc = base()
banner(doc, "HUAWEI HEALTH", "2-Minute Video Presentation Script · English Version · SDG 3, Malaysia")
para(doc, "Student: LIUYULIN    ·    Matric: A206211    ·    Instructor: NORIZAL",
     9.5, INK, True, before=10, after=3)
para(doc, "Target length: 1:50–2:00  ·  Voiceover: ~235 words  ·  Record at 1080p",
     8.8, MUTED, after=7)

heading(doc, "How the video meets the brief", 11, 5, 2)
req = doc.add_table(rows=6, cols=3)
req.style = "Table Grid"
cell_margins(req, 45, 45, 70, 70)
for i, text in enumerate(["Requirement", "Time", "Evidence to show"]):
    c = req.rows[0].cells[i]
    shade(c, "111114")
    r = c.paragraphs[0].add_run(text)
    r.bold = True
    r.font.size = Pt(8.2)
    r.font.color.rgb = WHITE
    r.font.name = "Segoe UI"
req_rows = [
    ("1. SDG problem", "0:00–0:20", "Say SDG 3 + inactivity/sleep problem; show Today."),
    ("2. App demo", "0:20–1:00", "Tap Today → History → Add → Insights → Profile."),
    ("3. Add + display", "1:00–1:25", "Add workout → Save → Detail → back to Today/History."),
    ("4. Project name", "throughout", "HUAWEI HEALTH wordmark at the top; app label in launcher."),
    ("5. Code", "1:25–2:00", "HuaweiHealthApp.kt routes/NavHost + HealthViewModel.kt uiState/addEntry."),
]
for row_idx, values in enumerate(req_rows, 1):
    for col_idx, value in enumerate(values):
        c = req.rows[row_idx].cells[col_idx]
        if row_idx % 2 == 0:
            shade(c, "F7F7F9")
        p = c.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(value)
        r.font.size = Pt(8.0)
        r.font.color.rgb = INK
        r.font.name = "Segoe UI"
for row in req.rows:
    row.cells[0].width = Inches(1.3)
    row.cells[1].width = Inches(0.9)
    row.cells[2].width = Inches(4.5)

heading(doc, "Script and screen actions", 11, 9, 2)
script = doc.add_table(rows=6, cols=3)
script.style = "Table Grid"
cell_margins(script, 45, 45, 65, 65)
for i, text in enumerate(["Time", "On screen", "Voiceover"]):
    c = script.rows[0].cells[i]
    shade(c, "111114")
    r = c.paragraphs[0].add_run(text)
    r.bold = True
    r.font.size = Pt(8.2)
    r.font.color.rgb = WHITE
    r.font.name = "Segoe UI"

script_rows = [
    ("0:00–0:20",
     "Today dashboard; HUAWEI HEALTH visible at the top.",
     "\u201cGood morning. My project is Huawei Health, for SDG 3 \u2014 Good Health and Well-being in Malaysia. "
     "Many university students are physically inactive and sleep poorly, but existing apps are cluttered, "
     "track only one habit, or require an account.\u201d"),
    ("0:20–0:40",
     "Show the five bottom tabs slowly: Today, History, Add, Insights, Profile.",
     "\u201cHuawei Health is a six-screen Jetpack Compose app with five bottom tabs. It lets students log "
     "workouts, sleep, meals and weight, then see a daily wellness score and weekly progress. Everything "
     "is private and offline.\u201d"),
    ("0:40–1:00",
     "Tap History, then Insights, then Profile; pause on the name and A206211.",
     "\u201cHere is the navigation: Today is the dashboard, History lists every check-in, Add is the form, "
     "Insights shows the weekly score, and Profile holds my goals and milestones. The project name, "
     "HUAWEI HEALTH, is visible at the top.\u201d"),
    ("1:00–1:25",
     "Add → enter \u201cEvening walk\u201d, 25 min → Save → Detail; return to Today, then History.",
     "\u201cNow I'll add a workout. In Add, I enter a 25-minute evening walk and save. The new item opens "
     "in Detail, read from the shared ViewModel. Back on Today, my activity minutes and score have "
     "updated, and the same record appears in History. That is the shared state working across screens.\u201d"),
    ("1:25–2:00",
     "Android Studio: show HuaweiHealthApp.kt routes/NavHost, then HealthViewModel.kt uiState/addEntry; return to Today.",
     "\u201cIn code, the NavHost has six destinations: home, history, log, insights, profile and detail with "
     "an entryId. HealthViewModel owns one uiState, created with mutableStateOf. addEntry copies a new list "
     "into uiState, so every screen recomposes. One ViewModel, five bottom functions, six screens, "
     "completely offline. Thank you.\u201d"),
]
for row_idx, values in enumerate(script_rows, 1):
    trPr = script.rows[row_idx]._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))
    for col_idx, value in enumerate(values):
        c = script.rows[row_idx].cells[col_idx]
        if row_idx % 2 == 0:
            shade(c, "F7F7F9")
        p = c.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.04
        r = p.add_run(value)
        r.font.size = Pt(7.9)
        r.font.color.rgb = INK if col_idx < 2 else BODY
        r.font.name = "Segoe UI"
for row in script.rows:
    row.cells[0].width = Inches(0.7)
    row.cells[1].width = Inches(2.0)
    row.cells[2].width = Inches(4.0)

doc.add_page_break()
heading(doc, "Code to show (1:25–2:00)", 11, 9, 2)
code(doc,
"""// HuaweiHealthApp.kt
const val HOME = "home"; const val HISTORY = "history"
const val INSIGHTS = "insights"; const val PROFILE = "profile"
const val LOG = "log?type={type}"; const val DETAIL = "detail/{entryId}"

NavHost(navController, startDestination = Routes.HOME) {
    composable(Routes.HOME) { HomeScreen(...) }
    composable(Routes.PROFILE) { ProfileScreen(...) }
    composable(Routes.DETAIL) { DetailScreen(entryId, ...) }
}

// HealthViewModel.kt
var uiState by mutableStateOf(HealthUiState())
uiState = uiState.copy(entries = uiState.entries + entry)""")
para(doc, "Point only at these lines. Mention that the five bottom tabs and the detail screen belong to the same NavHost.",
     8.5, MUTED, italic=True, after=5)

heading(doc, "Before recording", 11, 8, 2)
for text in [
    "Close other apps and notifications; enable Do Not Disturb.",
    "Open Today first; confirm HUAWEI HEALTH is visible.",
    "Rehearse the Add flow once so the new record and updated totals are ready.",
    "Keep HuaweiHealthApp.kt and HealthViewModel.kt open in Android Studio.",
    "Record one continuous take; restart rather than exceed 2:00.",
]:
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(text)
    r.font.size = Pt(9)
    r.font.color.rgb = BODY
    r.font.name = "Segoe UI"

para(doc, "The voiceover is about 235 words. At a calm 130 words per minute this is roughly 1:48, "
          "leaving time for taps and transitions.",
     8.5, MUTED, italic=True, before=6, after=0)
out2 = ROOT / "A206211_LIUYULIN_NORIZAL_Project1_VideoScript.docx"
doc.save(out2)
print("saved", out2)
