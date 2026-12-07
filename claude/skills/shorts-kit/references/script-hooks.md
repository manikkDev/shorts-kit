# Script and hooks: facts, story loop, hooks, voice text

Stages 2–3 of `workflow.md`. Outputs: `facts.md`, `script.md` (3 hooks, one marked, beat table, loop map) and
`voice/script.voice.txt`. Gates: **self** for facts (no unsourced number), **owner: "Script OK, hook N"** for the
script. No voice credit before that OK (owner-taste gate 1).
Every length, timing and pacing number lives in `house-numbers.md` (Format, Voice); this file links to it.
Worked examples use Swertz Decoded; the method is channel-neutral.

What the owner approved: v3-style natural flow, one idea per sentence, talks to "you", light on numbers, one plain
line on what the famous person found. What was rejected: scripts that explain too much (rulers, side numbers),
hooks that read as something else, a famous name whose role is never said (research/02 A1, B1, B2).

## 1. Facts gate (before a single script line)
Fill `facts.md` from the template. Three passes (research/01 §3.1):
1. **Extract.** Every claim the short could make goes in a row: names, dates, numbers, quotes, rankings, "first
   ever", and the claims hidden in the hook and the on-screen text. Note the type and whether it can change over time.
2. **Verify.** For each: the best primary source you opened yourself, its date, the link, a verdict
   (**CONFIRMED / REWORD / WRONG / CAN'T VERIFY**) and a safer wording. Hook claims need **two** sources.
3. **Skeptic.** Read every line as the most annoying "well, actually" commenter. Make each line defensible but
   still punchy. Write the rewrites into the "Allowed wording" column.

Source tiers (research/03 §2.7): **1** standard, patent, maker docs, peer review · **2** encyclopedia, university,
national lab · **3** press. Script numbers need tier 1–2. A tier-3-only claim is cut or softened.

Red flags (each one needs a second source or a softer wording):

| Red flag | Example | Safe move |
|---|---|---|
| Superlatives | "biggest", "first ever", "only", "every" | "one of the first", "most standard QR codes" |
| Live numbers | prices, user counts, valuations | leave out, or "about" with the date in facts.md |
| People's current roles | "the CEO of…" | check the date; avoid if not needed |
| Famous quotes | anything in quote marks | primary transcript or cut |
| Round percentages | "90 % of people…" | find the study or cut |
| Legends | the melted candy bar | "the story goes…" |
| Disputed years | patent filed vs granted | the safe form ("in the 1930s") |
| Conditional effects | "your GPS would drift…" | say the condition ("left uncorrected") |
| Fear or safety claims | skimming from across the room | tier 1 or cut |
| Home tests | "shine a light through it" | try it on a real object; say "you might see" |

- **One figure per quantity.** The number in the voice, the caption, the on-screen text and the title is the same
  number, written once in `facts.md` (owner-taste gate 3; research/02 B1 S4).
- **Myths section:** the belief, proof it is common (search phrasing, comments), the true version, the source.
- **Do-not-say list:** true but off-idea facts that tempt a second idea. Cut them here, not in the script.

## 2. The story loop
The spine of every short (research/01 §2; storytelling-hooks; research/03 §2.4).

| Part | Job | Rule |
|---|---|---|
| **Stakes** | Line 1 makes the thing personal | "Your <object>" + a contradiction or consequence the viewer can SEE |
| **Big question** | Opens Loop A | Opened and answered on the house timing (`house-numbers.md` Format); only one per short |
| **Head fake** | Expectation A, then the turn to B | A is the common belief, B is the true mechanism; both sourced; never a straw man |
| **Re-hooks** | Keep attention between hook and payoff | A spoken turn word + a visual change on the same word, on the house re-hook clock |
| **Payoff** | Closes Loop A | One plain sentence that names the object again; the strongest picture of the short |
| **Loop ending** | Replay | Last line bridges into line 1; last frame flows into frame 0 (`house-numbers.md` Loop) |

- **Loops:** one big question, at most two small loops, each closed within about 5–15 s. Mark them in the VO column:
  `[A open]`, `[B open]`, `[B close]`, `[A close]` (research/03 §2.4).
- **Join beats with "but" and "so"**, never "and then" (research/03 §2.2).
- **Turn words:** vary them inside a short and never reuse the same turn line in consecutive shorts (template
  signal). Pool: "But…", "So…", "Here's the catch.", "Then in 1831…", "That's why…", "Not through…".
- Put the **strongest re-hook at about 20–25 s**: the second drop on most curves follows the hook (rule until
  our own graphs say otherwise; research/03 §2.4).
- **Write the hook and the last line first**, then fill the middle (research/03 §2.1 via the retention rulebook).

## 3. Beat skeleton with word budgets
Example at about 56 s. The total must land in the house word range and the payoff in the house window
(`house-numbers.md` Format); scale the beats if the story is shorter. Adapted from research/03 §2.3 with the
payoff moved later so it sits inside the house window.

| Time (≈56 s) | Beat | Words | Job |
|---|---|---|---|
| 0–3 s | Hook | 7–10 | Object + contradiction or stakes; opens Loop A |
| 3–8 s | Ground + belief A | 10–14 | The plain *what* in one sentence, or the common belief set up for the head fake |
| 8–21 s | Mechanism 1 | 26–30 | One picture, one analogy; ends on "but…" (Loop B) |
| 21–38 s | Turn / twist | 30–36 | The true surprise (myth refuted, history, number); the strongest re-hook |
| 38–47 s | **Payoff of Loop A** | 18–24 | The "aha"; the payoff sentence itself is ≤ 15 words |
| 47–54 s | So what | 12–16 | What it means in the viewer's hand; home test or send trigger |
| 54–56 s | Loop line | 4–8 | Bridges into line 1 |

- **Ground early:** giving the plain *what* by about 8 s lowers confusion for low-knowledge viewers while the
  *how/why* stays open as the big question (research/03 §2.3).
- **End within 1–3 s of the "so what".** No padding to the max length; story length decides (research/03 §2.5).
- **CTA:** the best one is a send trigger inside the story ("Show this to whoever still…"). No keyword CTA, no
  follow line in the voice beyond a tag the length of a breath, no end card (research/01 §3.2; research/03 §2.5).

## 4. Hook types ranked for explainers
Our ranking, a hypothesis until the experiment log re-ranks it after 20 posts (research/03 §2.1; `BACKLOG.md`).

| Rank | Type | Fill-in pattern | Decoded example | Risk |
|---|---|---|---|---|
| 1 | **Paradox object** | "Your <object> has no <expected part>. So how does it <act>?" | "Your bank card has no battery. So how does it talk?" | Must resolve fully |
| 2 | **Myth flip** | "Your <object> does NOT <common belief>." | "Your microwave does NOT cook food from the inside." | Belief must be truly common |
| 3 | **Scale shock** | "Every time you <action>, your <object> <does N things>." | "Every unlock fires over 30,000 invisible dots at your face." | Number primary-sourced, worded exactly |
| 4 | **Stakes / without X** | "Without <discovery>, your <object> would <visible failure>." | "Without Einstein, Maps would put you in the wrong place." | Say the condition honestly |
| 5 | **Home test** | "<Do a simple thing> with your <object>. <What you'll see>." | "Shine a light through your bank card." | Try it on a real object first |
| 6 | **Show the end first** | Flash the final picture briefly → "Here's what just happened." | Card glowing on the reader → rewind | Spoils the payoff if the picture explains too much |
| 7 | **Origin accident** | "This <object> exists because <odd true event>." | "This was invented because a candy bar melted." | Legend: "the story goes"; better as a mid re-hook |
| 8 | **Plain question** | "How does <object> <act>?" | "How does tap-to-pay work?" | Weak in the feed; use as the title only |

Hook process (research/01 §3.1):
1. Write **10 hooks in ≥ 5 types**, each within the owner's hook cap (owner-taste gate 4: ≤ 10 plain words,
   something visible, stakes for "you", understood in 2 s).
