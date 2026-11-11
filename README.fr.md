<picture><source media="(prefers-color-scheme: dark)" srcset="banner.svg"><img src="banner-light.svg" alt="MiniMax H3 Atlas" width="100%"></picture>

[English](README.md) · [Français](README.fr.md)

# Atlas MiniMax H3

Une carte de ce qui s'est construit sur MiniMax H3, le modèle audio-vidéo à poids ouverts de MiniMax, entre fin juillet et le 11 novembre 2026 : réentraînements, LoRA, modèles distillés, quantifications, décodeurs, services hébergés. Le point de départ est l'arbre généalogique publié par [cocktailpeanut](https://x.com/cocktailpeanut/status/2120324258601570436) le 11 novembre 2026. La carte retourne à la page d'origine de chaque famille (Hugging Face, GitHub, article, documentation de l'éditeur) et note ce que cette page écrit : sur quoi elle est construite, sa licence telle qu'elle est écrite, les poids publiés, la mémoire annoncée, les dates.

<img src="monde.jpg" alt="image-monde" width="100%">

## Ce qu'il contient

- [`MAP.fr.md`](MAP.fr.md) : la carte, un schéma par branche, avec les liens que les pages écrivent ([English](MAP.md)).
- [`TABLES.fr.md`](TABLES.fr.md) : une ligne par page lue, regroupées par famille, avec le type, la description, la licence déclarée, les poids, la mémoire et les dates ([English](TABLES.md)).
- [`SOURCES.md`](SOURCES.md) : chaque page lue, sa révision, et les phrases citées derrière chaque ligne et chaque flèche (en anglais).
- `data/families.json` : les données sources, une entrée par famille, avec ses pages et ses citations. [`data/SCHEMA.md`](data/SCHEMA.md) en décrit le format.
- `scripts/` : `build.py` produit la carte, les tableaux et les sources à partir du JSON ; `check_quotes.py` recharge chaque page et y cherche chaque citation ; `fetch_hf.py` relit l'API de Hugging Face et affiche ce qui a changé.

## Comment le lire

- `?` : la page ne le dit pas. Rien n'est deviné.
- `+` après un nom de famille : la famille est absente de l'arbre de départ.
- « non vérifié » : aucune page d'origine n'écrit le lien avec H3. « vérifié en partie » : une partie des pages est en accès restreint ou n'écrit pas ce lien. La note sous le tableau précise laquelle.
- Une flèche existe quand une page l'écrit : une phrase de la fiche, ou à défaut le champ `base_model`. Une famille sans lien écrit apparaît en tirets.
- La colonne licence recopie le champ déclaré par la page. Avant tout usage, lire le texte de licence de chaque dépôt : ses fichiers sont listés dans `SOURCES.md`.
- La mémoire est celle que l'auteur de la page annonce, sur son matériel.
- Les dates viennent de l'API de Hugging Face : création du dépôt et dernière modification.

## Ce qui ressort (11 novembre 2026)

- 68 familles, 155 pages lues (123 fiches Hugging Face, 32 autres pages), 103 liens. 53 familles portent un nom de l'arbre de départ. 15 ont été ajoutées : reconditionnements de référence (Comfy-Org, DeepBeepMeep), quantifications GGUF, NVFP4 et INT8, portages MLX, checkpoints fusionnés, LoRA de caméra, d'aspect et d'action, outils côté texte.
- La branche la plus fournie est l'accélération : 19 familles et 42 pages de modèles distillés et de LoRA en peu de pas.
- Sur 103 liens, 39 sont écrits comme une base, 24 comme une dépendance à l'exécution, 11 comme un reconditionnement, 10 comme une fusion, 8 comme une distillation, 5 comme une initialisation. 6 reposent sur le seul champ `base_model`, que 19 fiches sur 123 laissent vide.
- 10 familles citent le reconditionnement de Comfy-Org comme parent, 6 citent LightX2V Turbo, 4 citent LarryVRH Turbo.
- Licence : 87 fiches déclarent la licence communautaire MiniMax H3, sous trois graphies. 15 déclarent `apache-2.0`, 12 ne déclarent rien. Le texte de la licence de base définit son territoire comme le monde entier hors Union européenne, Royaume-Uni, Corée du Sud et États-Unis. La FAQ de MiniMax écrit que cette limite veut dire « not yet ».
- Mémoire : 62 fiches sur 123 donnent un chiffre de mémoire ou de matériel. La fiche du modèle de base n'en donne aucun. Les chiffres les plus bas viennent des quantifications : un GGUF Q3_K_M de 8,9 Go annoncé pour des cartes d'environ 12 Go, un pic de 11,0 GiB mesuré par son auteur sur une carte de 16 Go avec un checkpoint fusionné en INT8, 21,47 Go résidents pour un portage MLX 8 bits.
- Services hébergés : fal, HeyGen et Pruna écrivent sur leurs propres pages que leur modèle part de MiniMax H3. Pour Hedra, la seule source trouvée est un article de presse, et la famille reste « non vérifié ».
- Dates : le dépôt du modèle de base a été créé le 28 juillet 2026 et son premier commit date du 3 août. La page la plus récente de la carte a été créée le 10 novembre.

## Reconstruire

```
python3 scripts/build.py                # MAP, TABLES et SOURCES depuis data/families.json
python3 scripts/check_quotes.py --web   # recharge chaque page et y cherche chaque citation
python3 scripts/fetch_hf.py             # ce qui a changé sur Hugging Face depuis la lecture
```

Les trois scripts tournent avec Python 3 seul et n'utilisent aucune clé d'API.

## Limites

La lecture date d'un seul jour, le 11 novembre 2026, et les pages changent : chaque fiche Hugging Face est épinglée à la révision lue. Le regroupement en familles et en branches est le nôtre. La carte part de l'arbre de départ et d'une recherche par nom sur Hugging Face ; un dépôt qui ne nomme pas H3 peut y manquer. La carte laisse de côté deux dépôts que leur auteur étiquette « not-for-all-audiences » ou « Uncensored ». Les corrections sont bienvenues en issue, avec une source datée.

## Licence

Données et textes : [CC BY-SA 4.0](LICENSE). Code de `scripts/` : [MIT](LICENSE-CODE). L'image de l'arbre de départ reste à son auteur : ce dépôt la cite et renvoie vers elle.

---

État vérifié au 11 novembre 2026.

Ismaël Joffroy Chandoutis, 2026. Textes sous licence [CC BY-SA 4.0](LICENSE).

Par [Ismaël Joffroy Chandoutis](https://ismaeljoffroychandoutis.com).
