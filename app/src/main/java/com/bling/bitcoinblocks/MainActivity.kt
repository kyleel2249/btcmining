package com.bling.bitcoinblocks

import android.app.Activity
import android.os.Bundle
import android.widget.TextView

/**
 * Minimal launch target for validating the reconstructed Android/Gradle/Firebase
 * project wiring. This is scaffolding, not a recreation of the original Unity game.
 */
class MainActivity : Activity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(
            TextView(this).apply {
                text = "Bitcoin Blocks\nFirebase configuration loaded by Google Services Gradle plugin."
                textSize = 18f
                setPadding(32, 48, 32, 48)
            }
        )
    }
}
