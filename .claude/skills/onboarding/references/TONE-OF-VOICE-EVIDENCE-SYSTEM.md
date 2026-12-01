# Tone of Voice Evidence System

Private ledger: .user-profile/voice-evidence.md
Approved output: .user-profile/voice.md

## Evidence classes
- Interview response: evidence only about conversational style in this interview.
- Written sample: actual post, caption, email, article or script; evidence for that written channel.
- Spoken transcript: evidence about spoken style only.
- Approved AI edit: evidence of an approved preference, not necessarily original unassisted voice.
- Direct preference: how the person wants to sound; store as STATED_PREFERENCE.
- Rejected example: wording the author explicitly says does not sound like them.

Unapproved AI drafts and generic templates are not evidence.

## Ledger fields
Each record needs: stable ID; source type; source reference/date; channel; short exact excerpt; neutral observation; candidate pattern; occurrence count; counterexamples; confidence; status; and public-use permission.

Statuses: OBSERVATION, PROPOSED_PATTERN, USER_CONFIRMED_RULE, REJECTED, STATED_PREFERENCE.

## Rule promotion
One occurrence remains an observation. As a default, propose a recurring pattern only after three examples across at least two independent samples or contexts. Check counterexamples and channel variation, then ask the author to confirm. This is a practical safeguard, not a statistical guarantee. Direct preferences can be recorded immediately but must not be presented as observed behaviour.

## Separate channels
Never average spoken Reels, conversational replies, Instagram captions, Stories, Threads, professional emails and educational writing into one voice without evidence. Record variations where a person naturally sounds different by channel.

## Calibration
Create three short samples in different relevant contexts. Ask what sounds like the person, what needs adjustment and what does not sound like them. Update the ledger and ask for approval before finalising the profile.

## Privacy
The filled ledger is personal data and must remain in .user-profile/. Never commit personal examples or include them in shared templates.
