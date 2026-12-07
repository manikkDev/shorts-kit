# Working on the Shorts Kit (agent guide)

This repo is the owner's short-form video kit: machine setup, skills, playbooks, tools, a channel template and
a Remotion template. It is NOT a channel. It is used on Windows and macOS. Keep this file short.

## Rules

1. The kit is private and generic. No channel ids, Buffer ids, voice ids, emails, keys or names of reference
   creators anywhere (grep before committing). Channel facts live in each channel's `CHANNEL.md` and json files.
2. Every pinned version lives in `setup/manifest.json` (tools, venvs, models, fonts, Remotion, Premiere,
   plugins, MCP, env and secret names) or `setup/requirements/*.txt` (Python). Never hard-code a version in
   `kit.py`.
3. `setup/kit.py` is stdlib-only Python 3.9+ and must work on Windows and macOS. After any change:
   `python setup/kit.py install --dry-run --yes` and `... --dry-run --yes --as-platform darwin`, then the
   GitHub Actions `setup-test` workflow before calling it done.
4. Skills under `claude/skills/` are linked into `~/.claude/skills/` on each machine, so an edit here is live at
   once. `LOCAL.md` files are per machine and never committed (`setup/local/*.LOCAL.md.tmpl` are their
   templates). Agents (`claude/agents/`) are linked into each channel's `.claude/agents`.
5. Vendored third-party skills: record upstream and commit in `setup/skills.lock.json`; an edit to one sets
   `local_edits: true` with the reason, so a re-vendor does not lose it. List the licence in `NOTICE.md`.
6. Tools in `tools/` are Python that runs on both OSes; the first docstring line names the venv. Heavy jobs go
   through `tools/safe_run.py`. No absolute machine paths in skills or tools.
7. Lessons: new ones go to `claude/skills/shorts-kit/INBOX.md`; sorted ones live in the playbooks
   (`references/`); planned changes in `BACKLOG.md`. Numbers only in `references/house-numbers.md`.
8. Commit with a message that says why. Push only when the owner says. Bump `VERSION` and add to
   `CHANGELOG.md` for changes another machine or agent must know about.

## Layout

- `setup/` kit.py, manifest.json, requirements/, install.sh / install.ps1, secrets/, local/, MAC.md, locks
- `claude/` skills/, agents/, scheduled-tasks/, CLAUDE.global.md (block for ~/.claude/CLAUDE.md), settings.json
- `tools/` the own tools (transcribe, safe_run, render_chunks, stills, review_kit, mix_qa, el_tts, ...)
- `template/channel/` new-channel overlay; `template/remotion/` the Remotion project template
- `assets/fonts/` OFL fonts installed per user; `research/` the evidence behind the playbooks
