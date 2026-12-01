# Instagram Visual Grid Planner

The planner is the entry point to the **Instagram Visual Intelligence** workflow.

## Capabilities
- Plan a new 3x3, 3x4 or 3x5 grid.
- Audit an existing grid from a screenshot or assets.
- Recompose existing posts without rewriting their content.
- Art-direct every cover using approved brand context.
- Compare editorial, graphic-led and human-led directions.
- Preview a grid and distinguish real assets from placeholders.
- Check profile crop, thumbnail readability, colour rhythm and publishing order.

## Workflow
1. Read approved profile, brand/design system, campaign brief and content plan.
2. Establish objective, grid size, continuation/new batch, asset availability and pinned posts.
3. Build a tile inventory and map every post to its message and strategic role.
4. Extract visual DNA: fixed rules, flexible range, palette roles, typography, imagery and motifs.
5. Compose candidate layouts using `references/GRID-COMPOSITION-ENGINE.md`.
6. Render a three-column preview when supported; otherwise use the plan template.
7. Run `references/GRID-VISUAL-AUDIT.md` and report evidence, scores, hard-fail checks and prioritised fixes.
8. Revise and save only the approved version.

## Grid order and crop
Show final display order and chronological publishing order separately. For a new batch of ordinary posts, newest appears top-left, so publish order runs opposite to final display order. Pinned posts are modelled separately.

The upstream Instagram Skill documents a 3:4 profile-grid crop and 4:5 feed media canvas. Treat dimensions as versioned specifications, not permanent assumptions. Verify current behaviour against the live preview/spec before production and keep essential text/faces/logos inside the visible crop.

## Upstream references
See `references/UPSTREAM-INTEGRATIONS.md` for source links, licenses and what AI LAB adapts.
- social-media-skills/instagram-skill: preview/crop-validation concepts only; no posting, scheduling, account connection or WoopSocial integration.
- zstvns/design-skills: brand/creative/art direction and design-coherence principles; AI LAB retains its own profile architecture.
- anthropics/skills/canvas-design: reference-only for static visual craft; not a grid renderer.

## Boundaries
No publishing, scheduling, DM, like, follow, comment or automatic account retrieval. Do not claim a renderer, script or live account integration exists until implemented and tested. Personal visual profiles and plans stay in `.user-profile/` or private project folders, never in the shared template.

## Acceptance checks
- Natural-language grid requests route to this planner.
- Approved brand context is used without imposing a universal palette.
- Each tile has specific art direction and asset status.
- A 3-column preview or clearly labelled fallback is supplied.
- Display order and publish order are separate.
- Crop and pinned-post constraints are explicit.
- The visual audit includes evidence and prioritised recommendations.
- No unsupported claim about generated assets or external integrations is made.
