"""asset_hunt.py - search several open image sources at once; write manifest.json + a numbered contact.jpg.
venv: audio (needs Pillow for the contact sheet; --dry runs on any Python 3.9+ stdlib)

Usage:
  python -I asset_hunt.py OUTDIR "query one" ["query two" ...] [--limit 8] [--polyhaven] [--dry]
  python -I asset_hunt.py --selftest

Sources: Wikimedia Commons (bitmap + drawing only), Openverse (commercial + modification filter),
NASA Image Library, Smithsonian Open Access (CC0 media only), Poly Haven (CC0 3D models, only with --polyhaven).
Key (optional, env, never printed): SMITHSONIAN_API_KEY (an api.data.gov key). Without it DEMO_KEY is used,
which allows only a handful of calls; the hunt warns and carries on.

Every candidate gets "use": ok | credit | credit+SA | reference only | check page (see assets.md section 1).
"reference only" (NC/ND) tiles are red on the sheet and may never go on screen. Thumbnails are fetched into
memory for the sheet only; nothing at full resolution is downloaded (that needs the owner's OK).
"""
import io, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request

UA = "shorts-kit-asset-hunt/1.0 (private research tool; python-urllib)"  # Wikimedia asks for a descriptive UA


def get(url, raw=False):
    req = urllib.request.Request(url, headers={"User-Agent": UA})
    for attempt in (1, 2):  # one retry: Openverse returns a 504 now and then
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                data = r.read()
            break
        except urllib.error.HTTPError as e:
            if attempt == 2 or e.code < 500:
                raise
            time.sleep(3)
    return data if raw else json.loads(data.decode("utf-8"))


def q(s):
    return urllib.parse.quote(s)


def strip_html(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s or "")).strip()


def use_class(lic):
    """What the licence allows on screen in a monetised short."""
    L = (lic or "").upper().replace("-", " ")
    if not L or L == "?":
        return "check page"
    if re.search(r"\bNC\b|\bND\b|NONCOMMERCIAL|NODERIV", L):
        return "reference only"
    if re.search(r"CC0|PUBLIC DOMAIN|\bPDM\b|\bPD\b|NASA|US GOV", L):
        return "ok"
    if re.search(r"\bSA\b", L):
        return "credit+SA"
    if re.search(r"\bBY\b", L):
        return "credit"
    return "check page"


def openverse(query, n):
    d = get(f"https://api.openverse.org/v1/images/?q={q(query)}&page_size={n}"
            "&license_type=commercial,modification")
    return [dict(source="openverse:" + r["source"], title=r["title"] or "", page=r["foreign_landing_url"],
                 thumb=r.get("thumbnail") or r["url"], full=r["url"], w=r.get("width"), h=r.get("height"),
                 licence=f"CC {r['license'].upper()} {r['license_version'] or ''}".strip()
                 .replace("CC CC0", "CC0").replace("CC PDM", "PDM"),
                 author=r.get("creator") or "", attribution=r.get("attribution") or "")
            for r in d["results"]]


def commons(query, n):
    d = get("https://commons.wikimedia.org/w/api.php?action=query&format=json&generator=search"
            f"&gsrsearch={q(query + ' filetype:bitmap|drawing')}&gsrnamespace=6&gsrlimit={n}"
            "&prop=imageinfo&iiprop=url|extmetadata|size"
            "&iiextmetadatafilter=LicenseShortName|Artist|AttributionRequired&iiurlwidth=480")
    out = []
    for p in d.get("query", {}).get("pages", {}).values():
        if not p.get("imageinfo"):
            continue
        ii = p["imageinfo"][0]; m = ii.get("extmetadata", {})
        out.append(dict(source="commons", title=p["title"], page=ii["descriptionurl"],
                        thumb=ii.get("thumburl") or ii["url"], full=ii["url"], w=ii.get("width"), h=ii.get("height"),
                        licence=m.get("LicenseShortName", {}).get("value", "?"),
                        author=strip_html(m.get("Artist", {}).get("value", "")), attribution=""))
    return out


