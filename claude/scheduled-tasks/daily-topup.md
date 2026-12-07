---
name: {channel_slug}-daily-topup
description: Prune posted {channel_name} videos and schedule the next approved shorts in Buffer, 48 h ahead
---
<!-- Template. kit.py (or the agent) fills every {placeholder} from the channel's posting.json when it creates
the scheduled task. Suggested schedule: daily at {run_time} {timezone}. Never paste real ids into this kit file. -->

You keep the {channel_name} posting queue topped up in Buffer. Work in {channel_dir}.

First read:
- {kit_dir}/claude/skills/shorts-kit/references/posting-analytics.md (fields, captions, AI labels, hosting, verify)
- {channel_dir}/posting.json (Buffer organization and channel ids, slots, time zone, max_scheduled, hosting repo)
- {channel_dir}/queue.json

HARD RULES
- Only schedule queue items with "approved": true. Never approve anything yourself. Never edit a title,
  description or caption the owner approved. Never use shareNow.
- Never send firstComment (the free plan rejects it). The question line is already in the caption.
- Every Instagram Reel gets metadata.instagram.isAiGenerated: true. YouTube isAiGenerated stays false unless
  the queue item says otherwise.
- Never print ids, keys or tokens in your messages. If something looks wrong, skip that item and report it.

1. Prune. For each queue item with "scheduled" set and "pruned": false, use list_posts (organization from
   posting.json) to read both of its posts. Only when BOTH are status sent, run
   `python -I "{kit_dir}/tools/host_media.py" --channel "{channel_dir}" --prune <slug> [<slug> ...]`
   (one call for all slugs ready today), then set "pruned": true on those items.
2. Top up. Count this channel's posts with status scheduled. Find the free slots from posting.json "slots"
   ({slots}, {timezone}) from now up to 48 hours ahead, keeping the total at or below max_scheduled
   ({max_scheduled}). For each free slot, in order, take the next item with "approved": true and no
   "scheduled", then:
   a. `python -I "{kit_dir}/tools/host_media.py" --channel "{channel_dir}" --file <item.file> --name <slug>`;
      continue only if it reports HTTP 200.
   b. create_post on the YouTube channel: schedulingType automatic, mode customScheduled, dueAt = the slot
      with its offset ({utc_offset}), text = youtube.description, video asset url + thumbnailOffset,
      metadata.youtube = type short, title, categoryId ({youtube_category_id}), privacy public,
      madeForKids false, notifySubscribers true, isAiGenerated false.
   c. create_post on the Instagram channel at the same dueAt: text = instagram.caption, same asset,
      metadata.instagram = type reel, shouldShareToFeed true, isAiGenerated true. No firstComment.
   d. list_posts status scheduled: both posts are there at the right time. Then write "scheduled"
      (dueAt, url, youtubePostId, instagramPostId) into the item.
3. Report. Put these at the TOP of your final message when true:
   - "QUEUE LOW: <n> approved shorts left" when fewer than 2 approved, unscheduled items remain.
   - "POST ERROR: <title>, <platform>, <error text>" for any post with status error.
   - "SKIPPED: <slug>, <reason>" for any item you skipped.
   Then a short plain-English summary: what was pruned, what was scheduled (title + time in {timezone}),
   how many approved videos are left.
