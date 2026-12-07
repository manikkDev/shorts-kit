# Ideas and strategy: find, score and rotate topics

Stage 1 of `workflow.md`. Output: 3 scored candidates in the channel's `topics.md`, one marked "my pick".
Gate: **the owner picks**. Every number that is not a rubric weight lives in `house-numbers.md`.
Worked examples use Swertz Decoded (hidden science of everyday tech); swap in your channel's world from `CHANNEL.md`.

The first lesson that shaped this file: a topic picked for the agent's comfort (a coding trick) was killed as
"not interesting"; topics picked as "a thing you own does something you can't explain" were approved first time
(research/02 B1 S1, A1).

## 1. The topic bar (all four, or it is not a candidate)
- **Everyday thing the viewer owns or touches** (Decoded: card, earbuds, microwave, QR menu). Each channel writes
  its own version of this line in `CHANNEL.md`.
- **One true, surprising fact with a primary source.** The surprise is the short; no surprise, no short.
- **One clear picture** explains it (a coil glowing through a card; dots bending over a face). If it needs three
  abstract diagrams, it is the wrong topic or the wrong angle.
- **A first shot unlike the last 3 shorts** (owner-taste gate 2).

## 2. Where proven demand comes from
Use **at least 3 sources per topic** and write the evidence into the topic card (research/03 §1.1).

| # | Source | What to pull | When |
|---|---|---|---|
| 1 | YouTube Studio → Analytics → **Trends** | Top searches of your audience (28 d), breakout videos, **"Content gaps for Shorts"** (searches with few or poor results) | monthly |
| 2 | **Ask Studio** (replaced the Inspiration tab) | "Which questions about <world> does my audience search that I have not covered?" Leads only: verify in 1 and 3 | monthly |
| 3 | YouTube + Google autocomplete | Type "how does my <object>", "why does <object>", "<object> without battery / internet"; keep phrasings that autocomplete | per topic |
| 4 | Google Trends / YouTube search filter | Compare 3–5 candidate objects; prefer stable or seasonally rising interest | per topic |
| 5 | **Competitor outliers** (§3) | Shorts that beat their own channel's median by a wide margin | weekly |
| 6 | **Comment mining** (§4) | Viewer questions, in their words | after every 48 h read |
| 7 | **Pocket audit** | List every object you touch in one day; ownership makes a short "send-worthy" | monthly |
| 8 | Instagram search suggestions | Instagram search ranks on caption keywords; its suggestions show how people phrase things | per topic |

Rule: the same object as a competitor is fine. The angle, the picture and the twist must be ours (§9).

## 3. Outlier method (proven topic, new angle)
1. List 5–10 channels that make the same kind of short (same world, faceless or not).
2. For each, take its last 20 uploads and find the median views.
3. Mark Shorts with views **≥ 3× that channel's median**, posted in the last 90 days (research/03 §1.1). YouTube's
   test "Research" tab shows the same idea as an "outlier multiplier".
4. For each outlier write: object, the promise in its hook, its picture, what it did NOT explain.
5. The gap in step 4 is our angle: a myth it repeated, a mechanism it skipped, a history twist, a home test.
6. Never copy the script, the structure or the visuals. Log the outlier URL and multiplier as demand evidence only.

## 4. Comment mining (questions are topics)
1. Read comments on our last shorts and on competitor outliers.
2. Copy every comment that is a **question or a doubt**: "wait, so how does…", "is that why…", "do the other
   cards…", "that's wrong, it's…".
3. Group them by object. One real question = one topic, or one re-hook line inside a short.
4. A doubt ("that's wrong") is a myth candidate: check it in a primary source before using it.
5. Same question 3+ times on one short = an unclosed loop. Answer it in a pinned comment and log a follow-up topic
   (research/03 §5.2).
6. Borrow from the desire-hooks pack only the habit "find the wants in the audience's own words": for an explainer
   channel the want is to understand one thing, not an outcome to buy (research/01 §6).

## 5. Trends content gaps and search phrasing
- "Content gaps for Shorts" = searches where viewers find few or weak Shorts. A gap plus a pocket object is the
  strongest single demand signal we can read for free (research/03 §0.6, §1.1).
- Keep the exact search phrase. It becomes the title's search noun and the first caption line
  (`posting-analytics.md`).
- Ask Studio and autocomplete give leads, not proof. A lead with no second source scores 0–1 on demand.
- A short with a high **search share** after 28 d has an evergreen tail: its next question from the comments is a
  ready topic (research/03 §5.2).

## 6. Scoring rubric
Score each criterion 0–3, multiply by the weight, add up. Write the scores into `topics.md` (research/03 §1.2).

