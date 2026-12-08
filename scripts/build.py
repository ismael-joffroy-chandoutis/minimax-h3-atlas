#!/usr/bin/env python3
"""Render TABLES.md, TABLES.fr.md, MAP.md, MAP.fr.md and SOURCES.md from data/families.json.

Usage: python3 scripts/build.py
The JSON file is the only input. Nothing is fetched.
"""
import json
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
D = json.load(open(os.path.join(ROOT, "data", "families.json"), encoding="utf-8"))
FAM = {f["id"]: f for f in D["families"]}
READ = D["read_date"]
PREV = D.get("previous_read_date", READ)

T = {
    "en": dict(
        tables_title="Tables",
        tables_intro=(
            "One row per origin page, grouped by family. Read on {prev}, completed on {read}. "
            "Dates, licence fields and file sizes come from the Hugging Face API. "
            "Descriptions and memory figures summarise the page; the sentences they rest on are quoted in [SOURCES.md](SOURCES.md).\n\n"
            "- `?` means the page does not say.\n"
            "- `+` after a family name means the family is absent from the starting tree.\n"
            "- Marks of the second reading ({read}, after the first one of {prev}): *new family*; **new** = page created after {prev}; **caught up** = page that existed on {prev} but was missed; **changed** = page of {prev} whose content moved since. Unmarked rows keep the reading of {prev}.\n"
            "- *Type* is our own label. *Licence declared* is the value of the page's licence field, copied as written; it is not a legal reading.\n"
            "- *Weights* counts weight files (.safetensors, .gguf, .pt, .pth, .ckpt, .bin, .sft, .onnx) and their total size.\n"
        ),
        cols="| Family | Page | Type | What the page says | Licence declared | Weights | Memory, as the page states it | Created → last change |",
        mark={"new": "new", "added": "caught up", "changed": "changed", "family": "new family", "gone": "no longer reachable on {d}"},
        none="none declared", files="files", nofiles="no weight file listed", gated="gated",
        notverified="not verified", partly="partly verified", other="not stated",
        map_title="Map",
        map_intro=(
            "Families and the links their own pages state, read on {prev} and completed on {read}. One diagram per branch.\n\n"
            "- Arrows go from parent to child. The label says what the child's page writes about the parent: `base` (built on it), `distilled`, `initialised`, `merged in`, `repacked`.\n"
            "- A dotted arrow labelled `runtime` means the page asks for the parent at run time and states no other link.\n"
            "- An arrow labelled `base_model field` rests on the page's metadata only.\n"
            "- A dashed box has no stated link on the pages we read.\n"
            "- The date under a name is the creation date of the family's earliest page.\n"
            "- A thick blue box is a family that appeared between {prev} and {read}.\n\n"
            "The sentence behind each arrow is in [SOURCES.md](SOURCES.md#relations).\n"
        ),
        overview="Overview", fam="families", pages="pages",
        lab={"built on": "base", "distilled from": "distilled", "initialised from": "initialised",
             "merged with": "merged in", "repack of": "repacked", "needs at runtime": "runtime",
             "base_model field": "base_model field"},
        kinds={},
        notes="Notes", web={}, sub={}, names={}, titles={},
    ),
    "fr": dict(
        tables_title="Tableaux",
        tables_intro=(
            "Une ligne par page d'origine, regroupées par famille. Lecture du {prev}, complétée le {read}. "
            "Les dates, les champs de licence et les tailles de fichiers viennent de l'API de Hugging Face. "
            "Les descriptions et les chiffres de mémoire résument la page ; les phrases sur lesquelles ils reposent sont citées dans [SOURCES.md](SOURCES.md) (en anglais).\n\n"
            "- `?` : la page ne le dit pas.\n"
            "- `+` après un nom de famille : la famille est absente de l'arbre de départ.\n"
            "- Marques de la seconde lecture (le {read}, après celle du {prev}) : *nouvelle famille* ; **nouveau** = page créée après le {prev} ; **rattrapé** = page qui existait le {prev} mais avait été manquée ; **modifié** = page du {prev} dont le contenu a changé depuis. Les lignes sans marque gardent la lecture du {prev}.\n"
            "- *Type* est notre propre étiquette. *Licence déclarée* reprend le champ de licence de la page, tel qu'il est écrit ; ce n'est pas une lecture juridique.\n"
            "- *Poids* compte les fichiers de poids (.safetensors, .gguf, .pt, .pth, .ckpt, .bin, .sft, .onnx) et leur taille totale.\n"
        ),
        cols="| Famille | Page | Type | Ce que dit la page | Licence déclarée | Poids | Mémoire, telle que la page l'écrit | Création → dernière modification |",
        mark={"new": "nouveau", "added": "rattrapé", "changed": "modifié", "family": "nouvelle famille", "gone": "plus accessible le {d}"},
        none="aucune déclarée", files="fichiers", nofiles="aucun fichier de poids listé", gated="accès sur demande",
        notverified="non vérifié", partly="vérifié en partie", other="non précisé",
        map_title="Carte",
        map_intro=(
            "Les familles et les liens que leurs propres pages écrivent, lus le {prev} et complétés le {read}. Un schéma par branche.\n\n"
            "- Les flèches vont du parent à l'enfant. L'étiquette reprend ce que la page de l'enfant écrit du parent : `base` (construit dessus), `distillé`, `initialisé`, `fusionné`, `reconditionné`.\n"
            "- Une flèche pointillée étiquetée `exécution` : la page demande le parent à l'exécution et n'écrit aucun autre lien.\n"
            "- Une flèche étiquetée « champ base_model » ne repose que sur les métadonnées de la page.\n"
            "- Une boîte en tirets n'a aucun lien écrit sur les pages lues.\n"
            "- La date sous un nom est la date de création de la page la plus ancienne de la famille.\n"
            "- Une boîte à trait bleu épais : famille apparue entre le {prev} et le {read}.\n\n"
            "La phrase derrière chaque flèche est dans [SOURCES.md](SOURCES.md#relations) (en anglais).\n"
        ),
        overview="Vue d'ensemble", fam="familles", pages="pages",
        lab={"built on": "base", "distilled from": "distillé", "initialised from": "initialisé",
             "merged with": "fusionné", "repack of": "reconditionné", "needs at runtime": "exécution",
             "base_model field": "champ base_model"},
        kinds={
            "base": "modèle de base", "full fine-tune": "réentraînement complet", "merge": "fusion",
            "distilled few-step model": "modèle distillé peu de pas", "few-step LoRA": "LoRA peu de pas",
            "adapter/LoRA": "adaptateur / LoRA", "control adapter": "adaptateur de contrôle",
            "quantization/repack": "quantification / reconditionnement", "VAE/decoder": "VAE / décodeur",
            "upscaler": "agrandisseur", "training adapter": "adaptateur d'entraînement",
            "world-model checkpoint": "modèle de monde", "dataset-derived LoRA": "LoRA tiré d'un jeu de données",
            "hosted-only": "service hébergé", "other": "non précisé",
        },
        notes="Notes",
        web={"documentation": "documentation", "paper": "article de recherche", "hosted service": "service hébergé",
             "code repository": "dépôt de code", "project page": "page de projet", "blog post": "billet de blog",
             "API record": "fiche d'API", "licence text": "texte de licence", "licence notes": "notes sur la licence",
             "press article": "article de presse"},
        sub={"(GitHub licence field)": "(champ de licence GitHub)", "submitted ": "soumis le ", "created ": "créé le ",
             "first commit ": "premier commit le ", "November 2026": "novembre 2026"},
        names={
            "comfy-org": "Reconditionnement Comfy-Org", "wan2gp-weights": "Poids DeepBeepMeep (Wan2GP)",
            "fal-h3-max": "Famille fal H3 Max", "p-video-2-pro": "Famille P-Video-2-Pro",
            "hedra-physics": "Modèles de physique H3 de Hedra",
            "fused-hybrids": "Checkpoints élagués, fusionnés et hybrides",
            "turbo-conversions": "LoRA turbo convertis et redimensionnés", "fasth3": "Famille FastH3",
            "fastvideo-pika-qad": "QAD FastVideo de Pika H3 Flex", "veda": "Prédicteurs Veda",
            "ptd-taobao": "PTD et PTD + RefAsymOPD (Taobao Content AI)",
            "gguf": "Quantifications GGUF", "nvfp4-int8": "NVFP4, INT4 et INT8 ConvRot",
            "mlx": "Portages MLX (Apple silicon)", "mvwm": "Checkpoints MVWM", "viggle": "Modèles Viggle",
            "alissonerdx": "LoRA Alissonerdx", "akatz": "Character Swap et Person Remover d'akatz-ai",
            "anti-burn": "LoRA H3 Anti-Burn", "jojocodex": "LoRA d'espace et de caméra (Jojocodex)",
            "orbit-crossview": "LoRA de caméra en orbite et en vues croisées",
            "look-loras": "LoRA d'aspect et d'époque", "action-loras": "LoRA d'action et curseurs",
            "fizgig": "Adaptateur d'entraînement Fizgig", "circlestone": "Adaptateur d'entraînement CircleStone",
            "decoders": "Décodeurs H3 distillés", "latent-upscalers": "Adaptateurs et agrandisseurs de latents",
            "encoder-tools": "Outils côté texte",
        },
        titles={
            "article on Hedra (secondary source)": "article sur Hedra (source secondaire)",
            " · full text": " · texte intégral", "blog post on MiniMax H3": "billet de blog sur MiniMax H3",
            "commit history of": "historique des commits de", "Code World Model project page": "Code World Model, page de projet",
            "StreamRender-H3 project page": "StreamRender-H3, page de projet", "(camera controls)": "(contrôles de caméra)",
            ", image to video": ", image vers vidéo", "MiniMax-H3 backend doc": "documentation du backend MiniMax-H3",
            "Pruna docs": "Documentation Pruna", "Pruna API docs": "Documentation d'API Pruna",
            "(prunaai on Replicate)": "(prunaai sur Replicate)", "Q&A About License": "Q&A About License (questions sur la licence)",
        },
    ),
}


