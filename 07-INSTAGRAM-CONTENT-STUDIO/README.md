# Instagram Content Studio

**Claude Code Skill:** `/instagram-content`

Центральний маршрут для Instagram-контенту.

## Стандартний процес
Інтерв'ю → контентний кут / основна теза → погодження напряму → створення → редактура → затвердження.

Формати: експертні й продажні пости, Reels scripts, Stories, каруселі, captions, прогріви, запуски й контент-плани.

Claude читає персональні профілі з `.user-profile/`, ставить лише відсутні запитання по одному, не вигадує кейси чи результати та зберігає вже затверджені формулювання.

Для спеціалізованого виробництва передає погоджений бриф у відповідний Skill: `/ig-reel`, `/ig-caption`, `/ig-story`, `/ig-plan`, `/ig-repurpose`, `/carousel-studio` тощо.


## Marketing Skills layer

The Content Studio is supported by nine selected Marketing Skills from [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills). See [MARKETING-SKILLS-INTEGRATION.md](MARKETING-SKILLS-INTEGRATION.md) for source attribution, local adaptations, routing and the full workflow.

`/instagram-content` remains the single entry point. Claude selectively uses customer research, competitor profiling, offer design, marketing psychology, content strategy, launch strategy, social strategy, copywriting and copy editing based on the request. The user does not need to choose or call these specialist skills manually.

Existing `ig-*` and `carousel-studio` workflows remain responsible for format-specific production. Marketing Skills provide strategy and specialist methods; they do not replace the existing production skills.

The imported skills are adapted to adult English education, online teaching, CAE/CPE preparation, courses, intensives and membership/community offers. SaaS/B2B-only assumptions are not applied by default. No automatic publishing, scheduling, DMs or external account actions are performed.

Instagram competitor profile/post/Reel links use the dedicated local `competitor-research` Skill and Claude in Chrome as the primary browser workflow. See [Claude in Chrome setup](../00-START-HERE/CLAUDE-IN-CHROME-SETUP_UA.md). HasData remains an optional Advanced Workflow; see [HasData Advanced setup](../00-START-HERE/INSTAGRAM-MCP-SETUP_UA.md).
