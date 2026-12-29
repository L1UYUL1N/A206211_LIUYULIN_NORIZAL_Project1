from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_COLOR_INDEX

ROOT = Path(r"E:\TTTM2213\A206211_LIUYULIN_NORIZAL_Project1")
SHOTS = ROOT / "screenshots"
OUT = ROOT / "A206211_LIUYULIN_NORIZAL_Project1_Report.docx"

INK = RGBColor(0x11, 0x11, 0x14)
BODY = RGBColor(0x33, 0x33, 0x38)
MUTED = RGBColor(0x6B, 0x6B, 0x74)
ORANGE = RGBColor(0xE8, 0x62, 0x24)
MINT = RGBColor(0x1F, 0x9E, 0x76)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)


def shade(cell, hex_fill):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    tcPr.append(shd)


def cell_margins(table, top=80, bottom=80, left=110, right=110):
    tblPr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for side, value in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        node = OxmlElement(f"w:{side}")
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")
        mar.append(node)
    tblPr.append(mar)


def no_borders(table):
    tbl = table._tbl
    tblPr = tbl.tblPr
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "nil")
        borders.append(el)
    tblPr.append(borders)


def set_col_widths(table, widths):
    for row in table.rows:
        for idx, width in enumerate(widths):
            row.cells[idx].width = width


def para(doc, text="", size=10.5, color=BODY, bold=False, italic=False,
         before=0, after=6, align=None, line=1.18):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(before)
    p.paragraph_format.space_after = Pt(after)
    p.paragraph_format.line_spacing = line
    if align is not None:
        p.alignment = align
    run = p.add_run(text)
    run.font.size = Pt(size)
    run.font.color.rgb = color
    run.bold = bold
    run.italic = italic
    run.font.name = "Segoe UI"
    return p


def lead_para(doc, lead, text, size=10.5):
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    p.paragraph_format.line_spacing = 1.18
    r = p.add_run(lead)
    r.bold = True
    r.font.size = Pt(size)
    r.font.color.rgb = INK
    r.font.name = "Segoe UI"
    r2 = p.add_run(text)
    r2.font.size = Pt(size)
    r2.font.color.rgb = BODY
    r2.font.name = "Segoe UI"
    return p


def heading(doc, text, level=1):
    if level == 1:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(16)
        p.paragraph_format.space_after = Pt(6)
        r = p.add_run(text)
        r.bold = True
        r.font.size = Pt(19)
        r.font.color.rgb = INK
        r.font.name = "Segoe UI"
        # orange rule under heading
        pPr = p._p.get_or_add_pPr()
        pbdr = OxmlElement("w:pBdr")
        bottom = OxmlElement("w:bottom")
        bottom.set(qn("w:val"), "single")
        bottom.set(qn("w:sz"), "12")
        bottom.set(qn("w:space"), "4")
        bottom.set(qn("w:color"), "FF7A3D")
        pbdr.append(bottom)
        pPr.append(pbdr)
    else:
        p = doc.add_paragraph()
        p.paragraph_format.space_before = Pt(10)
        p.paragraph_format.space_after = Pt(3)
        r = p.add_run(text)
        r.bold = True
        r.font.size = Pt(12)
        r.font.color.rgb = ORANGE
        r.font.name = "Segoe UI"
    return p


def bullet(doc, text, bold_prefix=None):
    p = doc.add_paragraph(style="List Bullet")
    p.paragraph_format.space_after = Pt(3)
    p.paragraph_format.line_spacing = 1.12
    if bold_prefix:
        r = p.add_run(bold_prefix)
        r.bold = True
        r.font.size = Pt(10.5)
        r.font.color.rgb = INK
        r.font.name = "Segoe UI"
    r2 = p.add_run(text)
    r2.font.size = Pt(10.5)
    r2.font.color.rgb = BODY
    r2.font.name = "Segoe UI"
    return p


def code_block(doc, code):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(4)
    p.paragraph_format.space_after = Pt(8)
    p.paragraph_format.left_indent = Inches(0.12)
    p.paragraph_format.line_spacing = 1.0
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), "F2F2F5")
    pPr.append(shd)
    r = p.add_run(code)
    r.font.name = "Consolas"
    r.font.size = Pt(8)
    r.font.color.rgb = RGBColor(0x24, 0x24, 0x2A)
    return p


def caption(doc, text):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(2)
    p.paragraph_format.space_after = Pt(8)
    r = p.add_run(text)
    r.italic = True
    r.font.size = Pt(8.5)
    r.font.color.rgb = MUTED
    r.font.name = "Segoe UI"


