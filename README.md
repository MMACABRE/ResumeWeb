# Hossein Hoveysi · حسین هویسی

Open [index.html](index.html) directly in a modern browser. All rendering code, artwork and both downloadable résumés are embedded. The page makes no network requests on load. The KLERK link opens the external product site.

## Explore

Choose English or فارسی, then scroll through the sunset, glowing wireframe, polished metal, pixel art, particles and vortex. The résumé sits at the end. Use **Skip to résumé** on the desktop or **Résumé** during the journey to get there directly.

- Drag horizontally or use the left and right arrows to rotate the HH mark.
- Sweep the pointer through the particles or tap to scatter them. Nearby particles attract one another, separate at short range and gradually regroup into the mark.
- Use the up and down arrows or Page Up and Page Down to move between scenes. Home returns to the desktop and End jumps to the résumé from the journey.
- The gear opens motion controls. Device tilt needs compatible hardware and browser permission, generally over HTTPS. The page respects reduced motion.
- Open the project summaries to read their descriptions. The download follows the selected language.

## Implementation

The main canvas composites the landscape, perspective grid, letters and particles. A WebGL shader renders the rounded HH surfaces with a Canvas fallback. The generated wallpaper is original. The HH follows the supplied CAD outline. See the specification for dimensions.

The public PDFs are separate one-page exports of the bilingual résumé. Keep the HTML and both embedded downloads in sync when changing the copy. The private source résumé is excluded. No Telegram address was provided.

[Specification](SPEC.md) · [Earlier prototype](resume-scroll-prototype.html)

## Reference shortlist

- Retro interface details: [XP.css](https://botoxparty.github.io/XP.css/) and [8bitcn](https://www.8bitcn.com/docs/components)
- Pixel interaction: [21st.dev Pixel Trail](https://dev.21st.dev/%40danielpetho/components/pixel-trail)
- ASCII rendering: [Three.js ASCII demo](https://threejs.org/examples/webgl_effects_ascii.html) and [Emil Widlund’s shader](https://github.com/emilwidlund/ASCII)
- Scroll-linked reveal: [Aceternity Container Scroll Animation](https://ui.aceternity.com/components/container-scroll-animation)
- Particle motion and scene polish: [Three.js flocking](https://threejs.org/examples/webgl_gpgpu_birds.html) and [Dracarys](https://dracarys.robertborghesi.is/)
- 4D projection and interactive scene direction: [Tesseract Explorer](https://tsherif.github.io/tesseract-explorer/) and [Lusion](https://lusion.co/)