def cell(t):
    if t is None or t == "":
        return "?"
    return re.sub(r"\s+", " ", str(t)).replace("|", "\\|").strip()


def fam_name(f, lang):
    if lang == "fr" and f.get("name_fr"):
        return f["name_fr"]
    return T[lang]["names"].get(f["id"], f["name"])


def first_date(f):
    ds = [p.get("created") for p in f["pages"] if p.get("created")]
    return min(ds) if ds else None


def tables(lang):
    L = T[lang]
    out = [f"# {L['tables_title']}\n", L["tables_intro"].format(read=day(READ, lang), prev=day(PREV, lang))]
    for b in D["branches"]:
        fams = [f for f in D["families"] if f["branch"] == b["id"]]
        out.append(f"\n## {b[lang]}\n")
        out.append(L["cols"])
        out.append("|---|---|---|---|---|---|---|---|")
        for f in fams:
            label = f"**{fam_name(f, lang)}**" + ("" if f["in_starting_tree"] else " `+`")
            if f.get("since_previous") == "new":
                label += f"<br>*{L['mark']['family']}*"
            if f["status"] == "not verified":
                label += f"<br>*{L['notverified']}*"
            elif f["status"] == "partly verified":
                label += f"<br>*{L['partly']}*"
            if not f["pages"]:
                note = f.get("note_" + lang) or "?"
                out.append(f"| {label} | ? | ? | {cell(note)} | ? | ? | ? | ? |")
                continue
            for i, p in enumerate(f["pages"]):
                first = label if i == 0 else ""
                if p["kind"] == "hugging-face-model":
                    page = f"[{p['id']}]({p['url']})"
                    if p.get("since_previous"):
                        page = f"**{L['mark'][p['since_previous']]}** " + page
                    if p.get("unreachable_on"):
                        page += f"<br>*{L['mark']['gone'].format(d=p['unreachable_on'])}*"
                    if p.get("publisher_as_written"):
                        page += f"<br>{cell(p['publisher_as_written'])}"
                    kind = p.get("type")
                    kind = (L["kinds"].get(kind, kind) if kind else "?")
                    if kind == "other":
                        kind = L["other"]
                    lic = p.get("licence_declared") or L["none"]
                    if p.get("weight_files"):
                        w = f"{p['weight_files']} {L['files']}<br>{p['weights_gb']:.1f} GB".replace(".", "," if lang == "fr" else ".")
                    else:
                        w = L["nofiles"]
                    if p.get("gated"):
                        w += f"<br>{L['gated']}"
                    mem = p.get("memory_" + lang)
                    dates = f"{p.get('created') or '?'}<br>→ {p.get('last_modified') or '?'}"
                    what = p.get("what_" + lang)
                else:
                    title, pub = cell(p.get("title") or p["url"]), cell(p.get("publisher_as_written") or "")
                    for a, b in sorted(L["titles"].items(), key=lambda x: -len(x[0])):
                        title, pub = title.replace(a, b), pub.replace(a, b)
                    page = f"[{title}]({p['url']})" + (f"<br>{pub}" if pub else "")
                    kind = L["web"].get(p.get("type"), p.get("type") or "?")
                    lic = p.get("licence_as_written_" + lang) or p.get("licence_as_written") or "?"
                    w = p.get("weights_" + lang) or "?"
                    mem = p.get("memory_" + lang)
                    dates = p.get("date_on_page") or "?"
                    for a, b in L["sub"].items():
                        lic, dates = lic.replace(a, b), dates.replace(a, b)
                    what = p.get("what_" + lang)
                out.append(f"| {first} | {page} | {cell(kind)} | {cell(what)} | {cell(lic)} | {w} | {cell(mem)} | {dates} |")
        noted = [f for f in fams if f.get("note_" + lang) and f["pages"]]
        if noted:
            out.append(f"\n{L['notes']}\n")
            for f in noted:
                out.append(f"- **{fam_name(f, lang)}**. {f['note_' + lang]}")
    return "\n".join(out) + "\n"


