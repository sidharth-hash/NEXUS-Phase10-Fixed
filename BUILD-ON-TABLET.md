# Build NEXUS Companion APK from a tablet (cloud build)

This project includes `.github/workflows/build-apk.yml`. GitHub Actions runs the Android build on a cloud runner; Android Studio is not needed on the tablet.

## One-time setup
1. Sign in to GitHub in your tablet browser and create a new repository. A private repository is fine.
2. Extract `NEXUS-Companion-v2.0-source.zip` using the Files app so you can see the `NEXUS-Companion` folder.
3. In the repository, use **Add file → Upload files**. Upload the contents of the `NEXUS-Companion` folder, keeping the folder structure. The repository root must contain `NEXUS-Companion/` and its `.github/` folder. Commit the upload to the default branch.
4. Open the repository's **Actions** tab. Select **Build NEXUS Companion APK**, choose **Run workflow**, and run it on the default branch.
5. When the run finishes successfully, open that run and scroll to **Artifacts**. Download `NEXUS-Companion-debug-APK`.
6. Extract the downloaded artifact ZIP. It contains `app-debug.apk`. Tap it to install, allowing installation from your browser/files app if Android asks.

## Notes
- The APK produced is a debug build, suitable for personal testing, not a Play Store release.
- Android may show a warning because the APK is not Play Store-signed. Install only the APK produced by your own repository's successful workflow.
- After installing, grant only the permissions needed for the features you choose: Usage Access for usage reports, Accessibility access for app blocking, and notifications for focus notifications.
- App blocking is a best-effort focus aid, not tamper-proof. Test it carefully before relying on it.
- Keep your NEXUS JSON export as a backup before replacing or reinstalling anything.
