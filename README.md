# BoostSSH public pages

Public product, privacy and terms pages for BoostSSH. These pages contain no Android application source, secrets, analytics scripts or user data. Hosted by GitHub Pages at https://x4bnet.github.io/boostssh/.

Preview with `python -m http.server 8766 --bind 127.0.0.1`.

The Android app's minimum supported platform is Android 8.0 (API 26). Optional backups use Google Drive; the developer does not operate a data collection or synchronization backend.

The Australian English Play listing lives in `store/en-AU/`. The numbered images in `phone/` are in gallery order. Their captions and accessibility descriptions are recorded in `screenshots.json`. The original Android captures are under `store/sources/`.

To rebuild the graphics, install `@resvg/resvg-js@2.6.2` and `pngjs@7.0.0` with npm and run `node scripts/render-assets.cjs`. The renderer uses the Arial system font.

The phone gallery uses BoostSSH running on Android emulators. The SSH editor shows a demo manifest. The cluster overview and deployment preview use a seeded Kubernetes API fixture. The pod shell and grouped hosts come from the November 2026 Play captures. The Operations team screen uses the sharing test fixture with no member addresses or collection codes displayed.
