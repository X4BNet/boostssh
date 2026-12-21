# Capturing the BoostSSH walkthroughs

The four published clips were recorded with Android screenrecord on API 36.1 using a debug build of the Android v1.0.15 tag. The app UI and interactions are real. Server responses, resource names and data are examples. No production sign-in or external cluster is needed.

## Set up

1. Use a fresh disposable emulator with the debug app installed, English locale, portrait 720 × 1280, 300 dpi, default font scaling and light theme. Set all three Android animation scales to 0.5× and enable Show taps. Use the demo clock at 09:41, hide notifications, and keep the screen awake. Use a clean terminal with a 40-column line width (eight volume-up presses from the default in this capture).
2. Put adb on PATH. Install Python 3, Pillow and imageio-ffmpeg. Set DEMO_SERIAL to the emulator serial reported by adb devices. Run the scripts **from an empty working directory outside the public site**. Set the scripts path in the examples to your checkout.
3. Seed a local test API with Atlas, namespace shop, a checkout pod in CrashLoopBackOff with a BackOff event and a missing DATABASE_URL in Previous logs. Use a checkout deployment with image tag 2.4.1 and a dry-run response reflecting the proposed 2.5.0. These are independent scenarios. Return to Overview between takes.
4. Save a disposable SSH host named Staging with a verified fingerprint. Use a temporary Git repository, a synthetic full /data volume, and matching sample api.log. The repository starts with two replicas committed and three in the working tree. Open Vim on line 6, the replica count. The manifest take saves a real edit to four replicas. Reset the fixture before another take.

## Record

Check the initial screen and coordinates in capture.py before each take. Timings depend on the emulator and sample endpoints. Never run coordinate playback against real data.

| Scene | Starting view |
| --- | --- |
| kubernetes | Atlas overview, Pods tile visible, checkout second in the list |
| deployment | Same overview, Deployments tile visible, checkout second in the list |
| ssh | Manage Connections with Staging at the top |
| manifest | Cleared Staging terminal in the temporary repository |

Run `python <scripts>/capture.py kubernetes` and repeat with each scene name. Inspect the final preview.png and full raw recording after each run. Recheck that only demo data is visible, including the status bar and keyboard. If the test fixture is restarted, import its fresh CA and verify its new SSH fingerprint.

Run `python <scripts>/export.py ./exports`. Review every MP4 and WebP pair at phone width. Adjust poster times to show the result, ensure the ending holds long enough to read and confirm the loop boundary. Aim for 10–18 seconds, 2 MB per clip and 100 KB per poster. Copy only the approved pairs into assets/demos.
