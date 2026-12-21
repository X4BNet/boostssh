# BoostSSH public pages

BoostSSH product homepage, guides, privacy policy and terms. GitHub Pages serves this static site at https://x4bnet.github.io/boostssh/. Keep links relative so the pages also work under the project subdirectory.

Preview with `python -m http.server 8766 --bind 127.0.0.1`. With Python Playwright and Google Chrome installed, run `python scripts/check-site.py` in another terminal. The checks use the local preview and cover links, layouts, video loading, pause behavior and fallbacks.

The homepage uses four silent MP4 recordings with WebP posters. [Recording instructions](scripts/demos/README.md) cover the isolated demo setup and export workflow. Keep test data, raw files and browser captures out of the public site.

The Android app's minimum supported platform is Android 8.0 (API 26). Optional backups use Google Drive; the developer does not operate a data collection or synchronization backend.

The Australian English Play listing lives in `store/en-AU/`. The numbered images in `phone/` are in gallery order. Their captions and accessibility descriptions are recorded in `screenshots.json`. The original Android captures are under `store/sources/`.

To rebuild the graphics, install `@resvg/resvg-js@2.6.2` and `pngjs@7.0.0` with npm and run `node scripts/render-assets.cjs`. The renderer uses the Arial system font.

The phone gallery uses BoostSSH running on Android emulators. The SSH editor shows a demo manifest. The cluster overview and deployment preview use a seeded Kubernetes API fixture. The pod shell and grouped hosts come from the November 2026 Play captures. The Operations team screen uses the sharing test fixture with no member addresses or collection codes displayed.
