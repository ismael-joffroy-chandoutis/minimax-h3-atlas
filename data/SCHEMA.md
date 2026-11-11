# Format of `families.json`

One JSON object. Every text field is in English unless its name ends in `_fr`.

## Top level

| Field | Content |
|---|---|
| `read_date` | Day on which every page was read (ISO date). |
| `starting_point` | The post the map starts from: `author`, `url`, `posted`, `text` of the post, `counts_printed_on_image`. |
| `branches` | Ordered list of branches: `id`, `en`, `fr`. |
| `families` | One object per family (below). |
| `relations` | One object per arrow of the map (below). |

## Family

| Field | Content |
|---|---|
| `id` | Stable identifier. |
| `name` | Name shown in the tables and on the map. |
| `branch` | `id` of a branch. |
| `in_starting_tree` | `true` when the family carries a label of the starting tree. |
| `starting_tree_label` | That label, as printed on the image; `null` otherwise. |
| `status` | `verified`, `partly verified` or `not verified`. |
| `note_en`, `note_fr` | Optional note: what stayed closed, what differs from the starting tree. |
| `pages` | Pages read for this family: Hugging Face model pages first, then other pages. |

## Page, `kind: "hugging-face-model"`

Fields read from the Hugging Face API:

| Field | Content |
|---|---|
| `id`, `url` | Repository `owner/name` and its address. |
| `read`, `revision` | Read date and commit hash of the version that was read. |
| `created`, `last_modified` | Dates given by the API. |
| `licence_field`, `licence_name_field` | `license` and `license_name` of the card metadata, as written. |
| `licence_declared` | `license_name` when `license` is `other`, else `license`; `null` when nothing is declared. |
| `licence_files` | LICENSE and NOTICE files listed in the repository. |
| `base_model_field`, `base_model_relation_field` | `base_model` and `base_model_relation` of the card metadata. |
| `gated` | `false`, or the access mode of a gated repository. |
| `downloads_at_read` | Download counter on the read date. |
| `weight_files`, `weights_gb` | Number and total size of weight files (.safetensors, .gguf, .pt, .pth, .ckpt, .bin, .sft, .onnx). |
| `largest_files` | Up to four `[name, size in GB]`. |
| `arxiv_tags` | `arxiv:` tags of the repository. |

Fields read from the model card (`card_read: true`):

| Field | Content |
|---|---|
| `publisher_as_written` | Who publishes, as the card says. |
| `type` | Our label for the kind of release. |
| `what_en`, `what_fr` | Summary of what the card says the release is. |
| `variants` | Variants or files the card names. |
| `memory_en`, `memory_fr` | Summary of the memory or hardware statements; `null` when the card gives none. |
| `quotes` | Sentences copied from the card: `memory`, `steps`, `licence`, `training_only`, `status`. |
| `relations` | Links the card states: `parent` (as named by the card), `type`, `quote`. |
| `links` | Papers and code repositories linked from the card. |
| `notes` | Reading notes. |

## Page, `kind: "web-page"`

| Field | Content |
|---|---|
| `url`, `title`, `read` | Address, title given here, read date. |
| `publisher_as_written` | Who publishes the page. |
| `type` | `blog post`, `documentation`, `hosted service`, `paper`, `code repository`, `project page`, `API record`, `licence text`, `licence notes`, `press article`. |
| `what_en`, `what_fr` | What the page is. |
| `licence_as_written` | Licence stated on the page; `?` when none. |
| `weights_en`, `weights_fr` | What the page says about weights. |
| `date_on_page` | Date found on the page or in its metadata; `null` when none. |
| `quotes_list` | Sentences copied from the page: `about`, `quote`. |
| `notes` | Reading notes. |

## Relation

| Field | Content |
|---|---|
| `parent`, `child` | Family identifiers. |
| `evidence` | List of `page`, `source`, `type`, and `quote` or `value`. `source` is `card` (sentence of a Hugging Face card), `page` (sentence of a web page) or `metadata` (`base_model` field). |
| `kind` | `derived` (a page states a derivation), `runtime` (a page only asks for the parent at run time), `metadata` (the `base_model` field only). |
| `label` | Arrow label: `built on`, `distilled from`, `initialised from`, `merged with`, `repack of`, `needs at runtime`, `base_model field`. With several statements, the most frequent one; `built on` when none holds a majority. |

## Rules

- A quote is a contiguous fragment of the page; line breaks inside it are replaced by spaces.
- `?` and `null` mean the page does not say.
- A parent named by a card but absent from the map (a tool, a framework, a repository outside the map) stays in the card's `relations` and produces no arrow.
