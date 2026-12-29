# Huawei Health — SDG 3 Health Companion
### TTTM2213 Project 1 · Parts 1–3

**Student:** LIUYULIN · **Matric:** A206211 · **Instructor:** NORIZAL

Huawei Health is a six-screen Jetpack Compose app with **five usable functions in the
bottom taskbar** (Today, History, Add, Insights, Profile) plus a check-in detail
sub-screen. It helps students build healthier daily habits and follows the dark,
card-based visual language of the reference dashboard: charcoal surfaces, large
numbers, soft accent glows, orange as the primary action colour, and
purple/green/pink accents for Sleep, Nutrition and Weight.

| Today | History | Insights |
|---|---|---|
| ![Today](screenshots/01_today.png) | ![History](screenshots/02_history.png) | ![Insights](screenshots/03_insights.png) |

| New check-in (Add) | Detail | Profile |
|---|---|---|
| ![New check-in](screenshots/04_new_checkin.png) | ![Detail](screenshots/05_detail.png) | ![Profile](screenshots/06_profile.png) |

> **Submission documents**
>
> - [Problem Statement DOCX](A206211_LIUYULIN_NORIZAL_Project1_ProblemStatement.docx)
>   · [PDF](A206211_LIUYULIN_NORIZAL_Project1_ProblemStatement.pdf) — concise version (~230 words)
> - [2-Minute Video Script DOCX (English)](A206211_LIUYULIN_NORIZAL_Project1_VideoScript.docx)
>   · [PDF](A206211_LIUYULIN_NORIZAL_Project1_VideoScript.pdf)
> - [Full Part 1–3 Report PDF](A206211_LIUYULIN_NORIZAL_Project1_Report.pdf)
> - [3-minute speaking notes](PRESENTATION_SCRIPT.md) ·
>   [中文代码展示指南](代码展示指南.md)

---

## Part 1 — SDG Problem Explanation

**SDG theme:** SDG 3 — Good Health and Well-being (target 3.4: reduce premature
mortality from non-communicable diseases and promote mental health and well-being).

**The problem.** Young adults in Malaysia often manage their health in fragments:
a workout app counts exercise, a calorie app counts food, and a phone's health
app counts sleep. None of them shows how last night's sleep, today's meals and
today's movement add up. University students especially face irregular sleep,
long sedentary study sessions and skipped meals, but the consequences are
invisible in the moment. Because there is no simple feedback loop, healthy
choices feel abstract and are easy to postpone.

**Why it matters.** Daily habits compound. Poor sleep, physical inactivity and
poor nutrition are major modifiable risk factors for non-communicable diseases
and can affect mood, concentration and academic performance. A tool that makes
the connection visible — without subscriptions, accounts or guilt — can help
young people notice patterns early and take one small action today.

**The solution.** Huawei Health is a private, offline health journal with six
screens. A user logs a workout, sleep, meal or weigh-in in a few seconds. The app
turns those entries into a transparent daily Wellness Score (40% movement, 35%
sleep, 25% nutrition), a weekly movement chart, averages, trends and editable
goals. All data stays in the ViewModel and disappears when the app is closed; no
Room database, no cloud and no personal account are used.

**Impact.** The app improves health awareness and health literacy at the moment
of decision. It helps a student answer questions such as “Am I moving enough
this week?”, “How does my sleep compare with my target?” and “How close am I to
my daily energy goal?” — the first step towards sustained behaviour change.

---

## Part 2 — UI + Navigation

### Six screens, five bottom-bar functions

| # | Screen | Bottom bar | File | Role |
|---|--------|------------|------|------|
| 1 | **Today** | 1/5 · Today | `HomeScreen.kt` | Home dashboard: greeting, date, streak, activity, nutrition, sleep, wellness, weekly rhythm and recent check-ins. |
| 2 | **History** | 2/5 · History | `HistoryScreen.kt` | Summary list grouped by date with filters and weekly totals. |
| 3 | **New check-in** | 3/5 · Add | `LogEntryScreen.kt` | Form input: choose Workout / Sleep / Meal / Weight, validate and save. |
| 4 | **Insights** | 4/5 · Insights | `InsightsScreen.kt` | Calculation / processing: weekly score, movement chart, averages, score breakdown and editable goals. |
| 5 | **Profile** | 5/5 · Profile | `ProfileScreen.kt` | User profile: edit display name, view target progress/milestones, reset demo data. |
| 6 | **Check-in detail** | — (sub-screen) | `DetailScreen.kt` | Item detail: full values, stats, goal progress, note and delete. |

### Navigation flow

