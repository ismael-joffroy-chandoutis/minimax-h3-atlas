<picture><source media="(prefers-color-scheme: dark)" srcset="banner.svg"><img src="banner-light.svg" alt="MiniMax H3 Atlas" width="100%"></picture>

[English](README.md) · [Français](README.fr.md)

# Atlas MiniMax H3

Une carte de ce qui s'est construit sur MiniMax H3, le modèle audio-vidéo à poids ouverts de MiniMax, entre fin juillet et le 6 décembre 2026 : réentraînements, LoRA, modèles distillés, quantifications, décodeurs, services hébergés. Le point de départ est l'arbre généalogique publié par [cocktailpeanut](https://x.com/cocktailpeanut/status/2120324258601570436) le 11 novembre 2026. La carte retourne à la page d'origine de chaque famille (Hugging Face, GitHub, article, documentation de l'éditeur) et note ce que cette page écrit : sur quoi elle est construite, sa licence telle qu'elle est écrite, les poids publiés, la mémoire annoncée, les dates. La seconde lecture, le 6 décembre 2026, part aussi de la liste communautaire tenue par MiniMax (espace Hugging Face `MiniMaxAI/ecosystem`, 1 893 modèles ce jour-là) et marque tout ce qui est apparu ou a changé depuis le 11 novembre.

<img src="monde.jpg" alt="image-monde" width="100%">

## Ce qu'il contient

- [`MAP.fr.md`](MAP.fr.md) : la carte, un schéma par branche, avec les liens que les pages écrivent ([English](MAP.md)).
- [`TABLES.fr.md`](TABLES.fr.md) : une ligne par page lue, regroupées par famille, avec le type, la description, la licence déclarée, les poids, la mémoire et les dates ([English](TABLES.md)).
- [`NOUVEAUTES.fr.md`](NOUVEAUTES.fr.md) : ce qui est apparu ou a changé sur Hugging Face entre le 11 novembre et le 6 décembre 2026, par branche ([English](NEWS.md)).
- [`OUTILS.fr.md`](OUTILS.fr.md) : ce qui vit hors de Hugging Face au 6 décembre 2026 (ComfyUI, sa documentation, Wan2GP, Pinokio, GitHub, Civitai), les réglages recommandés par les sources officielles, les techniques de plan long et les classements du jour. En français seulement.
- [`SOURCES.md`](SOURCES.md) : chaque page lue, sa révision, et les phrases citées derrière chaque ligne et chaque flèche (en anglais).
- `data/families.json` : les données sources, une entrée par famille, avec ses pages et ses citations. [`data/SCHEMA.md`](data/SCHEMA.md) en décrit le format.
- `scripts/` : `build.py` produit la carte, les tableaux et les sources à partir du JSON ; `check_quotes.py` recharge chaque page et y cherche chaque citation ; `fetch_hf.py` relit l'API de Hugging Face et affiche ce qui a changé.

## Comment le lire

- `?` : la page ne le dit pas. Rien n'est deviné.
- « nouveau » : page créée après le 11 novembre 2026. « rattrapé » : page qui existait le 11 novembre mais que la première lecture avait manquée. « modifié » : page du 11 novembre dont la révision a changé, relue. « nouvelle famille » : famille absente de la carte du 11 novembre. « plus accessible le 6 décembre 2026 » : page lue le 11 novembre qui ne répond plus ; sa ligne et ses citations restent celles du 11 novembre.
- `+` après un nom de famille : la famille est absente de l'arbre de départ.
- « non vérifié » : aucune page d'origine n'écrit le lien avec H3. « vérifié en partie » : une partie des pages est en accès restreint ou n'écrit pas ce lien. La note sous le tableau précise laquelle.
- Une flèche existe quand une page l'écrit : une phrase de la fiche, ou à défaut le champ `base_model`. Une famille sans lien écrit apparaît en tirets.
- La colonne licence recopie le champ déclaré par la page. Avant tout usage, lire le texte de licence de chaque dépôt : ses fichiers sont listés dans `SOURCES.md`.
- La mémoire est celle que l'auteur de la page annonce, sur son matériel.
- Les dates viennent de l'API de Hugging Face : création du dépôt et dernière modification.

## Ce qui a changé (6 décembre 2026)

- 154 familles (68 le 11 novembre), dont 86 nouvelles ; 334 pages (302 fiches Hugging Face, 32 autres pages) ; 217 liens (103 le 11 novembre), dont 114 nouveaux.
- 200 fiches lues le 6 décembre : 107 créées après le 11 novembre (du 12 novembre au 5 décembre), 72 qui existaient le 11 novembre mais avaient été manquées, 21 fiches du 11 novembre modifiées depuis et relues à leur nouvelle révision.
- Les nouvelles familles vont surtout vers la branche image fixe (19) et les LoRA de style, de caméra et de mouvement (16), puis les réentraînements et fusions (13) et l'accélération (12). L'accélération reste la branche qui reçoit le plus de pages nouvelles ou rattrapées (37).
- Sur les 114 nouveaux liens, 42 sont écrits comme une base, 16 comme une fusion, 15 comme une dépendance à l'exécution, 8 comme un reconditionnement, 2 comme une distillation, 1 comme une initialisation ; 30 reposent sur le seul champ `base_model`. Parents les plus cités : MiniMax H3 lui-même (47), MiniMax H3-Image (25), le reconditionnement de Comfy-Org (13).
- MiniMax n'a publié aucune nouvelle version du modèle vidéo depuis le 11 novembre ; ses seuls dépôts créés depuis sont ceux de H3-Image. Ce qui bouge vient de la communauté : accélérateurs (pi-H3 1.0 puis 1.5, Turbo Fusion de lightx2v, AnyFlow 2.0 de NVIDIA, HyperFlow Flash), versions réduites (H3-Tiny), fusions en chaîne (Sulphur-3, 10Eros-Max, Singularity), plans longs (fenêtres de contexte, chaînage en latent). Le détail hors Hugging Face est dans `OUTILS.fr.md`.
- Classements du 6 décembre : MiniMax H3 est le premier modèle ouvert en image vers vidéo chez Artificial Analysis (7e sur 46, Elo 1135) et chez arena.ai (3e sur 51, score 1495, « Best open model »).
- Deux fiches lues le 11 novembre ne répondent plus (HTTP 401) : `Perflow-Shuai/MiniMax-H3-3Step-LoRA` et `DANNY621/H3-World`. Elles restent sur la carte, marquées.
- Les 1 207 citations des fiches Hugging Face ont été recontrôlées contre chaque fiche à la révision lue : toutes exactes ; les 9 qui n'ont pas pu être relues viennent des deux fiches devenues inaccessibles.
- 25 des 200 fiches lues le 6 décembre se présentent comme non censurées ou pour adultes ; elles sont sur la carte et marquées comme telles.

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
python3 scripts/build.py                # MAP, TABLES, SOURCES, NOUVEAUTES et NEWS depuis data/families.json
python3 scripts/check_quotes.py --web   # recharge chaque page et y cherche chaque citation
python3 scripts/fetch_hf.py             # ce qui a changé sur Hugging Face depuis la lecture
```

Les trois scripts tournent avec Python 3 seul et n'utilisent aucune clé d'API.

## Limites

Chaque lecture date d'un seul jour (11 novembre et 6 décembre 2026) et les pages changent : chaque fiche Hugging Face est épinglée à la révision lue. Le regroupement en familles et en branches est le nôtre. La carte part de l'arbre de départ et d'une recherche par nom sur Hugging Face ; un dépôt qui ne nomme pas H3 peut y manquer. La lecture du 11 novembre laissait de côté deux dépôts que leur auteur étiquetait « not-for-all-audiences » ou « Uncensored » ; celle du 6 décembre les inclut et les marque. Les fiches Civitai ne sont pas dans les données : `OUTILS.fr.md` les résume. Les corrections sont bienvenues en issue, avec une source datée.

## Licence

Données et textes : [CC BY-SA 4.0](LICENSE). Code de `scripts/` : [MIT](LICENSE-CODE). L'image de l'arbre de départ reste à son auteur : ce dépôt la cite et renvoie vers elle.

---

État vérifié au 6 décembre 2026 (première lecture le 11 novembre 2026).

Ismaël Joffroy Chandoutis, 2026. Textes sous licence [CC BY-SA 4.0](LICENSE).

Par [Ismaël Joffroy Chandoutis](https://ismaeljoffroychandoutis.com).
