# 03: Ideas, story, hooks, retention, packaging and the analytics loop

Researched 2026-12-07 for the shorts-kit (faceless 55–60 s vertical explainers, Remotion + ElevenLabs voice,
YouTube Shorts + Instagram Reels, 2 posts a day through Buffer). First channel: Swertz Decoded.

**This file builds on the existing rulebook and does not repeat it.** Read it alongside:
- `D:\Adobe Pr Exports\Ai Edits\channel-system\decoded\research\03-retention-captions.md` (hook recipe, loops, but/so,
  pacing, captions, safe zones, loop endings, cheap-AI tells, 17-point pre-publish checklist). Cited below as **[R03 §x]**.
- `.claude/skills/storytelling-hooks` (six levers, three hook layers, bookend) and `.claude/skills/decoded-shorts` (pipeline, voice gate).

Evidence tags: **[Official]** platform docs or staff · **[Study]** peer-reviewed or large dataset · **[Press]** tech press
reporting · **[Vendor]** tool/blog sites, test before trusting · **[Rule]** our decision · **[Uncertain]** could not verify
at the primary source. Sources are `[S#]`, listed at the end.

---

## 0. What changed or is new since R03 (read this first)

1. **Instagram now enforces AI labels (2 Dec 2026).** Unlabelled *realistic* AI content (images, video **and audio**) is not
   recommended to non-followers; repeat offenders lose recommendations at account level. The label itself does not cut
   reach [S1][S2][S3] [Press]. An ElevenLabs narrator is realistic-sounding audio, so **turn the AI label on for every Reel** (§4.6).
2. **YouTube view counting changed again (24 Aug 2026).** A "view" now counts from the first frame; the old definition is
   "engaged view" (stayed past the initial seconds), which still drives earnings and most analytics [S4] [Official].
3. **YouTube's Shorts engagement metric is now labelled "Stayed to watch"** in Help (% of times viewers stayed past the
   initial seconds, loops excluded) [S5] [Official]. R03 calls it "Viewed vs swiped away"; Studio labels vary by account [Uncertain].
4. **YouTube inauthentic-content policy was clarified 16 Jul 2026**: three categories, enforced per channel; "tutorials that
   copy material already common on the platform" can count as generic [S6] [Press]. This matters for explainers (§1.5).
5. **YouTube "Prioritizing original content on Shorts" (Oct 2026)**: systems to further favour originals and cut reach of
   re-uploads [S7] [Official, page body not readable to us; quoted secondhand].
6. **Idea tools moved.** The Inspiration tab is being deprecated (Aug 2026) in favour of Ask Studio; Trends tab still lists
   top searches, breakout videos and **content gaps for Shorts** [S8][S9] [Official]. A "Research" tab with outlier
   multipliers is a limited test [S10] [Press].
7. **Shorts cannot use YouTube's title/thumbnail A/B testing** [S11] [Official]. Our A/B channel is the experiment log (§5)
   plus Instagram Trial Reels.

---

## 1. Idea selection

### 1.1 Where proven demand comes from (use at least 3 per topic)
| # | Source | What to pull | Tag |
|---|---|---|---|
| 1 | YouTube Studio → Analytics → **Trends** (Research) | "Top searches" of our audience (28 d), "Breakout videos", **"Content gaps for Shorts"** (searches with few or poor results) | [Official] [S9] |
| 2 | **Ask Studio** (replaces Inspiration tab) | "Which everyday-tech questions does my audience search that I haven't covered?" Treat answers as leads, verify in 1 and 3 | [Official] [S8] |
| 3 | YouTube + Google autocomplete | Type "how does my [object]", "why does [object]", "[object] without battery/internet"; keep phrasing that autocompletes | [Rule] |
| 4 | Google Trends (trends.google.com), YouTube Search filter | Compare 3–5 candidate objects; prefer stable or seasonal-rising interest | [Rule] |
| 5 | **Competitor outliers** | On 5–10 similar explainer channels, list Shorts with views ≥ **3× that channel's median** of its last 20 uploads, posted in the last 90 days. The topic is proven; the angle must be ours. The Research-tab test shows the same idea as an "outlier multiplier" (4×–132× in screenshots) | [Press] [S10] + [Rule] |
| 6 | **Comment mining** | On our Shorts and competitor outliers, copy comments that are questions ("wait, so how does…", "is that why…", "do the other cards…"). Each real question = a topic or a re-hook line | [Rule] |
| 7 | **Pocket audit** | Once a month, list every object touched in one day (keys, card, earbuds, charger, microwave, QR menu, lift button, car key fob). Everyday ownership is what makes a Short "send-worthy" | [Rule] |
| 8 | Instagram search bar suggestions | Instagram search ranks on caption keywords; its suggestions show phrasing people use [S12] | [Official] |