def add_page_number(paragraph):
    paragraph.alignment = WD_ALIGN_PARAGRAPH.RIGHT
    run = paragraph.add_run("Huawei Health · A206211 · ")
    run.font.size = Pt(8)
    run.font.color.rgb = MUTED
    run.font.name = "Segoe UI"
    fldChar = OxmlElement("w:fldChar")
    fldChar.set(qn("w:fldCharType"), "begin")
    instrText = OxmlElement("w:instrText")
    instrText.set(qn("xml:space"), "preserve")
    instrText.text = "PAGE"
    fldEnd = OxmlElement("w:fldChar")
    fldEnd.set(qn("w:fldCharType"), "end")
    run._r.append(fldChar)
    run._r.append(instrText)
    run._r.append(fldEnd)


def screenshot_row(doc, items, widths):
    table = doc.add_table(rows=1, cols=len(items))
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    no_borders(table)
    cell_margins(table, 20, 20, 20, 20)
    for idx, (path, label) in enumerate(items):
        cell = table.rows[0].cells[idx]
        cell.width = widths[idx]
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.add_run().add_picture(str(path), width=widths[idx])
        cap = cell.add_paragraph()
        cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        r = cap.add_run(label)
        r.font.size = Pt(8)
        r.font.color.rgb = MUTED
        r.font.name = "Segoe UI"
    return table


doc = Document()

# Page setup
section = doc.sections[0]
section.page_width = Inches(8.27)
section.page_height = Inches(11.69)
section.top_margin = Inches(0.65)
section.bottom_margin = Inches(0.65)
section.left_margin = Inches(0.72)
section.right_margin = Inches(0.72)

# Normal style
style = doc.styles["Normal"]
style.font.name = "Segoe UI"
style.font.size = Pt(10.5)
style.font.color.rgb = BODY

# Footer
footer_p = section.footer.paragraphs[0]
add_page_number(footer_p)

# ------------------------------------------------------------------ cover
cover = doc.add_table(rows=1, cols=1)
no_borders(cover)
cover.autofit = True
cell = cover.rows[0].cells[0]
shade(cell, "111114")
cell.width = Inches(6.83)
cp = cell.paragraphs[0]
cp.paragraph_format.space_before = Pt(16)
cp.paragraph_format.space_after = Pt(2)
r = cp.add_run("HUAWEI HEALTH")
r.bold = True
r.font.size = Pt(30)
r.font.color.rgb = WHITE
r.font.name = "Segoe UI"
cp2 = cell.add_paragraph()
cp2.paragraph_format.space_after = Pt(14)
r = cp2.add_run("A six-screen health companion for SDG 3")
r.font.size = Pt(13)
r.font.color.rgb = RGBColor(0xC9, 0xC9, 0xD2)
r.font.name = "Segoe UI"

para(doc, "PROJECT 1 · COMPLETE SDG MOBILE APPLICATION", 9, ORANGE, True, after=3, before=14)
para(doc, "Parts 1–3: Problem, UI + Navigation, ViewModel + Shared State", 22, INK, True, after=4, line=1.05)
para(doc, "TTTM2213 · Jetpack Compose · Individual project", 10, MUTED, after=4)
para(doc, "Student: LIUYULIN    ·    Matric: A206211    ·    Instructor: NORIZAL", 10, INK, True, after=10)

meta = doc.add_table(rows=2, cols=4)
no_borders(meta)
cell_margins(meta, 80, 80, 100, 100)
meta_data = [
    ("SDG THEME", "SDG 3 — Good Health and Well-being"),
    ("SCREENS", "6 screens · 5 bottom tabs"),
    ("STATE", "1 ViewModel · 1 shared UI state"),
    ("PERSISTENCE", "None (Room / cloud not allowed)"),
]
for i, (label, value) in enumerate(meta_data):
    c = meta.rows[0].cells[i]
    shade(c, "F3F3F6")
    p = c.paragraphs[0]
    p.paragraph_format.space_after = Pt(1)
    r = p.add_run(label)
    r.font.size = Pt(7.5)
    r.bold = True
    r.font.color.rgb = ORANGE
    r.font.name = "Segoe UI"
    p2 = c.add_paragraph()
    p2.paragraph_format.space_after = Pt(2)
    r = p2.add_run(value)
    r.font.size = Pt(9)
    r.font.color.rgb = INK
    r.font.name = "Segoe UI"