def nid(fid):
    return "n_" + re.sub(r"[^a-z0-9]", "_", fid)


def node(f, lang):
    d = first_date(f)
    name = fam_name(f, lang).replace('"', "'")
    return f'{nid(f["id"])}["{name}' + (f"<br>{d}" if d else "") + '"]'


def maps(lang):
    L = T[lang]
    out = [f"# {L['map_title']}\n", L["map_intro"].format(read=day(READ, lang), prev=day(PREV, lang))]
    out.append(f"\n## {L['overview']}\n")
    out.append(overview(lang))
    rel_by_child = {}
    for r in D["relations"]:
        rel_by_child.setdefault(r["child"], []).append(r)
    for b in D["branches"]:
        fams = [f for f in D["families"] if f["branch"] == b["id"]]
        out.append(f"\n## {b[lang]}\n")
        lines = ["```mermaid", "flowchart LR"]
        declared, edges, opens = set(), [], []
        for f in fams:
            rels = rel_by_child.get(f["id"], [])
            if f["id"] not in declared:
                lines.append("  " + node(f, lang))
                declared.add(f["id"])
            if not rels and f["id"] != "minimax-h3":
                opens.append(nid(f["id"]))
            for r in rels:
                if r["parent"] not in declared:
                    lines.append("  " + node(FAM[r["parent"]], lang))
                    declared.add(r["parent"])
                lab = L["lab"][r["label"]]
                arrow = "-.->" if r["kind"] == "runtime" else "-->"
                edges.append(f'  {nid(r["parent"])} {arrow}|{lab}| {nid(f["id"])}')
        lines += edges
        lines.append("  classDef root stroke:#FF4400,stroke-width:2px")
        lines.append("  classDef open stroke-dasharray:5 4")
        lines.append("  classDef new stroke:#1f6feb,stroke-width:3px")
        news = [nid(x) for x in declared if FAM[x].get("since_previous") == "new"]
        if news:
            lines.append("  class " + ",".join(sorted(news)) + " new")
        if "minimax-h3" in declared:
            lines.append("  class n_minimax_h3 root")
        if opens:
            lines.append("  class " + ",".join(opens) + " open")
        lines.append("```")
        out.append("\n".join(lines))
    return "\n".join(out) + "\n"


