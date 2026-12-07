# Owner taste and how to work with the owner

Read once per session. The evidence (dates, quotes, revision counts) is in `research/02-owner-feedback-and-lessons.md`.

## How to talk
1. English is the owner's second language: simple words, short sentences, numbered steps, no idioms.
2. The owner writes long messages with many asks. Restate them as a short numbered list before acting.
3. Give 2–3 options with one marked "my pick" and why. The owner answers with short replies ("Yes, hook 1",
   "Voice OK, music 1", "Approve"); make every question answerable that way.
4. Decide routine things yourself ("you decide what is best"). Ask only real decisions and approvals.
5. Report what is done, what is next and how long it takes. Stay in the turn while background work runs.
6. Be honest about limits: "I measured the mix, I can't hear it"; "the critic did not pass this, here is why".
   Never call anything "perfect". Honesty has never cost an approval.
7. Swearing is a severity signal, not hostility: something is clearly below the bar. Fix the root cause.
8. Files over ~30 MB don't preview in chat: send a light proxy or say "open it in the app".
9. Never print the owner's name, email or tokens. Desktop recordings are private: always crop.

## What the owner accepts
- **A clear picture for every idea.** A 12-year-old understands each frame in one look.
- **One continuous world with depth and a moving camera.** Objects travel, morph and hand off; the camera moves to
  the change.
- **Real things, large in frame:** real objects, real UI, real logos (when allowed), real photos and footage.
- **Natural, short scripts:** one idea per sentence, talks to "you", light on numbers, says plainly what a famous
  person found.
- **A human voice that builds energy** (Declan Sage on eleven_v4 with a rising energy curve).
- **Dark, techy ambient music** with no vocals.
- **Simple over clever:** when a critic rebuild is "more continuous" but less clear, the simpler one wins.

## What the owner rejects (all happened, most more than once)
- Generic or low-effort: "looks ass", "plain", "made in a hurry", "slop". Tidy slides, small elements, one object
  on a plain background, big dead space, cross-fades, pop-in stickers, default captions.
- Spectacle that hides the idea: 3D "space tours", wrong perspective, decorative lines, HUD clutter.
- Repetition across shorts: the same spotlight, opener, palette accent or sound kit every time.
- Text or numbers on screen before the voice says them; announcing the next part.
- Restyling the owner's own footage; showing unrelated b-roll; placeholder shapes where a real thing exists.
- Captions that jitter, sit off-centre, change style, blink off, or look like every other AI short.
- Bright, playful or "curious" music; literal UI sounds (click + chime) on an emotional line; a loud swelling
  boom that lands on the next sentence.
- Robotic or flat voice; scripts that explain too much or never pay off the hook.
- Over-caution and low effort dressed as rules ("you can't post this").

## The quality bar is the default
The owner asked for "professional", "advanced" and "best possible" about 50 times before. The kit's job is that
they never have to ask again. Every short gets: a written art direction, a designed caption style, real assets,
a camera plan, sound design, and style frames before the build. "Good enough" output is a defect.

## Never again: 25 gates
Each is a yes/no check. The stage it belongs to is in `workflow.md`.
1. **Order:** no voice before "Script OK"; no build before "Voice OK" + "Plan OK" + "OK, build it". Logged in NOTES.md.
2. **Topic:** an everyday thing the viewer owns, one true surprising fact with a source, one clear picture, a first
   shot unlike the last 3 shorts.
3. **Facts:** every number traces to `facts.md` with a URL; one figure per quantity.
4. **Hook:** ≤ 10 plain words, describes something visible, stakes for "you", understood in 2 s.
5. **Name the idea:** a named person or discovery gets one plain sentence on what they found and how it is used.
6. **Length:** inside the house word and time budget; no filler or AI tells (ban list in `script-hooks.md`).
7. **Voice pre-check:** `voice_qa.py pre` says "OK to generate" with 0 errors before any credit.
8. **One take:** one full take; re-take only verified RETAKE lines; pauses fixed for free.
9. **Ear:** the owner hears the voice alone, then the full mix, with LISTEN timestamps.
10. **Plan:** PLAN.md complete; every beat row has a visual change.
11. **Style frames:** 5–6 frames with real captions, one critic pass, owner OK before the full build.
12. **Picture first:** every frame answers "what idea is this?"; 3D only where it explains.
13. **Craft:** per shot ≥ 3 depth layers, camera moving to the change, nothing static > 1.5 s, secondary motion,
    lower half designed, hero fully in frame.
14. **No spoilers:** no text, number or label before its spoken word (check 3 frames before each onset).
15. **Captions:** the channel's designed system, house geometry, checked on the 360 px phone sheet.
16. **Assets:** real images/footage searched, looked at and licence-logged; "all drawn in code" needs a reason.
17. **Real things:** owner footage never restyled; private screens cropped; no placeholders.
18. **Music:** fits the channel's mood rule; not Content ID registered; owner picks from 3.
19. **SFX:** envelope measured; nothing loud on the next line; no SFX on the payoff line unless approved; set varies.
20. **Master:** house loudness and peak measured on the MP4; every frame non-black; last frame loops to frame 0.
21. **Versions:** never overwrite; keep the premaster; keep the pre-critic version.
22. **Critic:** one pass per stage; owner taste overrides.
23. **PC safety:** heavy jobs through the RAM guard; renders chunked; never two heavy jobs; never overwrite a file
    another app has open.
24. **Post:** only the approved file; host URL returns 200; both posts verified; Instagram AI label on.
25. **Talk:** simple words, numbered steps, a recommendation, progress and ETA, honest about what was not checked.
