# Carousel Studio — Design System Integration

Before every carousel, load .user-profile/design-system.md and, where applicable, the approved project-specific PROJECTS/<slug>/design-system.md. Project-specific tokens apply only to that project. Never import another person's brand tokens.

A design system is canonical only when Status is APPROVED and approval date/source are recorded. A draft is not binding. A one-off approved change applies only to the current carousel; it does not update the global file. A global refresh requires a proposed diff and explicit approval. If files conflict, flag the conflict.

Apply palette, typography/weights and Ukrainian glyph coverage; grid, canvas, margins and spacing; type scale; image/crop/contrast rules; shape, icon, illustration, texture and shadow style; recurring components; accessibility; prohibited treatments. Do not invent missing colours, fonts or assets. Verify Ukrainian letters і, ї, є, ґ and required weights before marking a font suitable.

Preserve current approval gates: copy approval → format/photo/material choice → design-plan approval → separate explicit permission to create → Content/Visual/Technical QA. Record the design-system path/version in the handoff.

## Visual carousel concepts and composition

Before preparing a design plan, read `03-CAROUSEL-STUDIO/VISUAL-CAROUSEL-CONCEPTS.md`. This is the visual concept library for complete expert/business carousels. Select one primary concept for each carousel; optional techniques are secondary and must remain consistent with the approved Design System.

The available concepts are:
- Dark Creative
- Warm Editorial
- Dark Photo Story
- Photo-led Recommendations
- Expert Portfolio
- Modern Graphic Explainer
- Seamless Visual Narrative

The concept library is not a fixed-template pack. Build a distinct composition for each slide while maintaining a coherent visual language. A reference can inform composition and treatment but must not overwrite approved brand tokens or be copied literally.

## Canvas presets and safe zones

Supported design presets:
- Primary: 1080 × 1350 px (4:5).
- Alternative: 1080 × 1440 px (3:4), only when selected and supported by the actual publishing workflow.

Use identical dimensions for every slide in one carousel. Check compatibility with the actual publishing/export route rather than assuming every scheduler supports both presets.

For a 1080 px wide canvas, initial internal safe-zone margins are 80–100 px left and right, 80–100 px top, and 90–110 px bottom. These are Carousel Studio design guidelines, not official Instagram interface limits. Scale proportionally for other canvas widths. An approved project Design System may define other margins; flag any change that could reduce readability.

Keep headlines, body copy, meaningful captions, logo, CTA, faces and essential screenshot information inside the safe content zone. Background images, textures, abstract shapes and intentional seamless continuation can extend into the decorative bleed zone. This distinction must appear in the composition plan.

Use the approved type scale where it exists. As initial references only, main headlines may be around 56–100 px, body text around 32–44 px and supporting labels around 24–28 px. Do not shrink approved text below comfortable mobile readability merely to fit a composition.

Check the cover in the actual profile-grid preview/publishing crop where available. Do not assume one universal crop across all app versions and publishing paths.

## Seamless implementation requirements

Seamless is a supported first-class visual direction, not a mandatory effect. It can use continuous photography, connected graphics, continuous typography or progressive reveal.

When using seamless:
- Define the slide count, order, dimensions and exact boundary map before creation.
- For a panoramic source, create a master canvas whose width equals the number of panels multiplied by the panel width; split it into equal panels at exact boundaries.
- Keep all panels at the same approved carousel dimensions.
- Record the element crossing each boundary and how its position, scale and perspective continue.
- Keep important text, faces, logos, CTA and essential objects inside each panel's safe content zone.
- Preview the entire sequence in swipe order and inspect every slide individually.
- If exact alignment cannot be verified with available tools, disclose the limitation; do not claim pixel-accurate seamlessness.

