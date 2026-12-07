# Posting and analytics: package, host, schedule in Buffer, verify, learn

Stages 14–15 in `workflow.md`. Evidence: `research/03-story-hooks-retention-strategy.md` §4–5 and the first
Decoded posts (research 02 §B12). Slots, labels and stock numbers live in `house-numbers.md` (Posting);
channel values (ids, slots, handle, hosting repo) live in the channel's `posting.json`. Never write a Buffer
id, channel id, key or the owner's email into a kit file; read them from `posting.json` at run time.

## 0. The one hard rule
Only a file the owner called **"Approve"** (that exact `vN`) is posted. Log the words and date in `NOTES.md`,
then add it to `queue.json` with `"approved": true`. Never approve anything yourself; never use `shareNow`.

## 1. Packaging (write it before the approve message, so the owner approves both)

### YouTube title
| Rule | Why |
|---|---|
| ≤ 60 characters; hook words + the search noun in the **first 40** | ~40 chars show in the mobile Shorts player; search reads the whole title |
| Same idea as the spoken hook, different words | Two chances to land the hook |
| Pattern: `<Object> + <contradiction or stake>` | "Your Bank Card Has No Battery. So How?" (38) |
| No lies, no ALL CAPS, no emoji | Clickbait that does not pay off kills retention |
| Credits line only per `house-numbers.md` (Posting) | Voice plan terms |

No A/B tests exist for Shorts titles: test titles only through the experiment log (§7).

### YouTube description (≤ 4 short lines + credits)
```
<Search-phrased question with the object name>?
<1–2 lines with the core fact, plain keywords>
<Series line from CHANNEL.md, e.g. "New hidden-science short every day.">
<credit line from assets-licence.md, only if any asset needs one>
#<broad> #<broad> #<topic>
```
- 3 hashtags (2 broad + 1 topic). Hashtags link to topic pages; they do not add reach.
- Tags: Buffer has no tag field. 3–5 base tags live in YouTube Studio upload defaults (set once per channel).
- Category: `youtube_category_id` from `posting.json` (Decoded: 28, Science & Technology).

### Instagram caption
```
Line 1 (≤ 60 chars, keywords): <hook line>  (one emoji at most)
Lines 2–3: the plain answer in 2 short lines, with the search words (e.g. contactless, NFC, induction)
Line 4: send trigger or question: "Tag someone who thinks cards have batteries."
Line 5: Follow <ig_handle from posting.json> for <channel promise>.
#<broad> #<broad> #<topic> #<topic> #<topic>     (5 hashtags maximum)
```
Instagram search ranks caption keywords. The question line goes **in the caption**, never in `firstComment`.

### Cover frame
- One subject, ≤ 4 huge words, inside y 240–1680 (survives the Instagram 3:4 grid crop).
- Pick the strongest hook frame and set its time in ms as `thumbnailOffset` on the video asset (Decoded GPS
  used 800). The Instagram cover reportedly cannot be changed later: check it before scheduling.

### Captions file
After the YouTube post goes live, upload the `.srt` (exact script text) in YouTube Studio. Buffer cannot
attach captions. It helps search and auto-translate. Tell the owner if you cannot do it yourself.

## 2. AI disclosure
| Platform | Our standard short (stylised 2D/3D motion graphics + ElevenLabs narrator) | Field |
|---|---|---|
| **Instagram** | **Label ON for every Reel.** Meta's test is "could people mistake it for a real recording"; realistic AI audio is in scope; unlabelled realistic AI content loses recommendations to non-followers; the label does not cut reach | `metadata.instagram.isAiGenerated: true` |
| **YouTube** | **Off** for animated or clearly unrealistic visuals with an AI narrator. **On** only for realistic AI people, realistic AI footage of a real place or event, a real person made to say or do something, or AI music as the main focus | `metadata.youtube.isAiGenerated: false` (true only in those cases) |

A cloned voice of a real, identifiable person is never used without their consent.

## 3. Host the file
Buffer needs a public direct URL and fetches it at publish time, so the file must stay online until **both**
posts are `sent`.

