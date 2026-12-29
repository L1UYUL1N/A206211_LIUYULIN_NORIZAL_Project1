package com.huaweihealth.app

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.SystemBarStyle
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.core.view.WindowCompat
import androidx.lifecycle.viewmodel.compose.viewModel
import com.huaweihealth.app.ui.theme.HuaweiHealthTheme
import com.huaweihealth.app.viewmodel.HealthViewModel

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)

        enableEdgeToEdge(
            statusBarStyle = SystemBarStyle.dark(android.graphics.Color.TRANSPARENT),
            navigationBarStyle = SystemBarStyle.dark(android.graphics.Color.TRANSPARENT)
        )

        // 深色界面：状态栏/导航栏使用浅色图标。
        WindowCompat.getInsetsController(window, window.decorView).apply {
            isAppearanceLightStatusBars = false
            isAppearanceLightNavigationBars = false
        }

        setContent {
            // 【Lab 3｜Theme】整个 App 只在这里套一次主题；颜色/字体/形状见 ui/theme。
            HuaweiHealthTheme {
                // 【Part 3｜Shared State】唯一 ViewModel 创建在 NavHost 之上，所有分屏共享。
                val healthViewModel: HealthViewModel = viewModel()
                HuaweiHealthApp(viewModel = healthViewModel)
            }
        }
    }
}