2. Rank the top 3 with a one-line reason each; send all 3 in `script.md`, one marked "recommended".
3. Pick the **clearest**, not the cleverest. Read it as a 12-year-old on mute: does the first noun name the
   object, and does the contradiction arrive by about word 8? (research/03 §2.2)
4. Test what it could be misread as. "Your phone would be 11 km off" read as the phone moving (research/02 B2 H2).

Banned openers: "Did you know", "Imagine", "In this video", greetings, "Here's the secret", and any first-person
claim the narrator cannot honestly make ("I tested…") (research/03 §2.1).

## 5. First frame + first line + on-screen text
A hook is three layers landing at 0:00, and most feeds start muted (storytelling-hooks "three hook layers").

| Layer | Rule |
|---|---|
| **First frame** | Bright, already moving, the object from the title, makes sense on mute; the consequence is visible, not just the subject (research/02 B2 H3) |
| **First line** | Starts on the house voice-start time; the hook from §4 |
| **On-screen text** | Only the **key words or the number** of the spoken line, never the full line, never a different sentence |

- Resolution of a source conflict: one rulebook says the overlay repeats the voice, the other says it complements
  it. **Ours:** the overlay is the 2–5 key words or the number of the line being said (research/03 §2.2). One idea
  in two channels beats two ideas for non-native and muted viewers.
