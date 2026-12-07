# assets/

Channel-wide assets used by more than one short. Per-short assets stay in that short's folder.

| Folder | What | Rule |
|---|---|---|
| `fonts/` | the channel's faces (TTF/OTF/WOFF2) | OFL or bought licence; licence file next to each font |
| `logos/` | channel logo, watermark, end card | own work only; third-party logos only per the kit's assets playbook |
| `sfx/` | the channel's SFX palette (see CHANNEL.md) | source + licence in `sfx/LICENCES.md`, one line per file |
| `music/` | licensed tracks used more than once | licence proof next to each track |
| `icons/` | icon sets | licence noted (e.g. ISC, MIT) |

Big binaries are gitignored by type (mp3/wav/mp4); keep a list of what is here and where it came from in
`LICENCES.md`, so another machine can fetch the same files.
