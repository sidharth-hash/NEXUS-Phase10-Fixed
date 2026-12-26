# NEXUS 2.0 · Premium Slate

This repository is an independent visual-refresh build of NEXUS. The original repository remains unchanged.

## What changed
- Premium Slate palette: charcoal and midnight slate surfaces with restrained purple, cyan, emerald, and warm amber accents.
- Cleaner card surfaces, softer borders, clearer progress bars, and refreshed chart colors.
- Subtle hover transitions and reduced visual noise.
- The refresh is applied to the existing WebView dashboard during the Android build.

## What did not change
- Task, notes, calendar, projects, focus timer, habits, journal, analytics, deadline planning, and wellbeing behavior.
- Local storage/data model and Android bridge behavior.
- App name and branding.

## Build
1. Open **Actions**.
2. Run **Build NEXUS Companion APK**.
3. Keep **Apply visual refresh** enabled.
4. Download the **NEXUS-Premium-Slate-debug-APK** artifact after the workflow succeeds.

The source archive is included at the repository root. The debug APK must pass GitHub Actions before it should be treated as buildable. Physical-device testing is still required for Android usage access and accessibility-based focus blocking.
