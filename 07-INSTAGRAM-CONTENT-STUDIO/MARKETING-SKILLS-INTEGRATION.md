# Marketing Skills Integration — AI LAB

## Purpose

This document connects selected skills from [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) to AI LAB's existing Instagram Content Studio. The imported skills are specialist knowledge modules, not nine independent chatbots and not a replacement for existing AI LAB workflows.

**One entry point:** `/instagram-content` remains the main coordinator for content work. Claude Code selects only the specialist skills needed for the current request.

## Source and licence

- Upstream repository: https://github.com/coreyhaines31/marketingskills
- Pinned source commit: `2bf95edb4ebd37198ab7fd18b99ba95c2145ec64`
- Source snapshot date: 2026-11-26
- Upstream release shown in the source plugin manifest: `2.14.29`
- Upstream licence: MIT. The original notice is preserved in `THIRD-PARTY-NOTICES/marketingskills-MIT-LICENSE.txt`.
- AI LAB additions: local education-business adaptation overlays, routing rules and context boundaries appended to the imported Skill files.
- This is a pinned snapshot, not an automatic update feed. Review upstream changes before updating; do not overwrite local adaptations blindly.

## The nine imported skills

| Skill | Source version | AI LAB responsibility | Use it when |
|---|---:|---|---|
| `customer-research` | 2.0.9 | Audience insight, voice-of-customer, feedback synthesis | The task needs evidence about adult learners, motivations, objections or student feedback |
| `competitor-profiling` | 2.1.9 | Public competitor intelligence | Comparing teachers, language schools, course offers, public prices or content positioning |
| `offers` | 1.0.6 | Product and offer design | Improving the value and structure of a course, intensive, digital product or club membership |
| `marketing-psychology` | 2.0.3 | Ethical behaviour and decision-making principles | Selecting a respectful angle, explaining motivation or reducing uncertainty |
| `content-strategy` | 2.1.8 | Editorial priorities, themes and campaign architecture | Planning content themes, a weekly/monthly calendar or a multi-stage campaign |
| `launch` | 2.2.4 | Launch and enrolment sequence | Opening enrolment, launching a course/intensive, announcing a new resource or membership intake |
| `social` | 2.6.1 | Platform strategy and social-content logic | Planning or adapting organic content for Instagram, Threads and Telegram |
| `copywriting` | 2.3.6 | Drafting persuasive copy | Writing promotional copy, course descriptions, landing pages, campaigns or social messages |
| `copy-editing` | 2.2.4 | Editorial quality and voice preservation | Improving an existing draft without changing its core meaning or authorial voice |

## Routing: select the smallest useful set

Do not load all nine skills for every request. Use the user's intent to choose the smallest combination:

| User request | Main skills | Existing AI LAB production skill |
|---|---|---|
| One simple Instagram/Threads post | `social`, then `copy-editing` if needed | `ig-caption` only if a caption-specific workflow is useful |
| Reels idea or script | `social`; add `customer-research` only when audience insight is missing | `ig-reel` |
| Stories sequence | `social`; add `offers` for a sales sequence | `ig-story` |
| Carousel | `content-strategy` or `social` for the angle; `copywriting` for slide copy | `carousel-studio` |
| Weekly/monthly content plan | `content-strategy` + `social` | `ig-plan` |
| Instagram profile grid / visual feed plan | `content-strategy` + `social` only when content angles need planning; use approved brand design system | `ig-grid-planner` (alongside `ig-plan`, never replacing it) |
| Repurpose an existing asset | `social` | `ig-repurpose` |
| Understand audience pains/objections | `customer-research` | Feed validated insights to the relevant content workflow |
| Competitor audit — Instagram URLs/usernames | Local `competitor-research` + Claude in Chrome for accessible public pages; HasData only as an optional Advanced Workflow | No automatic production handoff |
| Competitor audit — websites, course pages, offers and public prices | `competitor-profiling`; add `customer-research` only if customer evidence is also needed | No automatic production handoff |
| Improve a course/club offer | `offers`; optionally `marketing-psychology` | `copywriting` after the offer is clarified |
| Launch a course/intensive/club intake | `launch` + `content-strategy` + `social`; add `offers` if the offer itself needs work | `ig-plan`, `ig-story`, `ig-reel`, `ig-caption`, `carousel-studio` as required |
| Draft a sales page/course description | `offers` when offer design is in scope, then `copywriting` | Use existing website/content workflow if needed |
| Edit an existing draft | `copy-editing` | Preserve already approved structure/content |

These are routing defaults, not mandatory chains. Skip any step whose work has already been completed or whose output is not needed. Do not re-research a topic when sufficient verified context already exists.

## Practical workflow

