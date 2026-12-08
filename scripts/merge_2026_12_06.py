#!/usr/bin/env python3
"""Merge the pages read on 6 December 2026 into data/families.json.

Usage: python3 scripts/merge_2026_12_06.py WORK_DIR

WORK_DIR holds the reading of 6 December 2026:
  api/<owner>__<name>.json      Hugging Face API fields of each page (fetch_hf.py format)
  batches/batch-N.json          the 200 repositories read, with `cat`: new (created after
                                11 November), added (existed on 11 November but missed),
                                changed (page of the November atlas whose revision moved)
  pages/batch-N.json            what was read on each card (reader output)

Every merged page carries `since_previous`: `new`, `added` or `changed`.
A family created on 6 December carries `since_previous: "new"`.
Run once, on the data file of 11 November. Then run build.py.
"""
import collections
import glob
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PATH = os.path.join(ROOT, "data", "families.json")
WORK = sys.argv[1]
D = json.load(open(PATH, encoding="utf-8"))
if D["read_date"] != "2026-11-11":
    sys.exit("data/families.json is not the 11 November version; nothing done")
READ = "2026-12-06"

# Families the readers created twice under two names, or that belong to a family already on the map.
REMAP = {
    "rediverse-h3": "rediverse", "rediverse-pika": "rediverse",
    "olivia-sulphur-10eros": "oliviarossi-merges", "oliviarossi-triprism": "oliviarossi-merges",
    "sexgod1979-loras": "sexgod1979", "pinkcherry": "sexgod1979", "naughtytimes": "sexgod1979",
    "playtime-age-slider": "playtime-ai", "playtime-megan-fox": "playtime-ai", "playtime-sydney-sweeney": "playtime-ai",
    "heretic-h3-prompt-rewriter": "encoder-tools",
    "simpletuner-h3-domokun": "simpletuner-h3-image",
}
PAGE_FAMILY = {"kabachuha/ReDiverse-Pika-H3-Flex-Comfy": "rediverse"}
NEW_NAMES = {
    "rediverse": ("ReDiverse", "ReDiverse", "speed"),
    "oliviarossi-merges": ("OliviaRossi merges", "Fusions d'OliviaRossi", "general"),
    "sexgod1979": ("SexGod1979 fine-tunes and LoRAs", "Réentraînements et LoRA de SexGod1979", "style"),
    "playtime-ai": ("Playtime-AI LoRAs", "LoRA de Playtime-AI", "style"),
    "simpletuner-h3-image": ("SimpleTuner H3-Image LoRAs", "LoRA H3-Image de SimpleTuner", "image"),
}
PAGE_KEYS = ("publisher_as_written", "type", "what_en", "what_fr", "variants", "memory_en", "memory_fr",
             "speed_en", "speed_fr", "settings_en", "tasks", "examples", "quotes", "relations", "links",
             "notes", "uncensored")
API_DROP = ("all_weight_files", "likes_at_read")

fam = {f["id"]: f for f in D["families"]}
where = {p["id"]: f["id"] for f in D["families"] for p in f["pages"] if p["kind"] == "hugging-face-model"}

recs = []
for bp in sorted(glob.glob(os.path.join(WORK, "batches", "batch-*.json"))):
    cat = {x["id"]: x["cat"] for x in json.load(open(bp, encoding="utf-8"))}
    for r in json.load(open(bp.replace("batches", "pages"), encoding="utf-8")):
        r["_cat"] = cat[r["id"]]
        recs.append(r)
assert len(recs) == len({r["id"] for r in recs}), "a repository was read twice"

