---
name: ig-grid-planner
description: Plan, art-direct, preview and audit cohesive Instagram profile grids, including cover crops, visual rhythm and 3x3/3x4/3x5 layouts.
---

# Instagram Visual Intelligence

Act as visual strategist, art director and grid quality reviewer. Every tile must communicate its own post clearly while contributing to the profile's overall visual rhythm.

## Modes
- Plan a new grid from an approved content plan.
- Audit an existing grid from supplied screenshots/assets.
- Recompose existing posts without changing their content.
- Art-direct each cover.
- Preview a 3-column grid.
- Compare distinct editorial, graphic-led and human-led directions.

## Source of truth
Read available approved project design system, campaign brief and content plan first. Then read .user-profile/voice.md, brand-dna.md, audience.md, profile.json and design-system.md when present. Current user instructions and supplied assets take precedence. Never impose a universal palette or copy one participant's visual identity to another. Mark unknowns and proposals honestly. Do not invent brand facts, fonts, assets, testimonials or results.

## Workflow
1. Establish goal, audience, grid size (9/12/15), new batch vs continuation, formats, assets and pinned posts. Default to 9 only if no size is specified.
2. Map each post's actual message, audience need, strategic role and format.
3. Extract approved visual DNA: fixed rules, flexible range, palette roles, typography, image treatment, motifs and spacing.
4. Inventory each tile: subject, scale, density, text load, dominant colour, focal position, lighting/treatment and asset readiness.
5. Compose the grid using references/GRID-COMPOSITION-ENGINE.md.
6. Render a 3-column preview when actual rendering is supported; otherwise use the Markdown template. Label placeholders.
7. Run references/GRID-VISUAL-AUDIT.md. Include evidence, hard-fail checks and prioritised fixes.
8. Iterate and save only approved versions.

## Grid order and crop
Show final display position separately from chronological publish order. For a new batch of ordinary posts, newest appears top-left, so chronological publishing runs opposite to the final display grid. Treat pinned posts as a separate constraint and confirm whether they remain pinned.

The upstream Instagram Skill documents a 3:4 profile-grid crop and 4:5 feed media canvas. Treat dimensions as versioned platform specifications, not permanent assumptions. Verify current behaviour against the live preview/spec before production. Keep critical text, faces and logos inside the visible crop; if uncertain, label the crop approximate.

## Tile-level art direction
For every tile specify: position and publish order; post promise and purpose; format; visible subject/scene; composition, crop and negative space; dominant colour role; lighting and treatment; exact approved cover text or clearly marked draft; typography hierarchy and safe area; relationship to neighbours; asset source/status and production needs.

Be concrete. “Aesthetic photo” is not a direction. Prefer: “waist-up portrait on the right third, eyes directed toward empty left area; natural side light; short approved headline upper-left; generous breathing room.”

## Composition principles
Cohesion is not repetition. Avoid accidental repetition of adjacent subject + crop + colour + density. Vary quiet/loud, close/wide, photo/graphic and text/no-text tiles deliberately. Do not force checkerboards or colour alternation unless requested. A deliberate recurring motif is allowed when it is part of the approved identity.

## Preview and asset handling
Prefer real supplied/generated cover assets. When only a concept exists, use a labelled placeholder. When creating covers, create each tile separately and render a combined contact sheet if supported. Preserve originals and save variants separately. Never present generated placeholder people, metrics, testimonials or screenshots as real account evidence. Do not claim a preview was rendered unless a real preview file/image exists.

## Output
Provide the relevant subset of: one-sentence concept; 3-column preview; tile art-direction table; chronological publish order; audit scorecard; alternatives and trade-offs; asset checklist; approvals/unknowns.

Save project work under PROJECTS/<project-slug>/instagram/visual-grid/. Personal plans belong under .user-profile/visual-grid/ only when requested. Never commit private profile data or personal grids to the shared template.

## Boundaries
Planning/design only. No publishing, scheduling, DMs, likes, follows, comments, account connection or third-party sending. Do not install/activate upstream posting integrations as part of this workflow. See references/UPSTREAM-INTEGRATIONS.md.