def nasa(query, n):
    d = get(f"https://images-api.nasa.gov/search?q={q(query)}&media_type=image&page_size={n}")
    out = []
    for it in d["collection"]["items"][:n]:
        m = it["data"][0]
        out.append(dict(source="nasa", title=m["title"], page=f"https://images.nasa.gov/details/{m['nasa_id']}",
                        thumb=it["links"][0]["href"], full=f"https://images-api.nasa.gov/asset/{m['nasa_id']}",
                        w=None, h=None, licence="NASA media (check description for third-party copyright)",
                        author=m.get("center") or "", attribution="Imagery: NASA"))
    return out


def smithsonian(query, n):
    key = os.environ.get("SMITHSONIAN_API_KEY") or "DEMO_KEY"
    d = get(f"https://api.si.edu/openaccess/api/v1.0/search?q={q(query)}+AND+online_visual_material:true"
            f"&rows={n}&api_key={key}")
    out = []
    for r in d["response"]["rows"]:
        c = r["content"]["descriptiveNonRepeating"]
        media = [m for m in (c.get("online_media") or {}).get("media", [])
                 if m.get("type") == "Images" and m.get("usage", {}).get("access") == "CC0"]  # per-media, not per-record
        if media:
            out.append(dict(source="smithsonian:" + r.get("unitCode", ""), title=r["title"], page=c.get("record_link"),
                            thumb=media[0].get("thumbnail"), full=media[0].get("content"), w=None, h=None,
                            licence="CC0", author="Smithsonian", attribution=""))
    return out


_PH = {}


def polyhaven(query, n):
    if "models" not in _PH:  # one list call per run; no text search in the API, so match name + tags locally
        _PH["models"] = get("https://api.polyhaven.com/assets?t=models")
    words = [w for w in query.lower().split() if len(w) > 2]
    hits = []
    for aid, a in _PH["models"].items():
        hay = set(re.findall(r"[a-z0-9]+", " ".join([a.get("name", "")] + a.get("tags", []) + a.get("categories", [])).lower()))
        score = sum(w in hay for w in words)  # whole words: "card" must not match "cardboard"
        if score:
            hits.append((score, a.get("download_count", 0), aid, a))
    hits.sort(key=lambda h: (-h[0], -h[1]))
    return [dict(source="polyhaven:model", title=a.get("name", aid), page=f"https://polyhaven.com/a/{aid}",
                 thumb=a.get("thumbnail_url"), full=f"https://polyhaven.com/a/{aid}", w=None, h=None,
                 licence="CC0", author=", ".join(a.get("authors", {})), attribution="")
            for _, _, aid, a in hits[:n]]


def dedup_key(title):
    return title.lower().removeprefix("file:").rsplit(".", 1)[0].strip()  # Openverse re-lists Commons files


