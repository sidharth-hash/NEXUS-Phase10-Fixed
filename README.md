# NEXUS Phase 10 Fixed

This repository is prepared to build the fixed NEXUS Android project with GitHub Actions.

## Build

1. Upload the provided `NEXUS-Phase10-Fixed.zip` file to the repository root.
2. GitHub Actions will start automatically, or run **Build NEXUS APK** from the Actions tab.
3. When the workflow succeeds, open the run and download the `NEXUS-debug-apk` artifact.

The ZIP should contain the top-level `NEXUS/` project directory. The workflow extracts it and runs `gradle assembleDebug`.

The source fixes have not yet been device-tested. The APK must be installed and checked on an Android device before treating screen-time tracking and app blocking as verified.