1. **Understand the request.** Read the current conversation, relevant project files and any supplied material. Do not ask the user to repeat known facts.
2. **Load brand and audience context.** Read `.user-profile/voice.md`, `.user-profile/brand-dna.md`, `.user-profile/audience.md` and `.user-profile/profile.json` when present. Read relevant approved product/campaign files only when needed.
3. **Choose specialist skills.** Select the minimum useful set from the routing table. The user should not need to name these skills.
4. **Research only when needed.** Distinguish source evidence, observed pattern, inference and hypothesis. Cite/date public research. Never invent statistics, customer quotes, competitor facts or student outcomes.
5. **For Instagram grid requests, run the Visual Grid Planner.** Read `.claude/skills/ig-grid-planner/SKILL.md`; use the approved design system and content plan, create a 3-column preview, specify every tile visually, and distinguish grid display position from publishing chronology. See `INSTAGRAM-VISUAL-GRID-PLANNER.md` and `templates/VISUAL-GRID-PLAN.template.md`.
6. **Present the direction when the task needs strategy.** For a campaign or content plan, show the goal, audience, angle and sequence before drafting every asset. For a clear one-post request, proceed without an unnecessary strategy approval step.
7. **Create using existing AI LAB specialists.** Pass the approved brief to `ig-reel`, `ig-story`, `ig-caption`, `ig-plan`, `ig-repurpose` or `carousel-studio` when their format-specific workflow is useful. Do not duplicate their job.
8. **Edit and verify.** Use `copy-editing` for final polish where needed. Check platform, length, tone, offer facts, CTA and consistency with approved context.
9. **Return drafts for review.** Nothing is published, scheduled, messaged or sent automatically. Preserve approved lines and do not rewrite them without a request.
10. **Save durable campaign work only when useful.** For an ongoing campaign, use `PROJECTS/<slug>/instagram/` and save brief, plan, drafts and approval history. Do not create project files for a one-off short post unless requested.

## Context precedence

When sources conflict, apply this order:

1. The user's explicit instruction in the current request.
2. Current conversation details and user-provided campaign brief.
3. Approved AI LAB profile and product/project documents in `.user-profile/` and `PROJECTS/`.
4. Verifiable customer/market evidence with source and date.
5. Generic frameworks and examples from the imported Marketing Skills.

Do not create a second product-marketing profile under `.agents/product-marketing.md`. AI LAB's `.user-profile/` and approved project files are canonical.

## AI LAB business and channel adaptations

- Primary context: expert-led English teaching and adult education, including General English, Business English, CAE/CPE preparation, speaking courses/intensives, digital learning materials and FLUENTAMIN membership/community where relevant.
- Primary social channels: Instagram and Threads. Telegram is an owned community/channel for member communication and retention.
- Current preferred content balance as a starting point: 30% reach/virality, 50% trust/loyalty, 20% sales. Change only when the user asks or current performance evidence supports a change.
- Default content language is Ukrainian unless the task calls for English or another language. Respect requested `ти/ви` form, platform style and target audience.
- Use the user's existing tone-of-voice evidence; generic upstream examples must not overwrite it.
- Treat course launch strategy as enrolment/campaign planning, not SaaS alpha/beta or Product Hunt launch by default.
- All claims about programme structure, lesson count, group size, price, student result, available seats, deadline, bonuses and guarantee must be verified against approved product information.
- Use psychological principles ethically. Do not exploit language anxiety, learner shame, age, relocation stress or career insecurity. Do not fabricate scarcity, authority or social proof.
- Use public competitor information only. Do not infer teaching quality or business results from follower counts or public engagement alone.
- Never access private accounts, scrape login-restricted content, publish, schedule, DM or message without a separately authorised integration and explicit instruction.

## Boundaries and optional dependencies

Some upstream skills mention other Marketing Skills or third-party integrations that are not part of this selected set. Treat those links as optional references. Do not assume that Firecrawl, DataForSEO, GA4, CRM, social-listening APIs or other paid tools are connected. If unavailable, use approved public sources or user-provided material and mark unavailable metrics as such.

The generic SaaS/B2B portions of upstream skills are not automatically applicable to AI LAB. The local adaptation overlays in each imported `SKILL.md` are authoritative for AI LAB tasks.

## Instagram Competitor Research — primary browser workflow + optional HasData

The Instagram competitor research workflow is a separate AI LAB capability, not a tenth imported skill from `coreyhaines31/marketingskills`. The user does not need to call it manually: Instagram profile/post/Reel URLs or usernames trigger `/instagram-content`, which loads `.claude/skills/competitor-research/SKILL.md`.

### Primary method: Claude in Chrome