- Example: voice "Your bank card has no battery. So how does it talk?" → overlay "NO BATTERY?" → frame 0 = the
  card already sliding toward a reader, coil faintly glowing.
- The overlay appears **on** its spoken word, never before (owner-taste gate 14). Caption geometry, the hook
  caption system and the hand-off to the default captions: `captions.md` and `house-numbers.md` Captions.
- Later beats: flash the key word or number of the twist and the payoff the same way. Labels add new information;
  a label never repeats the caption.

## 6. Desire-hook ideas that transfer
A desire-hooks pack (outcome-first templates for selling a transformation) was judged for explainers
(research/01 §6; research/03 §2.8). The viewer of an explainer wants the *click* of understanding, not a result.

Take the mechanisms:
- **Outcome first:** open on the impossible end state of the object ("Your card powers itself from the machine")
  = the paradox and scale-shock hooks.
- **Hide the how:** the hook promises the mechanism; the video delivers it. A hook that explains is dead.
- **≤ 15 words** is the pack's cap. For us it becomes the **payoff sentence cap**; the spoken hook keeps the
  owner's tighter cap (§4).
- **The line after the hook** matters as much as the hook: ours is the "ground" line (§3).

Take two templates only as **true history stories**:

| Template | Use as | Example |
|---|---|---|
| Case ("How Z got Y") | A real historical or scientific case, sourced | "In 1945, a melted candy bar started your microwave." |
| Turnaround ("From X to Y") | Before/after of a problem or a belief: the head fake in hook form | "You think it blocks the noise. It plays MORE noise." |
| Path ("A → B in N steps") | Inside mechanism beats only (the path of a signal), not as a hook | "From the factory floor to your menu" |

