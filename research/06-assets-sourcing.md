# 06 - Asset sourcing: find relevant, licensed, good assets and check them by eye

Checked 2026-12-07. Every "Tested" line below is a real keyless call made that day (JSON only, nothing
downloaded). Sources that need a key or an account were read from their docs, not called.
Context: Decoded looks like flat 2.5D illustration drawn in code, accurate to the real object. So most
sourced pictures are **reference for drawing**. Only a few go on screen.

## 0. Why the agent kept failing (and the fix in one paragraph)

The searches used the viewer's words ("dot projector", "GPS satellite"). Open image search returns noise
for those. Tested: Openverse `dot projector` gave 62 results, and 3 of the top 5 were photos of an NYC
office building. Openverse `GPS satellite` (commercial filter) gave phone screenshots and charts. Commons
`GPS Block IIIA` gave 5 of 5 official public-domain photos of the real satellite. The fix: (1) search
with the **engineer's words** (part names, patent terms, model numbers), (2) put the results on **one
contact sheet the agent actually looks at**, (3) **log the licence before the file enters the project**.
If nothing passes, draw it from references. Never fall back to a generic shape.

## 1. Licence rules for a monetised channel (read first)

| Licence | On screen in a monetised Short? | What you owe |
|---|---|---|
| Public domain / CC0 / PDM / US-gov work | Yes | Nothing (credit anyway, e.g. "Imagery: NASA") |
| CC BY | Yes | Credit (title, author, source, licence) in the description |
| CC BY-SA | Yes, with care | Credit. An image you **modify** (recolour, trace, cut out) must stay BY-SA. Prefer it unmodified, or use it as reference only |
| CC BY-NC / BY-NC-SA / BY-ND | **No** | Treat monetised YouTube as commercial. Reference only (iFixit falls here) |
| Pixabay / Pexels / Unsplash / Coverr licences | Yes | No credit needed, but logos/brands in the shot are **not** licensed. Do not sell the file as is |
| "Logo licence" / trademark | Only nominative use, from the official kit | Follow brand rules. Decoded default: **no brand logos** (the card short had no network or contactless marks) |
| AI-generated | See section 6 | Tool terms, plus a YouTube disclosure if it looks realistic |

Two rules always apply: confirm the licence on the **file's own page**, not only in the API field (API
metadata is community-entered and can be stale), and any download into the project needs the owner's OK
(list the file, source and size first).

## 2. Image, illustration and photo sources

