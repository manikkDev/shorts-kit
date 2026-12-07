# {{SHORT_TITLE}}: script {{VERSION}}

<!-- Stage 3 (references/script-hooks.md). Gate: owner says "Script OK, hook N". No voice credit before that.
     Word count, length, payoff window and re-hook clock: references/house-numbers.md (Format).
     Every number must match facts.md. On-screen = key words or the number only, never the full line. -->

{{WORDS}} words, about {{SECONDS}} s. Big question: "{{BIG_QUESTION}}" (opens {{T_OPEN}} s, answered {{T_PAYOFF}} s = {{PCT}} %).
Facts: `facts.md` · Voice text: `voice/script.voice.txt` · Pre-check: {{VOICE_QA_PRE_RESULT}}

## Hook options
<!-- 10 drafted in >= 5 types (keep the extras at the bottom); send the top 3, one marked.
     Each within the owner's hook cap (owner-taste gate 4). Types: script-hooks.md §4. -->
1. **(recommended)** "{{HOOK_1}}"
   - Type: {{TYPE}} · First frame: {{FIRST_FRAME}} · Overlay: "{{KEY_WORDS}}" · Why: {{REASON}}
2. "{{HOOK_2}}"
   - Type: {{TYPE}} · First frame: {{FIRST_FRAME}} · Overlay: "{{KEY_WORDS}}" · Why: {{REASON}}
3. "{{HOOK_3}}"
   - Type: {{TYPE}} · First frame: {{FIRST_FRAME}} · Overlay: "{{KEY_WORDS}}" · Why: {{REASON}}

## Script (with hook {{N}})
<!-- One sentence per row. Time = estimate at the house speaking rate; real times come from words.ts.
     Loop marks in the VO column: `[A open]` `[B open]` `[B close]` `[A close]`.
     Picture = the idea the frame shows; every row changes something. SFX idea = an idea, not a file;
     nothing on the payoff or an emotional last line unless planned and approved. -->
| Time | VO | On-screen | Picture | SFX idea |
|---|---|---|---|---|
| {{0.0-2.8}} | {{HOOK_LINE}} `[A open]` | {{KEY_WORDS}} | {{PICTURE}} | {{SFX_IDEA}} |
| {{T}} | {{GROUND_LINE}} | – | {{PICTURE}} | – |
| {{T}} | {{MECHANISM_LINE}} `[B open]` | {{NUMBER_OR_–}} | {{PICTURE}} | {{SFX_IDEA}} |
| {{T}} | {{TURN_LINE}} `[B close]` | – | {{PICTURE}} | {{SFX_IDEA}} |
| {{T}} | {{PAYOFF_LINE}} `[A close]` | {{KEY_WORDS}} | {{PICTURE}} | <!-- silence or music only unless approved --> |
| {{T}} | {{SO_WHAT_LINE}} | – | {{PICTURE}} | – |
| {{T}} | {{LOOP_LINE}} | – | {{PICTURE_THAT_FLOWS_INTO_FRAME_0}} | – |

## Story loop
- **Stakes:** {{STAKES}}
- **Head fake:** A = "{{BELIEF}}" (facts.md myth) → B = "{{TRUTH}}"
- **Re-hooks:** "{{TURN_1}}" ({{T}} s), "{{TURN_2}}" ({{T}} s), ... <!-- strongest near 20-25 s; none repeats the last short's -->
- **Name the idea:** {{PERSON_OR_DISCOVERY}}, {{YEAR}}: "{{ONE_SENTENCE_ROLE}}" <!-- or "none named" -->
- **Payoff (<= 15 words, names the object):** "{{PAYOFF_SENTENCE}}"
- **Bookend:** "{{FIRST_LINE_PHRASE}}" → "{{LAST_LINE_PHRASE}}"
- **Send trigger / home test:** {{SEND_TRIGGER}}

## Pre-send checklist
<!-- references/script-hooks.md "Verify before you move on". Tick all before sending to the owner. -->
- [ ] Every number and claim matches facts.md (one figure per quantity)
- [ ] 3 hooks, different types, one marked; each has first frame + overlay
- [ ] Loop A opens and closes on the house timing; all loops closed
- [ ] Head fake true on both sides; name-the-idea sentence present (if a name is used)
- [ ] Words and sentence length inside house-numbers; ban-list grep clean
- [ ] Last line bridges to line 1; no voice CTA; every row has a visual change
- [ ] `voice_qa.py pre` = "OK to generate", 0 errors

## Spare hooks
<!-- The other drafted hooks (type + line). Useful for Trial Reels hook tests and future shorts. -->
- {{TYPE}}: "{{HOOK}}"
