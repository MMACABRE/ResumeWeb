"""Rebuild both offline downloads from the website's print layout with Playwright."""
import base64
import os
from pathlib import Path
import re
import sys

from playwright.sync_api import sync_playwright

site = Path(__file__).resolve().parents[1] / "index.html"
output = Path(sys.argv[1]) if len(sys.argv) > 1 else site.parent / "exports"
output.mkdir(parents=True, exist_ok=True)
encoded = []
with sync_playwright() as playwright:
    browser = playwright.chromium.launch(executable_path=os.getenv("CHROMIUM_PATH"))
    page = browser.new_page(reduced_motion="reduce")
    page.goto(site.as_uri())
    page.emulate_media(media="print")
    for lang in ("EN", "FA"):
        page.evaluate("fa => language(fa)", lang == "FA")
        page.evaluate("""async () => {
            document.title = document.querySelector('#cv h2').textContent
            for (const project of document.querySelectorAll('details')) project.open = true
            await document.querySelector('#cv .portrait img').decode()
            await document.fonts.ready
        }""")
        pdf = page.pdf(path=output / f"Hossein-Hoveysi-{lang}.pdf", prefer_css_page_size=True,
                       print_background=True, tagged=True)
        if len(re.findall(rb"/Type\s*/Page\b", pdf)) != 1:
            raise ValueError(f"{lang} PDF must fit on one page")
        encoded.append(base64.b64encode(pdf).decode("ascii"))
    browser.close()

html, count = re.subn(r"const documentsENFA=\[.*?\]", f"const documentsENFA={encoded}", site.read_text())
if count != 1:
    raise ValueError("Missing or duplicate PDF data")
site.write_text(html)