Rule: never copy an outlier's script, structure or visuals. Same object is fine; the angle, picture and twist must be new.
YouTube now cuts reach for re-uploads and judges "interchangeable" channels (§1.5) [S7][S13].

### 1.2 Scoring rubric (score 0–3 each; write the scores into `topics.md`)
| Criterion | 0 | 3 | Weight |
|---|---|---|---|
| **Everyday ownership** | Few viewers own/use it | Almost everyone touched it today | ×2 |
| **Curiosity gap** | "How X works" with no surprise | A built-in contradiction ("no battery, yet it talks") | ×2 |
| **Myth to correct** | None | A common, checkable wrong belief we can refute | ×1.5 |
| **One-picture idea** | Needs 3+ abstract diagrams | One clear moving picture explains it (dot grid on a face, coil in a card) | ×2 |
| **1-sentence payoff** | Payoff needs a paragraph | Payoff fits ≤ 15 plain words | ×1.5 |
| **Proven demand** | No search/outlier signal | Content gap + competitor outlier + comment questions | ×1.5 |
| **Novelty vs our channel** | Same object family/hook type as one of the last 3 | New object family, new hook type, new opening picture | ×1 |
| **Fact safety** | Numbers disputed, only blog sources | Primary source (standard, patent, maker docs, peer review) | ×1 (gate: 0 = reject) |
| **Send test** | Nobody would DM it | "You have to see this" to a friend; home test possible | ×1.5 |
| **Build cost** | New 3D assets for everything | Reuses our asset library; 1 new hero model | ×0.5 |

Max 45. **Make ≥ 32; park 25–31 for a better angle; drop < 25.** Fact safety 0 is an automatic reject.
Why "myth to correct" scores: a controlled study found explainer videos that state and then refute a common misconception
produced larger learning gains (effect size ~0.8 vs plain exposition), and students rated the plain version "clearer"
while learning less [S14] [Study]. Why "curiosity gap" scores: curiosity raised memory for answers 1–2 weeks later and made
people pay to learn answers [S15] [Study]. (Small lab samples; treat as direction, not a law.)

### 1.3 Series and format thinking
- YouTube explicitly allows "a series following a set of characters across episodes" and the same intro/outro if the bulk
  differs [S13] [Official]. A **named series** is allowed and helps returning viewers; a **template** is what gets punished.
- Run 3–4 recurring **series frames**, each with its own hook family, so 2 posts/day never look the same:
  | Series frame | Hook family | Example object |
  |---|---|---|
  | "No battery. Still works." | paradox | contactless card, car key, passive RFID tag |
  | "You've been told wrong" | myth flip | microwave "inside out", phone charging overnight |
  | "Invented by accident" | origin twist | microwave, super glue, Post-it |
  | "Hidden in plain sight" | home test | coil in a card, polariser in sunglasses, QR damage |
  | "Without ___, it breaks" | stakes | GPS + relativity, phone + crystal oscillator |
- **Rotation matrix [Rule]:** no two consecutive posts share series frame, hook type, opening picture, palette accent or
  structure. Log these 5 fields per video (§5.3) so the check is mechanical.
- Series names live in the description/caption and on the cover, never as a shared animated intro.

### 1.4 Topic card template (one per idea in `topics.md`)
```
## <object>: <angle in 6 words>
Series: … | Hook type: … | Score: __/45 (ownership _, gap _, myth _, picture _, payoff _, demand _, novelty _, facts _, send _, cost _)
Demand evidence: content gap "<query>" · outlier <url> (×N) · comments "<quote>"
Big question (1 line): …           Payoff (≤ 15 words): …
Myth to refute (true + sourced): …  Home test / send hook: …
Primary sources: … | Do-not-say list: …
```

### 1.5 Staying monetisable as a faceless AI-voice channel
What YouTube says [S13][S6] [Official/Press]:
- Not monetisable: content "that looks like it's made with a template"; "AI-generated content made with generic or unoriginal
  templates giving the impression of mass production"; "image slideshows, templated storylines, or scrolling text with
  minimal or no narrative, commentary, or educational value"; channels where content "feels interchangeable from video to video".
- Reviewers look at the channel's main theme, most-viewed and newest videos, watch time, metadata and About section [S13].
- July 2026 adds: tutorials that copy material already common on the platform may count as generic; enforcement is
  channel-level [S6]. AI use itself is allowed when the final video shows creative vision and value [S13][S6].
- Earlier reporting: in early 2026, large channels were removed under this policy, including some human-made faceless ones
  [R03 S10] [Press].