# ------------------------------------------------------------------ part 1
heading(doc, "Part 1 — SDG Problem Explanation", 1)

para(doc, "SDG 3 · Good Health and Well-being  |  Target 3.4: promote mental health and well-being and reduce premature mortality from non-communicable diseases.",
     9.5, ORANGE, True, after=8)

lead_para(doc, "The problem. ",
          "Young adults often manage their health in fragments. A workout app counts exercise, a calorie app counts food, "
          "and a phone health app counts sleep, but none of them shows how last night's sleep, today's meals and today's "
          "movement add up. University students are especially exposed to irregular sleep, long sedentary study sessions "
          "and skipped meals, yet the consequences are invisible in the moment. Without a simple feedback loop, healthy "
          "choices feel abstract and are easy to postpone.")

lead_para(doc, "Why it matters. ",
          "Daily habits compound. Poor sleep, physical inactivity and poor nutrition are major modifiable risk factors for "
          "non-communicable diseases and can affect mood, concentration and academic performance. A tool that makes the "
          "connection visible — without subscriptions, accounts or guilt — can help young people notice patterns early and "
          "take one small action today.")

lead_para(doc, "The solution. ",
          "Huawei Health is a private, offline health journal with six screens and five bottom-bar functions. A user logs a "
          "workout, sleep, meal or weigh-in in a few seconds. The app turns those entries into a transparent daily Wellness "
          "Score (40% movement, 35% sleep, 25% nutrition), a weekly movement chart, averages, trends and editable goals. "
          "All data lives in the ViewModel and is cleared when the app is closed; no Room database, no cloud and no "
          "personal account are used.")

lead_para(doc, "Impact. ",
          "The app improves health awareness and health literacy at the moment of decision. It helps a student answer "
          "questions such as “Am I moving enough this week?”, “How does my sleep compare with my target?” and “How close "
          "am I to my daily energy goal?” — the first step towards sustained behaviour change.")

# ------------------------------------------------------------------ part 2
heading(doc, "Part 2 — UI + Navigation", 1)
para(doc, "The UI translates the reference dashboard into a dark, card-based Material 3 interface: charcoal surfaces, "
          "oversized numeric values, muted captions and colour-coded habit categories. Each card is a reusable composable, "
          "and every screen reads from the same state object.", 10.5, BODY, after=8)

heading(doc, "Six screens: five bottom-bar functions + detail", 2)
roles = doc.add_table(rows=7, cols=3)
roles.style = "Table Grid"
cell_margins(roles, 55, 55, 80, 80)
roles_header = ["#", "Screen / bottom tab", "Role"]
for i, text in enumerate(roles_header):
    c = roles.rows[0].cells[i]
    shade(c, "111114")
    p = c.paragraphs[0]
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(9)
    r.font.color.rgb = WHITE
    r.font.name = "Segoe UI"
role_rows = [
    ("1", "Today  ·  tab 1", "Home dashboard: greeting, streak, daily check-in prompt and four metric cards."),
    ("2", "History  ·  tab 2", "Summary list grouped by date, filterable by habit type."),
    ("3", "New check-in  ·  tab 3", "Form input (Add): Workout / Sleep / Meal / Weight, validate and save."),
    ("4", "Insights  ·  tab 4", "Calculation/processing: weekly score, charts, averages, score breakdown and goals."),
    ("5", "Profile  ·  tab 5", "Edit display name, view target progress and milestones, reset demo data."),
    ("6", "Check-in detail", "Sub-screen: full value, stats, goal progress, note and delete."),
]
for row_idx, (num, name, role) in enumerate(role_rows, start=1):
    values = (num, name, role)
    for col_idx, value in enumerate(values):
        c = roles.rows[row_idx].cells[col_idx]
        if row_idx % 2 == 0:
            shade(c, "F7F7F9")
        p = c.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(value)
        r.font.size = Pt(8.2)
        r.font.color.rgb = INK if col_idx != 2 else BODY
        r.bold = col_idx == 1
        r.font.name = "Segoe UI"
set_col_widths(roles, [Inches(0.35), Inches(1.55), Inches(4.9)])

para(doc, "", 4, after=0)
screenshot_row(
    doc,
    [(SHOTS / "01_today.png", "Today dashboard"),
     (SHOTS / "02_history.png", "History"),
     (SHOTS / "03_insights.png", "Insights")],
    [Inches(2.18), Inches(2.18), Inches(2.18)]
)
caption(doc, "Captured from the debug build on an Android 37 emulator. The five-item bottom bar is visible on every "
              "top-level screen. Profile is screenshot 06; the form and detail screens are 04 and 05.")

