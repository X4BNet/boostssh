"""Check the static preview with Python Playwright and installed Chrome."""

import sys
from urllib.parse import urldefrag, urlsplit

from playwright.sync_api import expect, sync_playwright

BASE = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8766").rstrip("/") + "/"
PLAY = "https://play.google.com/store/apps/details?id=com.splitice.boostssh"
PAGES = ["", "privacy.html", "privacy-windows.html", "terms.html"] + [
    f"guides/{name}.html" for name in ("ssh", "kubernetes", "backup", "sharing")
]


def check_pages(browser):
    page = browser.new_page(reduced_motion="reduce")
    ids, links, errors = {}, set(), []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("response", lambda r: errors.append(r.url) if r.status >= 400 else None)
    for path in PAGES:
        page.goto(BASE + path)
        expect(page.locator("h1")).to_have_count(1)
        if path == "privacy.html":
            expect(page.locator('a[href="privacy-windows.html"]')).to_be_visible()
        if path == "privacy-windows.html":
            expect(page.locator('a[href="https://github.com/X4BNet/boostssh-desktop"]').first).to_be_visible()
            expect(page.locator('a[href^="mailto:"]')).to_be_visible()
        ids[page.url] = page.locator("[id]").evaluate_all("els => els.map(e => e.id)")
        links.update(page.locator("a").evaluate_all("els => els.map(e => e.href)"))
        if not path or path.startswith("guides/"):
            expect(page.locator(".store")).to_have_attribute("href", PLAY)
        for width in [320, 360, 390, 700, 701, 768, 1024, 1440]:
            page.set_viewport_size({"width": width, "height": 844})
            assert page.evaluate("document.documentElement.scrollWidth") <= width, (
                path,
                width,
            )
        page.evaluate("document.documentElement.style.fontSize = '200%'")
        assert page.evaluate("document.documentElement.scrollWidth") <= 1440, path
    for url in links:
        if urlsplit(url).netloc == urlsplit(BASE).netloc:
            path, anchor = urldefrag(url)
            assert path in ids and (not anchor or anchor in ids[path]), url
    assert not errors, errors
    page.close()


def check_playback(browser):
    page = browser.new_page(viewport={"width": 1440, "height": 900})
    requested = set()

    def track(request):
        if request.url.endswith(".mp4"):
            requested.add(request.url.rsplit("/", 1)[1])

    page.on("request", track)
    page.goto(BASE)
    ssh, kube, manifest, deployment = [
        page.locator(f"#{name} video")
        for name in ("ssh", "kubernetes", "manifest", "deployment")
    ]
    page.wait_for_function(
        "Array.from(document.querySelectorAll('.stage video')).every(v => v.currentTime > 0)"
    )
    assert requested == {"ssh.mp4", "kubernetes.mp4"}, requested
    ssh.evaluate("v => v.pause()")
    manifest.evaluate("v => v.scrollIntoView({block:'center'})")
    expect(kube).to_have_js_property("paused", True)
    for clip in (manifest, deployment):
        expect(clip).to_have_js_property("paused", False)
    ssh.evaluate("v => v.scrollIntoView({block:'center'})")
    expect(kube).to_have_js_property("paused", False)
    expect(ssh).to_have_js_property("paused", True)

    page.emulate_media(reduced_motion="reduce")
    expect(kube).to_have_js_property("paused", True)
    page.reload()
    expect(ssh).to_have_js_property("paused", True)
    ssh.press("Space")
    expect(ssh).to_have_js_property("paused", False)
    ssh.press("Space")
    expect(ssh).to_have_js_property("paused", True)
    page.close()


def check_fallback(browser, mode):
    page = browser.new_page(java_script_enabled=mode != "disabled")
    if mode == "blocked":
        page.add_init_script(
            "HTMLMediaElement.prototype.play = () => Promise.reject(new DOMException('blocked'))"
        )
    if mode == "failure":
        page.route("**/*.mp4", lambda route: route.abort())
    if mode == "slow":
        page.route("**/*.mp4", lambda route: None)
    page.goto(BASE, wait_until="domcontentloaded")
    expect(page.locator(".button").first).to_have_attribute("href", PLAY)
    expect(page.locator(".walk").first).to_be_visible()
    video = page.locator("#ssh video")
    expect(video).to_have_attribute("poster", "assets/demos/ssh.webp")
    if mode == "failure":
        expect(video).to_have_js_property("controls", False)
    if mode in ("blocked", "disabled"):
        expect(video).to_have_js_property("paused", True)
    page.close()


if __name__ == "__main__":
    with sync_playwright() as pw:
        chrome = pw.chromium.launch(channel="chrome")
        check_pages(chrome)
        check_playback(chrome)
        for scenario in ("blocked", "failure", "disabled", "slow"):
            check_fallback(chrome, scenario)
        chrome.close()
        print("Passed layout, internal links, playback and fallback checks.")