```
python -I "$SHORTS_KIT/tools/host_media.py" --channel "$SHORTS_HOME/<Channel>" --file export/<slug>-vN.mp4 --name <slug>
```
- Repo: `hosting_repo` in `posting.json` (a public GitHub repo); clone in `$SHORTS_AI_HOME/hosting/<repo>`
  unless `hosting_clone` is set. Needs `gh` logged in.
- The tool prints the raw URL and waits for **HTTP 200**. No 200 → do not schedule.
- File must be the posting copy under the size in `house-numbers.md` (Render and delivery); the tool refuses
  anything over 95 MB.
- Rehearse with `--dry-run` (prints every step, changes nothing).
- Prune after both posts are sent: `host_media.py --channel ... --prune <slug> [<slug> ...]`. It deletes the
  files and rebuilds `main` as one commit, so old videos leave no history.

## 4. Buffer posts
Read `organization_id`, `youtube_channel_id`, `instagram_channel_id`, `timezone`, `slots` and
`max_scheduled` from `posting.json`. Use the Buffer connector (`create_post`, `list_posts`).

### Pick the slot
1. `list_posts` with `status: ["scheduled"]` for this channel's two channel ids.
2. Take the next slot from `slots` (in the channel's time zone) with no post yet.
3. Never exceed `max_scheduled` posts in total (Buffer free plan holds 10; 2 slots × 2 apps × 2 days = 8).

### YouTube post (create first)
| Field | Value |
|---|---|
| `channelId` | `youtube_channel_id` |
| `schedulingType` | `automatic` |
| `mode` | `customScheduled` |
| `dueAt` | slot time WITH offset, e.g. `2026-12-08T06:30:00+05:30` |
| `text` | the description (§1) |
| `assets` | `[{ video: { url: <raw URL>, metadata: { thumbnailOffset: <ms> } } }]` |
| `metadata.youtube` | `type: "short"`, `title`, `categoryId` (string), `privacy: "public"`, `madeForKids: false`, `notifySubscribers: true`, `isAiGenerated: false` (§2) |

### Instagram post (same `dueAt`)
| Field | Value |
|---|---|
| `channelId` | `instagram_channel_id` |
| `schedulingType` / `mode` / `dueAt` | `automatic` / `customScheduled` / same as YouTube |
| `text` | the caption (§1) |
| `assets` | same video URL and `thumbnailOffset` |
| `metadata.instagram` | `type: "reel"`, `shouldShareToFeed: true`, `isAiGenerated: true` |
| `firstComment` | **never** (the free plan rejects it: "First comment requires a paid plan") |

### Verify
1. `list_posts` with `status: ["scheduled"]`: both posts exist, right channel, right `dueAt`, the IG one
   shows the AI label and reel type.
2. Any post with status `error`: tell the owner first thing, with the error text.
3. Tell the owner: title, time (channel time zone), both post ids.

## 5. The queue (`$SHORTS_HOME/<Channel>/queue.json`)
One item per approved short, in posting order. Shape (no real ids in the kit):
```json
{
  "slug": "2026-12-07-bank-card", "file": "videos/<folder>/export/<slug>-v2.mp4",
  "approved": true, "approvedNote": "Owner: \"Approve v2\" 2026-12-07",
  "youtube": { "title": "...", "description": "..." },
  "instagram": { "caption": "..." },
  "thumbnailOffset": 800,
  "experiment": "hook type: paradox vs myth",
  "scheduled": { "dueAt": "...", "url": "...", "youtubePostId": "...", "instagramPostId": "..." },
  "pruned": false
}
```
- Add the item right after "Approve"; schedule it right away if a slot within 48 h is free.
- Write `scheduled` only after §4 Verify passes. Set `pruned: true` only after `host_media.py --prune`.
- Stock rule from `house-numbers.md`: when fewer than 2 approved items wait, say so at the top of the
  session and propose the next topic before anything else.
- The daily task (`claude/scheduled-tasks/daily-topup.md`) prunes and tops up 48 h ahead from approved
  items only.

## 6. Analytics loop: what to read, when
Baseline = **our own rolling median of the last 10 posts**. Platforms publish no niche benchmarks.

| When | YouTube (Studio → Short → Analytics) | Instagram (Reel → Insights) | Question |
|---|---|---|---|
| **48 h** | Stayed to watch %; engaged views ÷ views; first-5 s retention; APV | Skip rate; avg watch time ÷ length; retention chart | Did the hook and frame 0 work? |
| **7 d** | Views, engaged views, APV, AVD, retention dips (timestamps), traffic sources (feed / search / browse), subs, likes, shares, comments | Views, reach, non-follower %, sends per reach, saves, reposts, follows | Did body, payoff and send trigger work? |
| **28 d** (monthly) | Search share of views per Short; Trends tab gaps | Which series earned follows | Which topics have a long search tail? |

Where the numbers come from: Buffer `list_posts` with `includeMetrics: true` or
`get_aggregated_post_metrics` gives basic counts. Retention (stayed %, APV, skip rate) lives only in YouTube
Studio and Instagram Insights: ask the owner for a screenshot, or read it in their browser if they allow it.

### Diagnosis → the next short (change ONE thing)
| Symptom (vs our median) | Likely cause | Change next time |
|---|---|---|
| Stayed % low / skip rate high | Frame 0, first 3 words, topic unclear on mute | New hook type; brighter moving frame 0; object named in words 1–3 |
| Good hook, APV low, dip at 8–15 s | Setup drags, jargon, no "ground" sentence | Ground beat ≤ 10 words; picture earlier |
| Dip at 20–30 s | Middle sag | Stronger re-hook (twist or myth) at 20–25 s + visual reset |
| APV good but < 100 % (no replays) | Ending does not loop | Tighter loop line; end 1–2 s after payoff |
| High retention, few sends | Interesting, not personal | Home test or send trigger; higher-ownership topics |
| High search share | Evergreen demand | Make the follow-up (next question from comments) |
| Comments ask the same question | Unclosed loop or a next topic | Answer in a reply; log as a topic candidate |
| One series wins twice | Format fit | Raise that series to ~40 %, never 100 % |

## 7. Experiment log (`$SHORTS_HOME/<Channel>/experiment-log.md`)
Template: `template/channel/experiment-log.md`. One row per post.
1. **One variable per post**, everything else per the standard. Write the hypothesis before posting.
2. A result counts after **3 posts in the same direction** (single Shorts are noisy).
3. Winners go into the playbook that owns them (via `INBOX.md`); losers are logged too, so nobody retries them blindly.
4. Weekly (Sunday): update medians, mark keep/drop, pick next week's 2 test variables.
5. Hook A/B on Instagram: Trial Reels with 2 opening lines, done natively in the app (Buffer support unknown).

First tests to queue: paradox vs myth-flip hook (stayed %); 50–58 s vs 38–45 s (APV, replays); overlay =
number vs key words (IG skip %); send trigger vs follow line (sends, follows); object-first vs
contradiction-first title (search share at 28 d).

## 8. Traps
- Scheduling a file before "Approve" of that exact version (GPS v3 had to be pulled back to drafts).
- `firstComment` on Instagram: rejected on the free plan. Question line goes in the caption.
- Forgetting `isAiGenerated: true` on the Reel. Check it in the `list_posts` result.
- `dueAt` without the time-zone offset, or a time in the past.
- Pruning a file before **both** posts are `sent`: Buffer fetches at publish time and the post fails.
- More than `max_scheduled` posts in Buffer: the free plan refuses the 11th.
- Deleting and re-uploading a weak Short: spam risk. Learn and make the next one better.
- Printing ids, keys or the raw `posting.json` into chat or kit files.
- Watermarks, borders or a different cut per app: same master file on both.

## 9. Verify before you move on
- [ ] "Approve vN" logged in `NOTES.md`; queue item has `approved: true` and the exact file.
- [ ] Title ≤ 60 chars with hook + noun in the first 40; description, caption, hashtags per §1.
- [ ] Cover frame checked; `thumbnailOffset` set on both assets.
- [ ] Hosted URL returned HTTP 200.
- [ ] Both posts `scheduled` at the same `dueAt`; IG reel with `shouldShareToFeed` and AI label ON; no `firstComment`.
- [ ] Queue item has `scheduled` with both post ids; the owner got title, time and ids.
- [ ] Experiment row written (one variable, hypothesis) before the post goes live.
- [ ] 48 h and 7 d reads booked in `NOTES.md`; lessons that help any short go into `INBOX.md`.
