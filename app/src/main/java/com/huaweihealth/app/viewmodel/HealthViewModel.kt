package com.huaweihealth.app.viewmodel

import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.lifecycle.ViewModel
import com.huaweihealth.app.data.EntryType
import com.huaweihealth.app.data.HealthEntry
import com.huaweihealth.app.data.HealthUiState
import com.huaweihealth.app.data.Intensity
import java.time.LocalDate
import java.time.LocalTime
import java.time.format.DateTimeFormatter
import java.time.format.TextStyle
import java.util.Locale
import kotlin.math.abs
import kotlin.math.roundToInt

/** One calendar day summarised for the weekly charts. */
data class DaySummary(
    val date: LocalDate,
    val label: String,
    val workoutMinutes: Int,
    val calories: Int,
    val sleepHours: Float,
    val score: Int,
    val hasEntries: Boolean
)

/** The three weighted pieces of the daily wellness score. */
data class ScoreBreakdown(
    val movement: Int,
    val sleep: Int,
    val food: Int
) {
    val total: Int
        get() = (movement + sleep + food).coerceIn(0, 100)
}

class HealthViewModel : ViewModel() {

    // 【Lab 2｜State】状态变量名 uiState；mutableStateOf 让 Compose 自动重组。
    var uiState by mutableStateOf(HealthUiState())
        private set

    private var nextId: Long = (uiState.entries.maxOfOrNull { it.id } ?: 0L) + 1L

    // ---------------------------------------------------------------------
    // Shared state readers
    // ---------------------------------------------------------------------

    val entries: List<HealthEntry>
        get() = uiState.entries.sortedWith(
            compareByDescending<HealthEntry> { it.date }
                .thenByDescending { it.createdAt }
        )

    val today: LocalDate
        get() = LocalDate.now()

    val todayEntries: List<HealthEntry>
        get() = entries.filter { it.date == today }

    val todayWorkoutMinutes: Int
        get() = todayEntries
            .filter { it.type == EntryType.WORKOUT }
            .sumOf { it.amount.roundToInt() }

    val todayCalories: Int
        get() = todayEntries
            .filter { it.type == EntryType.MEAL }
            .sumOf { it.amount.roundToInt() }

    val todayBurn: Int
        get() = todayEntries
            .filter { it.type == EntryType.WORKOUT }
            .sumOf { estimatedBurn(it) }

    val latestSleep: HealthEntry?
        get() = entries
            .filter { it.type == EntryType.SLEEP }
            .maxWithOrNull(compareBy<HealthEntry> { it.date }.thenBy { it.time })

    val latestSleepHours: Float
        get() = latestSleep?.amount ?: 0f

    val latestWeightEntry: HealthEntry?
        get() = entries
            .filter { it.type == EntryType.WEIGHT }
            .maxWithOrNull(compareBy<HealthEntry> { it.date }.thenBy { it.time })

    val latestWeight: Float?
        get() = latestWeightEntry?.amount

    val wellnessScore: Int
        get() = scoreFor(today)

    val greeting: String
        get() = when (LocalTime.now().hour) {
            in 0..11 -> "Good morning"
            in 12..17 -> "Good afternoon"
            else -> "Good evening"
        }

    val todayLabel: String
        get() = today.format(DateTimeFormatter.ofPattern("EEEE, d MMMM", Locale.ENGLISH))

    val streak: Int
        get() {
            var cursor = if (entries.any { it.date == today }) today else today.minusDays(1)
            var count = 0
            while (entries.any { it.date == cursor }) {
                count++
                cursor = cursor.minusDays(1)
            }
            return count
        }

    val weekDays: List<DaySummary>
        get() = (6 downTo 0).map { offset ->
            val date = today.minusDays(offset.toLong())
            val dayEntries = entries.filter { it.date == date }
            DaySummary(
                date = date,
                label = date.dayOfWeek.getDisplayName(TextStyle.NARROW, Locale.ENGLISH),
                workoutMinutes = dayEntries
                    .filter { it.type == EntryType.WORKOUT }
                    .sumOf { it.amount.roundToInt() },
                calories = dayEntries
                    .filter { it.type == EntryType.MEAL }
                    .sumOf { it.amount.roundToInt() },
                sleepHours = dayEntries
                    .filter { it.type == EntryType.SLEEP }
                    .maxOfOrNull { it.amount } ?: 0f,
                score = scoreFor(date),
                hasEntries = dayEntries.isNotEmpty()
            )
        }

    val weeklyActiveMinutes: Int
        get() = weekDays.sumOf { it.workoutMinutes }

    val weeklyCheckIns: Int
        get() = entries.count { !it.date.isBefore(today.minusDays(6)) }

    val weeklyAverageScore: Int
        get() {
            val activeDays = weekDays.filter { it.hasEntries }
            if (activeDays.isEmpty()) return 0
            return (activeDays.sumOf { it.score }.toFloat() / activeDays.size).roundToInt()
        }

    val averageSleep: Float
        get() {
            val values = weekDays.map { it.sleepHours }.filter { it > 0f }
            if (values.isEmpty()) return 0f
            return values.average().toFloat()
        }