Channel self-audit, **every 10 uploads [Rule]:**
- [ ] Put the last 10 first frames and covers side by side: can a stranger tell them apart in 3 s?
- [ ] Each video has its own angle not found in the top 5 search results for that object (we add a refutation, a
      history twist, a home test or an original picture — not just "how X works").
- [ ] Script written per topic from our own fact sheet; no fill-in-the-blank script template reused word for word.
- [ ] Narration varies: hook type, sentence rhythm, voice tags and music bed differ across the last 5.
- [ ] About section + channel description state the human role: research, fact-checking, original 3D/motion design.
- [ ] Zero re-uploads of others' clips; every asset licensed and logged.
- [ ] If any check fails: drop to 1 post/day until it passes (R03 §5.3 rule stands).

---

## 2. Script architecture for 50–60 s explainers

### 2.1 Hook types ranked for this format [Rule: our ranking, grounded in S14/S15; re-rank from the log after 20 posts]
| Rank | Type | Why it works for explainers | Decoded example | Risk |
|---|---|---|---|---|
| 1 | **Paradox object** | Contradiction about an object the viewer holds = instant info gap | "Your bank card has no battery. So how does it talk?" | Must resolve fully |
| 2 | **Myth flip (refutation)** | Refutation beats exposition for learning [S14]; feels like a reward to be corrected | "Your microwave does NOT cook food from the inside." | Belief must be truly common; never a straw man |
| 3 | **Scale shock** | A sourced number makes the invisible concrete | "Every unlock fires over 30,000 invisible dots at your face." | Number must be primary-sourced and worded exactly |
| 4 | **Stakes / "without X"** | Consequence for the viewer's own device | "Without Einstein, your GPS would drift kilometres a day." | Conditional wording must be honest ("left uncorrected") |
| 5 | **Home test** | Invites trying + commenting + sending | "Hold your bank card up to a bright light." | Must verify on a real object first |
| 6 | **Show the end first** | Strong final picture flashed 0.3–0.5 s, then rewind | Card glowing on reader → "Here's what just happened." | Spoils the payoff if the picture explains too much |
| 7 | **Origin accident** | Story + surprise; better as the mid-video re-hook | "This was invented because a candy bar melted." | Legends: say "the story goes" |
| 8 | **Plain question** | Matches search phrasing, weak in the feed | "How does tap-to-pay work?" | Lowest stop power; use only as title, not spoken hook |

Banned openers (already in R03 §1.4): "Did you know", "Imagine", "In this video", greetings, first-person claims the
narrator cannot honestly make ("I tested…").

### 2.2 First frame + first line + on-screen text: how they combine
- R03 says on-screen hook text **repeats the key words** of the voice; the storytelling-hooks skill says the overlay
  **complements, never duplicates**. **Resolution for this kit [Rule]:** overlay = the 2–5 *key words or the number* of the
  spoken line (never a different sentence, never a word-for-word caption). Many viewers are non-native and mute; one idea
  in two channels beats two ideas. Example: voice "Your bank card has no battery. So how does it talk?" → overlay
  "NO BATTERY?" → frame 0 = card already sliding toward a reader, coil faintly glowing.
- Frame 0 must make sense on mute (R03 §1.2). The object in frame 0 is the object in the title (consistency test).
- The hook's first noun is the object; the contradiction arrives by word 8.

### 2.3 Beat skeleton with word budget (≈ 2.2 words/s; Declan measured ~135 wpm with pauses)
Total **120–133 words for 54–59 s** (decoded-shorts §1). The public explainer-skill uses words ≈ (seconds − 1.5) × 2.4
(60 s ≈ 140 words) [S16] — fine for a faster voice; we keep our measured rate.
| Time | Beat | Words | Job |
|---|---|---|---|
| 0–3 s | Hook | 7–10 | Object + contradiction/stakes; opens the big question (Loop A) |
| 3–8 s | Ground | 10–12 | The plain *what* in one sentence ("It's powered by the reader itself.") — closes a small loop, keeps the big *how/why* open |
| 8–20 s | Mechanism step 1 | 25–28 | One picture, one analogy. Ends on "but…" (Loop B) |
| 20–32 s | Mechanism step 2 / twist | 25–28 | The true surprise (myth, history, number). Re-hook line + visual change |
| 32–46 s | **Payoff of Loop A** (at 70–85 %) | 25–30 | The "aha" in ≤ 15 words, strongest visual |
| 46–56 s | So what | 15–20 | What it means in the viewer's hand; home test or consequence |
| 56–59 s | Loop line | 4–8 | Bridges into the first line (R03 §2.4) |

