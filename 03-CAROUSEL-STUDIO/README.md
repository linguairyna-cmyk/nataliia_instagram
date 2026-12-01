# Carousel Studio

## Canonical files

- Master prompt: [CAROUSEL_STUDIO_MASTER_PROMPT_UA_v2.md](CAROUSEL_STUDIO_MASTER_PROMPT_UA_v2.md)
- Claude Code Skill: [.claude/skills/carousel-studio/SKILL.md](../.claude/skills/carousel-studio/SKILL.md)
- Visual concept library: [VISUAL-CAROUSEL-CONCEPTS.md](VISUAL-CAROUSEL-CONCEPTS.md)
- Design System rules: [DESIGN-SYSTEM-INTEGRATION.md](DESIGN-SYSTEM-INTEGRATION.md)

У корені репозиторію є єдина активна копія Skill. Дубльована копія всередині цієї папки видалена.

## Visual concept library

Carousel Studio uses seven complete visual directions for expert and business carousels:

1. Dark Creative
2. Warm Editorial
3. Dark Photo Story
4. Photo-led Recommendations
5. Expert Portfolio
6. Modern Graphic Explainer
7. Seamless Visual Narrative

The concept library also defines reusable composition techniques, slide-by-slide Composition Plan requirements, canvas presets, Safe Content Zone / Decorative Bleed Zone, cover preview checks and seamless alignment rules.

These are visual directions, not fixed templates. Each slide should have a purposeful composition while preserving one coherent visual identity. The approved user Design System remains the source of brand colours, typography and visual rules.

## Workflow

Інтерв'ю → concept/angle → погодження → текст слайдів → окреме погодження тексту → design mode (Reference / My Design System / Hybrid) → вибір primary visual concept → розподіл фото та матеріалів → slide-by-slide Composition Plan → погодження дизайн-плану → окремий прямий дозвіл на створення → дизайн/експорт, якщо доступний → Content / Visual / Technical QA.

Не пропускай етапи погодження, визначені Master Prompt і Skill. Не вигадуй джерела, статистику, результати, відгуки чи докази.

## Canonical Design System

Перед кожною каруселлю читай затверджений `.user-profile/design-system.md`. Для окремого брендованого проєкту може діяти approved `PROJECTS/<slug>/design-system.md`. Правила: [DESIGN-SYSTEM-INTEGRATION.md](DESIGN-SYSTEM-INTEGRATION.md). Чернетки не є канонічними, глобальні зміни потребують окремого погодження.

## Canvas and safe zones

- Primary preset: 1080 × 1350 px (4:5).
- Alternative preset: 1080 × 1440 px (3:4), when the selected publishing workflow supports it.
- Initial safe-zone guidance for a 1080 px wide canvas: 80–100 px left/right, 80–100 px top, 90–110 px bottom.
- Safe-zone values are internal design guidance, not official Instagram interface limits.
- Important text, logos, CTA, faces and essential screenshot content stay inside the Safe Content Zone.
- Background photos, textures, shapes and deliberate seamless continuations may use the Decorative Bleed Zone.
- Verify the cover in the actual publishing/profile preview when available.

## Seamless

Seamless is a first-class optional direction, not a mandatory effect. It supports Photo Seamless, Graphic Seamless, Typography Seamless and Progressive Seamless. For every seamless run, specify panel order and exact boundaries; inspect the full swipe sequence and each slide independently. If exact continuity cannot be verified with available tools, disclose the limitation and do not claim pixel-accurate alignment.

## Approval rules

Залишаються обов'язковими окремі погодження тексту, дизайн-плану та прямий дозвіл на створення. Вибір візуальної концепції не замінює затвердження дизайн-плану.