    val averageCalories: Int
        get() {
            val values = weekDays.map { it.calories }.filter { it > 0 }
            if (values.isEmpty()) return 0
            return values.average().roundToInt()
        }

    // ---------------------------------------------------------------------
    // Calculations
    // ---------------------------------------------------------------------

    fun workoutMinutesFor(date: LocalDate): Int = entries
        .filter { it.date == date && it.type == EntryType.WORKOUT }
        .sumOf { it.amount.roundToInt() }

    fun caloriesFor(date: LocalDate): Int = entries
        .filter { it.date == date && it.type == EntryType.MEAL }
        .sumOf { it.amount.roundToInt() }

    fun sleepFor(date: LocalDate): Float = entries
        .filter { it.date == date && it.type == EntryType.SLEEP }
        .maxOfOrNull { it.amount } ?: 0f

    /** 40% movement + 35% sleep + 25% nutrition, capped at 100. */
    fun scoreBreakdown(date: LocalDate): ScoreBreakdown {
        val dayEntries = entries.filter { it.date == date }
        if (dayEntries.isEmpty()) return ScoreBreakdown(0, 0, 0)

        val minutes = dayEntries
            .filter { it.type == EntryType.WORKOUT }
            .sumOf { it.amount.roundToInt() }
        val sleep = dayEntries
            .filter { it.type == EntryType.SLEEP }
            .maxOfOrNull { it.amount } ?: 0f
        val calories = dayEntries
            .filter { it.type == EntryType.MEAL }
            .sumOf { it.amount.roundToInt() }

        if (minutes == 0 && sleep == 0f && calories == 0) {
            return ScoreBreakdown(0, 0, 0)
        }

        val activityScore =
            40f * (minutes.toFloat() / uiState.activityGoalMinutes).coerceIn(0f, 1f)

        val sleepScore = if (sleep <= 0f) {
            0f
        } else {
            val closeness =
                1f - abs(sleep - uiState.sleepGoalHours) / uiState.sleepGoalHours
            35f * closeness.coerceIn(0f, 1f)
        }

        val foodScore = if (calories <= 0) {
            0f
        } else {
            val closeness =
                1f - abs(calories - uiState.calorieGoal) / uiState.calorieGoal.toFloat()
            25f * closeness.coerceIn(0f, 1f)
        }

        return ScoreBreakdown(
            movement = activityScore.roundToInt(),
            sleep = sleepScore.roundToInt(),
            food = foodScore.roundToInt()
        )
    }

    fun scoreFor(date: LocalDate): Int = scoreBreakdown(date).total

    fun estimatedBurn(minutes: Float, intensity: Intensity): Int {
        val weight = latestWeight ?: 68f
        return (intensity.met * 3.5f * weight / 200f * minutes).roundToInt()
    }

    fun estimatedBurn(entry: HealthEntry): Int {
        if (entry.type != EntryType.WORKOUT) return 0
        return estimatedBurn(entry.amount, entry.intensity)
    }

    fun entryById(id: Long): HealthEntry? = uiState.entries.firstOrNull { it.id == id }

    fun previousWeight(entry: HealthEntry): Float? = entries
        .filter { it.type == EntryType.WEIGHT && it.createdAt < entry.createdAt }
        .maxByOrNull { it.createdAt }
        ?.amount

    fun weightChange(entry: HealthEntry): Float? {
        val previous = previousWeight(entry) ?: return null
        return entry.amount - previous
    }

    fun weightChangeThisWeek(): Float? {
        val weights = entries
            .filter { it.type == EntryType.WEIGHT && !it.date.isBefore(today.minusDays(6)) }
            .sortedBy { it.createdAt }
        if (weights.size < 2) return null
        return weights.last().amount - weights.first().amount
    }

    // ---------------------------------------------------------------------
    // Shared state writers
    // ---------------------------------------------------------------------

    fun addEntry(
        type: EntryType,
        title: String,
        amount: Float,
        note: String,
        intensity: Intensity = Intensity.MODERATE
    ): Long {
        // 新增记录：copy() 生成新列表，Today / History / Insights 会一起刷新。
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

    fun deleteEntry(id: Long) {
        uiState = uiState.copy(entries = uiState.entries.filterNot { it.id == id })
    }

    /** Profile 分屏：修改显示名称，同步更新首页头像与问候语。 */
    fun updateUserName(name: String) {
        val cleaned = name.trim().take(24)
        if (cleaned.isNotEmpty()) {
            uiState = uiState.copy(userName = cleaned)
        }
    }

    /** Profile 分屏：一键恢复 7 天演示数据，方便课堂重复展示。 */
    fun resetDemoData() {
        uiState = HealthUiState()
        nextId = (uiState.entries.maxOfOrNull { it.id } ?: 0L) + 1L
    }

    fun updateActivityGoal(minutes: Int) {
        uiState = uiState.copy(
            activityGoalMinutes = minutes.coerceIn(10, 180)
        )
    }

    fun updateSleepGoal(hours: Float) {
        uiState = uiState.copy(
            sleepGoalHours = hours.coerceIn(5f, 12f)
        )
    }

    fun updateCalorieGoal(calories: Int) {
        uiState = uiState.copy(
            calorieGoal = calories.coerceIn(1200, 3500)
        )
    }
}