```
Bottom taskbar: [1 Today] [2 History] [3 Add] [4 Insights] [5 Profile]
                              │
                              ▼
                        New check-in ──Save──► [6 Detail]  (bottom bar hidden)
Today / History row ─────────────────────────► [6 Detail]
```

* Five bottom tabs: `home`, `history`, `log?type={type}`, `insights`, `profile`.
* The Add tab keeps the bottom bar visible; saving navigates to
  `detail/{entryId}` and removes the form from the back stack.
* Today and History rows also open Detail; Back returns to the tab that opened it.
* Bottom tabs use `launchSingleTop`, `saveState` / `restoreState` and
  `popUpTo(startDestination)` so tab state is not duplicated.
* The orange “+” on Today, History and Insights also opens the same form.
* Every destination uses a short fade + horizontal slide transition.
* Detail receives only an `entryId`; it looks the item up in the shared ViewModel.

### Route table

| Route | Arguments | Opened from |
|-------|-----------|-------------|
| `home` | — | App start, bottom bar 1 |
| `history` | — | Bottom bar 2, “See all” |
| `log?type={type}` | optional `type` (`WORKOUT`, `SLEEP`, `MEAL`, `WEIGHT`, `ANY`) | Bottom bar 3, Today/History/Insights “+” |
| `insights` | — | Bottom bar 4, weekly card |
| `profile` | — | Bottom bar 5 |
| `detail/{entryId}` | `Long` entry id | Recent list, History row, after save |

### UI components used (Lab 1)

`Scaffold`, `NavHost`, `LazyVerticalGrid`, `LazyColumn`, `Card`, `Text`,
`Icon`, `ImageVector` icons, `OutlinedTextField`, `Button`, `TextButton`,
`NavigationBar`, `AlertDialog`, `Canvas` (custom line chart, progress rings,
sleep bar), `Row`, `Column`, `Spacer`, `Box`, custom `FilterPill`, `TypeBadge`,
`StatTile` and `EntryRow`.

The dashboard deliberately mirrors the reference image: a two-column grid of
rounded dark cards, oversized numeric values, muted captions and colour-coded
categories.

---

## Part 3 — ViewModel + Shared State

### One ViewModel, one state object

`HealthViewModel` owns the entire app state:

```kotlin
class HealthViewModel : ViewModel() {
    var uiState by mutableStateOf(HealthUiState())
        private set
}
```

`HealthUiState` contains the entries plus the user's goals:

```kotlin
data class HealthUiState(
    val userName: String = "LIUYULIN",
    val entries: List<HealthEntry> = demoEntries(),
    val activityGoalMinutes: Int = 30,
    val sleepGoalHours: Float = 8f,
    val calorieGoal: Int = 2200
)
```

The same instance is created once in `MainActivity` and passed to `HuaweiHealthApp`,
where every screen receives it. Because `uiState` is a Compose `mutableStateOf`,
any write triggers recomposition of every screen that reads it.

### Adding an item and displaying it on another screen

1. The user fills in the form on **New check-in**. Draft text is local UI state
   (`rememberSaveable`), so typing does not touch global app state.
2. **Save** calls `viewModel.addEntry(...)`, which appends a new `HealthEntry` to
   `uiState.entries` and returns its id.
3. Navigation opens **Check-in detail** for that id. The detail screen reads the
   new item from the ViewModel, and Today / History / Insights are already
   recomposed with the new totals.
4. Deleting from detail calls `viewModel.deleteEntry(id)`; every screen updates
   immediately.

```kotlin
fun addEntry(
    type: EntryType,
    title: String,
    amount: Float,
    note: String,
    intensity: Intensity = Intensity.MODERATE
): Long {
    val entry = HealthEntry(
        id = nextId++,
        type = type,
        title = title.trim(),
        amount = amount,
        note = note.trim(),
        date = LocalDate.now(),
        time = LocalTime.now(),
        intensity = intensity,
        createdAt = System.currentTimeMillis()
    )
    uiState = uiState.copy(entries = uiState.entries + entry)
    return entry.id
}
```

### Derived data (no duplicated state)

Totals, averages and the Wellness Score are computed getters, not separate
variables, so they can never go out of sync:

* `todayWorkoutMinutes`, `todayCalories`, `todayBurn`
* `latestSleepHours`, `latestWeight`, `streak`
* `weekDays`, `weeklyActiveMinutes`, `weeklyAverageScore`, `averageSleep`
* `scoreBreakdown(date)` → movement / sleep / food points
* `estimatedBurn(...)` → MET-based calorie estimate

### Goals are shared too

The Insights screen can change the activity, sleep and calorie goals:

```kotlin
fun updateActivityGoal(minutes: Int) {
    uiState = uiState.copy(activityGoalMinutes = minutes.coerceIn(10, 180))
}
```