Drop: **Proof** and **Restart**. Never a first-person result claim ("I got…", "I tested…", "If I started
over…"): a faceless AI narrator did not do it, and inventing a result is clickbait the platforms can punish.

## 7. Plain-language rules
For non-native and muted viewers (research/03 §2.6; owner-taste "natural, short scripts").
- One idea per sentence; sentence length in `house-numbers.md` (Format). Active voice, everyday words, no idioms.
- Talk to "you". Spoken style: "After one day? Eleven kilometres." beats a written sentence (research/02 B3 V2).
- Define a term the moment it appears, **and show it**. A technical word with no picture gets cut.
- **One analogy per short**, and the analogy is also the picture. Two analogies confuse.
- Numbers: one headline number, at most two supporting ones, each with a unit and a comparison.
- Cut side numbers and second mechanisms. "Explains too much" was a rejection reason (research/02 B1 S3).
- Read it aloud. A line you stumble on, the voice will rush.

## 8. Ban list (AI tells and filler)
Grep `script.md` and `script.voice.txt` for these before sending; `voice_qa.py pre` does not check them.

| Group | Banned |
|---|---|
| Openers | did you know · imagine · in this video · hey guys · ever wondered · let's dive in · let's take a look |
| Hype words | fascinating · mind-blowing · insane · crazy · game-changer · revolutionary · incredible |
| AI tells | delve · in a world where · it's not just X, it's Y · the secret behind · unlock the power · here's the secret |
| Filler | essentially · basically · literally · actually (as filler) · sounds like nothing · in fact · simply put |
| Fake loops | you won't believe · stay tuned · wait for it · the answer will surprise you · but wait, there's more |
| CTAs in voice | like and subscribe · comment below · follow for more (a follow nudge goes in the caption) |
Sources: research/03 §2.6, research/02 B1 S4, research/03 rulebook §6. Add a phrase here when the owner flags one.

## 9. Name the idea
If a person or a discovery is in the hook, the title or the script, **one plain sentence says what they found and
how it is used here**, with its year, shown as a picture (owner-taste gate 5; research/02 B1 S2).
- Pass: "In 1831, Michael Faraday found the trick. A changing magnet pushes electricity through a wire."
- Fail: "Thank Einstein." (his role never said; the owner called it hollow.)
- A name with no role sentence is cut from the script and the title.

## 10. Script table format (`script.md`)

| Time | VO (with loop marks) | On-screen | Picture | SFX idea |
|---|---|---|---|---|
| 0.0–2.8 | Your bank card has no battery. `[A open]` | NO BATTERY? | Card in a hand already sliding to a reader; coil faint | soft air tick on "battery" |
| 2.8–4.6 | So how does it talk to the machine? | – | Reader face, field lines start to rise | – |

- **Time:** estimated from the house speaking rate; real times come from `words.ts` after the voice (`voice.md`).
- **VO:** the exact spoken words, one sentence per row; loop marks in backticks.
- **On-screen:** key words or the number only, from `facts.md`; "–" when captions carry it alone.
- **Picture:** what idea the frame shows, in one line. Every row has a visual change (owner-taste gate 10).
- **SFX idea:** an idea, not a file. Nothing on the payoff line or an emotional last line unless planned and
  approved (`sound.md`). Details go to PLAN.md later.

## 11. Writing the voice text (`voice/script.voice.txt`)
- One spoken line per text line, same words as the VO column.
- Numbers, units and symbols as words ("over thirteen million times a second"); captions keep digits through the
  display map (`voice.md`).
- Audio tags, CAPS, ellipses and pause rules: `voice.md`, limits in `house-numbers.md` (Voice).
- Run `voice_qa.py pre script.voice.txt`: it must print "OK to generate" with 0 errors; fix each warning or write
  why it stays (owner-taste gate 7). It checks digits, symbols, tags, sentence length and word count.

## 12. What goes to the owner (stage 3 message)
```
Script for <short>: <N> words, about <S> s. My pick: hook 1.
1. (recommended) "<hook>"  type <type> · first frame <one line> · overlay "<key words>"
2. "<hook>" ...
3. "<hook>" ...
Full script: script.md (beat table). Facts: facts.md (all sourced). Voice pre-check: OK, 0 errors.
Music options: music-options.md (my pick: 1).
Reply "Script OK, hook 1, music 1" or tell me what to change.
```
Batch the music options with the script when the order allows it (`workflow.md`).

## Traps
- **Voicing before "Script OK".** It burned thousands of credits once (research/02 B3 V3). Never.
- **Script from facts, not from the promise.** Every line must serve the big question.
- **Over-correcting after a critic** by adding mechanisms and numbers. Simple won twice.
- **Overlay that captions the whole line**, or text that lands before the voice says it.
- **A hook that is accurate but abstract.** Describe what the viewer would SEE.
- **Payoff before the house window**, or a second big question that never closes.
- **The same turn line or hook type as the last short.** Check the rotation in `ideas-strategy.md` §9.
- **A head fake built on a belief nobody holds.** Prove it is common in `facts.md`.
- **First-person claims** from a faceless narrator; desire templates used as-is.
- **Ending on a CTA or end card** instead of the loop line.
- **Trusting `voice_qa.py pre` for style.** It does not check the ban list, the hook or the facts.

## Verify before you move on (pre-send checklist)
- [ ] `facts.md`: every claim in voice, hook, on-screen text and title has a tier 1–2 source and a verdict;
      hook claims have two; myths and do-not-say filled; home tests tried or worded "you might".
- [ ] One figure per quantity: script, overlay and title numbers match `facts.md` exactly.
- [ ] 3 hooks of different types, each within the owner's hook cap, one marked; each has first frame + overlay.
- [ ] Big question opened and answered on the house timing; loop marks show every loop closed.
- [ ] Head fake A and B both true and sourced; at least one "but" turn; strongest re-hook near 20–25 s.
- [ ] Payoff sentence ≤ 15 words and names the object; one analogy; terms shown when said.
- [ ] Named person or discovery has its one-sentence role.
- [ ] Word count and sentence length inside `house-numbers.md`; ban-list grep clean.
- [ ] Last line bridges into line 1; send trigger or home test in the last beats; no voice CTA.
- [ ] Beat table complete (Time | VO | On-screen | Picture | SFX idea); every row has a visual change.
- [ ] `script.voice.txt` written; `voice_qa.py pre` = "OK to generate", 0 errors.
- [ ] Owner message answerable with one reply; the OK is logged in `NOTES.md` with the date and exact words.
