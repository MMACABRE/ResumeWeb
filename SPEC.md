# Interactive résumé website specification

## Destination

Build a single-file, bilingual portfolio website that surprises visitors with a sequence of live, code-generated visual transformations and presents résumé details alongside each scene.

Primary visitors are clients and hiring managers. The experience must communicate Hossein's visual and creative approach and technical skills.

## Content rules

- The opening uses only short orientation copy.
- Use approved résumé facts and contact values in both languages.
- Keep the résumé document available for printing and download only.
- Embed all fonts, artwork, icons and both one-page PDFs.

## Experience

1. After the page is ready, show the XP desktop. Choosing a language briefly raises the page and lets it settle back.
2. Snap to the sunset landscape with Hossein’s name and role.
3. Trace the glowing wireframe HH with a stripe from the sunset.
4. Give the polished metal mark extra scroll distance. Show rotating blueprint gears, a blue plinth, CAD tools and an expandable printer schematic.
5. Cover the mark in ASCII characters over a moving green pixel landscape. Present programming skills, the KLERK Clinic CRM button, AI tools and forward-deployed engineering.
6. Turn the mark into interactive shaded ink spheres above shifting mountains. Show experience, education and languages.
7. Finish with the portrait, separate email and phone buttons, and the localized PDF download. Use pointing hands on the clinic and contact buttons.

## `HH` mark

- Build the mark from code-generated geometry.
- Use the drawing’s 10 × 11 outline. Both H forms are 6 × 8 with 2-unit strokes. They share the central stem, with the right H offset 3 units downward.
- Do not use the reference image as the website logo.
- The mark stays recognizable at key moments and can become abstract during transitions.

## Motion and interaction

- Scroll position controls the transition timeline continuously.
- Turn the HH between chapters and settle it front-facing, then ease into a slow continuous turn around its vertical axis with a gentle five-degree tilt forward and back. Keep the landscapes, metal reflections and ink moving at rest.
- Pointer movement affects particles and dragging rotates the mark.
- Touch movement affects the same systems where the device supports it.
- Support dragging or rotating the 3D object.
- Keep the printer drawing and KLERK link keyboard-accessible.
- Support keyboard controls for navigation and actions.
- Support touch gestures.
- Support motion-device tilt where permission and hardware allow it.
- Provide a pause control in an accessibility control panel.
- Respect `prefers-reduced-motion` with a stable, readable scene state.
- Use maximum spectacle on capable devices, with calmer behavior on mobile.

## Technical constraints

- Keep the project as one HTML file until the visual result is approved.
- Generate the 3D objects and animations with code.
- Prefer WebGL. Provide a Canvas fallback.
- Wait for the embedded assets and renderer before enabling scrolling.
- Required target is desktop and mobile Safari and Chrome.
- Keep the résumé readable and keyboard-accessible.
- Let scrolling lead to contact without skip buttons or persistent navigation overlays.

## Acceptance criteria

- The initial view looks like a normal Windows XP desktop.
- The transition from ordinary desktop to the animated world is clear and surprising.
- The `HH` geometry keeps the supplied proportions through every representation.
- Scroll continuously controls scene blending.
- Animation continues without scrolling.
- Pointer, touch, keyboard, drag, project, and supported tilt interactions work.
- Reduced-motion mode remains usable.
- Scene snapping leaves all résumé information reachable on short screens.
- Contact details use only the approved phone number and email.
- The supplied PDF is not rendered as website content.
- The site works without WebGL through the Canvas fallback.
- Both languages remain readable, including right-to-left Persian layout.
