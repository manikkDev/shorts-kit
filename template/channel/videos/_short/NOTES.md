# {{SHORT_TITLE}} ({{YYYY-MM-DD}}-{{SLUG}}): notes

<!-- The handoff file. A new session must be able to continue from this file alone.
     Update after EVERY gate: the gate row, "Next step", and any lesson.
     A step whose gate is not logged here is not done (references/workflow.md).
     An OK is for one step and one version: "Approve v2" does not approve v3. -->

Channel: {{CHANNEL_NAME}} · Topic: {{OBJECT}}: {{ANGLE}} · Series: {{SERIES}} · Hook type: {{HOOK_TYPE}}
Status: {{CURRENT_STAGE}} · Last updated: {{YYYY-MM-DD HH:MM}}

## Gate log
<!-- Owner gates from workflow.md. Paste the owner's EXACT words. Leave a row empty until the OK arrives. -->
| # | Gate (workflow stage) | What was shown (file / version) | Owner's exact words | Date |
|---|---|---|---|---|
| 1 | Topic picked (1) | topics.md candidates {{A/B/C}} | "{{REPLY}}" | {{DATE}} |
| 2 | Script OK, hook N (3) | script.md {{VERSION}} | "{{REPLY}}" | {{DATE}} |
| 3 | Music picked (4) | music-options.md | "{{REPLY}}" | {{DATE}} |
| 4 | Voice OK (5) | voice/{{TAKE_FILE}} | "{{REPLY}}" | {{DATE}} |
| 5 | Downloads OK (7) | assets list (name, source, size) | "{{REPLY}}" | {{DATE}} |
| 6 | Plan OK (8) | PLAN.md {{VERSION}} | "{{REPLY}}" | {{DATE}} |
| 7 | OK, build it (9) | review/style-frames.jpg | "{{REPLY}}" | {{DATE}} |
| 8 | Approve (13) | export/{{SLUG}}-v{{N}}.mp4 | "{{REPLY}}" | {{DATE}} |

## Self checks
<!-- Free gates the agent passes alone. Write the evidence, not "done". -->
- Facts (2): every number sourced in facts.md: {{YES/NO}}
- Voice pre-check (3): `voice_qa.py pre` result: {{RESULT}}
- Voice post-check (5): RETAKE {{N}} · POST-FIX {{N}} · LISTEN times sent: {{TIMES}} · credits used: {{CREDITS}}
- Word times (6): words.ts from the real take (not estimate): {{YES/NO}}
- Render (12): frame scan clean · mix_qa: {{RESULT}}

## Versions
<!-- Never overwrite a version. Audio-only changes = remux of the premaster. -->
| Version | File | What changed | Owner feedback | Date |
|---|---|---|---|---|
| v1 | export/{{SLUG}}-v1.mp4 | first full render | "{{FEEDBACK}}" | {{DATE}} |

## Post
<!-- Stage 14: only the approved file. -->
Approved file: {{FILE}} · Host URL (200): {{URL}} · YT: {{SLOT}} {{STATUS}} · IG: {{SLOT}} {{STATUS}} · AI label: {{ON/OFF}}

## Next step
<!-- ONE concrete action a new session starts with, plus what it waits on. -->
{{NEXT_STEP}} <!-- e.g. "Send script.md v1 + music options; waiting for 'Script OK, hook N'." -->

## Lessons
<!-- A lesson that helps ANY short: copy it to $SHORTS_KIT/claude/skills/shorts-kit/INBOX.md the same day
     (one dated line with the evidence). A fact true only for this channel: CHANNEL.md. -->
- {{YYYY-MM-DD}}: {{LESSON}} (evidence: {{EVIDENCE}}) → {{INBOX / CHANNEL.md}}
