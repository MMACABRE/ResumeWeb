"""Offline smoke tests for the portfolio. Uses Playwright and Chromium."""
import os
from pathlib import Path
from playwright.sync_api import sync_playwright

SITE = (Path(__file__).resolve().parents[1] / "index.html").as_uri()


def swipe(page, session, forward=True):
    """Send a short vertical touch gesture through Chromium's input pipeline."""
    w, h = page.viewport_size["width"], page.viewport_size["height"]
    y = h * (.78 if forward else .22)
    step = h * (.051 if forward else -.051)
    for i in range(8):
        session.send("Input.dispatchTouchEvent", {
            "type": "touchMove" if i else "touchStart",
            "touchPoints": [{"x": w / 2, "y": y - i * step}],
        })
        page.wait_for_timeout(16)
    session.send("Input.dispatchTouchEvent", {"type": "touchEnd", "touchPoints": []})


def check(browser, width, height, language, reduced):
    page = browser.new_page(viewport={"width": width, "height": height}, is_mobile=True,
                            has_touch=True, offline=True,
                            reduced_motion="reduce" if reduced else "no-preference")
    page.set_default_timeout(6500)
    errors = []
    page.on("pageerror", lambda error: errors.append(str(error)))
    page.on("request", lambda r: errors.append(r.url) if r.url.startswith("http") else None)
    page.goto(SITE)
    page.wait_for_function("ready && !document.documentElement.classList.contains('loading')")
    assert page.evaluate("""wall.naturalWidth && [...document.images].every(img => img.naturalWidth)
        && [...document.fonts].every(font => font.status === 'loaded')""")
    page.tap("#" + language)
    if not reduced:
        page.wait_for_function("xp.getBoundingClientRect().top < -10")
        page.wait_for_function("!document.body.classList.contains('hint')")
    assert page.evaluate("scrollY === 0 && xp.getBoundingClientRect().top === 0")
    assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    assert page.evaluate("document.dir") == ("rtl" if language == "fa" else "ltr")
    assert not page.locator("#cv").is_visible()
    session = page.context.new_cdp_session(page)
    if not reduced:
        page.evaluate("window.positions=[]; addEventListener('scroll',()=>positions.push(scrollY))")
    for i in range(1, 7):
        if not reduced:
            page.evaluate("positions.length=0")
        swipe(page, session)
        page.wait_for_function(f"progress === {i} && rotation === {i} && landing === null")
        if not reduced:
            positions = page.evaluate("positions")
            assert positions and positions == sorted(positions), positions
        if 2 <= i <= 5:
            assert page.evaluate("idleAngle < .04")
            if not reduced:
                page.wait_for_function("idleAngle > .1")
        if i == 3:
            page.tap("#drawing")
            assert page.locator("#schematic").is_visible()
            for sheet in range(5):
                if sheet:
                    page.tap("#next-sheet")
                page.evaluate("sheetImage.decode()")
                assert page.locator("#sheet-number").inner_text() == f"{sheet+1} / 5"
            page.tap("#zoom-in")
            assert page.evaluate("viewport.scrollWidth > viewport.clientWidth")
            page.tap("#prev-sheet")
            assert page.evaluate("sheet === 3 && zoom === 1")
            page.tap("#schematic form button")
            assert page.evaluate("!viewer.open && progress === 3")
        if i == 4:
            link = page.locator(".clinic a")
            assert link.get_attribute("href") == "https://klerk.ir/"
            link.tap(trial=True)
            for w, h in ((height, width), (width, height)):
                page.set_viewport_size({"width": w, "height": h})
                page.wait_for_function(f"w === {w} && progress === 4 && Math.abs(scrollY-stops[4]) < 1")
        if i == 5 and not reduced:
            page.touchscreen.tap(*page.evaluate("[areas[5].x,areas[5].y]"))
            page.wait_for_function("particles.some(p => Math.abs(p.vx)>1)")
        if page.evaluate(f"chapters[{i}].offsetHeight > innerHeight + 28"):
            swipe(page, session)
            page.wait_for_function(f"chapters[{i}].getBoundingClientRect().bottom <= innerHeight+2 "
                                   f"&& progress === {i} && landing === null")
    for selector, href in [("#phone", "tel:09165069060"), ("#email", "mailto:hosseinhoveysi@gmail.com")]:
        link = page.locator(selector)
        assert link.get_attribute("href") == href
        link.tap(trial=True)
    with page.expect_download() as download:
        page.tap("#pdf")
    assert download.value.suggested_filename.endswith(language.upper() + ".pdf")
    assert download.value.path().read_bytes().startswith(b"%PDF-")
    for i in reversed(range(6)):
        swipe(page, session, False)
        page.wait_for_function(f"progress === {i} && landing === null")
    if not reduced:
        page.set_viewport_size({"width": 1366, "height": 768})
        page.wait_for_function("w === 1366")
        for i in range(1, 7):
            page.mouse.wheel(0, 100)
            page.wait_for_function(f"progress === {i} && landing === null")
    assert not errors, errors
    page.close()
    print(f"Passed {width}×{height}, {language}, reduced motion {reduced}", flush=True)


with sync_playwright() as playwright:
    browser = playwright.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"),
                                         args=["--disable-webgl"])
    check(browser, 390, 844, "en", False)
    check(browser, 320, 568, "fa", True)
    browser.close()
