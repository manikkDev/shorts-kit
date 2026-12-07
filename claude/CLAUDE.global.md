# Shorts Kit

- For ANY short-form video work (plan, script, voice, build, render, review, post), load the `shorts-kit`
  skill first; it routes to the playbooks and the channel's own CHANNEL.md.
- The kit is a git repo at `$SHORTS_KIT`; `~/.claude/skills/*` are links into it, so editing a skill IS a kit
  edit. Check with `python3 "$SHORTS_KIT/setup/kit.py" status` (Windows: `python`); commit with a why;
  push only when the owner says.
- Channels live in `$SHORTS_HOME/<Channel>/`; make a new one with `kit.py new-channel "<Name>"`.
- Generic lessons go into the kit the same day (shorts-kit INBOX.md), never only into one channel.
- Voice, posting and generation go through the ElevenLabs, Buffer and Higgsfield connectors. Never post,
  schedule or spend credits without the owner's OK for that exact video.
- Secrets: env vars (Windows) / login Keychain (macOS). Check presence only; never print or pass a key.
