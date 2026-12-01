# Upstream references — Instagram Visual Intelligence

Reviewed 2026-12-01. These are references/adaptations, not automatic installations.

## Instagram Skill — social-media-skills
Repository: https://github.com/social-media-skills/instagram-skill
License: MIT (confirmed in upstream repository/release information).
Relevant upstream capabilities: local media checks, cover-crop validation, 3-column profile preview, feed preview and asset manifests.
AI LAB adapts: check both feed canvas and profile-grid crop, render contact sheets, validate text-safe areas and distinguish real assets from placeholders.
Not enabled: scheduling, posting, WoopSocial/MCP upload, account analytics, account connection or any external Instagram action.
Upstream describes a 3:4 profile-grid crop and 4:5 feed canvas. Verify current platform behaviour before production. We do not vendor scripts in this integration; if code is imported later, preserve MIT notices and pin the source commit.

## Design Skills — zstvns/design-skills
Repository: https://github.com/zstvns/design-skills
License: MIT (repository README).
Relevant capabilities: brand diagnosis, creative direction, art direction, design principles and design-system foundations.
AI LAB adapts: fixed core vs flexible range, traceable visual decisions, art direction by asset class, coherence rather than mechanical repetition, and documented rationale.
The full upstream plugin suite is not installed. AI LAB retains its own .user-profile/ and project source-of-truth paths and does not create a competing .agents/ brand hierarchy.

## Canvas Design — anthropics/skills
Repository: https://github.com/anthropics/skills/tree/main/skills/canvas-design
The upstream skill points to its own LICENSE.txt; review complete terms before redistributing source text/assets.
Reference-only: visual-first canvas thinking and careful composition. No upstream text or code is copied.
Limitation: static-art/canvas skill, not an Instagram grid planner or feed-preview renderer.

## Integration policy
Do not claim an upstream tool is installed or executable in every AI LAB environment. Do not claim preview rendering/crop validation exists until implemented and tested. Keep planning separate from publishing. Any future publishing integration requires separate opt-in, security review and confirmation before each external action.
