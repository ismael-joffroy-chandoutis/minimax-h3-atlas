<picture><source media="(prefers-color-scheme: dark)" srcset="banner.svg"><img src="banner-light.svg" alt="MiniMax H3 Atlas" width="100%"></picture>

[English](README.md) · [Français](README.fr.md)

# MiniMax H3 Atlas

A map of what was built on MiniMax H3, the open-weight audio-video model from MiniMax, between late July and 11 November 2026: fine-tunes, LoRAs, distilled models, quantizations, decoders, hosted services. The starting point is the genealogy tree posted by [cocktailpeanut](https://x.com/cocktailpeanut/status/2120324258601570436) on 11 November 2026. The map goes back to the origin page of each family (Hugging Face, GitHub, paper, vendor documentation) and records what that page says: what the family is built on, its licence as written, the weights published, the memory it states, the dates.

<img src="monde.jpg" alt="image-monde" width="100%">

## What it contains

- [`MAP.md`](MAP.md): the map, one diagram per branch, with the links the pages state ([Français](MAP.fr.md)).
- [`TABLES.md`](TABLES.md): one row per page read, grouped by family, with type, description, licence declared, weights, memory and dates ([Français](TABLES.fr.md)).
- [`SOURCES.md`](SOURCES.md): every page read, its revision, and the sentences quoted behind each row and each arrow.
- `data/families.json`: the source data, one entry per family, with its pages and quotes. [`data/SCHEMA.md`](data/SCHEMA.md) describes the format.
- `scripts/`: `build.py` renders the map, the tables and the sources from the JSON; `check_quotes.py` downloads each page again and looks for each quote in it; `fetch_hf.py` reads the Hugging Face API and prints what changed.

## How to read it

- `?`: the page does not say. Nothing is guessed.
- `+` after a family name: the family is absent from the starting tree.
- "not verified": no origin page states the link to H3. "partly verified": some of the pages are gated or do not state that link. The note under the table says which.
- An arrow exists when a page states it: a sentence of the model card, or failing that the `base_model` field. A family with no stated link is drawn with a dashed box.
- The licence column copies the field the page declares. Before any use, read the licence text of each repository: its files are listed in `SOURCES.md`.
- Memory is what the author of the page states, on their own hardware.
- Dates come from the Hugging Face API: creation of the repository and last change.

## What stands out (11 November 2026)

- 68 families, 155 pages read (123 Hugging Face model cards, 32 other pages), 103 links. 53 families carry a name from the starting tree. 15 were added: reference repacks (Comfy-Org, DeepBeepMeep), GGUF, NVFP4 and INT8 quantizations, MLX ports, fused checkpoints, camera, look and action LoRAs, text-side tools.
- The largest branch is acceleration: 19 families and 42 pages of distilled models and few-step LoRAs.
- Of 103 links, 39 are stated as a base, 24 as a run-time dependency, 11 as a repack, 10 as a merge, 8 as a distillation, 5 as an initialisation. 6 rest on the `base_model` field alone, which 19 cards out of 123 leave empty.
- 10 families name the Comfy-Org repack as a parent, 6 name LightX2V Turbo, 4 name LarryVRH Turbo.
- Licence: 87 cards declare the MiniMax H3 community licence, under three spellings. 15 declare `apache-2.0`, 12 declare nothing. The text of the base licence defines its territory as worldwide excluding the European Union, the United Kingdom, South Korea and the United States. The MiniMax FAQ says this limit means "not yet".
- Memory: 62 cards out of 123 give a memory or hardware figure. The card of the base model gives none. The lowest figures come from quantizations: a Q3_K_M GGUF of 8.9 GB announced for cards of about 12 GB, a peak of 11.0 GiB measured by its author on a 16 GB card with a fused INT8 checkpoint, 21.47 GB resident for an 8-bit MLX port.
- Hosted services: fal, HeyGen and Pruna state on their own pages that their model starts from MiniMax H3. For Hedra, the only source found is a press article, and the family stays "not verified".
- Dates: the repository of the base model was created on 28 July 2026 and its first commit is dated 3 August. The most recent page of the map was created on 10 November.

## Rebuild

```
python3 scripts/build.py                # MAP, TABLES and SOURCES from data/families.json
python3 scripts/check_quotes.py --web   # downloads each page again and looks for each quote
python3 scripts/fetch_hf.py             # what changed on Hugging Face since the read
```

The three scripts run on plain Python 3 and use no API key.

## Limits

Everything was read on a single day, 11 November 2026, and pages change: each Hugging Face card is pinned to the revision that was read. The grouping into families and branches is ours. The map starts from the starting tree and from a search by name on Hugging Face; a repository that does not name H3 can be missing. The map leaves out two repositories that their author tags "not-for-all-audiences" or "Uncensored". Corrections are welcome as issues, with a dated source.

## Licence

Data and texts: [CC BY-SA 4.0](LICENSE). Code in `scripts/`: [MIT](LICENSE-CODE). The image of the starting tree belongs to its author: this repository cites it and links to it.

---

State checked on 11 November 2026.

Ismaël Joffroy Chandoutis, 2026. Texts under [CC BY-SA 4.0](LICENSE).

By [Ismaël Joffroy Chandoutis](https://ismaeljoffroychandoutis.com).