def overview(lang):
    L = T[lang]
    lines = ["```mermaid", "flowchart LR", '  root["MiniMax H3"]']
    for b in D["branches"]:
        if b["id"] == "base":
            continue
        fams = [f for f in D["families"] if f["branch"] == b["id"]]
        np = sum(len(f["pages"]) for f in fams)
        lines.append(f'  b_{b["id"]}["{b[lang]}<br>{len(fams)} {L["fam"]} · {np} {L["pages"]}"]')
        lines.append(f'  root --- b_{b["id"]}')
    lines.append("  classDef root stroke:#FF4400,stroke-width:2px")
    lines.append("  class root root")
    lines.append("```")
    return "\n".join(lines)


def q(text, where, read=None):
    return f'> "{text}" ({where}, read {read or READ})\n'


def sources():
    sp = D["starting_point"]
    out = ["# Sources\n",
           f"Every page read for this atlas, with the fields taken from it and the sentences quoted from it. Pages were read on {PREV}; new, missed and changed pages were read on {READ}, and each page gives its own read date. "
           "Quotes are contiguous fragments copied from the page; line breaks inside a quote are replaced by spaces. "
           "A Hugging Face page is pinned to the revision that was read, so each quote can be checked against that exact version.\n",
           "## Starting point\n",
           f"- Post by {sp['author']}: <{sp['url']}>, posted {sp['posted']}.",
           f"- Text of the post: \"{sp['text']}\".",
           f"- Printed on the image: \"{sp['counts_printed_on_image']}\".",
           "- The image is not reproduced in this repository.\n"]
    for b in D["branches"]:
        out.append(f"\n## {b['en']}\n")
        for f in [f for f in D["families"] if f["branch"] == b["id"]]:
            out.append(f"\n### {f['name']}\n")
            if f["in_starting_tree"]:
                out.append(f"- Label in the starting tree: \"{f['starting_tree_label']}\".")
            else:
                out.append("- Not in the starting tree.")
            out.append(f"- Status: {f['status']}.")
            if f.get("note_en"):
                out.append(f"- Note: {f['note_en']}")
            out.append("")
            for p in f["pages"]:
                if p["kind"] == "hugging-face-model":
                    out.append(f"#### {p['id']}\n")
                    rev = p.get("revision")
                    out.append(f"- Page: <{p['url']}>" + (f" · revision read: [{rev[:10]}]({p['url']}/blob/{rev}/README.md)" if rev else "") + f" · read {p.get('read', PREV)}" + (f" · {T['en']['mark'][p['since_previous']]} since {PREV}" if p.get('since_previous') else ""))
                    out.append(f"- Created {p.get('created')}, last change {p.get('last_modified')}.")
                    lf = ", ".join(p["licence_files"]) if p.get("licence_files") else "none listed"
                    out.append(f"- Licence fields: `license: {p.get('licence_field')}`, `license_name: {p.get('licence_name_field')}`. Licence files in the repository: {lf}.")
                    bm = p.get("base_model_field")
                    if bm:
                        bm = bm if isinstance(bm, str) else ", ".join(bm)
                        rel = p.get("base_model_relation_field")
                        out.append(f"- `base_model` field: {bm}" + (f" (`base_model_relation: {rel}`)" if rel else "") + ".")
                    else:
                        out.append("- `base_model` field: empty.")
                    if p.get("weight_files"):
                        big = "; ".join(f"`{n}` {s} GB" for n, s in p.get("largest_files", [])[:4])
                        out.append(f"- Weight files: {p['weight_files']}, {p['weights_gb']} GB in total. Largest: {big}.")
                    else:
                        out.append("- Weight files: none listed by the API.")
                    out.append(f"- Access: {'gated' if p.get('gated') else 'open'}. Downloads counted by Hugging Face on the read date: {p.get('downloads_at_read')}.")
                    if not p.get("card_read"):
                        out.append("- Model card: not read.\n")
                        continue
                    if p.get("variants"):
                        out.append("- Variants named: " + "; ".join(cell(v) for v in p["variants"]) + ".")
                    if p.get("links"):
                        out.append("- Links on the page: " + ", ".join(f"<{u}>" for u in p["links"]) + ".")
                    out.append("")
                    where = f"{p['id']} model card"
                    for k, lab in (("speed_en", "Speed, as the page states it"), ("settings_en", "Settings, as the page gives them")):
                        if p.get(k):
                            out.append(f"- {lab}: {cell(p[k])}")
                    if p.get("tasks"):
                        out.append("- Tasks: " + "; ".join(cell(t) for t in p["tasks"]) + ".")
                    if p.get("examples"):
                        out.append("- Examples and workflows: " + ", ".join(f"<{u}>" for u in p["examples"]) + ".")
                    if p.get("uncensored"):
                        out.append("- The page presents the release as uncensored or adult.")
                    out.append("")
                    for k, lab in (("memory", "Memory and hardware"), ("steps", "Sampling steps"), ("licence", "Licence, in the body of the page"),
                                   ("training_only", "Use restricted to training"), ("status", "Release status")):
                        if p.get("quotes", {}).get(k):
                            out.append(f"{lab}:\n")
                            out.append(q(p["quotes"][k], where, p.get("read")))
                    for r in p.get("relations", []):
                        if r.get("quote"):
                            out.append(f"Relation, {r['type']} · {cell(r['parent'])}:\n")
                            out.append(q(r["quote"], where, p.get("read")))
                    if p.get("notes"):
                        out.append("Reading notes:\n")
                        for n in p["notes"]:
                            out.append(f"- {cell(n)}")
                        out.append("")
                else:
                    out.append(f"#### {cell(p.get('title') or p['url'])}\n")
                    out.append(f"- Page: <{p['url']}> · read {p.get('read', READ)}.")
                    if p.get("date_on_page"):
                        out.append(f"- Date on the page: {p['date_on_page']}.")
                    out.append("")
                    for x in p.get("quotes_list", []):
                        out.append(f"{x['about']}:\n")
                        out.append(q(x["quote"], cell(p.get("title") or p["url"])))
                    if p.get("notes"):
                        out.append("Reading notes:\n")
                        for n in p["notes"]:
                            out.append(f"- {cell(n)}")
                        out.append("")
    out.append("\n## Relations\n")
    out.append("One line per arrow of the map: parent, child, and the evidence. `card` is a sentence of the child's Hugging Face page and `page` a sentence of a web page of the child, both quoted above under that page; `metadata` is the `base_model` field.\n")
    out.append("| Parent | Child | Arrow | Evidence |")
    out.append("|---|---|---|---|")
    for r in sorted(D["relations"], key=lambda r: (FAM[r["child"]]["branch"], r["child"], r["parent"])):
        ev = []
        for e in r["evidence"]:
            s = f"{e['page']}: {e['source']}, {e['type']}"
            if s not in ev:
                ev.append(s)
        out.append(f"| {FAM[r['parent']]['name']} | {FAM[r['child']]['name']} | {r['label']} | {cell('; '.join(ev))} |")
    return "\n".join(out) + "\n"

MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet", "août", "septembre", "octobre", "novembre", "décembre"]
MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]


def day(iso, lang):
    y, m, d = iso.split("-")
    return f"{int(d)} {MOIS[int(m) - 1]} {y}" if lang == "fr" else f"{int(d)} {MONTHS[int(m) - 1]} {y}"


TASKS_FR = {
    "ref2va (omni-reference)": "ref2va (omni-référence)", "t2va": "t2va (texte)", "i2va (first frame)": "i2va (première image)",
    "fl2va (first and last frame)": "fl2va (première et dernière image)", "image": "image", "other": "autre",
    "audio reference": "référence audio", "video edit": "retouche vidéo", "other (last-frame-only L2VA)": "autre (L2VA, dernière image seule)",
    "i2va (first frame, required)": "i2va (première image obligatoire)", "fl2va (last frame optional)": "fl2va (dernière image facultative)",
    "other (motion continuity repair for dynamic scenes; the card does not list H3 tasks)": "autre (réparation de la continuité du mouvement ; la carte ne liste pas les tâches H3)",
    "other (image editing with 1 to 8 input images)": "autre (retouche d'image depuis 1 à 8 images)",
    "other (prompt enhancement for H3)": "autre (enrichissement de consigne pour H3)",
    "other (prompt expansion for the image model, per tags)": "autre (développement de consigne pour le modèle d'image, d'après les étiquettes)",
    "other (bridge between two clips, extend, face and hand refinement, audio-only TTS, V2V ControlNet)": "autre (pont entre deux plans, prolongation, reprise des visages et des mains, synthèse vocale seule, ControlNet vidéo vers vidéo)",
    "other (mixed-resolution video sampling; task coverage not stated)": "autre (échantillonnage vidéo à résolution mixte ; tâches non précisées)",
}