def sheet(cands, thumbs, path, cell=300, cols=5):
    from PIL import Image, ImageDraw, ImageFont
    try:
        font = ImageFont.load_default(size=15)
    except TypeError:  # Pillow < 10.1
        font = ImageFont.load_default()
    colour = {"ok": "darkgreen", "credit": "darkorange", "credit+SA": "darkorange",
              "reference only": "red", "check page": "purple"}
    rows = (len(cands) + cols - 1) // cols
    img = Image.new("RGB", (cols * cell, max(1, rows) * (cell + 62)), "white")
    dr = ImageDraw.Draw(img)
    for i, (c, t) in enumerate(zip(cands, thumbs)):
        x, y = (i % cols) * cell, (i // cols) * (cell + 62)
        if t is None:
            dr.rectangle([x + 4, y + 4, x + cell - 4, y + cell - 4], outline="grey")
            dr.text((x + 12, y + cell // 2), "no thumbnail", fill="grey", font=font)
        else:
            t.thumbnail((cell - 8, cell - 8)); img.paste(t, (x + 4, y + 4))
        dr.text((x + 4, y + cell + 2), f"#{c['id']} {c['source'][:26]}", fill="black", font=font)
        dr.text((x + 4, y + cell + 20), c["title"].removeprefix("File:")[:34], fill="black", font=font)
        dr.text((x + 4, y + cell + 38), f"{c['use']}: {c['licence']}"[:36], fill=colour[c["use"]], font=font)
    img.save(path, quality=85)


def _selftest():
    assert use_class("CC BY-NC-SA 3.0") == "reference only"
    assert use_class("CC BY-ND 4.0") == "reference only"
    assert use_class("CC BY-SA 4.0") == "credit+SA"
    assert use_class("CC BY 2.0") == "credit"
    assert use_class("CC0") == use_class("Public domain") == use_class("PDM 1.0") == "ok"
    assert use_class("NASA media (check description for third-party copyright)") == "ok"
    assert use_class("?") == "check page"
    assert dedup_key("File:GPS Block IIIA.jpg") == dedup_key("GPS Block IIIA")
    assert strip_html('<a href="x">Jane</a>  Doe') == "Jane Doe"
    print("selftest OK")


def main():
    argv = sys.argv[1:]
    if "--selftest" in argv:
        return _selftest()
    if not argv or argv[0] in ("-h", "--help"):
        return print(__doc__)
    dry, use_ph, limit = "--dry" in argv, "--polyhaven" in argv, 8
    if "--limit" in argv:
        i = argv.index("--limit"); limit = int(argv[i + 1]); del argv[i:i + 2]
    args = [a for a in argv if a not in ("--dry", "--polyhaven")]
    if len(args) < 2:
        sys.exit("need OUTDIR and at least one query (see --help)")
    out, queries = args[0], args[1:]
    os.makedirs(out, exist_ok=True)
    sources = [commons, openverse, nasa, smithsonian] + ([polyhaven] if use_ph else [])
    cands, seen = [], set()
    for query in queries:
        for src in sources:
            try:
                found = src(query, limit)
            except Exception as e:  # one dead source must not kill the hunt (never print the URL: it may hold a key)
                print(f"WARN {src.__name__} '{query}': {type(e).__name__} {getattr(e, 'code', '')}", file=sys.stderr)
                continue
            for c in found:
                k = dedup_key(c["title"])
                if not k or k in seen:
                    continue
                seen.add(k)
                c.update(id=len(cands) + 1, query=query, use=use_class(c["licence"]))
                if not c["attribution"] and c["use"] in ("credit", "credit+SA"):
                    c["attribution"] = f'"{c["title"].removeprefix("File:").rsplit(".", 1)[0]}" by {c["author"] or "?"}, {c["licence"]}'
                cands.append(c)
            time.sleep(0.3)  # gentle: Commons asks for one request at a time
    for c in cands:  # filled in by the agent after LOOKING at the sheet (assets.md, step 4)
        c.update(relevance=None, quality=None, licence_ok=None, verdict=None, note="")
    with open(os.path.join(out, "manifest.json"), "w", encoding="utf-8") as f:
        json.dump(cands, f, indent=1, ensure_ascii=False)
    by_use = {u: sum(c["use"] == u for c in cands) for u in sorted({c["use"] for c in cands})}
    print(f"{len(cands)} candidates {by_use} -> {os.path.join(out, 'manifest.json')}")
    if dry or not cands:
        return
    from PIL import Image
    thumbs = []
    for c in cands:
        try:
            thumbs.append(Image.open(io.BytesIO(get(c["thumb"], raw=True))).convert("RGB"))
        except Exception:
            thumbs.append(None)
    sheet(cands, thumbs, os.path.join(out, "contact.jpg"))
    print(f"sheet -> {os.path.join(out, 'contact.jpg')} ({sum(t is None for t in thumbs)} missing thumbnails)")


if __name__ == "__main__":
    main()
