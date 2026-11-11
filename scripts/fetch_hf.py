#!/usr/bin/env python3
"""Read the public Hugging Face API for every model page of data/families.json
and print what changed since the recorded read: revision, last change, licence
fields, base_model field, access, weight files.

Usage: python3 scripts/fetch_hf.py [owner/name ...]

Without argument, every Hugging Face page of the data file is read. With
arguments, only those repositories; a repository absent from the data file is
printed in full, which is the starting point of a new row. Nothing is written:
data/families.json is edited by hand, then scripts/build.py renders the tables.
No token is used, so gated or private repositories answer with an error.
"""
import json
import os
import sys
import urllib.error
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA = json.load(open(os.path.join(ROOT, "data", "families.json"), encoding="utf-8"))
WEIGHTS = (".safetensors", ".gguf", ".pt", ".pth", ".ckpt", ".bin", ".sft", ".onnx")
KNOWN = {p["id"]: p for f in DATA["families"] for p in f["pages"] if p["kind"] == "hugging-face-model"}


def read(repo):
    url = f"https://huggingface.co/api/models/{repo}?blobs=true"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "atlas-fetch"}), timeout=60) as r:
            d = json.load(r)
    except urllib.error.HTTPError as e:
        return {"id": repo, "error": f"HTTP {e.code}"}
    except (urllib.error.URLError, TimeoutError) as e:
        return {"id": repo, "error": str(e)}
    card = d.get("cardData") or {}
    files = d.get("siblings") or []
    w = [(s["rfilename"], s.get("size") or 0) for s in files if s["rfilename"].lower().endswith(WEIGHTS)]
    lic, name = card.get("license"), card.get("license_name")
    return {
        "id": repo,
        "revision": d.get("sha"),
        "created": (d.get("createdAt") or "")[:10],
        "last_modified": (d.get("lastModified") or "")[:10],
        "licence_declared": name if (lic == "other" and name) else lic,
        "licence_field": lic,
        "licence_name_field": name,
        "licence_files": [s["rfilename"] for s in files
                          if s["rfilename"].split("/")[-1].upper().startswith(("LICENSE", "LICENCE", "NOTICE"))],
        "base_model_field": card.get("base_model"),
        "base_model_relation_field": card.get("base_model_relation"),
        "gated": d.get("gated"),
        "downloads_at_read": d.get("downloads"),
        "weight_files": len(w),
        "weights_gb": round(sum(size for _, size in w) / 1e9, 2),
        "largest_files": [[n, round(size / 1e9, 2)] for n, size in sorted(w, key=lambda x: -x[1])[:4]],
        "arxiv_tags": [t for t in d.get("tags", []) if t.startswith("arxiv:")],
    }


for repo in sys.argv[1:] or sorted(KNOWN):
    new = read(repo)
    old = KNOWN.get(repo)
    if "error" in new:
        print(f"{repo}: {new['error']}")
    elif old is None:
        print(json.dumps(new, indent=1, ensure_ascii=False))
    else:
        diff = {k: (old.get(k), v) for k, v in new.items()
                if k != "downloads_at_read" and old.get(k) != v}
        if diff:
            print(repo)
            for k, (a, b) in diff.items():
                print(f"  {k}: {a} → {b}")
        else:
            print(f"{repo}: unchanged")