NEWS = {
    "en": dict(title="New since {prev}", intro=(
        "What appeared or moved on Hugging Face between the first reading ({prev}) and the second ({read}). "
        "{fam_new} new families ({fam_old} → {fam_all}); {n_new} pages created after {prev}, {n_added} pages that existed on {prev} but were missed, "
        "{n_changed} pages of {prev} whose content changed, {n_gone} pages no longer reachable. "
        "Every row is detailed, with its quotes, in [SOURCES.md](SOURCES.md); the full tables are in [TABLES.md](TABLES.md).\n"),
        newfam="New families", pages="Pages", created="created", mem="Memory", speed="Speed", tasks="Tasks",
        lic="Licence declared", unc="presented as uncensored or adult", changed="Pages of {prev} that changed",
        gone="Pages of {prev} no longer reachable", last="last change", kinds={}),
    "fr": dict(title="Nouveautés depuis le {prev}", intro=(
        "Ce qui est apparu ou a bougé sur Hugging Face entre la première lecture ({prev}) et la seconde ({read}). "
        "{fam_new} familles nouvelles ({fam_old} → {fam_all}) ; {n_new} pages créées après le {prev}, {n_added} pages qui existaient le {prev} mais avaient été manquées, "
        "{n_changed} pages du {prev} dont le contenu a changé, {n_gone} pages devenues inaccessibles. "
        "Chaque ligne est détaillée, avec ses citations, dans [SOURCES.md](SOURCES.md) (en anglais) ; les tableaux complets sont dans [TABLES.fr.md](TABLES.fr.md).\n"),
        newfam="Familles nouvelles", pages="Pages", created="créée le", mem="Mémoire", speed="Vitesse", tasks="Tâches",
        lic="Licence déclarée", unc="présentée comme non censurée ou pour adultes", changed="Pages du {prev} qui ont changé",
        gone="Pages du {prev} devenues inaccessibles", last="dernière modification", kinds=None),
}