Why "ground early": the explainer-skill structure is hook → why it matters → answer in one plain sentence → how in 2–3
steps → takeaway [S16]. Giving the *what* early lowers confusion for low-knowledge viewers; the *how/why* stays as the one
big question so the 70–85 % payoff rule still holds.

### 2.4 Loops and re-hooks (additions to R03 §2)
- **One big question, max two small loops**, each closed within 5–15 s. Count them in `script.md` margins: `[A open]`,
  `[B open]`, `[B close]`, `[A close]`.
- Re-hook every 6–10 s = turn word + visual change on the same word. Vary turn words within a video; never reuse the same
  turn line in consecutive videos (template signal).
- Put the strongest re-hook at **~20–25 s**: on many retention curves the second drop follows the hook (check own graphs
  after 10 posts; [Rule] until measured).
- **Answer in the viewer's hand**: the payoff sentence names the object again ("…so your card borrows power from the
  machine"). Bookends and loop lines get easier.

### 2.5 Endings
- End within 1–3 s of the payoff's "so what". No padding to 60 s: YouTube's Shorts lead said there is no ideal length —
  "to what length do you need to tell your story?" [S17] [Official, via transcript].
- CTA: ≤ 1 s spoken or a small text tag; never a 1.5 s end card (the explainer-skill does this; it breaks the loop) [S16].
- Best "CTA" for reach is a **send trigger** inside the story ("Show this to whoever still microwaves from the inside").
  Sends per reach is a top Reels signal [R03 S16] [Official].

### 2.6 Plain-language rules (for non-native and mute viewers)
- ≤ 12 words average per sentence, one idea per sentence, active voice, everyday words; define a term the moment it
  appears, and show it [S18][S16].
- **One analogy per short**; two analogies confuse [S16]. Pick the analogy that is also the picture.
- Numbers: one headline number per short + at most two supporting numbers; always with a unit and a comparison.
- Ban list (add to the voice pre-check): "fascinating, mind-blowing, delve, let's dive in, in a world where, game-changer,
  essentially, basically, literally".

### 2.7 Fact sourcing (gate before any voice credit)
1. `facts.md`: every claim → source URL + tier (1 = standard/patent/maker docs/peer review; 2 = encyclopedia/university;
   3 = press). Script numbers need tier 1–2.
2. Myths section: the belief we refute + proof it is common (search phrasing, comments) + the true version.
3. Legends say "the story goes"; disputed years use the safe form ("in the 1930s").
4. Accumulated or conditional effects stated as such. No safety/fear claims without tier 1 support.
5. On-screen numbers must equal `facts.md` numbers (R03 checklist #16).

### 2.8 Assessment: the "desire hooks" pack (Proof, Case, Path, Restart, Turnaround)
(Judged from its described design: outcome-first, under 15 words, hide the how. The pack file was not found on disk.)
| Template | Fit for a non-selling explainer | Verdict |
|---|---|---|
| Proof ("I did X → got Y") | Needs a first-person result; a faceless AI narrator would be claiming things it did not do | **Drop** (honesty + Meta/YouTube realism concerns) |
| Case ("How Z got Y") | Works only for historical cases ("How one engineer's melted candy bar became your microwave") | **Adapt** as origin-accident re-hook |
| Path ("A → B in N steps") | Listicle drift; fights the one-big-question structure | **Drop** for hooks; fine inside mechanism beats |
| Restart ("If I started over…") | Creator-advice frame, irrelevant | **Drop** |
| Turnaround ("From X to Y") | Maps to object history ("From radar lab accident to every kitchen") | **Adapt** for the "Invented by accident" series |
Take the two mechanisms, not the templates: **outcome first, hide the how** (= paradox/scale-shock hooks) and the
**≤ 15-word cap** (our spoken hook cap stays 6–10 words). Desire-for-an-outcome hooks attract viewers who want a result
we never deliver; for this channel, curiosity about an object is the desire.

### 2.9 Assessment: github.com/jdrurka/explainer-skill [S16]
A small MIT Claude Code skill (1 commit at fetch time): script → scene plan → Fish Audio voice with word timestamps →
Remotion scenes → word-highlight captions → stills contact sheet → render.
- **Take:** the 5-step explainer structure (§2.3 "ground early"); "one familiar comparison"; "explain any term the moment you
  use it"; one idea per scene with every line matched to a visual and no decoration; fixed look (one background, 2–3
  meaning colours, one font, one motion style); per-scene stills + contact sheet before the full render.
