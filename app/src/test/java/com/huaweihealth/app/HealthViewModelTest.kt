package com.huaweihealth.app

import com.huaweihealth.app.data.EntryType
import com.huaweihealth.app.data.formatHours
import com.huaweihealth.app.viewmodel.HealthViewModel
import org.junit.Assert.assertEquals
import org.junit.Assert.assertNotNull
import org.junit.Assert.assertNull
import org.junit.Assert.assertTrue
import org.junit.Test

class HealthViewModelTest {

    @Test
    fun addEntry_appearsInSharedStateAndHistory() {
        val viewModel = HealthViewModel()
        val beforeCount = viewModel.entries.size
        val beforeMinutes = viewModel.todayWorkoutMinutes

        val id = viewModel.addEntry(
            type = EntryType.WORKOUT,
            title = "Unit-test run",
            amount = 20f,
            note = "Added from JUnit"
        )

        assertEquals(beforeCount + 1, viewModel.entries.size)
        assertEquals(beforeMinutes + 20, viewModel.todayWorkoutMinutes)
        assertNotNull(viewModel.entryById(id))
        assertEquals("Unit-test run", viewModel.entryById(id)?.title)
    }

    @Test
    fun deleteEntry_removesItEverywhere() {
        val viewModel = HealthViewModel()
        val id = viewModel.addEntry(
            type = EntryType.MEAL,
            title = "Test meal",
            amount = 500f,
            note = ""
        )

        viewModel.deleteEntry(id)

        assertNull(viewModel.entryById(id))
        assertTrue(viewModel.entries.none { it.id == id })
    }

    @Test
    fun changingActivityGoal_changesMovementScore() {
        val viewModel = HealthViewModel()
        val originalScore = viewModel.scoreBreakdown(viewModel.today).movement

        viewModel.updateActivityGoal(120)

        val newScore = viewModel.scoreBreakdown(viewModel.today).movement
        assertTrue("A larger goal should reduce the movement points", newScore < originalScore)
    }

    @Test
    fun formatHours_convertsDecimalHours() {
        assertEquals("7h 30m", formatHours(7.5f))
        assertEquals("8h", formatHours(8f))
        assertEquals("45m", formatHours(0.75f))
    }

    @Test
    fun profileName_isSharedThroughUiState() {
        val viewModel = HealthViewModel()

        viewModel.updateUserName("  Mei Ling  ")

        assertEquals("Mei Ling", viewModel.uiState.userName)
    }

    @Test
    fun resetDemoData_restoresEntriesAndGoals() {
        val viewModel = HealthViewModel()
        viewModel.addEntry(EntryType.MEAL, "Extra snack", 300f, "")
        viewModel.updateActivityGoal(90)
        viewModel.deleteEntry(viewModel.entries.first().id)

        viewModel.resetDemoData()

        assertEquals(18, viewModel.entries.size)
        assertEquals(30, viewModel.uiState.activityGoalMinutes)
        assertEquals("LIUYULIN", viewModel.uiState.userName)
    }
}