def news(lang):
    L, M = NEWS[lang], T[lang]
    kinds = M["kinds"]
    fams = D["families"]
    pages = [(f, p) for f in fams for p in f["pages"]]
    c = {k: sum(1 for _, p in pages if p.get("since_previous") == k) for k in ("new", "added", "changed")}
    fam_new = [f for f in fams if f.get("since_previous") == "new"]
    out = [f"# {L['title'].format(prev=day(PREV, lang))}\n", L["intro"].format(
        prev=day(PREV, lang), read=day(READ, lang), fam_new=len(fam_new), fam_old=len(fams) - len(fam_new), fam_all=len(fams),
        n_new=c["new"], n_added=c["added"], n_changed=c["changed"], n_gone=sum(1 for _, p in pages if p.get("unreachable_on")))]
    for b in D["branches"]:
        rows = [(f, p) for f, p in pages if f["branch"] == b["id"] and p.get("since_previous") in ("new", "added")]
        if not rows:
            continue
        out.append(f"\n## {b[lang]}\n")
        nf = [f for f in fam_new if f["branch"] == b["id"]]
        if nf:
            out.append(f"{L['newfam']} : " if lang == "fr" else f"{L['newfam']}: ")
            out[-1] += ", ".join(f"**{fam_name(f, lang)}**" for f in nf) + ".\n"
        for f, p in sorted(rows, key=lambda x: (x[1].get("created") or ""), reverse=True):
            kind = p.get("type") or "other"
            kind = kinds.get(kind, kind) if lang == "fr" else kind
            if kind == "other":
                kind = M["other"]
            head = f"- **{M['mark'][p['since_previous']]}** · [{p['id']}]({p['url']}) · {fam_name(f, lang)} · {cell(kind)} · {L['created']} {p.get('created') or '?'}"
            out.append(head)
            what = p.get("what_" + lang)
            if what:
                out.append(f"  {cell(what)}")
            extra = []
            if p.get("memory_" + lang):
                extra.append(f"{L['mem']} : {cell(p['memory_' + lang])}" if lang == "fr" else f"{L['mem']}: {cell(p['memory_' + lang])}")
            if p.get("speed_" + lang):
                extra.append(f"{L['speed']} : {cell(p['speed_' + lang])}" if lang == "fr" else f"{L['speed']}: {cell(p['speed_' + lang])}")
            if p.get("tasks"):
                extra.append((f"{L['tasks']} : " if lang == "fr" else f"{L['tasks']}: ") + ", ".join(cell(TASKS_FR.get(t, t) if lang == "fr" else t) for t in p["tasks"]))
            lic = p.get("licence_declared") or M["none"]
            extra.append((f"{L['lic']} : " if lang == "fr" else f"{L['lic']}: ") + f"`{lic}`")
            if p.get("uncensored"):
                extra.append(f"*{L['unc']}*")
            for e in extra:
                out.append(f"  - {e}")
    ch = [(f, p) for f, p in pages if p.get("since_previous") == "changed"]
    if ch:
        out.append(f"\n## {L['changed'].format(prev=day(PREV, lang))}\n")
        for f, p in sorted(ch, key=lambda x: x[1]["id"].lower()):
            out.append(f"- [{p['id']}]({p['url']}) · {fam_name(f, lang)} · {L['last']} {p.get('last_modified') or '?'}" + (f" : {cell(p.get('what_' + lang))}" if lang == "fr" and p.get('what_fr') else (f": {cell(p.get('what_en'))}" if p.get('what_en') else "")))
    gone = [(f, p) for f, p in pages if p.get("unreachable_on")]
    if gone:
        out.append(f"\n## {L['gone'].format(prev=day(PREV, lang))}\n")
        for f, p in gone:
            out.append(f"- [{p['id']}]({p['url']}) · {fam_name(f, lang)}")
    return "\n".join(out) + "\n"