- **Skip:** 1.5 s CTA end card (breaks loops); 30 fps; captions of up to 6 words on two lines (our 2–4-word one-line spec
  is stronger for mute, non-native viewers, R03 §4.3); Fish Audio (we use ElevenLabs with a voice gate).
- Our Remotion + voice pipeline already exceeds it; it adds no hook, retention or packaging rules.

---

## 3. Retention mechanics (2025–26, what is actually measured)

### 3.1 YouTube Shorts
- **Seed audience:** YouTube finds a set of people who may enjoy a Short; reach grows or tapers by how they respond;
  "the audience is the algorithm" [S17] [Official, Creator Insider 2023].
- **Stayed to watch** (= viewed vs swiped away): % of times viewers stayed past the initial seconds, loops excluded [S5].
  R03 target stays **≥ 70 %** [Analyst, secondhand]; YouTube publishes no benchmark.
- **Views vs engaged views:** since 24 Aug 2026 views count from the first frame; engaged views (past the initial
  seconds, no loops) drive earnings, CTR/AVD/retention maths and YPP qualification [S4]. **Engaged ÷ views** is a second
  read of hook strength.
- **Average percentage viewed / AVD** are computed on engaged views only [S5]. APV > 100 % means replays.
- **No time-of-day optimisation, no daily upload threshold, delete-and-repost risks being seen as spam, most Shorts
  thumbnails are never seen in the feed** [S17] [Official].
- Shorts and long-form watch history are treated separately [S19] [Vendor citing Creator Insider].
- **Length data:** no large dataset links Shorts length to retention [S20]. A creator survey (n = 507) named < 30 s as best
  for views; subscriber growth split evenly between < 30 s and 30–60 s [S20] [Vendor survey]. Pixability found 30–60 s
  videos had higher engagement rates than < 30 s (1.39 % vs 0.87 %) [S21] [Vendor data]. **Rule:** story length decides;
  default 50–59 s, run one 35–45 s test (§5.4).

### 3.2 Instagram Reels
- Top signals: watch time, likes per reach, **sends per reach** (sends matter most for non-follower reach) [R03 S16] [Official].
- **Skip rate** = % who skipped within the first 3 s [R03 S19] [Official]. Average across accounts ~60–65 %, lower for
  bigger accounts (1–5K followers: 65.5 %; 100K–1M: 60.5 %) [S22] [Vendor dataset]. Judge against our own median.
- **Average watch time** = total watch time ÷ initial plays; replays add time but not plays, so loops can push it above the
  Reel's length [S23] [Vendor].
- Reposts are a tracked metric (API: reposts minus deleted reposts) [S24] [Official].
- Retention chart in Reels insights since Aug 2025 [S23] [Vendor].
- Unoriginal or unlabelled-realistic-AI content is not recommended to non-followers (§4.6) [S1][R03 S18].

### 3.3 Pacing and visual change
No new primary data beyond R03 §3 (micro change every 1.5–3 s, shot change every 3–6 s, nothing static > 3 s) and
decoded-shorts §4. Keep them; use our own retention dips to place extra changes.

---

## 4. Packaging and upload

### 4.1 YouTube title
- ~40 characters show in the mobile Shorts player [R03 S15] [Vendor]; Shorts also rank in YouTube and Google search where
  the full title counts [S25] [Vendor]. **Rule:** hook words in the first 40 characters, the search noun inside them.
- Formula: `<Object> + <contradiction/stake>` — "Your Bank Card Has No Battery. So How?" (38). Same idea as the
  spoken hook, different words (R03 §5.1).
- No A/B tests for Shorts titles [S11]; test titles only via the log (§5).

### 4.2 Description, tags, category, captions
- Description (≤ 4 lines): search-phrased question + 1–2 fact lines with keywords → series name → 2–3 hashtags
  (`#science #technology #<object>`). Hashtags no longer help reach but link to topic pages; > 60 hashtags = all ignored
  [R03 S12/S13] [Official].
- Tags: "play a minimal role" except for common misspellings [S26] [Official] → set 3–5 in Studio upload defaults
  (Buffer has no tag field). Category 28 Science & Technology.
