from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import math

OUT = Path(r"E:\TTTM2213\A206211_LIUYULIN_NORIZAL_Project1\screenshots")
OUT.mkdir(parents=True, exist_ok=True)

BG = "#0F0F12"
SURFACE = "#1B1B20"
SURFACE_2 = "#232329"
BORDER = "#35353D"
ORANGE = "#FF7A3D"
MINT = "#4BE3A3"
VIOLET = "#A983FF"
PINK = "#FF5C8A"
TEXT = "#F6F6F8"
MUTED = "#A2A2AD"
DIM = "#70707B"

FONT_DIR = Path(r"C:\Windows\Fonts")
def font(name, size):
    return ImageFont.truetype(str(FONT_DIR / name), size)

REG = "segoeui.ttf"
BOLD = "segoeuib.ttf"
SEMI = "seguisb.ttf"
MONO = "consola.ttf"


def center(draw, box, text, f, fill=TEXT):
    x0, y0, x1, y1 = box
    bbox = draw.textbbox((0, 0), text, font=f)
    tw, th = bbox[2] - bbox[0], bbox[3] - bbox[1]
    draw.text((x0 + (x1 - x0 - tw) / 2, y0 + (y1 - y0 - th) / 2 - bbox[1]), text, font=f, fill=fill)


def arrow(draw, start, end, color=ORANGE, width=4, head=14, dashed=False):
    if dashed:
        # simple dashed line
        dist = math.dist(start, end)
        steps = int(dist // 18)
        for i in range(steps):
            t0 = i / steps
            t1 = min(1.0, (i + 0.55) / steps)
            p0 = (start[0] + (end[0] - start[0]) * t0, start[1] + (end[1] - start[1]) * t0)
            p1 = (start[0] + (end[0] - start[0]) * t1, start[1] + (end[1] - start[1]) * t1)
            draw.line([p0, p1], fill=color, width=width)
    else:
        draw.line([start, end], fill=color, width=width)
    ang = math.atan2(end[1] - start[1], end[0] - start[0])
    left = (end[0] - head * math.cos(ang - math.pi / 6), end[1] - head * math.sin(ang - math.pi / 6))
    right = (end[0] - head * math.cos(ang + math.pi / 6), end[1] - head * math.sin(ang + math.pi / 6))
    draw.polygon([end, left, right], fill=color)


def pill(draw, xy, text, f, fg=MUTED, bg=SURFACE_2, padx=22, pady=10):
    x, y = xy
    bbox = draw.textbbox((0, 0), text, font=f)
    w = bbox[2] - bbox[0] + padx * 2
    h = bbox[3] - bbox[1] + pady * 2
    draw.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=bg, outline=BORDER, width=1)
    draw.text((x + padx, y + pady - bbox[1]), text, font=f, fill=fg)
    return w, h


# ---------------------------------------------------------------- nav flow
W, H = 1800, 900
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

d.text((80, 54), "Navigation flow", font=font(BOLD, 46), fill=TEXT)
d.text((80, 116), "5 bottom-bar functions + 1 detail sub-screen, one NavHost", font=font(REG, 24), fill=MUTED)

# 5 bottom-bar tabs (the key requirement)
tabs = [
    ("1", "Today", "Dashboard", ORANGE),
    ("2", "History", "Summary list", MINT),
    ("3", "Add", "New check-in", ORANGE),
    ("4", "Insights", "Stats + goals", VIOLET),
    ("5", "Profile", "You + reset", PINK),
]
x = 70
for number, title, sub, accent in tabs:
    box = (x, 190, x + 300, 330)
    is_add = title == "Add"
    d.rounded_rectangle(
        box,
        radius=24,
        fill="#2A1A12" if is_add else SURFACE,
        outline=accent,
        width=3 if is_add else 2,
    )
    d.ellipse([x + 22, 210, x + 52, 240], fill=accent)
    d.text((x + 29, 214), number, font=font(BOLD, 16), fill="#111114")
    d.text((x + 64, 208), title, font=font(BOLD, 28), fill=TEXT)
    d.text((x + 22, 266), sub, font=font(REG, 17), fill=MUTED)
    x += 330

# form box (opens from Add)
form = (560, 480, 1040, 640)
d.rounded_rectangle(form, radius=24, fill=SURFACE, outline=ORANGE, width=2)
d.text((form[0] + 24, form[1] + 20), "New check-in", font=font(BOLD, 30), fill=TEXT)
d.text((form[0] + 24, form[1] + 64), "log?type={type}", font=font(MONO, 17), fill=ORANGE)
d.text((form[0] + 24, form[1] + 96), "Form input + validation", font=font(REG, 17), fill=MUTED)
d.text((form[0] + 24, form[1] + 124), "bottom bar stays visible on Add", font=font(REG, 15), fill=DIM)

# detail box
detail = (1240, 480, 1720, 640)
d.rounded_rectangle(detail, radius=24, fill=SURFACE, outline=MINT, width=2)
d.text((detail[0] + 24, detail[1] + 20), "Check-in detail", font=font(BOLD, 30), fill=TEXT)
d.text((detail[0] + 24, detail[1] + 64), "detail/{entryId}", font=font(MONO, 17), fill=MINT)
d.text((detail[0] + 24, detail[1] + 96), "6th screen; bottom bar hidden", font=font(REG, 17), fill=MUTED)
d.text((detail[0] + 24, detail[1] + 124), "resolves item from the ViewModel", font=font(REG, 15), fill=DIM)