- Official product: [Get started with Claude in Chrome](https://support.claude.com/en/articles/12012173-get-started-with-claude-in-chrome).
- Setup guide: [Claude in Chrome setup](../00-START-HERE/CLAUDE-IN-CHROME-SETUP_UA.md).
- Claude in Chrome can read, click and navigate websites, and its side panel can compare open tabs or pull details into a note/document. Availability depends on plan, rollout and organization settings; Google Chrome desktop is required for the extension.
- Use only publicly accessible competitor content. Do not attempt to open private profiles, bypass restrictions, access DMs, publish, like, follow, comment or message.
- The agent records what it actually reviewed, the number of accessible posts, the date range and exact source links. It never claims full account history or private Insights.
- Main output is a downloadable `Competitor-Research-YYYY-MM-DD.md` attached to the chat. The file-creation capability must be enabled in Claude. If the Chrome side panel cannot attach the file, continue the same task in Claude Web/Desktop with Code execution and file creation enabled; never claim an attachment exists unless it does.
- If an AI LAB workspace is available, a private copy may be saved under `.user-profile/instagram-research/`. Never commit personal reports to GitHub.
- Canonical report structure: `01-INSTAGRAM-AI-MANAGER/templates/COMPETITOR-RESEARCH-REPORT.template.md`.

### Optional Advanced Workflow: HasData

- Provider: [HasData Instagram MCP](https://hasdata.com/mcp/instagram).
- Remote implementation: [HasData/instagram-mcp](https://github.com/HasData/instagram-mcp), MIT licence. AI LAB connects to the hosted service; it does not vendor or run the upstream server.
- Setup guide: [HasData Advanced setup](../00-START-HERE/INSTAGRAM-MCP-SETUP_UA.md).
- Remote MCP endpoint: `https://mcp.hasdata.com/api/mcp?apis=instagram`.
- OAuth is preferred where supported; otherwise use protected Connector request header `x-api-key`. Never store API keys in Git, project files or chat.
- HasData is a third-party public-data collection service, not Meta's official Graph API. Do not promise private profile access or competitor Insights.
- Use only read-only tools actually exposed in the session. Provider docs describe profile lookup, public post feed/pagination, Reels and comments, but tool availability must be checked at runtime.
- Provider documentation previously stated 10 credits per successful call and 1,000 free credits/month. Re-check current plan terms in the dashboard before high-volume research.
- Public likes/comments/plays are not reach, saves, watch time, retention, leads, conversions or sales. Reels metadata is not the same as watching the video.
- Use HasData only when the user explicitly selects Advanced Workflow or agrees to switch after a limitation in the primary browser method. Do not silently use it as the default.

General `competitor-profiling` remains responsible for broader public-web research (competitor websites, course pages, public offers and prices). When both are needed, keep browser/HasData evidence and public-web evidence separately sourced and dated.

## Verification

The integration is complete only when:
- all nine Skill folders exist under `.claude/skills/`;
- each imported Skill contains its AI LAB adaptation overlay;
- all referenced local reference files exist;
- `instagram-content` routes work to the selected skills without requiring manual skill-name selection;
- existing `ig-*` and `carousel-studio` workflows remain intact;
- no automatic publishing or external account actions are triggered.

Mark missing or untested items as NOT RUN rather than claiming they work.


## Instagram Visual Intelligence — reviewed upstream references

The Visual Grid Planner has a dedicated set of reference integrations, documented in `references/UPSTREAM-INTEGRATIONS.md`:

| Upstream | AI LAB adaptation | Not enabled |
|---|---|---|
| [social-media-skills/instagram-skill](https://github.com/social-media-skills/instagram-skill) | Grid/feed preview concepts, profile-crop awareness, contact-sheet and asset-validation workflow | Posting, scheduling, WoopSocial/MCP, account analytics or account connection |
| [zstvns/design-skills](https://github.com/zstvns/design-skills) | Brand diagnosis, creative/art direction, design coherence and fixed-core/flexible-range principles | Full upstream plugin suite or a parallel brand-profile directory |
| [anthropics/skills/canvas-design](https://github.com/anthropics/skills/tree/main/skills/canvas-design) | Reference-only visual-first canvas composition | No copied source text/code; not a grid renderer |

The local execution contract is `.claude/skills/ig-grid-planner/SKILL.md`. Its composition method and audit rubric live in `references/GRID-COMPOSITION-ENGINE.md` and `references/GRID-VISUAL-AUDIT.md`. Sources, licenses and adaptation boundaries are recorded in `references/UPSTREAM-INTEGRATIONS.md`. This is a knowledge/workflow integration, not proof that upstream scripts or a production preview renderer are installed. Any imported code requires a pinned source commit, license notice and tests.
