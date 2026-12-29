# Huawei Health — 3-Minute Presentation Script & Q&A Prep

> Print this or keep it on a second screen. Times are cumulative.
> The demo uses the seven days of sample data already in the app.

---

## 0:00–0:20 — Open with the SDG

> “Good morning. My project is **Huawei Health**, a health companion for **SDG 3 —
> Good Health and Well-being**. It is a six-screen Jetpack Compose app with
> **five functions in the bottom taskbar**: Today, History, Add, Insights and
> Profile. It helps university students see how sleep, movement and food add up
> each day.”

**On screen:** Today dashboard, app name “HUAWEI HEALTH” visible at the top.

---

## 0:20–0:50 — The problem

> “Students track health in fragments: one app for workouts, one for calories,
> one for sleep. None of them shows the connection between last night’s sleep,
> today’s lunch and today’s movement. That makes unhealthy habits invisible and
> easy to postpone.
>
> Huawei Health closes that feedback loop. A student logs a habit in seconds and
> immediately sees a Wellness Score, weekly movement and progress towards
> personal goals. Everything is private and offline — no account, no cloud.”

---

## 0:50–1:50 — Live demo (six screens, five bottom tabs)

1. **Today** — “This is the dashboard. Four colour-coded cards show today’s
   activity, nutrition, sleep and Wellness Score. Below are the weekly rhythm
   and my recent check-ins. Notice the five tabs at the bottom.”
2. Tap the **Add** tab (third item in the bottom bar).
   **New check-in** — “I’ll add a workout. Duration 30 minutes, intensity
   Moderate. The estimated burn updates live from my latest weight.”
3. Tap **Save check-in**.
   **Detail** — “The new item opens here, read from the shared ViewModel. It
   shows the intensity, estimated calories and progress towards my 30-minute
   goal. I can delete it from the top-right.”
4. Tap **Back**, then **History** in the bottom bar.
   “History groups everything by date and lets me filter by habit.”
5. Tap **Insights**.
   “Insights calculates the weekly score, movement chart, sleep and calorie
   averages, and the 40/35/25 score breakdown.” Tap **+** once.
6. Tap **Profile**.
   “Profile is the fifth bottom-bar function. It shows milestones and lets me
   edit my display name or reset the demo data. Name and goals are shared state.”

---

## 1:50–2:40 — Lab 1 to Lab 4

> “**Lab 1 — UI components.** I used `Scaffold`, `LazyVerticalGrid`, `Card`,
> `Text`, `Icon`, `OutlinedTextField`, `Button`, `NavigationBar` and custom
> `Canvas` charts. The dark card grid follows the reference dashboard.”
>
> “**Lab 2 — State.** The form draft uses `rememberSaveable` for `title`,
> `amount`, `note` and `selectedType`. The shared app state is `uiState`, a
> `mutableStateOf(HealthUiState)` inside `HealthViewModel`. When I call
> `addEntry`, the new list is copied into `uiState`, so every screen recomposes.”
>
> “**Lab 3 — Theme.** This is `HuaweiHealthTheme` in `ui/theme/Theme.kt`: a dark
> Material 3 scheme with orange, mint, violet and pink accents, a custom type
> scale and 24 dp card shapes. I call it at the top of `setContent` in
> `MainActivity`.
>
> **Lab 4 — Navigation.** I used Navigation Compose. The `NavHost` has six
> destinations: `home`, `history`, `log?type={type}`, `insights`, `profile` and
> `detail/{entryId}`. The bottom bar has five items. Saving navigates from the
> form to detail with the new id and pops the form off the back stack.”

---

## 2:40–3:00 — Close

> “Huawei Health turns scattered health data into one clear daily picture while
> staying completely offline. It demonstrates Material 3 UI, state hoisting,
> one shared ViewModel, six screens, five bottom-bar functions and a complete
> Navigation Compose flow. Thank you — I’m happy to take a question.”

---

## Demo checklist (before you present)

- [ ] App installed and opened once.
- [ ] Start on **Today**, scroll to show all cards and the five bottom tabs.
- [ ] Add a **Workout** (or Meal) so the “add → detail” flow is fresh.
- [ ] Show History filter and Detail delete dialog (cancel it).
- [ ] Show Insights goal steppers changing a value.
- [ ] Show **Profile**, edit the name or point out milestones/reset.
- [ ] Rotate the phone once to show the ViewModel state survives.
- [ ] Keep Android Studio open on `HealthViewModel.kt` and `HuaweiHealthApp.kt`
      for code questions.

---

## Likely Q&A (Lab 1–4)

### 1. “Change the colour/size of this card live.”

Open `HomeScreen.kt`, find the card (for example `ActivityCard`). Change
`accent = Orange` to `accent = Mint`, or change
`style = MaterialTheme.typography.displayMedium` and `fontSize = 34.sp` to
`fontSize = 28.sp`. Save and re-run; Compose previews update too.

If asked to change it app-wide, edit `Orange` in `ui/theme/Color.kt` or the
`darkColorScheme(primary = ...)` in `Theme.kt`.

### 2. “Add one more field to the form and show it on another screen.”

1. Add `val mood: String = ""` to `HealthEntry`.
2. Add `var mood by rememberSaveable { mutableStateOf("") }` in
   `LogEntryScreen`.
3. Add an `OutlinedTextField` bound to `mood`.
4. Pass `mood = mood` through `viewModel.addEntry(...)` and set it on the new
   `HealthEntry`.
5. Display `entry.mood` in `DetailScreen` (add a `Text` or `StatTile`).
6. If the `addEntry` signature changes, update the call site.

This demonstrates the full data path: UI → ViewModel → state → another screen.