# Add -> form
arrow(d, (880, 330), (860, 480), color=ORANGE, width=5)
d.text((892, 382), "tap Add", font=font(BOLD, 18), fill=ORANGE)

# form -> detail
arrow(d, (1040, 560), (detail[0] - 11, 560), color=ORANGE, width=5)
d.text((1056, 514), "Save", font=font(BOLD, 19), fill=ORANGE)
d.text((1056, 586), "pop form", font=font(REG, 16), fill=MUTED)

# bottom notes
pill(d, (80, 742), "Bottom bar: 5 usable functions", font(REG, 20), fg=TEXT)
d.text((80, 814), "Today and History rows also open Detail. Back from Detail returns to the tab that opened it.",
       font=font(REG, 19), fill=MUTED)
d.text((80, 848), "Today's prompt, History's + and Insights' + also open the same New check-in form.",
       font=font(REG, 19), fill=MUTED)

img.save(OUT / "nav_flow.png", quality=95)
print("saved", OUT / "nav_flow.png")


# --------------------------------------------------------------- architecture
W, H = 1800, 880
img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

d.text((80, 48), "One ViewModel, one shared state", font=font(BOLD, 46), fill=TEXT)
d.text((80, 110), "All six screens read and write the same HealthUiState", font=font(REG, 24), fill=MUTED)

screens = ["Today", "History", "Add", "Insights", "Profile", "Detail"]
for i, name in enumerate(screens):
    y = 160 + i * 98
    d.rounded_rectangle([80, y, 420, y + 76], radius=18, fill=SURFACE, outline=BORDER, width=1)
    d.ellipse([104, y + 24, 136, y + 56], fill=ORANGE if i < 2 else MINT)
    d.text((156, y + 16), name, font=font(BOLD, 24), fill=TEXT)
    d.text((156, y + 46), "Composable screen", font=font(REG, 14), fill=MUTED)

# arrows screens -> vm
arrow(d, (430, 430), (620, 430), color=ORANGE, width=5)
arrow(d, (620, 468), (430, 468), color=MINT, width=4)
d.text((452, 388), "calls", font=font(REG, 17), fill=ORANGE)
d.text((452, 480), "observes", font=font(REG, 17), fill=MINT)

# viewmodel
vm = (620, 170, 1190, 690)
d.rounded_rectangle(vm, radius=26, fill=SURFACE, outline=ORANGE, width=3)
d.text((652, 200), "HealthViewModel", font=font(BOLD, 34), fill=TEXT)
d.text((652, 246), "single instance created in MainActivity", font=font(REG, 18), fill=MUTED)
d.line([(652, 282), (1158, 282)], fill=BORDER, width=1)
code_lines = [
    ("var uiState by mutableStateOf(", TEXT),
    ("    HealthUiState()", MINT),
    (")", TEXT),
    ("", TEXT),
    ("fun addEntry(...): Long", TEXT),
    ("fun deleteEntry(id: Long)", TEXT),
    ("fun updateActivityGoal(min)", TEXT),
    ("fun updateSleepGoal(hours)", TEXT),
    ("fun updateCalorieGoal(kcal)", TEXT),
    ("", TEXT),
    ("// derived getters", MUTED),
    ("todayWorkoutMinutes, weekDays,", MUTED),
    ("scoreBreakdown(), averageSleep", MUTED),
]
y = 310
for line, color in code_lines:
    d.text((658, y), line, font=font(MONO, 19), fill=color)
    y += 28

# ui state
state = (1320, 220, 1720, 640)
d.rounded_rectangle(state, radius=26, fill=SURFACE, outline=MINT, width=3)
d.text((1350, 250), "HealthUiState", font=font(BOLD, 32), fill=TEXT)
d.text((1350, 296), "immutable data class", font=font(REG, 17), fill=MUTED)
d.line([(1350, 332), (1690, 332)], fill=BORDER, width=1)
lines = [
    ("entries: List<HealthEntry>", MINT),
    ("userName: String", TEXT),
    ("activityGoalMinutes: Int", TEXT),
    ("sleepGoalHours: Float", TEXT),
    ("calorieGoal: Int", TEXT),
]
y = 360
for line, color in lines:
    d.text((1350, y), line, font=font(MONO, 17), fill=color)
    y += 34

arrow(d, (1190, 420), (1320, 420), color=ORANGE, width=5)
arrow(d, (1320, 460), (1190, 460), color=MINT, width=4)
d.text((1218, 382), "holds", font=font(REG, 17), fill=ORANGE)
d.text((1218, 474), "copy()", font=font(REG, 17), fill=MINT)

pill(d, (80, 776), "No Room  ·  No Firebase  ·  no network  ·  session-only demo data", font(REG, 21), fg=TEXT)
d.text((80, 840), "Because every screen gets this same instance, adding or deleting an entry immediately updates all totals and charts.",
       font=font(REG, 18), fill=MUTED)

img.save(OUT / "architecture.png", quality=95)
print("saved", OUT / "architecture.png")