# ------------------------------------------------------------------ nav page
heading(doc, "Navigation flow and routes", 2)
para(doc, "Navigation Compose drives a single NavHost with six destinations. Five are bottom-bar functions — Today, "
          "History, Add, Insights and Profile. The Add form keeps the bar visible; only detail is a focused sub-screen "
          "that hides the bar and shows a back arrow.", 10.5, BODY, after=8)

pic = doc.add_paragraph()
pic.alignment = WD_ALIGN_PARAGRAPH.CENTER
pic.add_run().add_picture(str(SHOTS / "nav_flow.png"), width=Inches(6.6))
caption(doc, "Navigation graph: five bottom-bar functions plus the parameterised detail sub-screen.")

routes = doc.add_table(rows=7, cols=3)
routes.style = "Table Grid"
cell_margins(routes, 50, 50, 75, 75)
header = ["Route", "Argument", "Opened from"]
for i, text in enumerate(header):
    c = routes.rows[0].cells[i]
    shade(c, "111114")
    p = c.paragraphs[0]
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(8.5)
    r.font.color.rgb = WHITE
    r.font.name = "Segoe UI"
route_rows = [
    ("home", "—", "Bottom tab 1"),
    ("history", "—", "Bottom tab 2, “See all”"),
    ("log?type={type}", "optional EntryType", "Bottom tab 3 (Add), orange +"),
    ("insights", "—", "Bottom tab 4, weekly card"),
    ("profile", "—", "Bottom tab 5"),
    ("detail/{entryId}", "Long id", "Recent row, History row, after save"),
]
for row_idx, values in enumerate(route_rows, start=1):
    for col_idx, value in enumerate(values):
        c = routes.rows[row_idx].cells[col_idx]
        if row_idx % 2 == 0:
            shade(c, "F7F7F9")
        p = c.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(value)
        r.font.size = Pt(8.5)
        r.font.name = "Consolas" if col_idx < 2 else "Segoe UI"
        r.font.color.rgb = INK
set_col_widths(routes, [Inches(1.55), Inches(1.3), Inches(3.95)])

para(doc, "", 4, after=0)
para(doc, "Lab 1 components used: Scaffold, NavHost, LazyVerticalGrid, LazyColumn, Card, Text, Icon, OutlinedTextField, "
          "Button, TextButton, NavigationBar, AlertDialog and custom Canvas charts (Sparkline, ProgressRing, GradientBar, "
          "WeeklyBars). Typography, spacing and card shapes are applied consistently through the theme.", 9.5, BODY, after=4)

# ------------------------------------------------------------------ part 3
heading(doc, "Part 3 — ViewModel + Shared State", 1)
para(doc, "HealthViewModel is created once in MainActivity and passed into HuaweiHealthApp, where every destination receives "
          "the same instance. It owns one observable HealthUiState; there is no second copy of the data in any screen.", 10.5, BODY, after=6)

pic = doc.add_paragraph()
pic.alignment = WD_ALIGN_PARAGRAPH.CENTER
pic.add_run().add_picture(str(SHOTS / "architecture.png"), width=Inches(6.6))
caption(doc, "One ViewModel instance holds one immutable state object. Screens call methods and observe the state.")

code_block(doc,
"""class HealthViewModel : ViewModel() {
    var uiState by mutableStateOf(HealthUiState())
        private set

    fun addEntry(type: EntryType, title: String, amount: Float,
                 note: String, intensity: Intensity): Long {
        val entry = HealthEntry(nextId++, type, title.trim(), amount,
                                note.trim(), LocalDate.now(), LocalTime.now(), intensity)
        uiState = uiState.copy(entries = uiState.entries + entry)
        return entry.id
    }
}""")

lead_para(doc, "Adding an item → seeing it elsewhere. ",
          "The form keeps draft text in local rememberSaveable state. Save calls addEntry, which appends the new entry and "
          "returns its id; Navigation then opens detail/{id}. Detail resolves the item from the ViewModel, while Today and "
          "History recompose with the new list and Insights recalculates totals, averages and the weekly score. Deleting "
          "from Detail calls deleteEntry and updates every screen immediately.")