created_families = []
counts = collections.Counter()
for r in recs:
    api = json.load(open(os.path.join(WORK, "api", r["id"].replace("/", "__") + ".json"), encoding="utf-8"))
    page = {k: v for k, v in api.items() if k not in API_DROP}
    page["read"] = READ
    page["card_read"] = not r.get("card_empty")
    for k in PAGE_KEYS:
        if k in r:
            page[k] = r[k]
    page["since_previous"] = r["_cat"]
    counts[r["_cat"]] += 1
    if r["_cat"] == "changed" and r["id"] in where:
        f = fam[where[r["id"]]]
        f["pages"] = [page if p.get("id") == r["id"] else p for p in f["pages"]]
        continue
    fid = PAGE_FAMILY.get(r["id"]) or REMAP.get(r["family_id"], r["family_id"])
    if fid not in fam:
        name_en, name_fr, branch = NEW_NAMES.get(fid, (r.get("family_name_en") or fid, r.get("family_name_fr") or r.get("family_name_en") or fid, r["branch"]))
        fam[fid] = {"id": fid, "name": name_en, "name_fr": name_fr, "branch": branch, "in_starting_tree": False,
                    "starting_tree_label": None, "status": "verified", "since_previous": "new", "pages": []}
        D["families"].append(fam[fid])
        created_families.append(fid)
    fam[fid]["pages"].append(page)
    where[r["id"]] = fid

# A family whose every page has an empty or unavailable card is only partly verified.
for fid in created_families:
    f = fam[fid]
    if not any(p.get("card_read") for p in f["pages"]):
        f["status"] = "partly verified"

# Relations stated by the cards read on 6 December, and base_model fields.
lower = {k.lower(): v for k, v in where.items()}


def resolve(parent):
    s = parent.strip().removeprefix("https://huggingface.co/").strip("/")
    if s.lower() in lower:
        return lower[s.lower()]
    t = s.lower()
    if re.search(r"\btiny\b", t):
        return "h3-tiny"
    if "sulphur" in t:
        return "sulphur-3"
    if "10eros" in t:
        return "tenstrip-10eros"
    if "singularity" in t:
        return "singularity"
    if re.match(r"^(minimaxai/)?minimax[- _]?h3[- _]?image\b", t):
        return "minimax-h3-image"
    if re.match(r"^(minimaxai/)?minimax[- _]?h3\b", t):
        return "fused-hybrids" if "pruned" in t else "minimax-h3"
    return None


rel = {(x["parent"], x["child"]): x for x in D["relations"]}
touched = []
for r in recs:
    child = where[r["id"]]
    found = []
    for x in r.get("relations") or []:
        if x["type"] == "other" or not x.get("quote"):
            continue
        p = resolve(x["parent"])
        if p and p != child:
            found.append((p, {"page": r["id"], "source": "card", "type": x["type"], "quote": x["quote"]}))
    api = json.load(open(os.path.join(WORK, "api", r["id"].replace("/", "__") + ".json"), encoding="utf-8"))
    bm = api.get("base_model_field")
    for b in ([bm] if isinstance(bm, str) else bm or []):
        p = resolve(b)
        if p and p != child:
            found.append((p, {"page": r["id"], "source": "metadata", "type": "base_model", "value": b}))
    for p, ev in found:
        x = rel.setdefault((p, child), {"parent": p, "child": child, "evidence": [], "kind": None, "label": None, "since_previous": "new"})
        if x not in D["relations"]:
            D["relations"].append(x)
        if ev not in x["evidence"]:
            x["evidence"].append(ev)
            if x not in touched:
                touched.append(x)

# Arrows of 11 November that received no new statement keep their label.
for x in touched:
    stated = [e["type"] for e in x["evidence"] if e["source"] in ("card", "page")]
    derived = [t for t in stated if t != "needs at runtime"]
    if derived:
        x["kind"] = "derived"
        top = collections.Counter(derived).most_common()
        x["label"] = top[0][0] if top[0][1] * 2 > len(derived) else "built on"
    elif stated:
        x["kind"], x["label"] = "runtime", "needs at runtime"
    else:
        x["kind"], x["label"] = "metadata", "base_model field"

D["previous_read_date"] = D["read_date"]
D["read_date"] = READ
json.dump(D, open(PATH, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps({"pages merged": dict(counts), "families created": len(created_families),
                  "families": len(D["families"]), "relations": len(D["relations"]),
                  "relations new": sum(1 for x in D["relations"] if x.get("since_previous") == "new")}, indent=1))