- Upload the **.srt** (exact script text) in Studio after Buffer posts it: helps search and auto-translate (R03 §4.3).
  Buffer cannot attach captions [Uncertain: check Buffer's YouTube fields on next post].
- Optional: link a related video when one exists [R03 S13].

### 4.3 Cover frame
- Feed viewers rarely see Shorts thumbnails [S17], but channel page, search and Instagram grid do. Design one cover frame
  per video: one subject, ≤ 4 huge words, inside y 240–1680 for the IG 3:4 grid (R03 §5.2). Set `thumbnailOffset` before
  scheduling; IG covers reportedly cannot be changed later [R03 S4].

### 4.4 Instagram caption
```
Line 1 (≤ 60 chars, keywords): Your bank card has no battery. So how does it pay?
Lines 2–3: the plain answer in 2 short lines (keywords: contactless, NFC, induction).
Line 4: send trigger or question: "Tag someone who thinks cards have batteries."
Line 5: Follow @swertz_decoded for the hidden science in your pocket.
5 hashtags max (cap since Dec 2025): #science #technology #nfc #contactless #howitworks
```
Instagram search ranks on caption keywords [S12] [Official]; hashtags are capped at 5 [R03 S17].

### 4.5 Posting time and cross-posting
- YouTube does not optimise for time of day and has no daily threshold [S17]. Keep the 06:30 / 19:30 IST slots; change
  time only as a single-variable test.
- Instagram: space posts hours apart [R03 S16]. Same master file on both apps; no watermarks, no borders [R03 S18].
- Instagram **Trial Reels** show a Reel to non-followers first; you then share or let it auto-share [S27] [Official].
  Use for hook A/B tests. Buffer support for Trial Reels is unknown [Uncertain] — do these natively in the app.
- Never delete and re-upload a weak Short (spam risk) [S17].

### 4.6 AI disclosure (decision table)
| Platform | Our standard case (stylised 3D/2D motion graphics + generic ElevenLabs narrator) | Must disclose when |
|---|---|---|
| **YouTube** | **No** label needed: animated/unrealistic visuals are exempt; AI help with script/captions/titles is exempt; disclosure alone "won't limit a video's audience or impact its eligibility to earn money" [S28] [Official] | Realistic AI footage of a real place/event; a real person made to say/do something; a realistic scene that did not happen; AI music as the main focus [S28]. Not disclosing repeatedly → labels added by YouTube, removal or YPP suspension [S28] |
| **Instagram/Facebook** | **Yes, turn on the AI label** on every Reel with an AI voice. Meta's test is whether people could mistake it for a real recording; realistic-sounding AI audio is in scope; unlabelled → no recommendations to non-followers; labels do not reduce reach [S1][S2][S3] [Press] | Always for realistic AI audio/video/images. Note: YouTube's help page does not list narration voices; Meta's does cover audio [S28][S1] |
- **Action [Uncertain]:** check whether Buffer's Instagram post fields can set the AI label. If not, either post Reels
  natively with the label or add the label after publish (if Instagram allows editing it) and confirm no "needs an AI label"
  notice. Fix this before the next scheduled Reel.
- A voice clone of a real, identifiable person is never used without their consent; on YouTube that becomes disclosable.

---

## 5. Analytics loop

### 5.1 What to read, when
| When | YouTube (Studio → Content → Short → Analytics) | Instagram (Reel → Insights) | Question it answers |
|---|---|---|---|
| **48 h** | Stayed to watch %; engaged views ÷ views; retention curve first 5 s; APV | Skip rate; avg watch time ÷ length; retention chart | Did the hook + first frame work? |
| **7 d** | Views, engaged views, APV, AVD, retention dips (timestamps), traffic source split (Shorts feed / search / browse), subs gained, likes, shares, comments | Views, reach, non-follower %, sends per reach, saves, reposts, follows, avg watch time | Did the body, payoff and send trigger work? |
| **28 d** (monthly) | Search share of views per Short; Trends tab top searches/content gaps; Ask Studio summary | Account-level: which series earned follows | Which topics have a long search tail? |

Use **our own rolling median of the last 10 posts** as the baseline; platforms publish no niche benchmarks [S23][S5].

### 5.2 Diagnosis → next-video decision
| Symptom (vs our median) | Likely cause | Change next time (one only) |
|---|---|---|
| Stayed to watch low / skip rate high | Frame 0, first 3 words, topic not clear on mute | New hook type from §2.1; brighter moving frame 0; object named in word 1–3 |
| Good hook, APV low, big dip at 8–15 s | Setup drags; jargon; no "ground" sentence | Cut ground beat to ≤ 10 words; picture earlier |
| Dip at 20–30 s | Middle sag | Stronger re-hook (twist/myth) at 20–25 s + visual reset |
| APV good, replays < 1 (APV < 100 %) | Ending doesn't loop | Tighter loop line; end 1–2 s after payoff |
| High retention, low sends/shares | Interesting but not personal | Add a home test or send trigger; pick higher "ownership" topics |
| Search share high on a Short | Evergreen demand | Make the follow-up (next question from comments) |
| Comments ask the same question | Unclosed loop or next topic | Clarify in pinned comment; log as topic candidate |
| One series beats others twice | Format fit | Raise that series' share to ~40 %, never 100 % (variety rule) |

### 5.3 Experiment log (`channel-system/decoded/experiment-log.md`, one row per post)
```
| date | slug | series | hook type | first-frame type | palette accent | length s | words | variable tested | hypothesis |
| YT stayed% | YT eng/views | YT APV | YT subs/1k eng | IG skip% | IG avgWT/len | IG sends/reach | IG follows | verdict (48h) | verdict (7d) | keep/drop |
```
Rules [Rule]:
1. Change **one variable per post** against the baseline; everything else follows the standard. Write the hypothesis
   before posting ("paradox hook beats myth hook on stayed%").
2. A result counts after **3 posts in the same direction** (single Shorts are noisy; seed audiences differ).
3. Adopt winners into decoded-shorts SKILL.md and §2.1 ranking; record losers too, so they are not retried blindly.
4. Every Sunday: update medians, mark keep/drop, pick next week's 2 test variables, feed demand/series data into §1.2 scores.
5. Hook A/B on Instagram: the same Reel with 2 opening lines as Trial Reels (§4.5), the winner shared to followers.

### 5.4 First 6 experiments to queue
1. Paradox hook vs myth-flip hook (same series family) — metric: stayed% / skip%.
2. 50–59 s vs 38–45 s version of a similar topic — metric: APV and replays.
3. Overlay = number vs overlay = key words — metric: stayed% on mute-heavy IG (skip%).
4. Send-trigger line vs follow line at the end — metric: sends per reach, follows.
5. Origin-twist re-hook at 20 s vs mechanism-only middle — metric: retention at 30 s.
6. Title with the object first vs contradiction first — metric: YouTube search share at 28 d.

---

## 6. One-page checklist (adds to R03 §7)
- [ ] Topic scored ≥ 32/45 with demand evidence (content gap / outlier / comments); fact safety ≥ 1.
- [ ] Series frame, hook type, first frame, accent, structure all differ from the previous post.
- [ ] Hook type chosen from §2.1; overlay carries the key words or the number of the spoken line.
- [ ] "Ground" sentence by 8 s; one big question; payoff at 70–85 %; payoff ≤ 15 words naming the object.
- [ ] One analogy, terms defined on first use, ban-list clean, 120–133 words.
- [ ] Send trigger or home test in the last 10 s; loop line; CTA ≤ 1 s.
- [ ] Title: hook + search noun in first 40 chars. Description ≤ 4 lines, 2–3 hashtags. Tags in Studio defaults. SRT uploaded.
- [ ] IG caption: keyword hook line, ≤ 5 hashtags, send question. **AI label ON.** Cover frame checked.
- [ ] YouTube altered-content: "No" unless realistic AI footage/real person/AI music.
- [ ] Experiment row written with the one variable under test.
- [ ] Every 10 uploads: channel self-audit (§1.5).

---

## Sources
- [S1] TechCrunch, Instagram cracks down on undisclosed realistic AI-generated content (2 Dec 2026): https://techcrunch.com/2026/12/02/instagram-cracks-down-on-undisclosed-realistic-ai-generated-content/
- [S2] Engadget, Meta will start penalizing accounts that don't label 'realistic' AI content (2 Dec 2026; covers images, video and audio): https://engadget.com/2333080/meta-will-start-penalizing-accounts-that-dont-label-realistic-ai-content
- [S3] Business Today, Instagram may limit reach of AI content without labels (3 Dec 2026): https://www.businesstoday.in/technology/news/story/instagram-may-limit-reach-of-ai-content-without-labels-heres-what-changes-570899-2026-12-03 · Meta Help, AI content identification and labeling: https://www.meta.com/help/artificial-intelligence/1783222608822690/ (page body not readable to us; the reported example "a reel narrated with a realistic AI-generated voiceover" is **[Uncertain]**) · Instagram Help: https://help.instagram.com/761121959519495
- [S4] YouTube Blog, Engaged views explained (19 Aug 2026; effective 24 Aug 2026): https://blog.youtube/inside-youtube/engaged-views-youtube-explained/
- [S5] YouTube Help, Understand your content performance (Shorts metrics: engaged views, stayed to watch, APV): https://support.google.com/youtube/answer/12220281?hl=en
- [S6] TechCrunch, YouTube clarifies policies around AI slop and upsetting videos (20 Jul 2026): https://techcrunch.com/2026/07/20/youtube-clarifies-policies-around-ai-slop-and-upsetting-videos/
- [S7] YouTube Help community, Prioritizing original content on Shorts (Oct 2026): https://support.google.com/youtube/blog/470890423/prioritizing-original-content-on-shorts?hl=en (quoted via OutlierKit, S19)
- [S8] YouTube Help, Explore Inspiration tab (deprecation from Aug 2026, use Ask Studio): https://support.google.com/youtube/answer/15575509?hl=en
- [S9] YouTube Help, Explore trends on YouTube (Trends tab, content gaps for Shorts): https://support.google.com/youtube/answer/11962757?hl=en
- [S10] Tubefilter, YouTube Research tab test: outlier multipliers and viewer comparison (5 Aug 2026): https://www.tubefilter.com/2026/08/05/youtube-research-tab-outlier-multipliers-viewer-comparison-data/
- [S11] YouTube Help, A/B test titles & thumbnails (not available for Shorts): https://support.google.com/youtube/answer/16391400?hl=en · https://support.google.com/youtube/answer/13861714
- [S12] Instagram, Breaking down how Instagram Search works (captions/keywords as signals): https://about.instagram.com/blog/announcements/break-down-how-instagram-search-works/
- [S13] YouTube Help, YPP monetisation policies (inauthentic/generic or repetitive content, channel review): https://support.google.com/youtube/answer/1311392?hl=en
- [S14] Muller, Bewes, Sharma, Reimann (2008), Saying the wrong thing: improving learning with multimedia by including misconceptions, J. Computer Assisted Learning 24(2) 144–155; summary: https://openjournals.library.sydney.edu.au/IISME/article/view/6345 · replication-style follow-up (2022): https://www.ncbi.nlm.nih.gov/pmc/articles/PMC8932681/
- [S15] Kang et al. (2009), The wick in the candle of learning: epistemic curiosity activates reward circuitry and enhances memory, Psychological Science 20(8): https://pubmed.ncbi.nlm.nih.gov/19619181/
- [S16] jdrurka/explainer-skill (README + SKILL.md, fetched 2026-12-07): https://github.com/jdrurka/explainer-skill · https://raw.githubusercontent.com/jdrurka/explainer-skill/main/SKILL.md
- [S17] Creator Insider Q&A with YouTube's Shorts product lead (23 Aug 2023): https://www.youtube.com/watch?v=n3jsYK_-aRU (quotes at t=25s, 183s, 260s, 327s, 345s, 388s, 443s, as transcribed by S19) · TechCrunch summary: https://techcrunch.com/2023/08/25/youtube-demystifies-the-shorts-algorithm-views-and-answers-other-creator-questions/
- [S18] Plain language guidelines (US federal): https://www.plainlanguage.gov/guidelines/
- [S19] OutlierKit, How the YouTube Shorts algorithm works, in YouTube's words (2026): https://outlierkit.com/resources/youtube-shorts-algorithm/
- [S20] Adobe Express, YouTube Shorts length study (creator survey, n = 507, Mar 2026): https://www.adobe.com/express/learn/blog/youtube-shorts-length-study
- [S21] eMarketer / Pixability, YouTube engagement by length: https://www.emarketer.com/content/exclusive-data--youtube-engagement-sweet-spot-sits-between-shorts-long-form-video
- [S22] Socialinsider, Instagram Reels statistics 2026 (skip rate by account size): https://socialinsider.io/blog/instagram-reels-statistics/
- [S23] Sprout Social, Instagram Reels analytics: https://sproutsocial.com/insights/instagram-reels-analytics/ · Sociality: https://sociality.io/blog/instagram-reels-analytics/
- [S24] Meta for Developers, Instagram Media Insights (reposts, metrics list): https://developers.facebook.com/docs/instagram-platform/reference/instagram-media/insights/
- [S25] vidIQ, YouTube Shorts titles / Shorts SEO: https://vidiq.com/blog/post/youtube-shorts-titles/
- [S26] YouTube Help, Add tags to your videos ("minimal role"): https://support.google.com/youtube/answer/146402
- [S27] Instagram Creators, Trial reels (10 Dec 2024): https://creators.instagram.com/blog/instagram-trial-reels
- [S28] YouTube Help, Disclosing altered or synthetic content: https://support.google.com/youtube/answer/14328491?hl=en
- [R03 S#] Sources numbered in `channel-system/decoded/research/03-retention-captions.md` (Mosseri signals, skip rate,
  hashtag caps, title length, original-content guidelines, loop endings).

Not verified at the primary source: Meta's exact help-page wording on AI voiceovers; the body of YouTube's Oct 2026
original-content post; whether Buffer can set the Instagram AI label or post Trial Reels; Trial Reels eligibility
thresholds; the "70 % stayed" benchmark (secondhand). Hook ranking (§2.1) and all [Rule] numbers are our hypotheses until
the experiment log confirms them.
