# Hossein Hoveysi · حسین هویسی

Open [index.html](index.html) directly in a modern browser. All rendering code, artwork and both downloadable résumés are embedded. The page makes no network requests on load. The KLERK link opens the external product site.

## Explore

Choose English or فارسی. The desktop lifts and returns once to show the scroll direction. Swipe up to move from the sunset to the wireframe, blueprint, pixel valley, ink landscape and contact buttons. The HH turns between scenes and faces forward at each stop, then eases into a slow spin around its vertical axis with a gentle five-degree tilt forward and back.

- Drag horizontally or use the left and right arrows to rotate the HH mark.
- Tap or sweep through the ink. Individual ink spheres move away and spring back into the drawing.
- Use the up and down arrows or Page Up and Page Down to move between scenes. Home returns to the desktop and End goes to contact.
- The desktop gear opens motion controls. Press P to pause or resume. Tilt needs compatible hardware and browser permission, generally over HTTPS. The page respects reduced motion.
- On the blueprint, select Preview PDF to browse all five sheets rendered from Printer.pdf. Zoom in and drag to inspect dimensions. On the pixel landscape, the green cross opens KLERK. The last scene offers email, phone and the selected language’s PDF.

## Implementation

The browser loads the whole document, decodes embedded images and fonts, and prepares the metal shader before opening the journey. Snap positions follow the measured chapter heights. Swipe distance and wheel movement determine where the page settles. Short screens can scroll through the text before moving on.

The main canvas composites the landscape, perspective grid, letters and particles. A WebGL shader renders the rounded HH surfaces with a Canvas fallback. The ASCII renderer projects the same CAD faces onto a character grid. Depth, orientation and a moving highlight determine each glyph.

The print-only résumé supplies the two embedded one-page PDFs. Keep its facts in sync with the scene copy. The private source résumé is excluded. No Telegram address was provided.

## Verification

Run `python3 scripts/check-site.py` with Python Playwright and Chromium installed. Set `CHROMIUM_PATH` to use a local Chromium executable. The checks run offline and cover touch scrolling in both directions, English, Persian, reduced motion, the printer drawing, link targets and PDF downloads.

## Artwork

The original wallpaper and live backgrounds are embedded in the HTML. The HH follows the supplied CAD outline. The attached clinic icon matches [KLERK’s touch icon](https://klerk.ir/apple-touch-icon.png?v=2). Other embedded marks come from [Icons8 SolidWorks](https://img.icons8.com/color/144/solidworks.png), [Autodesk Inventor on Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Autodesk_Inventor_Logo.svg), [Lobe Icons](https://github.com/lobehub/lobe-icons) and [Gmail in the Logos collection](https://github.com/gilbarbara/logos/blob/main/logos/google-gmail.svg).

[Deployment and rollback](DEPLOY.md) · [Specification](SPEC.md) · [Earlier prototype](resume-scroll-prototype.html)

## Reference shortlist

- Retro interface details: [XP.css](https://botoxparty.github.io/XP.css/) and [8bitcn](https://www.8bitcn.com/docs/components)
- Pixel interaction: [21st.dev Pixel Trail](https://dev.21st.dev/%40danielpetho/components/pixel-trail)
- ASCII rendering: [Three.js ASCII demo](https://threejs.org/examples/webgl_effects_ascii.html) and [Emil Widlund’s shader](https://github.com/emilwidlund/ASCII)
- Scroll-linked reveal: [Aceternity Container Scroll Animation](https://ui.aceternity.com/components/container-scroll-animation)
- Particle motion and scene polish: [Three.js flocking](https://threejs.org/examples/webgl_gpgpu_birds.html) and [Dracarys](https://dracarys.robertborghesi.is/)
- 4D projection and interactive scene direction: [Tesseract Explorer](https://tsherif.github.io/tesseract-explorer/) and [Lusion](https://lusion.co/)