| Criterion | 0 | 3 | Weight |
|---|---|---|---|
| **Everyday ownership** | Few viewers own or use it | Almost everyone touched it today | ×2 |
| **Curiosity gap** | "How X works", no surprise | A built-in contradiction ("no battery, yet it talks") | ×2 |
| **Myth to correct** | None | A common, checkable wrong belief we can refute | ×1.5 |
| **One-picture idea** | Needs 3+ abstract diagrams | One moving picture explains it | ×2 |
| **One-sentence payoff** | Payoff needs a paragraph | Payoff fits in one plain sentence (script-hooks.md §3) | ×1.5 |
| **Proven demand** | No signal | Content gap + competitor outlier + comment questions | ×1.5 |
| **Novelty vs our channel** | Same object family or hook type as one of the last 3 | New object family, hook type and opening picture | ×1.5 |
| **Fact safety** | Disputed numbers, blog sources only | Primary source (standard, patent, maker docs, peer review) | ×1 (0 = reject) |
| **Send test** | Nobody would forward it | "You have to see this"; a home test is possible | ×1.5 |
| **Build cost** | New 3D or new assets for everything | Reuses the asset library; one new hero | ×0.5 |

- Max **45**. **Make ≥ 32 · park 25–31 (find a better angle) · drop < 25.** Fact safety 0 rejects any total.
- Why myth scores: explainers that state and then refute a common misconception produced larger learning gains
  than plain explanation, while viewers rated the plain version "clearer" (research/03 §1.2, small lab study).
- Why the gap scores: curiosity raised memory for the answer 1–2 weeks later (research/03 §1.2).
- Re-weight from the experiment log, never from a hunch: one series or criterion that wins 3 times in a row earns
  a weight change, logged in `INBOX.md`.

## 7. Sending the 3 candidates (stage 1 message)
One message, answerable with one letter (owner-taste "How to talk").
```
Next short: 3 topics. My pick: A.
A. <Object>: <angle>  (score 36/45, series "<name>", hook type <type>)
   Hook: "<spoken hook>"   Picture: <the one picture>   Surprise: <fact> (<source>)
   Why it can travel: <demand evidence in one line>
B. ...
C. ...
Reply "A", "B" or "C".
```
- Each candidate: different series frame and hook type from the others and from the last post.
- Numbers in a candidate are pre-checked (one source opened); the full `facts.md` comes after the pick.
- When the approved queue is low, say so first and send the candidates before anything else (`workflow.md`).

## 8. Series and format thinking
YouTube allows "a series following a set of characters across episodes" and a shared intro/outro if the bulk of
each video differs. A **named series** helps returning viewers; a **template** is what gets punished
(research/03 §1.3).

Run 3–4 recurring **series frames**, each with its own hook family, so two posts a day never look alike.
Decoded's set, as the worked example:

| Series frame | Hook family | Example objects |
|---|---|---|
| "No battery. Still works." | paradox | contactless card, car key fob, passive tag |
| "You've been told wrong" | myth flip | microwave "from the inside", overnight phone charging |
| "Invented by accident" | origin twist (true history) | microwave, super glue, sticky notes |
| "Hidden in plain sight" | home test | coil in a card, polariser in sunglasses, QR corner squares |
| "Without ___, it breaks" | stakes | GPS and relativity, phone and its crystal clock |

New channel: write 3–5 frames in `CHANNEL.md` before the first topic. Each frame needs a hook family, a
different opening-picture type and at least 5 objects, or it is a one-off, not a series.

Rules:
- The series name lives in the caption, the description and the cover, **never** as a shared animated intro.
- One series that wins twice may grow to about 40 % of posts, never 100 % (research/03 §5.2).
- A series is a promise about the kind of surprise, not about the look. Look, palette accent and structure still
  change every short (`art-direction.md`).

## 9. Variety rules vs YouTube's inauthentic and repetitious content policy
What YouTube says (research/03 §1.5; research/03 §0.4–0.5):
- Not monetisable: content "made with a template", "AI-generated content made with generic or unoriginal templates
  giving the impression of mass production", image slideshows or scrolling text with little narrative or
  educational value, channels whose videos "feel interchangeable".
- July 2026: tutorials that copy material already common on the platform may count as generic; enforcement is
  **per channel**. Reviewers look at the main theme, most-viewed and newest videos, metadata and About section.
- AI use itself is allowed when the final video shows creative vision and value. Re-uploads lose reach.

Our rotation matrix (mechanical check before stage 1 is sent):