### Openverse (aggregator of CC images: Flickr, Wikimedia, museums)
- Good for: a fast wide first pass across many CC sources in one query.
- Licence: per item. Filter with `license_type=commercial,modification`, which drops NC and ND.
- Key: none. Rate (from response headers): anonymous **100/min burst, 1000/day**.
- API: `https://api.openverse.org/v1/images/?q=...&license_type=commercial,modification&page_size=20`
  ([docs](https://api.openverse.org/v1/)). Fields: `license`, `license_version`, `creator`,
  `attribution` (a ready credit line), `foreign_landing_url`.
- Tested: `face id dot projector` + commercial filter gave exactly 1 hit: the Commons teardown photo
  "Apple Face ID infrared dot projector", CC BY-SA 4.0, 2500x1673. Without the filter, the top hit was
  CC BY-NC (not usable on screen).
- Caveat: it re-lists Commons files. Deduplicate by title.

### Wikimedia Commons (MediaWiki API)
- Good for: real-object photos, teardown shots, official US-gov photos, diagrams and SVGs. **The best
  single source for Decoded.**
- Licence: per file. Read `extmetadata.LicenseShortName`, `AttributionRequired`, `Artist` (HTML: strip it).
- Key: none. You must send a descriptive User-Agent
  ([policy](https://meta.wikimedia.org/wiki/User-Agent_policy)). Make requests one at a time.
- API: `https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search&gsrsearch=QUERY filetype:bitmap|drawing&gsrnamespace=6&prop=imageinfo&iiprop=url|extmetadata|size&iiurlwidth=480`
  ([docs](https://www.mediawiki.org/wiki/API:Imageinfo)). Add `filetype:bitmap|drawing`, or the
  results fill up with PDF theses (seen in testing).
- Tested: `contactless card antenna` gave "Contactless Payment Card opened to show RF antenna" (CC BY-SA
  4.0, 3848x2594), "IC Inlay of Standard Ticket Transit Card" (CC BY-SA 4.0), and a generic PayPass card
  (CC0). `GPS Block IIIA` gave 5 public-domain photos up to 5924x3942.
- Tip: a Wikidata item's Commons category (property P373), e.g. "Category:GPS Block III", is often
  cleaner than search.

### NASA Image and Video Library
- Good for: spacecraft, Earth, launches, astronaut and ISS shots, plus video and audio.
- Licence: NASA media is generally not copyrighted in the US. Credit NASA. Don't imply endorsement. The
  NASA insignia and logotype are protected. Some items carry a third-party copyright noted in the
  description ([guidelines](https://www.nasa.gov/nasa-brand-center/images-and-media/)).
- Key: none. API: `https://images-api.nasa.gov/search?q=...&media_type=image|video`. Then
  `/asset/{nasa_id}` lists `~orig`, `~large` and `~medium` files (tested: 200 OK)
  ([docs](https://images.nasa.gov/docs/images.nasa.gov_api_docs.pdf)).
- Tested: `GPS satellite` gave 220 hits, but the top 5 were a CubeSat deployment and generic "Space
  Science". `GPS IIF` gave **0**. Lesson: NASA does not operate GPS (the US Space Force does). Ask "who
  owns the object?" before choosing a source. Also: NASA SVS (svs.gsfc.nasa.gov) gave us the GPS short's
  star map.

### ESA (no public search API)
- Licence: **only** items marked CC BY-SA 3.0 IGO are open. Credit "ESA/…" and keep share-alike.
  Everything else falls under ESA's standard terms, which need written permission for commercial use
  ([CC page](https://www.esa.int/Services/Creative_Commons_Attribution-ShareAlike_3.0_IGO_CC_BY-SA_3.0_IGO_licence),
  [notice](https://www.esa.int/ESA_Multimedia/Copyright_Notice_Images)). Good for Galileo and Earth
  observation. Browse by hand. Many CC items are mirrored on Commons, which is searchable.

### Smithsonian Open Access
- Good for: historical objects (telegraph keys, early radios, patent models), many shot on clean
  backgrounds, plus 3D scans.
- Licence: CC0 where `media[].usage.access == "CC0"` (check each media item, not just the record).
- Key: api.data.gov key. `DEMO_KEY` works for a handful of calls only (tested: HTTP 429 with
  `X-Ratelimit-Limit: 10` after about 6 calls). A free personal key (owner sign-up, ask first) is
  needed for real use. API: `https://api.si.edu/openaccess/api/v1.0/search`
  ([docs](https://edan.si.edu/openaccess/apidocs/)).
- Tested: `telegraph key AND online_media_type:Images` gave 203 rows, but none had media (the filter is
  ignored). `telegraph key AND online_visual_material:true` gave 13 rows with CC0 images ("Morse-Vail
  Telegraph Key", a telegraph key patent model). **Use `online_visual_material:true`.**

### The Met Open Access
- Good for: historical scientific instruments, clean museum photos. Licence: CC0 where `isPublicDomain: true`.
- Key: none. **The `v1/search` endpoint was retired on 2026-10-01** (tested: HTTP 410). Use
  `https://collectionapi.metmuseum.org/public/collection/v1.1/search?q=...&hasImages=true&limit=20`.
  Then call `v1/objects/{id}` for `primaryImage` ([docs](https://metmuseum.github.io/)).
- Tested: `telegraph` gave 123 objects. Object 8484 "Telegraph Instrument", isPublicDomain true, with a full image URL.

### Library of Congress
- Good for: historical photos and drawings marked "No known restrictions" per item ([API](https://www.loc.gov/apis/)).
- Tested: `loc.gov/photos/?fo=json` and `/pictures/?fo=json` both returned **HTTP 403 with a bot
  challenge** for scripted calls. Do not try to get around it. Browse by hand, or find the Commons mirror.

### Unsplash / Pexels / Pixabay (stock photos and video)
| | Key | Limits | Licence for our videos | Gotcha |
|---|---|---|---|---|
| [Pexels](https://www.pexels.com/api/documentation/) | yes (free, needs account) | 200/h, 20k/month | Free, no credit needed. Can't sell unaltered copies. Brands and people not cleared for endorsement | API apps must show a Pexels link. Video endpoint `/v1/videos/search` |
| [Pixabay](https://pixabay.com/api/docs/) | yes (free, needs account) | about 100 per 60 s. Cache 24 h, no mass download | [Content Licence](https://pixabay.com/service/license-summary/): no credit needed. Logos in a shot are not licensed. No standalone resale | Music came from here before. Check "Content ID registered" |
| [Unsplash](https://unsplash.com/documentation) | yes | demo 50/h, production 1000/h | Unsplash Licence: free commercial use | API terms **require hotlinking** and a download-tracking ping. That clashes with "copy into project". Use the website by hand, or skip it |

All three need an account, so **ask the owner** before any sign-up. Their search is tuned for mood shots,
not internals. For Decoded they suit a 1-2 s "reality anchor" (a hand tapping a card), almost never the explanation.

### Patent drawings (Google Patents) - the hidden gem for "how it works inside"
- Good for: exact internal layouts (dot projector optics, card coil plus chip module, antenna arrays),
  already in flat line-art style.
- Licence: **US** patent text and drawings are typically not subject to copyright (limited exceptions
  under 37 CFR 1.71(d)/(e), which show a visible notice) ([USPTO terms](https://www.uspto.gov/terms-use-uspto-websites)).
  On-screen use of a US figure is fine. Credit it: "US 11,783,629, fig. 10A". For EP, WO and other
  offices, use as reference only.
- Key: none for search by hand. The XHR endpoint the site uses responded keyless (unofficial, may change):
  `https://patents.google.com/xhr/query?url=q%3D%22dot%20projector%22%26assignee%3DApple`.
  Figure files sit at `https://patentimages.storage.googleapis.com/<figures[].full>` (tested HEAD: 200 PNG).
- Tested: that query gave 241 results. Top: US20250220095A1 / US11783629B2 "Handheld electronic device"
  (Apple), whose snippet reads "FIGS. 10A-10C ... combination flood illuminator and dot projector".
- Rule: a patent shows **one claimed design**, not the shipped product. Cross-check with a teardown
  photo before you call it "how your phone does it".

### iFixit teardowns
- Licence: all content is **CC BY-NC-SA 3.0** ([licensing](https://www.ifixit.com/Info/Licensing)). NC
  means **not on screen** in a monetised video. It is excellent as **drawing reference** (part order,
  proportions, colours).

## 3. Icons, vectors, logos

| Source | Licence | Use it for | Pitfall |
|---|---|---|---|
| [Iconify API](https://iconify.design/docs/api/) `api.iconify.design/search?query=satellite` | **per set**, returned in `collections[prefix].license` | 200k+ icons, one API, SVG out | Tested `satellite`: 32 icons. Sets were Apache-2.0 (material-symbols, mdi, ic), MIT (tabler) and **CC-BY-4.0 (solar: needs a credit)**. Always read the set licence. Keyless, cached 7 days |
| Phosphor (`@phosphor-icons/react`, already used) | MIT (Iconify `ph`: 9072 icons) | UI glyphs in our style | Six weights. Pick one per video |
| Lucide / Tabler | ISC / MIT | Thin-line alternatives | Mixing sets reads as cheap. One set per video |
| [Simple Icons](https://github.com/simple-icons/simple-icons/blob/develop/DISCLAIMER.md) `cdn.simpleicons.org/<slug>` | Project is CC0, but **some icons have their own licence**. Trademark rights are not granted | Recognisable brand marks when the script names a brand | Tested: visa, mastercard and apple all return 200. Available does not mean allowed: check brand guidelines. Decoded default is generic, no logos |
| [SVG Repo](https://www.svgrepo.com/page/licensing/) | **Mixed per icon**: its own licence, CC0, MIT/GPL/OFL, CC BY/BY-SA/**BY-NC**, "Logo licence" | Last resort for odd objects | Licence differs per icon. Logos give no rights. GPL items carry obligations. Read each page |
| Official brand kits / press pages | Brand terms | When a logo is truly needed | Already covered by `motion-graphics/references/research-and-assets.md` |

Icons are **glyphs, not illustrations**. A satellite icon is fine in a caption chip. It is not the hero
object. The hero object is drawn in code from references.

## 4. 3D models and textures

| Source | Licence | Key | Tested | Notes |
|---|---|---|---|---|
| [Poly Haven API](https://api.polyhaven.com) | CC0 assets | none | `assets?t=models&c=electronics` gave 32 models (circuit_board, digital_wrist_watch, classic_laptop, television…). `info/circuit_board`: 2590 downloads | Also on the Blender MCP (`search_assets`). The API itself asks commercial *integrations* to talk to them first. Downloading assets for our video is fine |
| [ambientCG API](https://ambientcg.com/api/v2/full_json) | CC0 | none | `type=Material&q=metal` gave 215 (Metal064…). `q=circuit` gave 0 | PBR textures for R3F (brushed metal, plastic, PCB-like) |
| [Sketchfab](https://sketchfab.com/developers/data-api/v3) | per model: CC0, CC BY, BY-SA, **BY-NC**, editorial, store | search keyless; **download needs OAuth (account)** | `q=satellite&downloadable=true&license=by` gave CC Attribution models. `q=credit card&license=cc0` gave 0 | Filter with `license=cc0` or `by`. "Editorial" and NC are not usable. Account means ask the owner first |
| NASA 3D Resources ([GitHub](https://github.com/nasa/NASA-3D-Resources), [site](https://science.nasa.gov/3d-resources/)) | NASA media guidelines | none | not called | Spacecraft GLB/OBJ. Accuracy varies by model |
| [Smithsonian 3D](https://3d.si.edu) | CC0 where marked | none | Commons search turned up CC0 "Morse telegraph key" scan textures (Smithsonian) | Historical objects scanned to museum quality |

For Decoded, 3D is mainly **reference** (turn it, then draw the silhouette flat) or an R3F hero shot
when the owner wants depth. A real model also catches proportion errors in a code drawing.

## 5. Stock video, and when footage beats drawing

Sources: Pexels and Pixabay video APIs (key needed, terms as above), NASA library (`media_type=video`,
public domain, e.g. launches, Earth from the ISS), [Coverr](https://coverr.co/license) (free commercial
use, no credit, but no Content ID claims and no resale. Its API has a free demo tier that requires
credit. Its library mixes in AI clips, flagged `is_ai_generated`).

Footage beats drawing only when **reality is the point**: proving the thing exists (a real launch, a real
phone unlocking in the dark), a 1-2 s grounding shot before the flat world takes over, or real physics
that is hard to fake (a liquid, a flame). Keep it short, grade it into the palette (duotone or
desaturate), and never let a stock clip carry the explanation. It must not show an identifiable person
"endorsing" anything, a readable brand, or a screen with someone else's UI.

## 6. AI image generation (last resort)

| Option | Cost | Output rights | Fit |
|---|---|---|---|
| FLUX.1 [schnell] run locally | free (needs GPU) | Apache-2.0 weights. Outputs are yours | Fine for textures and backdrops. Weak at exact parts |
| SDXL plus a style LoRA, run locally | free | CreativeML OpenRAIL++-M: outputs usable, with use restrictions | Can lock a flat style with a LoRA. Accuracy still poor |
| Recraft (vector output) | **paid plan only** | Free plan: images are public, owned by Recraft, **no commercial use** ([docs](https://www.recraft.ai/docs/plans-and-billing/commercial-rights-ownership-and-copyright)) | Best at flat vector style, if the owner pays |
| Hosted generators already connected (various MCPs) | credits | per provider terms | Each call spends credits: ask first |

Risks:
1. **Wrong technical detail.** Extra coils, impossible optics, invented chips. That breaks the
   real-object accuracy bar and the "no wrong facts" rule.
2. **Style drift** between shots.
3. **No copyright** in purely AI output in the US, so anyone can reuse it.
4. YouTube requires an **altered or synthetic content disclosure** for realistic content
   ([help](https://support.google.com/youtube/answer/14328491)). Flat illustrations are not
   "realistic", but realistic AI photos are.
5. Mass-produced AI content counts against monetisation under YouTube's inauthentic-content rules.

Use AI only for textures, abstract backdrops or a mood frame. Never for the object being explained, and
never for logos.

## 7. Reference for accuracy (images we look at, never show)

Before drawing any object, gather 3-6 references and keep them in `videos/<slug>/ref/` with a
`ref-sources.md` that lists the URLs and "reference only".

1. **Teardowns**: iFixit guide photos, Commons teardown photos (the opened-card antenna and the dot
   projector photo above), teardown videos (watch, screenshot for private reference only).
2. **Patents**: the drawing shows the layout and the text names the parts. Read the "detailed
   description" for numbers (dot count, coil turns, frequencies).
3. **Regulatory filings**: FCC ID internal photos ([fcc.gov/oet/ea/fccid](https://www.fcc.gov/oet/ea/fccid))
   for radios, readers and phones. Many devices have public internal photos.
4. **Datasheets and standards summaries**: the chip maker's datasheet (antenna class, sizes, 13.56 MHz),
   and ISO/IEC 14443 summaries for card antenna classes. Use them for exact dimensions.
5. **Official product pages and support docs** for the shipped product (which generation has which part).
6. **Museum objects** (Smithsonian, Met) for historical beats.

Accuracy checklist per object: part count, part order (front to back), proportions measured from a photo
(ratios, not guesses), colour of the real material, what moves and what doesn't, and one thing a
specialist would check (e.g. coil turns hug the card edge; the chip module sits at ISO contact position).

## 8. Keyword expansion (how to ask)

Build three query tiers per beat before calling anything:

| Tier | Source of words | Dot projector example | Card coil example | GPS example |
|---|---|---|---|---|
| 1. Engineer's name | Wikipedia article plus infobox, the patent title | "structured light projector", "TrueDepth camera", "flood illuminator" | "antenna coil", "card inlay", "dual-interface chip module" | "GPS Block IIIA", "GPS IIF", "rubidium atomic frequency standard" |
| 2. Part, component, standard | patent claims, datasheet | "VCSEL array", "diffractive optical element" | "ISO/IEC 14443", "13.56 MHz loop antenna", "RFID inlay" | "L-band antenna array", "navigation payload" |
| 3. Context | teardown and museum language | "iPhone X teardown dot projector" | "contactless card opened", "card x-ray" | "GPS III Buckley", "GPS satellite launch" |

Tactics:
- Quote exact phrases (`"dot projector"`). Add the maker or product generation. Drop words that mean
  something else (a bare "dot" matched a TV soap-opera uniform in testing).
- Ask "who built or operates it?" and search **that** owner's archive (GPS: Space Force/gps.gov photos
  via Commons, not NASA).
- From the first good patent, copy its CPC class and the "similar documents" list to find sibling drawings.
- From the first good Commons file, open its **categories** and browse sideways.
- Museum terms differ from everyday words: "telegraph key", not "morse machine". "Patent model" is a
  goldmine at the Smithsonian.
- Try the local-language word for regional objects. Try the obsolete name for old tech.

## 9. Decision tree (per beat)

```
What must the viewer SEE in this beat?
├─ A brand/logo named by the voice? ── official kit / Simple Icons + brand rules ── else generic shape (Decoded default)
├─ An abstract idea (time, signal, data)? ── DRAW in code (no sourcing)
├─ A real object or its insides?
│    ├─ Gather 3-6 REFERENCES (section 7) ── always
│    ├─ Can a flat 2.5D code drawing show it accurately? ── yes → DRAW from refs (default)
│    ├─ Is it a public-domain line drawing that fits (US patent fig, NASA diagram)? → SOURCE, restyle colours only
│    ├─ Does depth/rotation sell it (exploded view, orbit)? → 3D: CC0 model (Poly Haven/Smithsonian/NASA) or build in R3F from refs
│    └─ Is "this is real" the point (launch, real device)? → PHOTO/FOOTAGE ≤2 s, PD/CC0/CC BY or stock licence, graded to palette
├─ A texture or backdrop (metal, PCB, stars, clouds)? ── CC0 texture (ambientCG/Poly Haven/NASA) → else generate locally
└─ Nothing passes the sheet after 3 query tiers? ── DRAW from references. Never ship a generic placeholder; tell the owner what was missing
```

## 10. Pipeline: search → look → score → ask → log

1. **Shot list first.** For each beat, write one line: "viewer must see: <object/part>, <view>, <state>".
2. **Queries.** Three tiers per beat (section 8), 2-4 queries in total.
3. **Hunt.** `python -I asset_hunt.py videos/<slug>/assets/hunt/<beat> "q1" "q2" "q3"` writes
   `manifest.json` and `contact.jpg` (thumbnails only, in memory, then one sheet).
4. **Look.** The agent opens `contact.jpg` with the Read tool and **actually views it**. For every tile
   it fills in the manifest:
   - `relevance` 0-2 (0 wrong object, 1 related, 2 exactly the part or view needed)
   - `quality` 0-2 (0 under 1000 px or blurry or watermarked, 1 usable as reference, 2 clean and high-res)
   - `licence_ok` true/false (section 1; red labels on the sheet are NC/ND)
   - `verdict`: `use` / `reference` / `reject`, plus a short `note`
   Keep only relevance 2 and quality 2 or better for on-screen use. Relevance 2 alone is enough for reference.
5. **Confirm.** Open the file page of each `use` pick and re-read the licence and author there. Check for
   a watermark, a visible brand or a person.
6. **Ask.** Message the owner: "Want to download N files: <name, source, size, licence>. OK?" Download
   only after a yes, into `assets/raw/`, at the original resolution.
7. **Log.** Add one row per file to `videos/<slug>/assets-licence.md` (same table as the past three shorts):

```
| Asset | File | Source | Licence / credit | Notes |
| Opened contactless card (antenna) – reference only | ref/card-antenna.jpg | https://commons.wikimedia.org/wiki/File:Contactless_Payment_Card_opened_to_show_RF_antenna.jpg | CC BY-SA 4.0, author per file page | Reference for coil path; not on screen. Checked 2026-12-07 |
| GPS Block IIIA photo | public/gps/block3a.jpg | https://commons.wikimedia.org/wiki/File:GPS_Block_IIIA.jpg | Public domain (US gov) – credit "U.S. Space Force" | On screen 0:12–0:14. Checked 2026-12-07 |
```
   Then write the description credit line, e.g. "Imagery: NASA; U.S. Space Force; <title> by <author>,
   CC BY-SA 4.0 (Wikimedia Commons)".
8. **Gate before render.** Every file under `public/` used by the composition has a row. No NC/ND
   anywhere on screen. Every CC BY/BY-SA has a credit line.

### asset_hunt.py (tested 2026-12-07, Python 3.13 + Pillow 12)

Searches Openverse (commercial+modification filter), Commons (bitmap and drawing only), NASA and
Smithsonian (CC0 media only). Deduplicates Openverse's copies of Commons files. Writes `manifest.json`
with empty verdict fields and a 5-column contact sheet with NC/ND licences in red. `--dry` writes JSON
only. Dry run results: `"telegraph key" "dot projector"` gave 31 candidates (Commons 15, Openverse 10,
Smithsonian 6). `"contactless card antenna" "GPS Block IIIA"` gave 18 relevant ones. Generic
"dot projector" pulled in noise (laundrette uniform, flowers), which is exactly why step 4 exists. The
sheet renderer was self-tested with synthetic tiles (output 1500x340). A re-run of the exact code below
gave 29 candidates (Commons 16, Openverse 9, NASA 4). That run also showed the fail-soft path:
Smithsonian `DEMO_KEY` returned 429, and the script warned and carried on. A full run with thumbnails was not
run, to keep downloads to JSON only. Store it as `shorts-kit/tools/asset_hunt.py`.

```python
"""asset_hunt.py - search several open sources at once, write manifest.json + contact.jpg.
Usage: python -I asset_hunt.py OUTDIR "query one" ["query two" ...] [--dry]
Keys (optional, env, never printed): SI_API_KEY (api.data.gov; falls back to DEMO_KEY)."""
import io, json, os, sys, urllib.parse, urllib.request

UA = "shorts-kit-asset-hunt/0.1 (research)"
N = 8  # results per source per query

def get(url, raw=False):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        data = r.read()
    return data if raw else json.loads(data.decode("utf-8"))

def q(s): return urllib.parse.quote(s)

def openverse(query):
    d = get(f"https://api.openverse.org/v1/images/?q={q(query)}&page_size={N}&license_type=commercial,modification")
    return [dict(source="openverse:" + r["source"], title=r["title"], page=r["foreign_landing_url"],
                 thumb=r.get("thumbnail") or r["url"], full=r["url"], w=r.get("width"), h=r.get("height"),
                 licence=f"CC {r['license'].upper()} {r['license_version']}".replace("CC CC0", "CC0").replace("CC PDM", "PDM"),
                 author=r.get("creator"), attribution=r.get("attribution")) for r in d["results"]]

def commons(query):
    d = get("https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search"
            f"&gsrsearch={q(query + ' filetype:bitmap|drawing')}&gsrnamespace=6&gsrlimit={N}"
            "&prop=imageinfo&iiprop=url|extmetadata|size"
            "&iiextmetadatafilter=LicenseShortName|Artist|AttributionRequired&iiurlwidth=480")
    out = []
    for p in d.get("query", {}).get("pages", {}).values():
        ii = p["imageinfo"][0]; m = ii["extmetadata"]
        out.append(dict(source="commons", title=p["title"], page=ii["descriptionurl"], thumb=ii["thumburl"],
                        full=ii["url"], w=ii["width"], h=ii["height"],
                        licence=m.get("LicenseShortName", {}).get("value", "?"),
                        author=m.get("Artist", {}).get("value", ""),  # HTML; strip before logging
                        attribution=None))
    return out

def nasa(query):
    d = get(f"https://images-api.nasa.gov/search?q={q(query)}&media_type=image&page_size={N}")
    return [dict(source="nasa", title=it["data"][0]["title"],
                 page=f"https://images.nasa.gov/details/{it['data'][0]['nasa_id']}",
                 thumb=it["links"][0]["href"], full=f"https://images-api.nasa.gov/asset/{it['data'][0]['nasa_id']}",
                 w=None, h=None, licence="NASA media (check description for third-party copyright)",
                 author=it["data"][0].get("center"), attribution="NASA")
            for it in d["collection"]["items"][:N]]

def smithsonian(query):
    key = os.environ.get("SI_API_KEY", "DEMO_KEY")
    d = get(f"https://api.si.edu/openaccess/api/v1.0/search?q={q(query)}+AND+online_visual_material:true"
            f"&rows={N}&api_key={key}")
    out = []
    for r in d["response"]["rows"]:
        c = r["content"]["descriptiveNonRepeating"]
        media = [m for m in (c.get("online_media") or {}).get("media", [])
                 if m.get("type") == "Images" and m.get("usage", {}).get("access") == "CC0"]  # per-media CC0
        if media:
            out.append(dict(source="smithsonian:" + r["unitCode"], title=r["title"], page=c.get("record_link"),
                            thumb=media[0].get("thumbnail"), full=media[0].get("content"), w=None, h=None,
                            licence="CC0", author=None, attribution=None))
    return out

SOURCES = [openverse, commons, nasa, smithsonian]

def sheet(cands, thumbs, path, cell=300, cols=5):
    from PIL import Image, ImageDraw
    rows = (len(cands) + cols - 1) // cols
    img = Image.new("RGB", (cols * cell, rows * (cell + 40)), "white"); dr = ImageDraw.Draw(img)
    for i, (c, t) in enumerate(zip(cands, thumbs)):
        x, y = (i % cols) * cell, (i // cols) * (cell + 40)
        if t is not None:
            t.thumbnail((cell - 8, cell - 8)); img.paste(t, (x + 4, y + 4))
        dr.text((x + 4, y + cell + 2), f"#{i} {c['source'][:22]}", fill="black")
        bad = "NC" in c["licence"] or "ND" in c["licence"]
        dr.text((x + 4, y + cell + 18), c["licence"][:40], fill="red" if bad else "darkgreen")
    img.save(path, quality=85)

def main():
    args = [a for a in sys.argv[1:] if a != "--dry"]; dry = "--dry" in sys.argv
    out, queries = args[0], args[1:]
    os.makedirs(out, exist_ok=True)
    cands, seen = [], set()
    for query in queries:
        for src in SOURCES:
            try:
                for c in src(query):
                    key = c["title"].lower().removeprefix("file:").rsplit(".", 1)[0]  # Openverse re-lists Commons
                    if key in seen:
                        continue
                    seen.add(key); c["query"] = query; c["id"] = len(cands); cands.append(c)
            except Exception as e:  # one dead source must not kill the hunt
                print(f"WARN {src.__name__} '{query}': {type(e).__name__}", file=sys.stderr)
    for c in cands:  # filled in by the agent after LOOKING at the sheet
        c.update(relevance=None, quality=None, licence_ok=None, verdict=None, note="")
    with open(os.path.join(out, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(cands, f, indent=1, ensure_ascii=False)
    print(f"{len(cands)} candidates -> {out}/manifest.json")
    if dry:
        return
    from PIL import Image
    thumbs = []
    for c in cands:
        try:
            thumbs.append(Image.open(io.BytesIO(get(c["thumb"], raw=True))).convert("RGB"))
        except Exception:
            thumbs.append(None)
    sheet(cands, thumbs, os.path.join(out, "contact.jpg"))
    print(f"sheet -> {out}/contact.jpg")

if __name__ == "__main__":
    main()
```

Possible extensions, not built: the Met v1.1 and Google Patents figure fetchers (endpoints in section 2),
and the Iconify search for glyph beats. Add them only when a topic needs them.

## 11. Per-topic quick start (for the three shorts already made)

| Topic | On-screen candidates found | Reference set |
|---|---|---|
| GPS | Commons "GPS Block IIIA" (PD), NASA SVS stars, NASA Blue Marble clouds (used in v4) | gps.gov satellite pages, the Block III fact sheet |
| Face ID | US patent figures (flood illuminator plus dot projector, US11783629) | Commons teardown dot-projector photo (BY-SA), iFixit iPhone X teardown (NC: ref only) |
| Bank card | Commons PayPass card (CC0, but shows bank and network marks: crop or avoid) | Commons "opened to show RF antenna" and "IC inlay" (BY-SA), ISO/IEC 14443 antenna class summaries |

## Sources

- https://api.openverse.org/v1/ · https://www.mediawiki.org/wiki/API:Imageinfo · https://meta.wikimedia.org/wiki/User-Agent_policy
- https://images.nasa.gov/docs/images.nasa.gov_api_docs.pdf · https://www.nasa.gov/nasa-brand-center/images-and-media/
- https://www.esa.int/Services/Creative_Commons_Attribution-ShareAlike_3.0_IGO_CC_BY-SA_3.0_IGO_licence · https://www.esa.int/ESA_Multimedia/Copyright_Notice_Images
- https://edan.si.edu/openaccess/apidocs/ · https://metmuseum.github.io/ · https://www.loc.gov/apis/
- https://www.pexels.com/api/documentation/ · https://pixabay.com/api/docs/ · https://pixabay.com/service/license-summary/ · https://unsplash.com/documentation · https://coverr.co/license
- https://www.uspto.gov/terms-use-uspto-websites · https://patents.google.com · https://www.ifixit.com/Info/Licensing · https://www.fcc.gov/oet/ea/fccid
- https://iconify.design/docs/api/ · https://github.com/simple-icons/simple-icons/blob/develop/DISCLAIMER.md · https://www.svgrepo.com/page/licensing/
- https://api.polyhaven.com · https://ambientcg.com/api/v2/full_json · https://sketchfab.com/developers/data-api/v3 · https://github.com/nasa/NASA-3D-Resources · https://3d.si.edu
- https://www.recraft.ai/docs/plans-and-billing/commercial-rights-ownership-and-copyright · https://support.google.com/youtube/answer/14328491