Navigating back to Today immediately shows the new goal and recalculated
progress. This is a second, visible demonstration that state is shared.

### No Room / no cloud

As required, the project uses ViewModel state only. There is no Room, Firebase,
Retrofit or DataStore. Data is intentionally session-only; the app is a
demonstration of state sharing, not a production persistence layer.

---

## Lab 1–4 mapping (for the live presentation)

| Lab | Where it appears | What to say |
|-----|------------------|-------------|
| **Lab 1 — UI components** | `HomeScreen.kt`, `Common.kt` | “I used `Text`, `Card`, `LazyVerticalGrid`, `Canvas`, `OutlinedTextField`, `Button` and material icons to build the dashboard and form.” |
| **Lab 2 — State** | `LogEntryScreen.kt` (`title`, `amount`, `note`, `selectedType`, `titleError`) and `HealthViewModel.kt` (`uiState`) | “The form draft uses `rememberSaveable`; the shared app state is `uiState`, a `mutableStateOf(HealthUiState)` in `HealthViewModel`.” |
| **Lab 3 — Theme** | `ui/theme/Theme.kt`, `Color.kt`, `Type.kt`; called in `MainActivity.kt` | “This is `HuaweiHealthTheme`: a dark Material 3 scheme with orange, mint, violet and pink accents, custom typography and 24 dp card shapes. I call it at the top of `setContent` in `MainActivity`.” |
| **Lab 4 — Navigation** | `HuaweiHealthApp.kt` | “I used Navigation Compose with `NavHost`, six destinations and a five-item bottom navigation bar. Saving navigates from `log` to `detail/{entryId}`.” |

---

## Project structure

```
A206211_LIUYULIN_NORIZAL_Project1/
├── README.md                        # this Part 1–3 write-up
├── PRESENTATION_SCRIPT.md           # 3-minute demo + Q&A cheat sheet
├── 代码展示指南.md                    # 中文代码标注与 Lab 1–4 讲解路线
├── A206211_LIUYULIN_NORIZAL_Project1_Report.pdf     # full Part 1–3 report
├── A206211_LIUYULIN_NORIZAL_Project1_ProblemStatement.docx / .pdf
├── A206211_LIUYULIN_NORIZAL_Project1_VideoScript.docx / .pdf
├── A206211_LIUYULIN_NORIZAL_Project1.apk            # installable debug APK
├── screenshots/                     # emulator screenshots + diagrams
├── app/src/main/java/com/huaweihealth/app/
│   ├── MainActivity.kt              # theme + one shared ViewModel
│   ├── HuaweiHealthApp.kt              # routes, NavHost, 5-tab bottom bar
│   ├── data/
│   │   ├── HealthEntry.kt           # entry model + formatting helpers
│   │   └── HealthUiState.kt         # single state object + demo data
│   ├── viewmodel/
│   │   └── HealthViewModel.kt       # shared state, add/delete, calculations
│   └── ui/
│       ├── theme/                   # colours, type scale, Material 3 theme
│       ├── components/Common.kt     # cards, badges, charts, rows
│       └── screens/                 # 6 screens (5 bottom tabs + detail)
├── app/src/main/res/                # strings, theme, launcher icon
├── app/src/test/…/HealthViewModelTest.kt
├── build.gradle.kts / settings.gradle.kts
└── gradle/                          # wrapper
```

## Run it

1. Open the `A206211_LIUYULIN_NORIZAL_Project1` folder in Android Studio (Ladybug or newer).
2. Let Gradle sync; use JDK 17 (the Android Studio bundled JDK is fine).
3. Run the `app` configuration on an emulator or Android 8.0+ device.

> `local.properties` is generated by Android Studio and is intentionally excluded
> from the submission ZIP. If sync asks for the SDK location, select your
> installed Android SDK (or add `sdk.dir=...` to `local.properties`).
4. Optional command line:

```bash
./gradlew assembleDebug
# APK: app/build/outputs/apk/debug/app-debug.apk
```

A prebuilt debug APK is included at
`A206211_LIUYULIN_NORIZAL_Project1.apk` (and in the Gradle output folder).
The project was compiled and run on an Android 37 emulator; the screenshots in
`screenshots/` are from that build. All **6 ViewModel unit tests pass** (add,
delete, goal change, hour formatting, profile name, reset demo).

The app starts with seven days of demo check-ins so the dashboard is populated.
Delete them from Detail, or remove the `demoEntries()` default in
`HealthUiState.entries` for an empty first launch.

## Submission naming

The brief asks for `MatricNo_Name_Instructor_Project1`. Rename the project
folder (and optionally `rootProject.name` in `settings.gradle.kts`) to your own
matric number, name and instructor before zipping.