| Field | Rule vs the previous post | Rule vs the last 3 |
|---|---|---|
| Series frame | different | at most 1 repeat |
| Hook type | different | at most 1 repeat |
| Opening picture type | different | all different (owner-taste gate 2) |
| Palette accent | different | `art-direction.md` |
| Structure (where the head fake and the twist sit) | different | at most 1 repeat |

- Log these 5 fields per post in the channel's experiment log (`posting-analytics.md`) so the check is a lookup.
- Turn lines ("Here's the catch", "So engineers…") never repeat in consecutive shorts (`script-hooks.md` §2).
- Copy the last short's **architecture** (files, pipeline), never its **look** (research/02 B5 M9).
- Each short adds something not in the top 5 search results for its object: a refutation, a history twist, a home
  test or an original picture. "How X works" alone is the generic tutorial the policy names.

## 10. Monetisation self-audit (every 10 uploads)
Run after upload 10, 20, 30… Write the result as one dated line in the channel's `CHANNEL.md` (research/03 §1.5).
- [ ] Put the last 10 first frames and covers side by side: can a stranger tell them apart in 3 s?
- [ ] Each of the 10 has its own angle that is not in the top 5 search results for its object.
- [ ] Every script was written for its topic from its own `facts.md`; no fill-in script reused word for word.
- [ ] Hook type, sentence rhythm, voice tags and music bed differ across the last 5.
- [ ] Rotation matrix (§9) clean for all 10; no series above about 40 %.
- [ ] About section and channel description state the human role: research, fact checking, original motion design.
- [ ] Zero re-uploads of others' clips; every asset licensed and logged (`assets.md`).
- [ ] AI disclosure set as `posting-analytics.md` says for every post.
- [ ] **Any box fails: drop to one posting slot a day until it passes**, and tell the owner which box failed.

## 11. Topic card template (one per idea, in `topics.md`)
```
### <object>: <angle in 6 words>
Series: … | Hook type: … | Score: __/45 (own _, gap _, myth _, pic _, payoff _, demand _, novelty _, facts _, send _, cost _)
Demand evidence: content gap "<query>" · outlier <url> (×N) · comments "<quote>"
Big question (1 line): …            Payoff (one plain sentence): …
Myth to refute (true + sourced): …   Home test / send hook (checked on a real object?): …
The one picture: …                  Opening picture type (vs last 3): …
Primary sources: …                  Do-not-say: …
```
The template file is `template/channel/topics.md`.

## 12. Feeding the next topic from the numbers
Full analytics loop: `posting-analytics.md`. The topic-side decisions only:

| Signal (vs our median of the last 10) | Topic decision |
|---|---|
| High search share at 28 d | Make the follow-up from the comments' next question |
| High retention, low sends | Prefer higher "ownership" and "send test" scores next |
| The same question in comments 3+ times | Log it as a topic; pin an answer |
| One series beats the others twice | Raise its share toward about 40 %, never more |
| A topic family underperforms 3 times | Park the family; re-score with a new angle before reuse |
A result counts only after 3 posts point the same way (research/03 §5.3).

## Traps
- **Topic for the agent's comfort** (code, AI tools, what is easy to draw). The viewer must own the thing.
- **"How X works" with no surprise.** Scores 0 on the gap; it is also the generic tutorial the policy names.
- **Copying an outlier's angle** along with its object. Same object, new angle, new picture.
- **Two phone topics in a row** (or two of any object family): the novelty score exists for this.
- **A myth nobody believes.** Prove the belief is common (search phrasing, comments) or it is a straw man.
- **A home test you never tried.** Check it on a real object before it goes in a hook (research/01 §6).
- **Fear or safety claims** ("thieves read your card from across the room") without tier-1 support: drop them.
- **Scoring by feel.** Write the ten numbers; a total with no breakdown is not a score.
- **A shared intro or sting for the series.** Series names live in text, not in a repeated opening.
- **Re-posting a weak short.** Never delete and re-upload; make the follow-up instead (research/03 §4.5).

## Verify before you move on
- [ ] 3 candidates, each with ≥ 3 demand sources written down, one marked "my pick" with a reason.
- [ ] Every candidate passes the topic bar (§1) and scores ≥ 32/45 with fact safety ≥ 1.
- [ ] Candidates differ from each other and from the last post in series frame and hook type.
- [ ] Rotation matrix (§9) checked against the experiment log, not from memory.
- [ ] Every number in a candidate has one opened source; no fear claims; home tests marked "checked" or "to check".
- [ ] Message answerable with one letter; queue status mentioned if low.
- [ ] Upload count checked: if it is a multiple of 10, the self-audit (§10) is done and logged.
- [ ] Owner's pick logged in the short's `NOTES.md` gate log with the date and exact words.