lead_para(doc, "Derived data, not duplicated state. ",
          "todayWorkoutMinutes, todayCalories, todayBurn, latestSleepHours, latestWeight, streak, weekDays, "
          "weeklyAverageScore, averageSleep and scoreBreakdown(date) are computed getters. Since they are calculated from "
          "the single entries list, they cannot go out of sync.")

lead_para(doc, "Goals are shared too. ",
          "Insights can change the activity, sleep and calorie targets through updateActivityGoal/updateSleepGoal/"
          "updateCalorieGoal. Navigating back to Today shows the new target and recalculated progress — a second visible "
          "proof that state is shared. Profile edits the same state: updateUserName changes the avatar initial on Today and the "
          "name shown on Profile, while resetDemoData restores the seven-day sample set.")

lead_para(doc, "No Room, no cloud. ",
          "The brief excludes Room and cloud services, so the app uses ViewModel state only. Data is intentionally "
          "session-only; the seven days of sample check-ins exist so the dashboard is populated on first launch.")

# ------------------------------------------------------------------ page 5
doc.add_page_break()
heading(doc, "Lab 1–4 mapping and verification", 1)
lab = doc.add_table(rows=5, cols=3)
lab.style = "Table Grid"
cell_margins(lab, 70, 70, 80, 80)
headers = ["Lab", "Where it appears", "What was applied"]
for i, text in enumerate(headers):
    c = lab.rows[0].cells[i]
    shade(c, "111114")
    p = c.paragraphs[0]
    r = p.add_run(text)
    r.bold = True
    r.font.size = Pt(8.5)
    r.font.color.rgb = WHITE
    r.font.name = "Segoe UI"
lab_rows = [
    ("Lab 1\nUI", "HomeScreen.kt\nCommon.kt",
     "Material 3 cards, text, icons, grid/list layouts, text fields, buttons, navigation bar, dialogs and custom Canvas charts."),
    ("Lab 2\nState", "LogEntryScreen.kt\nHealthViewModel.kt",
     "rememberSaveable for the form draft (title, amount, note, selectedType); mutableStateOf(HealthUiState()) as the shared state."),
    ("Lab 3\nTheme", "ui/theme/*\nMainActivity.kt",
     "HuaweiHealthTheme: dark Material 3 scheme, custom type scale, 24 dp shapes. Applied at the top of setContent."),
    ("Lab 4\nNavigation", "HuaweiHealthApp.kt",
     "NavHost with 6 destinations (5 bottom tabs + detail), optional and Long arguments, saved tab state and transitions."),
]
for row_idx, values in enumerate(lab_rows, start=1):
    for col_idx, value in enumerate(values):
        c = lab.rows[row_idx].cells[col_idx]
        if row_idx % 2 == 0:
            shade(c, "F7F7F9")
        p = c.paragraphs[0]
        p.paragraph_format.space_after = Pt(0)
        r = p.add_run(value)
        r.font.size = Pt(8.5)
        r.font.bold = col_idx == 0
        r.font.color.rgb = INK
        r.font.name = "Segoe UI"
set_col_widths(lab, [Inches(0.8), Inches(1.7), Inches(4.3)])

heading(doc, "Build and test status", 2)
bullet(doc, "Debug APK assembled successfully with AGP 8.5.2, Gradle 8.7, Kotlin 1.9.24 and compileSdk 34.")
bullet(doc, "Installed and exercised on an Android 37 emulator: Today → Add tab → Save → Detail → Back → History → Insights → Profile.")
bullet(doc, "HealthViewModelTest: 6 tests passed — add/delete an entry, goal changes, decimal-hour formatting, shared profile name and reset-to-demo all behave correctly.")
bullet(doc, "APK: app/build/outputs/apk/debug/app-debug.apk. Source: app/src/main/java/com/huaweihealth/app/.")

heading(doc, "Presentation reminders", 2)
para(doc, "Use PRESENTATION_SCRIPT.md for the 3-minute script and 代码展示指南.md for Chinese code annotations. "
          "The short version: (1) SDG 3 and the fragmented-habits problem; (2) show the five bottom tabs, add a workout, "
          "open Detail, then History / Insights / Profile; (3) point to Lab 1 components, Lab 2 state names, Lab 3 theme "
          "call site and Lab 4 routes. Finish by changing a goal on Insights and returning to Today to show shared state.",
     10, BODY, after=6)

para(doc, "Project folder: A206211_LIUYULIN_NORIZAL_Project1 · Submit this folder (or its ZIP) to UKMFolio.",
     8.5, MUTED, italic=True, before=10, after=0)

doc.save(OUT)
print("saved", OUT)