def stats():
    fams = D["families"]
    pages = [p for f in fams for p in f["pages"]]
    hf = [p for p in pages if p["kind"] == "hugging-face-model"]
    lic = {}
    for p in hf:
        k = p.get("licence_declared") or "none declared"
        lic[k] = lic.get(k, 0) + 1
    return dict(
        families=len(fams), in_tree=sum(1 for f in fams if f["in_starting_tree"]),
        added=sum(1 for f in fams if not f["in_starting_tree"]),
        not_verified=[f["name"] for f in fams if f["status"] == "not verified"],
        partly=[f["name"] for f in fams if f["status"] == "partly verified"],
        pages=len(pages), hf_pages=len(hf), web_pages=len(pages) - len(hf),
        weights_gb=round(sum(p.get("weights_gb") or 0 for p in hf), 1),
        licence_declared=dict(sorted(lic.items(), key=lambda x: -x[1])),
        relations=len(D["relations"]),
        with_memory=sum(1 for p in hf if p.get("quotes", {}).get("memory")),
        since_previous={k: sum(1 for p in pages if p.get("since_previous") == k) for k in ("new", "added", "changed")},
        families_new=sum(1 for f in fams if f.get("since_previous") == "new"),
        unreachable=sum(1 for p in pages if p.get("unreachable_on")),
    )


if __name__ == "__main__":
    w = lambda name, text: open(os.path.join(ROOT, name), "w", encoding="utf-8").write(text)
    w("TABLES.md", tables("en"))
    w("TABLES.fr.md", tables("fr"))
    w("MAP.md", maps("en"))
    w("MAP.fr.md", maps("fr"))
    w("SOURCES.md", sources())
    w("NEWS.md", news("en"))
    w("NOUVEAUTES.fr.md", news("fr"))
    print(json.dumps(stats(), indent=1, ensure_ascii=False))