### 3. “Add a sixth bottom tab / seventh screen.”

1. Create `PlanScreen.kt` with a simple weekly-plan UI.
2. Add `const val PLAN = "plan"` in `Routes`.
3. Add `composable(Routes.PLAN) { PlanScreen(...) }` to the `NavHost`.
4. Add `Routes.PLAN` to `topLevelRoutes` so the bottom bar stays visible.
5. Add a sixth `NavigationBarItem` that calls `onNavigate(Routes.PLAN)`.

The existing five tabs are Today, History, Add, Insights and Profile; Detail is
the sixth screen and is opened from a list row.

### 4. “Change the start screen.”

In `HuaweiHealthApp.kt`, change:

```kotlin
startDestination = Routes.HOME
```

to `Routes.INSIGHTS` (or another route).

### 5. “How does Detail get the item? Why only pass an id?”

`DetailScreen` receives `entryId: Long` from the route, then calls
`viewModel.entryById(entryId)`. Passing only an id keeps the route small and
avoids stale copies; the detail always reads the latest state. If the entry was
deleted, the screen shows a “not found” state.

### 6. “What is the difference between `remember` and `rememberSaveable`?”

`remember` survives recomposition but not configuration changes such as
rotation. `rememberSaveable` also survives activity recreation by writing to the
saved-instance-state bundle. The form uses `rememberSaveable`; the app data uses
the ViewModel, which survives rotation.

### 7. “Why `mutableStateOf` instead of `StateFlow`?”

Both are valid. `mutableStateOf` integrates directly with Compose: reading
`uiState` in a composable subscribes it to recomposition. `StateFlow` would need
`collectAsStateWithLifecycle()`. The brief allows either. The important part is
that there is **one** source of truth.

### 8. “Why does the ViewModel survive rotation but the data disappear on app close?”

A `ViewModel` is retained by the `ViewModelStore` across configuration changes,
but it is cleared when the activity is finished. The project intentionally does
not persist to Room or the cloud, as required by the brief. Adding persistence
later would mean observing a repository instead of owning the list directly.

### 9. “How is the Wellness Score calculated?”

`scoreBreakdown(date)` returns:

- **Movement:** up to 40 points = `40 × min(minutes / goal, 1)`
- **Sleep:** up to 35 points, decreasing with distance from the sleep target
- **Nutrition:** up to 25 points, decreasing with distance from the calorie goal

`scoreFor(date)` adds them and caps at 100. No score if the day has no movement,
sleep or meal data. Weight is tracked but not scored.

### 10. “Where exactly is the theme applied?”

`MainActivity.onCreate` → `setContent { HuaweiHealthTheme { ... } }`.
`HuaweiHealthTheme` is defined in `ui/theme/Theme.kt` and wraps
`MaterialTheme(colorScheme, typography, shapes)`.

### 11. “How would you change the primary colour?”

Edit `Orange` in `ui/theme/Color.kt`, or change `primary = Orange` in
`HuaweiDarkScheme` in `Theme.kt`. The primary buttons, selected tab, progress
accents and orange highlights update automatically.

### 12. “How do you add a new entry type, e.g. Mood?”

Extend `EntryType` with `MOOD`, add cases to every `when` (display number/unit,
icon, accent, form copy, detail stats), add the form field and optionally update
the score. The compiler will flag the exhaustive `when` branches, which is the
safest way to find every place that needs updating.

### 13. “Why does the detail screen hide the bottom bar?”

`showChrome` checks whether the current route is one of the five bottom-bar
routes (`home`, `history`, `log`, `insights`, `profile`). Detail is a focused
sub-screen opened with an id, so it uses the full screen and a back arrow. The Add
form is a bottom-bar route, so the five tabs remain visible while logging.

### 14. “What does `popUpTo(logEntry.destination.id) { inclusive = true }` do?”

After saving, it removes the form from the back stack before showing the new
detail screen. Pressing Back from detail therefore returns to Today or History
instead of an already-submitted form.

### 15. “How are the charts drawn? Did you use a library?”

No chart library. `Sparkline`, `ProgressRing`, `ProgressBar`, `GradientBar` and
`WeeklyBars` are custom composables; the line/ring charts use Compose `Canvas`
with `Path`, `drawArc` and `Brush` gradients.

---

## If something goes wrong in the demo

- **App shows old data:** the ViewModel is session-only; close and reopen to
  reset the demo entries.
- **A new entry is not visible:** scroll to “Recent check-ins” or open History;
  the entry is also on Insights in the weekly totals.
- **Keyboard hides the Save button:** scroll the form; the header also has a
  Save action.
- **Emulator is slow:** open the Android Studio previews of the six screens as a
  backup, but still show the live navigation if possible.

---

## VSR recording checklist (Part 4, optional)

The video must be **max 2 minutes** and include:

1. SDG problem explanation (15–20 seconds).
2. App demo showing the five bottom tabs plus the detail sub-screen.
3. Add an item and see it on another screen (ViewModel state).
4. Project name **Huawei Health** visible on screen.
5. Code snippet: show `NavHost` routes and the `uiState` / `addEntry` code.

A simple recording plan:

| Time | Shot |
|------|------|
| 0:00–0:15 | Today dashboard + “Huawei Health, SDG 3” voice-over |
| 0:15–0:35 | Add tab → fill workout → Save |
| 0:35–0:50 | Detail → Back → History → Detail |
| 0:50–1:05 | Insights → change a goal → Profile → back to Today |
| 1:05–1:35 | Android Studio: `HuaweiHealthApp.kt` routes and `HealthViewModel` state |
| 1:35–2:00 | Recap problem → solution → impact |
