# Deploy the portfolio

The release ZIP contains only index.html. Both PDFs, the portrait, fonts and animation code are embedded. The server needs no application runtime, database or build tools.

1. Verify the archive using SHA256SUMS in the release directory. On Linux, run `sha256sum -c SHA256SUMS` with both PDF copies present.
2. Keep the current server version in a backup outside the public directory. Extract ResumeWeb.zip into a staging directory and confirm it contains index.html at the root.
3. On the existing static host, publish that file as the directory index at the intended URL. For a live site, upload under a temporary name in the same directory and rename it to index.html after transfer. Keep the existing server configuration and unrelated files intact.
4. Serve the page over HTTPS as UTF-8 HTML. Enable Brotli or gzip if available and let the browser revalidate the HTML on each visit. The site uses inline scripts and styles, embedded data images and fonts. If the host enforces a content security policy, check compatibility in staging.
5. Check the public URL on desktop and phone. Switch languages before scrolling. Check the upward nudge and return, then swipe between stops. Open the printer drawing, check the KLERK link and read to the bottom of Ink. Verify the last scene’s contact actions, PDF language and page count. Repeat for the other language.

To roll back, restore the previous index.html and purge any cached HTML at the host or CDN. The downloads roll back with the page.

## Build another release

Run `python3 scripts/package-site.py` from the repository. This creates a release directory with the ZIP, standalone PDF copies and SHA256SUMS. Only the extracted index.html belongs in the web root.

After editing résumé text or print styles, run `python3 scripts/export-resumes.py` before packaging. The export script needs Python with Playwright and Chromium installed. Set CHROMIUM_PATH to use a local Chromium executable. Review both PDFs in exports before publishing. The script updates the embedded downloads in index.html.
