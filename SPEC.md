# Interactive résumé website specification

## Destination

Build a single-file, bilingual portfolio website that surprises visitors with a sequence of live, code-generated visual transformations, then presents the résumé at the end.

Primary visitors are clients and hiring managers. The experience must communicate Hossein's visual and creative approach and technical skills.

## Content rules

- The opening uses only short orientation copy.
- Résumé data appears in the final scene.
- Do not embed or display the supplied résumé PDF as an image or document preview.
- Extract approved data from the PDF and place it into the final résumé layout.
- Public contact details are phone, email, and a Telegram link.
- Use the exact contact values from the résumé only after extracted text is approved.
- The final résumé includes profile, skills, work history, projects, languages, contact, and a PDF download.
- Use a readable document layout with animated project and skills sections.

## Experience

1. Begin with a normal Windows XP-style desktop. The opening should feel familiar and restrained.
2. Transition from the desktop into a sunset landscape.
3. Lift the glowing wireframe HH out of the landscape grid.
4. Fill the outline with polished metal once.
5. Break the metal into pixels and ASCII glyphs.
6. Release the pixels into particles with local attraction and short-range separation.
7. Let mouse sweeps and taps disrupt the particles as they begin spiraling outward.
8. Twist the cloud into an abstract light vortex.
9. Reform the HH as a living background behind the résumé.

## `HH` mark

- Build the mark from code-generated geometry.
- Use the drawing’s 10 × 11 outline. Both H forms are 6 × 8 with 2-unit strokes. They share the central stem, with the right H offset 3 units downward.
- Do not use the reference image as the website logo.
- The mark stays recognizable at key moments and can become abstract during transitions.

## Motion and interaction

- Scroll position controls the transition timeline continuously.
- Backgrounds, 3D objects, and particle systems continue moving when scrolling stops.
- Pointer movement affects light, particles, and object motion.
- Touch movement affects the same systems where the device supports it.
- Support dragging or rotating the 3D object.
- Support project-card interaction.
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
- Rich assets and a loading state are allowed.
- Required target is desktop and mobile Safari and Chrome.
- Keep the résumé readable and keyboard-accessible.
- Preserve a direct path through the final résumé scene without adding an early résumé panel.

## Acceptance criteria

- The initial view looks like a normal Windows XP desktop.
- The transition from ordinary desktop to the animated world is clear and surprising.
- The `HH` geometry keeps the supplied proportions through every representation.
- Scroll continuously controls scene blending.
- Animation continues without scrolling.
- Pointer, touch, keyboard, drag, project-card, and supported tilt interactions work.
- Reduced-motion mode remains usable.
- Résumé information appears only in the final scene.
- Contact details use only the approved phone number, email, and Telegram link.
- The supplied PDF is not rendered as website content.
- The site works without WebGL through the Canvas fallback.
- Both languages remain readable, including right-to-left Persian layout.
