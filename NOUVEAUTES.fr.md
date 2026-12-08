# Nouveautés depuis le 11 novembre 2026

Ce qui est apparu ou a bougé sur Hugging Face entre la première lecture (11 novembre 2026) et la seconde (6 décembre 2026). 86 familles nouvelles (68 → 154) ; 107 pages créées après le 11 novembre 2026, 72 pages qui existaient le 11 novembre 2026 mais avaient été manquées, 21 pages du 11 novembre 2026 dont le contenu a changé, 2 pages devenues inaccessibles. Chaque ligne est détaillée, avec ses citations, dans [SOURCES.md](SOURCES.md) (en anglais) ; les tableaux complets sont dans [TABLES.fr.md](TABLES.fr.md).


## Réentraînements généraux, fusions et hybrides

Familles nouvelles : **Sulphur-3**, **Workflows ComfyUI de javawock7618**, **Hybride Sulphur d’ibyteohdear**, **Hybrides FL2VA/Ref2VA de smhfacct**, **MoE parcimonieux H3 d’Agnes**, **Fusions d'OliviaRossi**, **Fusions Sulphur et Singularity de PRISSETIK**, **H3 × Z-Image de joeygambino**, **DenoMix**, **AiNinja94 H3 (carte indisponible)**, **Workflows H3 de PlagueKind**, **Poids H3 non documentés de Chdp207**, **10Eros-Max de TenStrip**.

- **nouveau** · [ibyteohdear/Sulphur3-hybrid-vbvr-dmd-turbo-fl2va](https://huggingface.co/ibyteohdear/Sulphur3-hybrid-vbvr-dmd-turbo-fl2va) · Hybride Sulphur d’ibyteohdear · non précisé · créée le 2026-11-30
  La carte fournit deux scripts Python/Gradio presque identiques pour un checkpoint H3 FL2VA, avec première image obligatoire et dernière image facultative. Elle déclare MiniMax-H3-Pruned comme base sans décrire la recette de fusion hybride.
  - Mémoire : Les scripts utilisent CUDA et déchargent l’encodeur de texte et le transformer sur le CPU ; aucune capacité ni modèle de GPU indiqué.
  - Tâches : i2va (première image), fl2va (première et dernière image)
  - Licence déclarée : `aucune déclarée`
  - *présentée comme non censurée ou pour adultes*
- **nouveau** · [chdp207/minimax_h3_ref2va_LightX2V4step_Mystic05_NDE05mlp_W4A8_EdgeFP8](https://huggingface.co/chdp207/minimax_h3_ref2va_LightX2V4step_Mystic05_NDE05mlp_W4A8_EdgeFP8) · Poids H3 non documentés de Chdp207 · non précisé · créée le 2026-11-27
  La carte sauvegardée contient seulement un en-tête de métadonnées et aucune description du modèle. Son contenu ne permet pas d’établir le type de modèle, ses parents, ses tâches ni ses réglages.
  - Licence déclarée : `apache-2.0`
- **nouveau** · [ibyteohdear/Sulphur-3-hybrid-dmd-turbo-fl2va](https://huggingface.co/ibyteohdear/Sulphur-3-hybrid-dmd-turbo-fl2va) · Hybride Sulphur d’ibyteohdear · non précisé · créée le 2026-11-26
  La carte fournit un script Gradio/Diffusers pour un modèle nommé Sulphur-3-hybrid-dmd-turbo-fl2va. Il exige une première image, accepte une dernière image et produit une vidéo avec audio ; la fabrication du modèle n’est pas décrite.
  - Mémoire : Le script utilise CUDA et le déchargement vers le CPU ; aucune capacité de VRAM ou de RAM n’est donnée.
  - Tâches : i2va (première image), fl2va (première et dernière image)
  - Licence déclarée : `aucune déclarée`
  - *présentée comme non censurée ou pour adultes*
- **nouveau** · [OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism-TurboFusion](https://huggingface.co/OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism-TurboFusion) · Fusions d'OliviaRossi · fusion · créée le 2026-11-24
  Fusion Tri-PRISM de Sulphur-3, 10Eros-Max 8stepTurbo et Singularity V2 Ref2VA, intégrant LightX2V Turbo-Fusion 8 pas à 1,0 et Realism Slider à 1,5. Elle propose des versions à 50 blocs et des variantes élaguées à 42 blocs de type H3-Tiny.
  - Mémoire : La variante W6A8 recommande Ampere SM80+ ; aucun besoin mémoire chiffré.
  - Tâches : t2va (texte), i2va (première image), ref2va (omni-référence)
  - Licence déclarée : `minimax-h3-community-license`
- **nouveau** · [OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism](https://huggingface.co/OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism) · Fusions d'OliviaRossi · fusion · créée le 2026-11-24
  Fusion Tri-PRISM de Sulphur-3, 10Eros-Max 8stepTurbo et Singularity V2 Ref2VA avec réduction AdaLN au rang 8. DMAD à 0,85, PDMD à 0,333 et Realism Slider à 1,5 sont intégrés successivement ; la carte décrit des versions BF16 et INT8 ConvRot.
  - Tâches : t2va (texte), i2va (première image), ref2va (omni-référence)
  - Licence déclarée : `minimax-h3-community-license`
- **nouveau** · [PRISSETIK/Minimax-H3-Sulphur3-Singularity13-Merge](https://huggingface.co/PRISSETIK/Minimax-H3-Sulphur3-Singularity13-Merge) · Fusions Sulphur et Singularity de PRISSETIK · fusion · créée le 2026-11-24
  Fusion par arithmétique de tâches ajoutant à pleine force les deltas Sulphur-3 et Singularity v1.3 à une base Ref2VA ou FL2VA. Les deux fichiers sont élagués en INT8 ConvRot, avec AdaLN adapté à la base de tables cible.
  - Tâches : ref2va (omni-référence), fl2va (première et dernière image)
  - Licence déclarée : `aucune déclarée`
- **nouveau** · [chinmankokumin/Sulphur-3_ref2va_w4a8](https://huggingface.co/chinmankokumin/Sulphur-3_ref2va_w4a8) · Sulphur-3 · quantification / reconditionnement · créée le 2026-11-22
  La carte d’une ligne identifie une quantification W4A8 du fichier s3_ref2va.safetensors de Sulphur-3. Elle ne fournit ni mode d’emploi ni mesure de performance.
  - Tâches : ref2va (omni-référence)
  - Licence déclarée : `aucune déclarée`
- **nouveau** · [chdp207/Sulphur-3](https://huggingface.co/chdp207/Sulphur-3) · Sulphur-3 · réentraînement complet · créée le 2026-11-22
  La carte présente Sulphur 3 comme un modèle vidéo H3 non censuré, utilisable comme un checkpoint H3 ordinaire. Elle décrit aussi une version sans LoRA RL, une variante Ref2VA non entraînée, un LoRA brut, un correcteur facultatif et des fichiers expérimentaux.
  - Mémoire : Des options consommant moins de VRAM sont indiquées dans quantized/, sans quantité ni matériel.
  - Tâches : autre, ref2va (omni-référence)
  - Licence déclarée : `minimax-h3-community-license`
  - *présentée comme non censurée ou pour adultes*
- **nouveau** · [OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-Merge](https://huggingface.co/OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-Merge) · Fusions d'OliviaRossi · fusion · créée le 2026-11-22
  Fusion à parts égales de Sulphur-3 et de 10Eros-Max v1.0 hybride, avec intégration successive des LoRA DMAD et PDMD. La carte décrit des versions BF16 et INT8 ConvRot pour ComfyUI.
  - Tâches : t2va (texte), i2va (première image)
  - Licence déclarée : `minimax-h3-community-license`
- **nouveau** · [Agnes-AI/Agnes-Video-H3-MoE](https://huggingface.co/Agnes-AI/Agnes-Video-H3-MoE) · MoE parcimonieux H3 d’Agnes · non précisé · créée le 2026-11-20
  Ensemble H3 FL2VA expérimental convertissant les FFN des blocs 15 à 34 en MoE parcimonieux par token, avec un expert partagé et un expert choisi parmi huit. Il combine les poids d’origine gelés, l’initialisation des experts et les poids Router/LoRA de rang 64 au pas d’entraînement 60 ; cet ensemble public exact n’est pas validé de bout en bout.
  - Mémoire : Le script CUDA décharge sur CPU et peut nécessiter beaucoup de RAM, de mémoire GPU et d’espace disque ; aucun besoin mémoire d’inférence chiffré. Entraînement sur deux GPU de modèles non précisés.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image), autre
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **nouveau** · [ibyteohdear/MiniMax-H3-Pruned-DMD-FL2VA-Turbo-Fused](https://huggingface.co/ibyteohdear/MiniMax-H3-Pruned-DMD-FL2VA-Turbo-Fused) · Checkpoints élagués, fusionnés et hybrides · non précisé · créée le 2026-11-19
  La carte contient un script Gradio/Diffusers pour ce checkpoint FL2VA élagué, avec une première image obligatoire et une dernière image facultative. Il charge un encodeur de texte Qwen3-VL quantifié, quantifie des couches du transformer en INT8 et utilise le déchargement sur CPU.
  - Mémoire : Le script utilise CUDA et le déchargement par groupes sur CPU ; aucune capacité de VRAM ou de RAM n’est indiquée.
  - Tâches : i2va (première image), fl2va (première et dernière image)
  - Licence déclarée : `aucune déclarée`
  - *présentée comme non censurée ou pour adultes*
- **nouveau** · [ibyteohdear/MiniMax-H3-Pruned-LightX8-hybrid-Fused](https://huggingface.co/ibyteohdear/MiniMax-H3-Pruned-LightX8-hybrid-Fused) · Checkpoints élagués, fusionnés et hybrides · non précisé · créée le 2026-11-16
  Le texte de la carte est un seul script Python Gradio ("MiniMax-H3 FL2VA Generator") qui charge le transformer diffusers de ce dépôt, un encodeur de texte Qwen3-VL quantifié et un enrichisseur de prompt optionnel. Aucune description du checkpoint en prose.
  - Mémoire : Le script décharge le transformer par groupes de blocs vers le CPU et le quantifie en int8 (poids seulement, torchao) ; aucun chiffre de VRAM n'est donné.
  - Tâches : i2va (première image obligatoire), fl2va (dernière image facultative)
  - Licence déclarée : `aucune déclarée`
  - *présentée comme non censurée ou pour adultes*
- **rattrapé** · [SulphurAI/Sulphur-3](https://huggingface.co/SulphurAI/Sulphur-3) · Sulphur-3 · non précisé · créée le 2026-10-31
  Modèle vidéo dérivé de H3 décrit comme non censuré, avec modèle s3 recommandé, version brute sans LoRA RL et variante Ref2VA non entraînée. Il fournit aussi un correcteur facultatif et une LoRA de la version brute.
  - Tâches : ref2va (omni-référence)
  - Licence déclarée : `minimax-h3-community-license`
  - *présentée comme non censurée ou pour adultes*
- **rattrapé** · [Deno2026/MiniMax-H3-DenoMix](https://huggingface.co/Deno2026/MiniMax-H3-DenoMix) · DenoMix · fusion · créée le 2026-10-27
  DenoMix est un modèle H3 de référence vers vidéo, élagué et quantifié en INT8 ConvRot dans un fichier unique, qui fusionne Singularity et d’autres poids non précisés avec le modèle R2V original. Deux workflows ComfyUI combinent génération à basse résolution, agrandissement du latent et finition.
  - Mémoire : Workflow par tuiles testé sur RTX 4060 Ti de 16 Go avec 32 Go de RAM pour un clip de 15 secondes à 24 images/s, généré à 960x544 puis affiné à 1920x1088.
  - Tâches : ref2va (omni-référence)
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **rattrapé** · [OliviaRossi/Minimax-h3_Singularity-x-10Eros-Max_PRISM](https://huggingface.co/OliviaRossi/Minimax-h3_Singularity-x-10Eros-Max_PRISM) · Singularity · fusion · créée le 2026-10-24
  Fusions PRISM de Singularity et 10Eros-Max Ref2VA, complétées par des combinaisons Pika Flex et DMAD/PDMD. La carte décrit un débruitage spectral, une interpolation polaire, un traitement des conflits de signe et un réajustement des amplitudes.
  - Mémoire : La variante W6A8 g32 est destinée aux GPU à faible VRAM ; aucune capacité ni matériel précisé.
  - Tâches : ref2va (omni-référence)
  - Licence déclarée : `other`
- **rattrapé** · [Winnougan/Cobijada_Minimax-H3_Hybrid_Pruned_ComfyUI](https://huggingface.co/Winnougan/Cobijada_Minimax-H3_Hybrid_Pruned_ComfyUI) · Checkpoints élagués, fusionnés et hybrides · fusion · créée le 2026-09-22
  Cobijada fusionne par sélection de tenseurs les checkpoints MiniMax-H3 FL et REF élagués et décrits comme non censurés. Il conserve les poids FL sauf adaln_proj dans les blocs 25 à 49, issus de REF, et propose le résultat en BF16, INT8 et W4A8 sans entraînement supplémentaire.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image), ref2va (omni-référence), référence audio
  - Licence déclarée : `apache-2.0`
  - *présentée comme non censurée ou pour adultes*
- **rattrapé** · [joeygambino/MiniMax-H3-x-Z-Image-native](https://huggingface.co/joeygambino/MiniMax-H3-x-Z-Image-native) · H3 × Z-Image de joeygambino · quantification / reconditionnement · créée le 2026-08-22
  Formats natifs ComfyUI de la greffe d’attention spatiale H3 × Z-Image de l’auteur. La carte décrit des modèles H3 élagués avec des gains sur les blocs tardifs à dose 0,5 et renvoie au dépôt GGUF pour les démonstrations et vérifications.
  - Mémoire : La famille 4 bits vise les cartes de 16 Go ; NVFP4 est natif sur Blackwell et émulé ailleurs ; MXFP8 est spécialisé pour Blackwell.
  - Vitesse : La carte annonce que le dépôt GGUF est 4 à 8× plus rapide que les versions natives 4 bits sur Ampere ; ni résolution, durée, nombre de pas ni GPU exact précisés.
  - Tâches : t2va (texte), fl2va (première et dernière image), ref2va (omni-référence)
  - Licence déclarée : `minimax-h3-community-license`
- **rattrapé** · [smhfacct/Minimax-H3-fl2va-ref2va-hybrid-models](https://huggingface.co/smhfacct/Minimax-H3-fl2va-ref2va-hybrid-models) · Hybrides FL2VA/Ref2VA de smhfacct · fusion · créée le 2026-08-11
  Fusions par sélection de poids des modèles FL2VA et Ref2VA élagués en INT8 ConvRot. Des projections AdaLN Ref2VA des blocs tardifs sont insérées dans une base FL2VA pour ajuster le compromis entre respect des références et fidélité audiovisuelle, sans nouvel entraînement.
  - Tâches : t2va (texte), ref2va (omni-référence), référence audio
  - Licence déclarée : `other`
- **rattrapé** · [javawock7618/comfy-MiniMax-H3-workflows](https://huggingface.co/javawock7618/comfy-MiniMax-H3-workflows) · Workflows ComfyUI de javawock7618 · non précisé · créée le 2026-08-06
  Collection de workflows ComfyUI (FLF/I2V INT8, R2V, Context Chain Ref2VA, Refiner, édition vidéo tout-en-un, Bridge, Face Refine, TTS) qui enchaînent des accélérations et des étapes de raffinement optionnelles autour de MiniMax-H3. Le dépôt contient des workflows, pas de poids.
  - Mémoire : Aucun chiffre ; la carte dit seulement que les poids INT8 conviennent aux systèmes à VRAM limitée par rapport aux configurations en pleine précision.
  - Tâches : i2va (première image), fl2va (première et dernière image), ref2va (omni-référence), retouche vidéo, autre (pont entre deux plans, prolongation, reprise des visages et des mains, synthèse vocale seule, ControlNet vidéo vers vidéo)
  - Licence déclarée : `aucune déclarée`
- **rattrapé** · [AiNinja94/MiniMax-H3](https://huggingface.co/AiNinja94/MiniMax-H3) · AiNinja94 H3 (carte indisponible) · non précisé · créée le 2026-08-05
  La carte enregistrée contient seulement ERROR HTTP 404 ; aucune description du modèle n’est disponible dans ce fichier.
  - Licence déclarée : `aucune déclarée`
- **rattrapé** · [TenStrip/10Eros-Max](https://huggingface.co/TenStrip/10Eros-Max) · 10Eros-Max de TenStrip · fusion · créée le 2026-08-04
  Famille de fusions hybrides H3 associant comportement du modèle de base, données transférées de LoRA, variantes turbo et données Sulphur3. La version v1.0 combine beta5, beta7 et Sulphur3 pour les références visuelles et images clés, avec une référence audio facultative pour le timbre vocal.
  - Mémoire : La fusion TURBO beta5 annonce une économie de 4,2 Go par rapport au chargement des deux adaptateurs turbo référence et FL ; aucun besoin matériel total indiqué.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image), ref2va (omni-référence), référence audio
  - Licence déclarée : `minimax-h3-community-license-agreement`
  - *présentée comme non censurée ou pour adultes*
- **rattrapé** · [Plaguekind/Minimax-H3](https://huggingface.co/Plaguekind/Minimax-H3) · Workflows H3 de PlagueKind · non précisé · créée le 2026-08-03
  Collection de workflows ComfyUI de PlagueKind pour MiniMax H3, combinant génération, références, attention parcimonieuse et agrandissement. Les instructions actuelles utilisent un hybride quantifié externe Eros/Singularity/PRISM/Pika, un encodeur texte Lokken et un VAE léger LynnReal.
  - Mémoire : Les notes historiques V5 et V2 mentionnent 16 Go de VRAM et un ralentissement au-delà de valeurs de découpage mémoire proches de 2 à 4 ; aucun minimum V13 n’est donné.
  - Vitesse : La V5 revendique jusqu’à 2,5× d’accélération par attention parcimonieuse ; la V5.5 annonce 15 à 20 % de gain à une densité de 0,9 contre 0,85. Matériel, résolution, durée du clip et nombre de pas ne sont pas fournis pour ces comparaisons.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image), ref2va (omni-référence), référence audio, retouche vidéo
  - Licence déclarée : `mit`

## Peu de pas et accélération

Familles nouvelles : **Dual Turbo Raretutor**, **ReDiverse**, **pi-H3**, **MPEG-Diffusion pour H3**, **H3-Tiny**, **AnyFlow 2.0**, **CROWN HyperPDMD-HD**, **Wuli H3 Turbo**, **Experts H3 MoE**, **Expérimentations H3 Silveroxides**, **H3 Turbo de Joyfox**, **CodecOPSD**.

- **nouveau** · [dc-ai/AnyFlow2-LoRA-Collections](https://huggingface.co/dc-ai/AnyFlow2-LoRA-Collections) · AnyFlow 2.0 · LoRA peu de pas · créée le 2026-12-04
  Collection de cinq adaptateurs LoRA EMA BF16 distillés par régression de trajectoires distributionnelles. Deux ciblent H3 T2VA et Ref2VA avec audio stéréo à quatre pas ; les autres ciblent FLUX et Wan.
  - Mémoire : Les poids peuvent être répartis entre GPU ; l’exemple lance quatre processus. Aucun modèle de GPU ni besoin en VRAM n’est indiqué.
  - Tâches : t2va (texte), ref2va (omni-référence)
  - Licence déclarée : `apache-2.0`
- **nouveau** · [Winnougan/MiniMax-H3-MoE-Experts](https://huggingface.co/Winnougan/MiniMax-H3-MoE-Experts) · Experts H3 MoE · non précisé · créée le 2026-11-30
  Des fichiers d’experts préconstruits pour l’ensemble de nœuds H3 MoE ComfyUI appliquent un expert partagé Agnes et huit experts routés aux blocs H3 15 à 34. Chaque fichier nécessite son modèle dense correspondant ; ce n’est pas un checkpoint de diffusion autonome.
  - Mémoire : Environ 17 Go de RAM restent occupés pendant l’utilisation des experts. La capacité de VRAM d’inférence n’est pas indiquée.
  - Tâches : fl2va (première et dernière image), ref2va (omni-référence)
  - Licence déclarée : `other`
- **nouveau** · [lightx2v/Minimax-H3-Turbo-Fusion](https://huggingface.co/lightx2v/Minimax-H3-Turbo-Fusion) · LightX2V Turbo / Turbo-SLA · LoRA peu de pas · créée le 2026-11-24
  LightX2V fusionne son checkpoint de distillation Ref2VA avec Pika Ref2VA Flex et Larry Turbo v4 step-600 EMA dans un seul adaptateur. Les versions à quatre et huit pas existent en Full et Lite r32 compressé par SVD.
  - Tâches : ref2va (omni-référence)
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **nouveau** · [HikariDawn/CodecOPSD-H3-Ref2VA](https://huggingface.co/HikariDawn/CodecOPSD-H3-Ref2VA) · CodecOPSD · adaptateur / LoRA · créée le 2026-11-23
  LoRA CodecOPSD pour MiniMax-H3 : un codec vidéo élimine les tokens de référence redondants, puis une auto-distillation sur politique entraîne les tokens conservés. Elle accélère la génération vidéo conditionnée par des références.
  - Mémoire : Débruitage du court métrage mesuré sur une B200 ; aucune quantité de VRAM précisée.
  - Vitesse : En moyenne 70 % des tokens de conditionnement supprimés et débruitage 1,87 fois plus rapide ; jusqu’à 8,4 fois avec davantage de références. Court métrage en cinq parties : 768x1344, 737 images au total, 348,0 s de débruitage sur une B200 ; nombre de pas non précisé.
  - Tâches : ref2va (omni-référence)
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **nouveau** · [HikariDawn/CodecOPSD-H3-Image](https://huggingface.co/HikariDawn/CodecOPSD-H3-Image) · CodecOPSD · adaptateur / LoRA · créée le 2026-11-23
  LoRA CodecOPSD pour MiniMax-H3-Image : un codec vidéo élimine les tokens de référence redondants, puis une auto-distillation sur politique entraîne les tokens conservés. Elle accélère la génération d’images conditionnée par des références.
  - Vitesse : Environ 65 % des tokens de référence supprimés et débruitage environ 2 fois plus rapide ; matériel, résolution et nombre de pas non précisés.
  - Tâches : image
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **nouveau** · [infosave/MiniMax-H3-Tiny-FewStep-cmf](https://huggingface.co/infosave/MiniMax-H3-Tiny-FewStep-cmf) · H3-Tiny · quantification / reconditionnement · créée le 2026-11-22
  Un fichier CMF regroupe l’élève H3-Tiny 17B MeanFlow FewStep pour cortiq. Il contient le DiT sur 4 bits, un encodeur Qwen3-VL-4B sur 4 bits avec ClipProj, le VAE vidéo et le décodeur audio stéréo.
  - Mémoire : RTX 3060 de 12 GB : pic CUDA de 10,5 à 11,4 GiB selon le test ; pic Vulkan de 9,4 GiB. MacBook Air M4 de 24 GB : 5,7 GB de mémoire résidente, reste du fichier mappé.
  - Vitesse : RTX 3060 de 12 GB à 120 W, i9-11900K, CUDA : T2VA 512x288/39 images en 24,1 s à 4 pas ou 30,4 s à 6 ; avec deux références, 32,5/40,9 s. 768x448/73 images/6 pas/deux références : 144,7 s. Vulkan 512x288/39 : 34,7 s (4 pas, texte) ou 63,2 s (6 pas, deux références). M4 Metal : 148/265 s pour ces derniers réglages. Temps jusqu’à l’écriture de l’AVI.
  - Tâches : t2va (texte), ref2va (omni-référence)
  - Licence déclarée : `minimax-h3-community`
- **nouveau** · [H3-Tiny/MiniMax-H3-Tiny-ComfyUI](https://huggingface.co/H3-Tiny/MiniMax-H3-Tiny-ComfyUI) · H3-Tiny · quantification / reconditionnement · créée le 2026-11-21
  Reconditionnements ComfyUI en fichier unique des transformers H3-Tiny élagués pour générer vidéo et audio. Quatre modèles sont proposés en BF16 et INT8, dont un Ref2VA 17B à peu de pas qui nécessite des nœuds de conditionnement de fin de pas.
  - Mémoire : En 1344×768 et 243 images sur un H200, la carte indique environ 17 Go de VRAM pour le DiT INT8 contre 33 Go en BF16 ; il ne s’agit pas de la mémoire totale de la chaîne.
  - Vitesse : L’échantillonnage INT8 est décrit comme aussi rapide que le BF16 en 1344×768 et 243 images sur un H200 ; aucune durée ni accélération chiffrée n’est donnée.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image), ref2va (omni-référence)
  - Licence déclarée : `minimax-h3-community-license`
- **nouveau** · [hoidhxd/HyperFlow-H3-Flash-INT8-ComfyUI-Hybrid](https://huggingface.co/hoidhxd/HyperFlow-H3-Flash-INT8-ComfyUI-Hybrid) · HyperFlow / H3 Flash · fusion · créée le 2026-11-20
  Hybride communautaire de HyperFlow Flash INT8 FL2VA et Ref2VA. Les blocs source 25 à 49 reçoivent la modulation AdaLN de Ref2VA réajustée à l’encodeur temporel FL2VA ; les autres poids INT8 restent inchangés.
  - Mémoire : RTX 5060 Ti de 16 GB, RAM système de 64 GB : pic de VRAM entre 14,1 et 15,8 GB ; environ 9,5 GB de poids transférés depuis la RAM système.
  - Vitesse : RTX 5060 Ti de 16 GB, 1344x768, 124 images, 6 pas : T2V/FL2VA dense en 395/584 s au total ; T2V/FL2VA/Ref2VA avec Sol en 301/284/262 s. Le chargement sur disque dur ajoute 80 à 90 s au premier essai.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image), ref2va (omni-référence)
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **nouveau** · [H3-Tiny/MiniMax-H3-Tiny-17B-Pruned-FL2VA](https://huggingface.co/H3-Tiny/MiniMax-H3-Tiny-17B-Pruned-FL2VA) · H3-Tiny · non précisé · créée le 2026-11-20
  Élagage structuré sans entraînement du transformeur H3 FL2VA à 17,07 milliards de paramètres. Le rang AdaLN est ramené à 8 et huit blocs sur 50 sont retirés ; le dépôt ne contient que le transformeur.
  - Tâches : t2va (texte), fl2va (première et dernière image)
  - Licence déclarée : `minimax-h3-community-license`
- **nouveau** · [ModelsLab/MiniMax-H3-Turbo-RL](https://huggingface.co/ModelsLab/MiniMax-H3-Turbo-RL) · LarryVRH Turbo · LoRA peu de pas · créée le 2026-11-19
  Un fichier LoRA pour MiniMax-H3 Ref2VA qui stocke côte à côte le Turbo LoRA V4 de larryvrh (distillation 8 pas) et une LoRA de rang 64 entraînée par ModelsLab par-dessus avec du Flow-DPO en ligne (rang 128 au total). Le sampler recommandé E4a fait 10 passes.
  - Vitesse : Pas de durée mesurée. Sampler E4a recommandé : 10 passes du transformer contre 8 pour Turbo V4 en Euler ; la carte attribue presque tout le gain mesuré au sampler.
  - Tâches : ref2va (omni-référence)
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **nouveau** · [kabachuha/ReDiverse-MiniMax-H3-Comfy](https://huggingface.co/kabachuha/ReDiverse-MiniMax-H3-Comfy) · ReDiverse · quantification / reconditionnement · créée le 2026-11-19
  Une conversion ComfyUI de la LoRA ReDiverse MiniMax-H3 vise à restaurer la diversité de génération après distillation. Elle s’ajoute à l’adaptateur LightX2V en quatre pas, avec activation au premier pas puis échantillonnage normal.
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **nouveau** · [kabachuha/ReDiverse-Pika-H3-Flex-Comfy](https://huggingface.co/kabachuha/ReDiverse-Pika-H3-Flex-Comfy) · ReDiverse · adaptateur / LoRA · créée le 2026-11-19
  Conversion compatible ComfyUI de la LoRA ReDiverse/ReDiverse-Pika-H3-Flex, appliquée par-dessus l'adaptateur distillé de Pika-Labs pour MiniMax-H3 afin de restaurer la diversité de génération après la distillation.
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **nouveau** · [H3-Tiny/MiniMax-H3-Tiny-14B-OKD-Ref2VA-v0.1](https://huggingface.co/H3-Tiny/MiniMax-H3-Tiny-14B-OKD-Ref2VA-v0.1) · H3-Tiny · réentraînement complet · créée le 2026-11-19
  Transformer MiniMax-H3 Ref2VA élagué structurellement (33 Md vers 17 Md puis 14 Md, soit 13,99 Md de paramètres) : le FFN de chaque bloc passe de 14336 à 9792 canaux, puis la qualité est récupérée par distillation OKD depuis le professeur de 33 Md. Transformer seul, format diffusers ; 50 pas d'échantillonnage.
  - Tâches : ref2va (omni-référence)
  - Licence déclarée : `minimax-h3-community-license`
- **nouveau** · [H3-Tiny/MiniMax-H3-Tiny-17B-Pruned-Ref2VA](https://huggingface.co/H3-Tiny/MiniMax-H3-Tiny-17B-Pruned-Ref2VA) · H3-Tiny · non précisé · créée le 2026-11-19
  Élagage structuré sans entraînement du transformeur H3 Ref2VA à 17,07 milliards de paramètres. Le rang AdaLN est ramené à 8 et huit blocs sur 50 sont retirés ; le dépôt ne contient que le transformeur.
  - Tâches : ref2va (omni-référence)
  - Licence déclarée : `minimax-h3-community-license`
- **nouveau** · [H3-Tiny/MiniMax-H3-Tiny-17B-FewStep-Ref2VA-v0.1](https://huggingface.co/H3-Tiny/MiniMax-H3-Tiny-17B-FewStep-Ref2VA-v0.1) · H3-Tiny · modèle distillé peu de pas · créée le 2026-11-19
  Transformer H3-Tiny Ref2VA de 17,08 milliards de paramètres, distillé pour peu de pas à partir d’un H3 élagué structurellement. Il génère vidéo et audio à partir du texte et d’images de référence, avec les composants H3 officiels chargés séparément.
  - Tâches : ref2va (omni-référence)
  - Licence déclarée : `minimax-h3-community-license`
- **nouveau** · [Kevin67456/minimax-h3-image-pdmd-2step](https://huggingface.co/Kevin67456/minimax-h3-image-pdmd-2step) · PDMD · quantification / reconditionnement · créée le 2026-11-18
  Ce dépôt conditionne le LoRA pDMD 2-NFE pour MiniMax-H3-Image aux formats diffusers et ComfyUI, avec un checkpoint ComfyUI préfusionné et un transformer converti. La carte décrit la génération d’images en deux pas et des passes facultatives de détail avec le même modèle ou un raffineur en contexte.
  - Mémoire : Un H200 de 141 Go, pic de 84 Go pour les grilles BF16 avec la chaîne P-H3 ; le raffinement IC atteint 95 Go. Les essais ComfyUI utilisent un H200 avec DiT BF16 et encodeur texte INT8.
  - Vitesse : BF16/FA3 sur un H200 en 4096×4096 : environ 25,1 s en 6 pas d’origine, 17,4 s en 2 pas pDMD (1,4×) ; une autre grille indique 17,7 s. Le raffinement IC ajoute environ 33 s. ComfyUI en 2048² avec DiT BF16 et encodeur INT8 : environ 20 s. Démonstration ZeroGPU RTX PRO 6000 FP8/Triton : environ 4,6 s en 2048² avec raffinement léger et 1 à 1,5 s pour les aperçus de 1 MP en deux pas.
  - Tâches : image
  - Licence déclarée : `apache-2.0`
- **nouveau** · [Raretutor/MiniMax-H3-Dual-Turbo-Lora-ComfyUI](https://huggingface.co/Raretutor/MiniMax-H3-Dual-Turbo-Lora-ComfyUI) · Dual Turbo Raretutor · fusion · créée le 2026-11-18
  Une paire complémentaire de LoRA fusionnées combine les poids de LarryVRH Turbo, TaoMate-H3 et DMAD pour la génération audio-vidéo en peu de pas. Les deux fichiers doivent être chargés ensemble.
  - Tâches : t2va (texte)
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **nouveau** · [ReDiverse/ReDiverse-MiniMax-H3](https://huggingface.co/ReDiverse/ReDiverse-MiniMax-H3) · ReDiverse · non précisé · créée le 2026-11-16
  La carte sauvegardée contient seulement ERROR HTTP 401 ; ce fichier ne permet pas de décrire son fonctionnement.
  - Licence déclarée : `minimax-h3-community`
- **nouveau** · [ReDiverse/ReDiverse-Pika-H3-Flex](https://huggingface.co/ReDiverse/ReDiverse-Pika-H3-Flex) · ReDiverse · non précisé · créée le 2026-11-16
  La carte sauvegardée contient uniquement une erreur HTTP 401 et ne peut donc pas être lue. Les métadonnées API identifient un adaptateur Pika-H3-Flex, mais la carte ne fournit aucune description vérifiable.
  - Licence déclarée : `minimax-h3-community`
- **nouveau** · [BennyDaBall/HyperFlow-H3-Flash-NVFP4-ComfyUI](https://huggingface.co/BennyDaBall/HyperFlow-H3-Flash-NVFP4-ComfyUI) · HyperFlow / H3 Flash · quantification / reconditionnement · créée le 2026-11-15
  Conversions ComfyUI NVFP4 W4A4 des deux transformers HyperFlow H3 Flash, calibrées pour le texte, les images de début et de fin et les images de référence. Les matrices denses sont quantifiées, tandis que les paires de faible rang et les modules d’embedding conservent leurs valeurs amont.
  - Mémoire : L’accélération FP4 demande un GPU NVIDIA Blackwell (RTX 50, RTX PRO Blackwell ou DGX Spark). Conversion réalisée sur trois RTX PRO 6000 Blackwell et une RTX 5090 ; mesures sur une RTX 5090. Aucun pic de VRAM ou besoin de RAM indiqué.
  - Vitesse : RTX 5090, ComfyUI 0.45.0, FL2VA 1344×768, 124 images, Euler CFG 1, traitement à chaud avec décodage et sauvegarde : 45,8 s à 6 pas, 36,6/55,7 s à 4/8 pas. MAX SPEED avec attention clairsemée et VAE Sol INT8 : 23,4/29,4/39,5 s à 4/6/8 pas. Mesures NVFP4 sur un seul passage à chaud.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image), ref2va (omni-référence)
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **nouveau** · [S3ckn11g0r/CROWN-MiniMax-H3-HyperPDMD-HD-3-4Step-LoRA](https://huggingface.co/S3ckn11g0r/CROWN-MiniMax-H3-HyperPDMD-HD-3-4Step-LoRA) · CROWN HyperPDMD-HD · LoRA peu de pas · créée le 2026-11-14
  La suite LoRA HyperPDMD-HD de NineCrowns vise la génération H3 en trois ou quatre pas, avec netteté et compensation des erreurs de quantification en BF16, ConvRot INT8 et GGUF Q4_K_M. Les adaptateurs FL2VA et Ref2VA sont fournis au rang moyen compressé 38 et au rang complet 64.
  - Mémoire : Annonce moins de 9 Gio de VRAM avec UnetLoaderGGUFAdvanced et patch_dtype=target ; recommande INT8 élagué pour 16 à 24 Go et BF16 sur station ou cloud. Distillation sur 8 GPU NVIDIA B200.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image), ref2va (omni-référence)
  - Licence déclarée : `apache-2.0`
- **nouveau** · [moonbox-dev/hyperflow-h3-flash-GGUF](https://huggingface.co/moonbox-dev/hyperflow-h3-flash-GGUF) · HyperFlow / H3 Flash · quantification / reconditionnement · créée le 2026-11-12
  Moonbox reprend quatre fichiers GGUF FL2VA de HyperFlow H3 Flash produits par l’éditeur, avec seulement un changement de nom. Seul le transformer est inclus ; la suite de la carte reproduit une documentation amont couvrant d’autres formats et tâches.
  - Mémoire : Q4_K_M est annoncé utilisable sur un GPU de 24 Go. Les essais GGUF amont reproduits utilisent des GPU de 24/32 Go avec au moins 16 Go de RAM et --fast-disk sur les PC de 16/32 Go ; les GPU de 16 Go ne sont pas mesurés.
  - Vitesse : Mesures amont reproduites, ComfyUI Q4_K_M à 1344×768, 6 pas et au moins 64 Go de RAM : RTX 5090, 99/575 s pour des clips de 5,2/15 s ; RTX 4090, 157/830 s. Ce ne sont pas des essais distincts du miroir.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image)
  - Licence déclarée : `minimax-h3-community-license`
- **nouveau** · [moonbox-dev/hyperflow-h3-flash-ref2va-GGUF](https://huggingface.co/moonbox-dev/hyperflow-h3-flash-ref2va-GGUF) · HyperFlow / H3 Flash · quantification / reconditionnement · créée le 2026-11-12
  Moonbox propose quatre quantifications GGUF du transformer HyperFlow H3 Flash Ref2VA produites par son éditeur, renommées sans autre modification. La carte amont reproduite décrit aussi des formats et tâches absents de ce miroir.
  - Mémoire : Les tests GGUF amont utilisent des GPU RTX de 24 et 32 Go avec au moins 16 Go de RAM ; les GPU de 16 Go ne sont pas mesurés. Utiliser --fast-disk sur les PC de 16 ou 32 Go de RAM.
  - Vitesse : Ref2VA GGUF amont, deux images, mode match, 1344×768, 6 pas : 135/660 s sur RTX 5090, 194/885 s sur RTX 4090, 401/2059 s sur RTX 3090 pour des vidéos de 5,2/15 s. Mesures amont, sans test distinct du miroir.
  - Tâches : ref2va (omni-référence)
  - Licence déclarée : `minimax-h3-community-license`
- **nouveau** · [Lakonik/pi-H3](https://huggingface.co/Lakonik/pi-H3) · pi-H3 · modèle distillé peu de pas · créée le 2026-11-12
  Adaptateurs 2 pas et 4 pas de MiniMax H3 combinant la distillation à peu de pas pi-Flow v2 et DWD (Decoding Without a Decoder), qui prédit les images vidéo directement au dernier pas, sans décodeur VAE. La version 1.5 améliore la cohérence image vers vidéo et réduit un peu le scintillement par rapport à la 1.0.
  - Vitesse : Aucun chronométrage ; la carte parle de la façon la plus rapide de générer des vidéos MiniMax H3 avec audio synchronisé (2 ou 4 pas).
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image)
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **nouveau** · [johndpope/MiniMax-H3-MPEG-Diffusion](https://huggingface.co/johndpope/MiniMax-H3-MPEG-Diffusion) · MPEG-Diffusion pour H3 · non précisé · créée le 2026-11-12
  Poids de recherche pour l'échantillonnage à deux pistes en résolution mixte sur le DiT de MiniMax H3 : cartes K/V ajustées et têtes de région qui donnent une région en pleine résolution (un visage par exemple) pendant que le reste est rendu en demi-résolution. La LoRA prévue par la méthode n'est pas publiée.
  - Vitesse : 1,94 fois la vitesse de la pleine résolution sur une vidéo de 22 images en 1344x768 (RTX 5090).
  - Tâches : autre (échantillonnage vidéo à résolution mixte ; tâches non précisées)
  - Licence déclarée : `minimax-h3-community-license`
- **rattrapé** · [akhaliq/minimax-h3-image-pdmd-2step](https://huggingface.co/akhaliq/minimax-h3-image-pdmd-2step) · PDMD · fusion · créée le 2026-11-10
  Ce dépôt applique le LoRA pDMD 2-NFE à MiniMax-H3-Image pour générer et éditer des images en deux évaluations jusqu’à 16 MP natifs. Il fournit deux formats de LoRA, un checkpoint ComfyUI déjà fusionné et un transformeur converti pour Diffusers, ainsi que des recettes optionnelles de finition.
  - Mémoire : Les grilles sont rendues sur un H200 de 141 Go avec un pic de mémoire GPU de 84 Go et l’encodeur Pruna 4B ; la finition IC lourde atteint 95 Go. La démonstration utilise une tranche ZeroGPU RTX PRO 6000.
  - Vitesse : À 4096x4096 en bf16/FA3 sur un H200 : environ 17,4 s en 2 étapes contre 25,1 s en 6 étapes avec le modèle de base, soit 1,4 fois plus rapide ; la finition IC ajoute environ 33 s. Une autre grille indique 17,7 s par image. ComfyUI annonce environ 20 s à 2048² sur H200 avec DiT bf16 et encodeur int8. La démonstration FP8/Triton annonce 4,6 s à 2048² avec finition légère et 1 à 1,5 s pour les prévisualisations de 1 MP en deux étapes.
  - Tâches : image
  - Licence déclarée : `apache-2.0`
- **rattrapé** · [BennyDaBall/HyperFlow-H3-Flash-INT8-ComfyUI](https://huggingface.co/BennyDaBall/HyperFlow-H3-Flash-INT8-ComfyUI) · HyperFlow / H3 Flash · quantification / reconditionnement · créée le 2026-11-07
  Quantification tierce INT8 ConvRot de HyperFlow H3 Flash pour les kernels natifs de ComfyUI. La mise à jour du 15 novembre remplace les valeurs INT8 initialement copiées par un nouveau calcul depuis BF16 et ajoute la compatibilité avec HyperFlow Loader.
  - Mémoire : Essai sur RTX 5090 de 32 Go et 64 Go de RAM ; pic GPU total de 23,6 Gio avec legacy ; poids de 15,9 à 16,3 Go.
  - Vitesse : Moyenne de 46,1 s à chaud pour 1344×768, 124 images (5,2 s à 24 fps), audio, 6 pas, CFG 1, RTX 5090, CK attention et patcher legacy ; environ 38 s avec sol-attn tau 1,25. Cinq graines, démarrage à froid exclu.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image), ref2va (omni-référence)
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **rattrapé** · [FastVideo/FastH3-Omni-Comfy](https://huggingface.co/FastVideo/FastH3-Omni-Comfy) · Famille FastH3 · quantification / reconditionnement · créée le 2026-10-20
  Reconditionnements BF16 et INT8 ConvRot de la version finale FastH3 Omni pour ComfyUI, permettant de générer vidéo et audio synchronisé depuis des références image, vidéo et audio ordonnées. Le dépôt fournit aussi les encodeurs et VAE compatibles.
  - Mémoire : L’accélération de l’encodage de texte NVFP4 nécessite Blackwell ; les encodeurs BF16 ou INT8 sont recommandés ailleurs. Aucune quantité de VRAM pour cet ensemble.
  - Tâches : ref2va (omni-référence), référence audio
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **rattrapé** · [FastVideo/FastVideo-FastH3-Trim-Comfy](https://huggingface.co/FastVideo/FastVideo-FastH3-Trim-Comfy) · Famille FastH3 · quantification / reconditionnement · créée le 2026-10-06
  Reconditionnement ComfyUI de FastH3 Trim expérimental, avec 42 blocs de transformeur et conditionnement temporel de rang 16, échantillonné en huit pas. Quatre précisions du modèle de diffusion sont décrites, avec encodeurs et VAE.
  - Mémoire : NVFP4 : Blackwell RTX 50, RTX PRO 6000 ou DGX Spark ; FP8 : Ada/RTX 40 ou ultérieur ; INT8 : NVIDIA récent. Capacité de VRAM non précisée.
  - Tâches : t2va (texte)
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **rattrapé** · [Wuli-art/MiniMax-H3-Turbo](https://huggingface.co/Wuli-art/MiniMax-H3-Turbo) · Wuli H3 Turbo · modèle distillé peu de pas · créée le 2026-09-23
  Wuli MiniMax-H3 Turbo fournit T2VA/FL2VA en quatre, six ou huit étapes et Ref2VA en huit étapes, avec génération conjointe du son. Les versions six/huit étapes sont des transformeurs complets ; la version quatre étapes est un adaptateur associant un LoRA et les projections de sortie vidéo/audio fusionnées.
  - Mémoire : PyTorch avec CUDA est requis ; le parcours Ref active par défaut le déchargement sur CPU. Aucune capacité de VRAM ou de RAM n’est indiquée.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image), ref2va (omni-référence), référence audio
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **rattrapé** · [Robert1212star/TaoMate-H3-3Step-ComfyUI](https://huggingface.co/Robert1212star/TaoMate-H3-3Step-ComfyUI) · TaoMate-H3 / TaoMate-HD · quantification / reconditionnement · créée le 2026-09-13
  Conversions non officielles au format ComfyUI de deux LoRA TaoMate H3 distinctes en trois pas. Le checkpoint FL2VA passe de FP32 à BF16 en conservant le rang et l’orientation des matrices ; aucun réentraînement ni élagage n’est indiqué.
  - Tâches : fl2va (première et dernière image)
  - Licence déclarée : `minimax-h3-community`
- **rattrapé** · [aptech0081/MiniMax-H3-PDD-ComfyUI](https://huggingface.co/aptech0081/MiniMax-H3-PDD-ComfyUI) · H3 Acc-LoRAs / PDD · quantification / reconditionnement · créée le 2026-08-26
  Conversions ComfyUI des poids d’accélération PDD d’Alibaba PAI, avec LoRA séparées et modèles Ref2VA INT8 intégrant le tronc fusionné. Les variantes avec têtes intègrent 32 têtes vidéo et 32 têtes audio pour le chargement natif.
  - Tâches : fl2va (première et dernière image), ref2va (omni-référence)
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **rattrapé** · [joyfox/MiniMax-H3-Turbo](https://huggingface.co/joyfox/MiniMax-H3-Turbo) · H3 Turbo de Joyfox · LoRA peu de pas · créée le 2026-08-10
  LoRA d’accélération audio-vidéo à quatre pas pour le modèle BF16 H3 FL2VA de ComfyUI, avec texte, première image et dernière image facultative. La carte décrit aussi un nœud de compatibilité pour une régression audio de ComfyUI v0.31.0.
  - Vitesse : 175 à 180 s dans trois comparaisons, vidéo de 10 s, environ 0,9 mégapixel/image, 4 pas, intensité 1.0 ; matériel non précisé. Les autres variantes comparées utilisent aussi quatre pas.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image)
  - Licence déclarée : `aucune déclarée`
- **rattrapé** · [Kijai/MiniMax-H3_comfy](https://huggingface.co/Kijai/MiniMax-H3_comfy) · TurboH3 FL2VA-I2VA · quantification / reconditionnement · créée le 2026-08-07
  Cette brève carte de collection décrit TurboH3-FL2VA-I2VA converti et élagué en INT8 ConvRot pour ComfyUI, puis renvoie à une LoRA de distillation LightX2V. Elle fournit les réglages à quatre pas de la conversion TurboH3.
  - Tâches : fl2va (première et dernière image), i2va (première image)
  - Licence déclarée : `aucune déclarée`
- **rattrapé** · [silveroxides/MiniMax-H3_tests](https://huggingface.co/silveroxides/MiniMax-H3_tests) · Expérimentations H3 Silveroxides · LoRA peu de pas · créée le 2026-08-07
  Un dépôt d’expérimentations dont la courte carte renvoie aux LoRA turbo actuels, complets et élagués, dans silver_official_releases. Elle indique que la version v2 ajoute des couches de configuration d’attention optimisées pour l’inférence et ne nécessite pas de correctif du moteur d’attention.
  - Licence déclarée : `aucune déclarée`
- **rattrapé** · [Abiray/MiniMax-H3-Turbo-Lora-Pruned-ComfyUI](https://huggingface.co/Abiray/MiniMax-H3-Turbo-Lora-Pruned-ComfyUI) · LarryVRH Turbo · LoRA peu de pas · créée le 2026-08-06
  Version élaguée et reformatée pour ComfyUI de la LoRA H3 Turbo de LarryVRH, destinée aux modèles H3 élagués ou à courbes. Elle utilise le chargement LoRA standard pour accélérer la vidéo avec audio stéréo synchronisé à 32 kHz.
  - Tâches : t2va (texte), i2va (première image), retouche vidéo
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **rattrapé** · [t8star/minimax-h3-4step-turbo-loras-comfyui-exp](https://huggingface.co/t8star/minimax-h3-4step-turbo-loras-comfyui-exp) · LarryVRH Turbo · LoRA peu de pas · créée le 2026-08-06
  Adaptation pour ComfyUI du LoRA H3 Turbo de LarryVRH. La courte carte signale des saturations audio à quatre pas et recommande 8 à 10 pas ou le sampler à double horloge de l’auteur.
  - Tâches : fl2va (première et dernière image)
  - Licence déclarée : `aucune déclarée`

## Quantification et portages

Familles nouvelles : **Portage AXERA AX8860**, **H3 ncnn Vulkan**, **MiniMax H3 Duo pour AI Pod**, **MiniMini-H3**.

- **nouveau** · [OrientLuna/MiniMini-H3-FL2VA](https://huggingface.co/OrientLuna/MiniMini-H3-FL2VA) · MiniMini-H3 · quantification / reconditionnement · créée le 2026-12-04
  MiniMini-H3-FL2VA v1.0 associe quantification mixte W3A8/W4A8, résidus SVDQuant de rang 32 et distillation du mouvement. Il conserve les 50 blocs, toute la largeur FFN et les têtes d’attention dans un fichier spécifique à OrbitX2V.
  - Mémoire : Cible les GPU grand public de 12 à 16 GiB ; les tests RTX 4090 atteignent 12,10 à 12,16 GiB avec tous les blocs résidents. Des options de transfert des blocs sont prévues pour les budgets inférieurs.
  - Vitesse : RTX 4090, 1024x576, 124 images, 20 pas : débruitage de 147,42 à 161,25 s sur quatre scènes, contre 139,80 à 152,39 s pour INT8 officiel avec keep=24. La carte annonce environ 5 à 15 % de ralentissement.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image)
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **nouveau** · [sfumato-ai/MiniMax-H3-NVFP4](https://huggingface.co/sfumato-ai/MiniMax-H3-NVFP4) · NVFP4, INT4 et INT8 ConvRot · quantification / reconditionnement · créée le 2026-12-02
  Poids NVFP4 natifs Blackwell pré-calibrés (12,83 Go par fichier) du transformer de MiniMax-H3 pour Ref2VA, FL2VA et MiniMax-H3-Image, produits par Sfumato pour son moteur tela. Cartes Blackwell uniquement.
  - Mémoire : Pic de VRAM de 16,2 à 16,4 GiB pour les remplacements Ref2VA (RTX PRO 6000) et de 14,1 à 14,3 GiB pour H3-Image en 16,82 Mpx ; les colonnes 4090 (W4A8, 6 GB Stream) concernent d'autres formats.
  - Vitesse : Temps DiT de 17,5 à 18,2 s sur des remplacements Ref2VA de 3 s (RTX PRO 6000, sm_120) contre 20,6 s pour la référence INT8 de 21 Go ; 7,3 à 8,2 s de DiT pour une image fixe de 16,82 Mpx.
  - Tâches : t2va (texte), fl2va (première et dernière image), ref2va (omni-référence), image
  - Licence déclarée : `minimax-h3-license`
- **nouveau** · [AXERA-TECH/MiniMax-H3-AX8860](https://huggingface.co/AXERA-TECH/MiniMax-H3-AX8860) · Portage AXERA AX8860 · quantification / reconditionnement · créée le 2026-11-30
  Ce portage de MiniMax-H3 pour AX8860 exécute l’encodeur de texte, l’encodeur visuel, le DiT et les deux VAE sur le NPU, avec un échantillonnage distillé fixé à quatre pas. Deux dossiers complets servent la génération depuis le texte et les images de début/fin, ou depuis des images de référence, via une CLI C++, un serveur HTTP et une interface web.
  - Mémoire : AX8860 SDK 0.6.0, quatre cœurs NPU. Mémoire NPU résidente d’environ 29,5 Gio ; à 768p 16:9 sur 5 s, pics de 39,0 Gio pour le texte, 42,0 Gio pour la première image et 41,4 Gio pour une référence. Pic mémoire du processus système d’environ 1,1 Gio à 768p ; pics NPU de 31 à 36 Gio aux résolutions inférieures.
  - Vitesse : AX8860, 4 cœurs NPU, 4 pas, première requête : 1344×768 sur 5 s/124 images en 520 s depuis le texte, 576 s depuis la première image et 575 s depuis une référence. Depuis le texte, 360p/240p demandent 39/19 s pour 3 s et 59/33 s pour 5 s. Démarrage d’environ 26 s.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image), ref2va (omni-référence)
  - Licence déclarée : `other`
- **nouveau** · [sfumato-ai/MiniMax-H3-INT4](https://huggingface.co/sfumato-ai/MiniMax-H3-INT4) · NVFP4, INT4 et INT8 ConvRot · quantification / reconditionnement · créée le 2026-11-29
  Paquets DiT W4A8 calibrés pour H3 Ref2VA, FL2VA et H3-Image, destinés au moteur C++ tela. La calibration combine des hessiennes audio/vidéo, SmoothQuant, une branche BF16 de rang 32 et Hadamard GPTQ.
  - Mémoire : CUDA sur RTX séries 30/40 et Blackwell. En W4A8 sur RTX 4090 : pic de 15,3 à 17,1 GiB pour les remplacements Ref2VA et de 13,3 GiB pour les images 3552×4736. Un budget de 6 GB en chargement progressif est présenté.
  - Vitesse : Temps du DiT W4A8 sur RTX 4090 : 73,8 s pour 5,17 s/124 images en 736×1312 ; 33,6 s pour 3 s/73 images en 736×1312 ; 34,4 s en 1120×864 et 41,7 s en 1280×736 pour des clips de 3 s. Nombre de pas non indiqué ; ces durées concernent le DiT seul.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image), ref2va (omni-référence), retouche vidéo, image
  - Licence déclarée : `minimax-h3-license`
- **nouveau** · [nvidia/MiniMax-H3-NVFP4](https://huggingface.co/nvidia/MiniMax-H3-NVFP4) · NVFP4, INT4 et INT8 ConvRot · quantification / reconditionnement · créée le 2026-11-25
  Conversion NVFP4 par NVIDIA Model Optimizer de la chaîne T2VA MiniMax-H3 au format diffusers. Elle quantifie 248 couches linéaires d’attention et de propagation, conserve les couches sensibles et AdaLN en précision supérieure et laisse encodeur texte, VAE et ordonnanceurs inchangés ; les variantes FL2VA et Ref2VA sont exclues.
  - Mémoire : Linux et NVIDIA Blackwell B300/GB300 sont indiqués ; les essais utilisent GB300 et TensorRT-LLM. Aucun pic de VRAM ni besoin de RAM n’est donné.
  - Tâches : t2va (texte)
  - Licence déclarée : `nvidia-open-model-agreement`
- **nouveau** · [AbstractFramework/minimax-h3-8bit](https://huggingface.co/AbstractFramework/minimax-h3-8bit) · Portages MLX (Apple silicon) · quantification / reconditionnement · créée le 2026-11-22
  La carte enregistrée contient seulement ERROR HTTP 401 ; aucune description du modèle n’est disponible dans ce fichier.
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **nouveau** · [nihui-szyl/h3-ncnn](https://huggingface.co/nihui-szyl/h3-ncnn) · H3 ncnn Vulkan · quantification / reconditionnement · créée le 2026-11-19
  Des graphes, poids et données de tokenizer MiniMax H3 convertis pour h3-ncnn-vulkan prennent en charge le texte, les images de début/fin et les références multimodales avec audio stéréo. La version comprend des banques de modulation BF16 portables et des banques pi-H3 facultatives pour les adaptateurs VAE en deux et quatre pas.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image), ref2va (omni-référence), référence audio
  - Licence déclarée : `minimax-h3-community-license`
- **nouveau** · [yichengup/minimax_h3-tyc-zs05-ltxqnorm-int8-convrot](https://huggingface.co/yichengup/minimax_h3-tyc-zs05-ltxqnorm-int8-convrot) · NVFP4, INT4 et INT8 ConvRot · quantification / reconditionnement · créée le 2026-11-12
  Variante ComfyUI INT8 ConvRot du modèle H3 officiel élagué, ajustée par Yicheng sans nouvel entraînement. Elle vise des mouvements rapides plus marqués ; la carte signale des déchirures, des mélanges et l’entraînement d’objets voisins.
  - Tâches : i2va (première image)
  - Licence déclarée : `minimax-h3-community-license`
- **nouveau** · [manateelazycat/MiniMax-H3-Duo-AIPod](https://huggingface.co/manateelazycat/MiniMax-H3-Duo-AIPod) · MiniMax H3 Duo pour AI Pod · non précisé · créée le 2026-11-12
  Paquet de déploiement de MiniMax-H3 pour la boutique AI Pod : un portage en parallélisme de séquence sur deux machines, deux Jetson AGX Thor reliés par quatre ports optiques de 25 Gbps, exposé par une API HTTP de génération vidéo. Carte en chinois ; version actuelle 0.2.1 avec AI Pod/Agent 2.3.304.
  - Mémoire : Deux machines Jetson AGX Thor ; aucun chiffre de mémoire sur la carte.
  - Vitesse : Génération complète médiane de 39,14 s, dont 33,70 s d'échantillonnage en 20 pas, pour 832x480, 56 images à 24 i/s (environ 2,33 s de vidéo) ; le paquet final installé annonce une médiane de 37,77 s (échantillonnage 33,38 s). La première requête à cache CUDA vide a pris 222,66 s.
  - Tâches : t2va (texte)
  - Licence déclarée : `minimax-h3-community-license`
- **rattrapé** · [coolthor/MiniMax-H3-pruned-NVFP4](https://huggingface.co/coolthor/MiniMax-H3-pruned-NVFP4) · NVFP4, INT4 et INT8 ConvRot · quantification / reconditionnement · créée le 2026-08-04
  La carte enregistrée est indisponible : elle contient seulement une erreur HTTP 401. Les métadonnées API identifient un dépôt MiniMax-H3 quantifié, mais aucun usage ni aucune performance ne peuvent être relevés dans la carte.
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **rattrapé** · [molbal/MiniMax-H3-GGUF](https://huggingface.co/molbal/MiniMax-H3-GGUF) · Quantifications GGUF · quantification / reconditionnement · créée le 2026-08-03
  Quantifications GGUF de MiniMax H3 FL2VA et Ref2VA en formats standard et spécifiques. La carte indique un élagage en FP8 avant conversion GGUF pour FL2VA et exige le fork ComfyUI-GGUF de l’éditeur pour Q8_CR/U16G.
  - Mémoire : U16G est décrit comme dimensionné pour des cartes de 16 Go de VRAM ; aucune mesure de mémoire totale du pipeline ni de RAM.
  - Vitesse : U16G est annoncé plus rapide que Q4_0 sur des cartes décrites par la formulation ambiguë « 16GB> VRAM » ; aucun modèle de GPU, temps mesuré ou réglage de génération n’accompagne cette affirmation.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image), ref2va (omni-référence), référence audio
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **rattrapé** · [Abiray/MiniMax-H3-GGUF](https://huggingface.co/Abiray/MiniMax-H3-GGUF) · Quantifications GGUF · quantification / reconditionnement · créée le 2026-08-03
  Quantifications GGUF des modèles H3 FL2VA et Ref2VA de base, avec encodeurs de texte et VAE audio/vidéo. La carte décrit les entrées première/dernière image et références multimodales, des sorties de 4 à 15 secondes et l’audio stéréo natif.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image), ref2va (omni-référence), référence audio
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **rattrapé** · [lilcheaty/MiniMax-H3-NVFP4](https://huggingface.co/lilcheaty/MiniMax-H3-NVFP4) · NVFP4, INT4 et INT8 ConvRot · quantification / reconditionnement · créée le 2026-08-03
  Quantifications NVFP4 de MiniMax-H3 FL2VA et Ref2VA pour ComfyUI, issues des reconditionnements Comfy-Org. Le dépôt comprend des modèles de diffusion élagués ou complets et des copies de poids à précision mixte, d’un encodeur et de VAE.
  - Mémoire : Le NVFP4 natif nécessite Blackwell. Le DiT élagué occupe 11 944 Mo ; la carte propose un RTX 5090 de 32 Go avec déchargement de l’encodeur sur CPU. Sur RTX PRO 6000 de 96 Go, 362 images passent à 1152x640 ou 768x960, mais 1344x768 provoque un arrêt forcé ; cette dernière taille est annoncée sûre à 124 images.
  - Vitesse : RTX PRO 6000 Blackwell de 96 Go, ComfyUI 0.30.0, Ref2VA, 864x480, 39 images, 20 étapes, res_multistep/beta : 1,90 s par itération en NVFP4 élagué contre 2,17 en INT8, soit 12,4 % de temps en moins. Ces mesures précèdent la reconstruction en une seule quantification et n’ont pas été répétées. À 362 images et 20 étapes : 29,51 s par itération à 768x960 et 28,73 à 1152x640.
  - Tâches : i2va (première image), fl2va (première et dernière image), ref2va (omni-référence), référence audio
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **rattrapé** · [Merserk/MiniMax-H3-INT4-ConvRot](https://huggingface.co/Merserk/MiniMax-H3-INT4-ConvRot) · NVFP4, INT4 et INT8 ConvRot · quantification / reconditionnement · créée le 2026-08-03
  Conversions communautaires INT4 ConvRot de MiniMax H3 pour ComfyUI, avec checkpoints FL2VA et Ref2VA complets ou élagués et encodeur texte INT4. La carte recommande les checkpoints élagués et le déchargement mémoire pour les GPU de 12 Go.
  - Mémoire : Pour les GPU de 12 Go, commencer par un checkpoint élagué avec déchargement mémoire ComfyUI ; 32 Go ou plus de RAM et un SSD NVMe rapide sont recommandés.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image), ref2va (omni-référence), référence audio
  - Licence déclarée : `minimax-h3-community-license`

## Contrôle, flux continu et modèles de monde

Familles nouvelles : **H3 Seamless Chain**, **H3 Long Videos**, **LynnReal Hand**, **ViewNeXt**.

- **nouveau** · [Journey9ni/ViewNeXt](https://huggingface.co/Journey9ni/ViewNeXt) · ViewNeXt · adaptateur de contrôle · créée le 2026-12-03
  ViewNeXt synthétise de nouveaux points de vue à partir d’une ou de quelques images de scène avec poses connues. Ses adaptateurs produisent des vues fixes aux poses demandées ou une vidéo suivant une trajectoire ; une variante distillée par PDMD permet la vidéo en six pas.
  - Tâches : image, autre
  - Licence déclarée : `apache-2.0`
- **nouveau** · [akhaliq/MiniMax-H3-Image-Fun-Controlnet-Union-2.0](https://huggingface.co/akhaliq/MiniMax-H3-Image-Fun-Controlnet-Union-2.0) · Fun ControlNet-Union · adaptateur de contrôle · créée le 2026-11-17
  Assemblage communautaire de H3-Image et Fun ControlNet-Union 2.0 avec scripts de validation. Les contrôles fonctionnels utilisent le modèle vidéo H3 ; la carte signale explicitement l’échec du contrôle sur H3-Image à six pas et utilise des images répétées en vidéo pour contrôler une image fixe.
  - Mémoire : Un H200 utilisé pour reproduire les démonstrations officielles ; aucun minimum de VRAM ou RAM indiqué.
  - Vitesse : Contrôle d’image fixe par 22 images répétées : environ 8 min sur H200 ; neuf démonstrations en environ une heure, téléchargements compris. Démonstrations à 40 pas, budget 704×1280, 24 images/s.
  - Tâches : retouche vidéo, image
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **nouveau** · [shaohao011/LynnReal-Hand-Base-1.0](https://huggingface.co/shaohao011/LynnReal-Hand-Base-1.0) · LynnReal Hand · modèle de monde · créée le 2026-11-15
  Modèle de monde vidéo contrôlé par une image initiale, du texte, une vidéo de mouvement des mains et des poses caméra alignées. Son modèle de 33 milliards de paramètres effectue une génération bidirectionnelle de séquence complète avec des tables AdaLN liées à un calendrier précis.
  - Mémoire : GPU CUDA Hopper avec FlashAttention-3 requis ; configuration de référence sur un H200. Linux, Python 3.10, PyTorch 2.9.1 CUDA 12.8.
  - Tâches : i2va (première image), autre
  - Licence déclarée : `minimax-h3-community`
- **rattrapé** · [Smite79/MiniMax-H3-Longvideos](https://huggingface.co/Smite79/MiniMax-H3-Longvideos) · H3 Long Videos · non précisé · créée le 2026-08-14
  Un ensemble de nœuds ComfyUI produit de longues vidéos MiniMax-H3 avec son à partir d’un récit par paragraphes, chaque plan reprenant la dernière image du précédent. Il utilise des références de personnages, des contrôles de dialogue par Whisper, des reprises et corrections locales, et une harmonisation des couleurs.
  - Tâches : t2va (texte), i2va (première image), ref2va (omni-référence)
  - Licence déclarée : `gpl-3.0`
- **rattrapé** · [joeygambino/MiniMax-H3-Multishot-Workflow](https://huggingface.co/joeygambino/MiniMax-H3-Multishot-Workflow) · H3 Seamless Chain · non précisé · créée le 2026-08-04
  Un ensemble de nœuds et de workflows ComfyUI enchaîne des clips MiniMax-H3 en une vidéo continue avec son. La version 2.7.0 ajoute des références vocales par sujet, corrige les enchaînements par images de frontière et ajoute une correction finale des textures et couleurs ; ce dépôt ne contient aucun poids.
  - Mémoire : Les réglages par défaut visent des GPU de 16 à 24 Go. Guide GGUF : Q8_0 pour 32 Go, Q5_1 pour 24 à 32 Go, Q4_0 pour 16 Go. low_ram_master écrit les plans terminés sur disque et limite le pic de RAM à environ deux plans ; l’encodeur distant libère plus de 15 Go sur la carte de rendu.
  - Vitesse : La carte annonce environ 2 secondes pour décoder une prévisualisation pleine résolution avec le TAE de 9 Mo, contre environ une minute par plan avec le VAE complet. Certains caches économiseraient 14 à 29 % du temps avec une déformation visible des personnes ; le matériel et les conditions complètes ne sont pas précisés.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image), ref2va (omni-référence), référence audio
  - Licence déclarée : `apache-2.0`

## Édition : personnes, régénération, propagation

Familles nouvelles : **MTVEdit-H3**, **Suppression de personnes et véhicules**, **FaceSwap UntMods**, **Aptech H3 remplacement de personnage**, **H3 Re-Time**, **ReFrameVideo**, **Horloge variable MATLOW**, **H3Remover**.

- **nouveau** · [aptech0081/h3_ref_char_replace_v1](https://huggingface.co/aptech0081/h3_ref_char_replace_v1) · Aptech H3 remplacement de personnage · adaptateur / LoRA · créée le 2026-11-30
  Un LoRA MiniMax H3 Ref2VA remplace une ou deux personnes dans une courte vidéo par des personnages de référence, en suivant la scène, la caméra, le mouvement et le son. La version 1.1 fournit un adaptateur complet et une version réduite par rang de Frobenius, dont le rendu est plus doux.
  - Tâches : ref2va (omni-référence), retouche vidéo, référence audio
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **nouveau** · [Alex240z/H3-Re-Time-v1](https://huggingface.co/Alex240z/H3-Re-Time-v1) · H3 Re-Time · adaptateur / LoRA · créée le 2026-11-26
  Un LoRA FL2VA de rang 16 adapte H3 à des latents sans compression temporelle, issus du VAE d’image, pour restaurer des vidéos par fenêtres glissantes. Il cible l’attention, AdaLN et les blocs MLP en excluant les poids de sortie pour rester compatible avec les adaptateurs PDD/turbo.
  - Tâches : retouche vidéo
  - Licence déclarée : `other`
- **nouveau** · [MATLOWAI/MiniMax-H3-Variable-Clock](https://huggingface.co/MATLOWAI/MiniMax-H3-Variable-Clock) · Horloge variable MATLOW · adaptateur / LoRA · créée le 2026-11-26
  LoRA expérimentaux de rang 16 et workflows donnant à H3 une horloge temporelle variable pour les ralentis et le changement de rythme vidéo. La version Stage-2 K=3 associe un débruitage en deux passes à une boucle RYS amortie et des LoRA facultatifs, tout en conservant les modèles K=2 antérieurs.
  - Mémoire : Entraînement antérieur : une RTX PRO 6000 ; aucun besoin de VRAM ou RAM d’inférence indiqué.
  - Vitesse : Workflow Pika Stage-2 antérieur : 90 s sur une machine de test non précisée ; images source 20 à 92, inject 0.45 et trois derniers points Pika. Ce temps ne concerne pas K=3.
  - Tâches : t2va (texte), retouche vidéo
  - Licence déclarée : `mit`
- **nouveau** · [akatz-ai/MiniMax-H3-Image-Character-Swap-LoRA](https://huggingface.co/akatz-ai/MiniMax-H3-Image-Character-Swap-LoRA) · Character Swap et Person Remover d'akatz-ai · LoRA tiré d'un jeu de données · créée le 2026-11-20
  LoRA H3 Image de rang 16 pour remplacer une personne par un personnage de fiche de référence en conservant pose, cadrage et lumière de la source. La dernière phase d’entraînement utilise 140 paires d’édition et 18 exemples de validation distincts.
  - Mémoire : Testé dans ComfyUI 0.45.0 sur RTX 4090 avec VRAM dynamique ; aucune capacité requise précisée.
  - Tâches : image
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **nouveau** · [lovartai/MTVEdit-H3](https://huggingface.co/lovartai/MTVEdit-H3) · MTVEdit-H3 · adaptateur / LoRA · créée le 2026-11-20
  MTVEdit-H3 est une LoRA Ref2VA entraînée pour réduire la dégradation visuelle et sonore lors d’éditions vidéo successives par instruction. La carte distingue les pertes du DiT de celles du VAE et recommande H3-MT-VAE lorsque le flux décode et réencode plusieurs fois.
  - Tâches : ref2va (omni-référence), retouche vidéo
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **nouveau** · [VoidEclipseAI/MiniMax-H3-ReFrame-VideoInpainting-LoRA](https://huggingface.co/VoidEclipseAI/MiniMax-H3-ReFrame-VideoInpainting-LoRA) · ReFrameVideo · adaptateur / LoRA · créée le 2026-11-18
  ReFrameVideo est un LoRA Ref2VA qui régénère des vidéos retouchées, remplit les zones grises RGB 128 et raccorde les sujets déplacés au décor. Un éditeur à calques prépare la vidéo, le masque, les références et le prompt ; une première image propre peut stabiliser le résultat.
  - Mémoire : Une RTX 4090 est utilisée pour le temps de génération annoncé ; aucun besoin chiffré de VRAM n’est donné.
  - Vitesse : Environ 4 à 5 minutes pour un clip de 5 s sur RTX 4090 en 768p et 6 pas avec le LoRA Pika recommandé.
  - Tâches : retouche vidéo, ref2va (omni-référence)
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **nouveau** · [chenkangjie1123/H3Remover](https://huggingface.co/chenkangjie1123/H3Remover) · H3Remover · non précisé · créée le 2026-11-18
  La carte sauvegardée contient seulement une erreur HTTP 401 ; aucune description du modèle n’y est lisible. Les métadonnées API identifient séparément un adaptateur H3 à accès contrôlé, avec des tags de suppression d’objets vidéo.
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **nouveau** · [jialidddh/MiniMax-H3-People-Vehicle-Removal-LoRA](https://huggingface.co/jialidddh/MiniMax-H3-People-Vehicle-Removal-LoRA) · Suppression de personnes et véhicules · adaptateur / LoRA · créée le 2026-11-15
  Cette LoRA MiniMax-H3 Ref2VA retire personnes et véhicules de scènes en perspective ou panoramiques à 360 degrés, à partir d’images de référence ordonnées dans le temps. L’entraînement associe reconstruction panoramique et paires de suppression en perspective, sans cibles de suppression panoramique appariées.
  - Tâches : ref2va (omni-référence), retouche vidéo
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **rattrapé** · [Viggle/Viggle-Image-Swap](https://huggingface.co/Viggle/Viggle-Image-Swap) · Modèles Viggle · adaptateur / LoRA · créée le 2026-10-27
  LoRA de rang 256 pour Qwen/Qwen-Image-2.1 qui remplace chaque personne d'une image par un personnage tiré d'une planche de personnage, en gardant pose, expression, cadrage, décor et lumière. Échantillonne en 6 pas sans CFG, ou avec un relais Turbo optionnel (2 + 6 pas).
  - Mémoire : Mesuré sur une B200 : pic de 46 Go (55 Go, 51,3 GiB, avec `--turbo`).
  - Vitesse : Environ 2,2 s par image (sortie 1344x768, une planche, bf16, B200, modèles chargés) ; environ 4,1 s avec `--turbo`.
  - Tâches : image
  - Licence déclarée : `qwen-research`
- **rattrapé** · [UntMods/FaceSwap_MiniMaxH3_REF2VA](https://huggingface.co/UntMods/FaceSwap_MiniMaxH3_REF2VA) · FaceSwap UntMods · adaptateur / LoRA · créée le 2026-09-15
  Une LoRA élaguée pour MiniMax H3 Ref2VA remplace l’identité du visage dans une vidéo par les identités de référence. La carte mentionne un workflow CRT-Nodes partagé et le déclencheur Faceswap.
  - Tâches : ref2va (omni-référence), retouche vidéo
  - Licence déclarée : `apache-2.0`
- **rattrapé** · [drbaph/Viggle-Animate-ComfyUI](https://huggingface.co/drbaph/Viggle-Animate-ComfyUI) · Modèles Viggle · quantification / reconditionnement · créée le 2026-09-05
  Conversions ComfyUI de Viggle-Animate pour remplacer une personne dans une vidéo à partir d’une image de référence. Le conditionnement utilise un embedding gelé au lieu d’un encodeur de texte, avec un sampler DMD2 à quatre pas.
  - Tâches : retouche vidéo
  - Licence déclarée : `minimax-h3-community-license`

## LoRA de style, de caméra et de mouvement

Familles nouvelles : **Transfert de style Ashmotv**, **STUDIO 1939**, **Archive Civitai EllaPriest45**, **Animation par images clés Alvdansen**, **Réentraînements et LoRA de SexGod1979**, **LoRA par sujet de malcolmrey**, **Style animation 3D de SOLRICKS**, **LoRA MLP Sulphur de T8star**, **LoRA de Playtime-AI**, **Mouvement H3 AnimateDiff**, **Mouvement humain amélioré**, **LoRA d’anatomie et de mouvement Hearmeman**, **Couverture cinématographique en plusieurs plans**, **Renforcement du mouvement Rzgar**, **MATLOWAI ORB360 et CardSpin**, **Style Waryusya**.

- **nouveau** · [t8star/Minimax-H3-Sulphur3-MLP-Loars-Comfy](https://huggingface.co/t8star/Minimax-H3-Sulphur3-MLP-Loars-Comfy) · LoRA MLP Sulphur de T8star · adaptateur / LoRA · créée le 2026-12-03
  Conversions indépendantes limitées aux MLP/FFN de LoRA H3 existants pour Sulphur-3 dans ComfyUI, sans réentraînement. Les versions au rang d’origine et les versions SVD plafonnées au rang 8 retirent les correctifs hors MLP pour tester leur compatibilité.
  - Tâches : i2va (première image)
  - Licence déclarée : `per-file-upstream-terms`
- **nouveau** · [Ashmotv/H3-Style-Transfer-LoRA](https://huggingface.co/Ashmotv/H3-Style-Transfer-LoRA) · Transfert de style Ashmotv · adaptateur / LoRA · créée le 2026-11-25
  Ces LoRA Ref2VA génèrent une nouvelle vidéo à partir d’un prompt de contenu et d’une image ou vidéo de référence stylistique. Le dépôt comprend deux adaptateurs principaux, deux fusions expérimentales par concaténation de rang et deux checkpoints de test v3.
  - Mémoire : La recette d’entraînement mentionne un H100 ; aucun besoin de VRAM/RAM pour l’inférence.
  - Tâches : ref2va (omni-référence)
  - Licence déclarée : `minimax-community-license`
- **nouveau** · [kentskooking/MiniMax-H3-AnimateDiff-LoRAs](https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-LoRAs) · Mouvement H3 AnimateDiff · adaptateur / LoRA · créée le 2026-11-22
  Deux LoRA de mouvement de rang 16 pour H3 FL2VA produisent du mouvement entre images de début et de fin, ou une boucle depuis une image unique. Ils fonctionnent avec un prompt vide, avec ou sans LoRA Turbo.
  - Tâches : i2va (première image), fl2va (première et dernière image)
  - Licence déclarée : `aucune déclarée`
- **nouveau** · [waryusya/waryusya_MiniMaxH3](https://huggingface.co/waryusya/waryusya_MiniMaxH3) · Style Waryusya · adaptateur / LoRA · créée le 2026-11-19
  LoRA de style anime et illustration pour MiniMax-H3, avec traits marqués et esthétique de personnages, kemono et garçons. Les variantes image et vidéo comprennent des fichiers dont les couches de poids audio ont été retirées.
  - Tâches : image, t2va (texte), i2va (première image)
  - Licence déclarée : `apache-2.0`
- **nouveau** · [JOKER141/H3-Dance-LoRA_Beat-Sync-Concept-Slider](https://huggingface.co/JOKER141/H3-Dance-LoRA_Beat-Sync-Concept-Slider) · LoRA d'action et curseurs · adaptateur / LoRA · créée le 2026-11-17
  Deux adaptateurs MiniMax-H3 combinables ciblent la chorégraphie et le mouvement synchronisé au rythme. La LoRA agit sur les mouvements du corps et les poses des mains ; le curseur module les accents rythmiques et la fluidité.
  - Tâches : autre
  - Licence déclarée : `minimax-h3-community-license`
- **rattrapé** · [MATLOWAI/MiniMax-H3-ORB360-CardSpin](https://huggingface.co/MATLOWAI/MiniMax-H3-ORB360-CardSpin) · MATLOWAI ORB360 et CardSpin · adaptateur / LoRA · créée le 2026-09-28
  Ces LoRA Ref2VA de rang 32 produisent une orbite horaire de 360 degrés autour d’un sujet immobile ou font tourner la photographie comme une carte mince. ORB360 step 1500 est recommandé pour le détail des orbites ; les deux CardSpin adoucissent l’image.
  - Mémoire : Entraînement sur une NVIDIA RTX PRO 6000 de 96 GB ; mémoire d’inférence non précisée.
  - Tâches : ref2va (omni-référence)
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **rattrapé** · [SOLRICKS/3D-Animation-Style-MiniMax-H3](https://huggingface.co/SOLRICKS/3D-Animation-Style-MiniMax-H3) · Style animation 3D de SOLRICKS · adaptateur / LoRA · créée le 2026-09-27
  La carte enregistrée est vide (la récupération a renvoyé un texte d'erreur HTTP 401). D'après l'API : un fichier LoRA de rang 16, 3dsrx_minimax_h3_rank16-step00001250.safetensors, étiqueté 3d-animation, text-to-video et image-to-video, avec base_model MiniMaxAI/MiniMax-H3.
  - Tâches : t2va (texte), i2va (première image)
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **rattrapé** · [Playtime-AI/Minimax_H3-Age_Slider](https://huggingface.co/Playtime-AI/Minimax_H3-Age_Slider) · LoRA de Playtime-AI · non précisé · créée le 2026-09-10
  Carte très courte annonçant une version Ref2VA expérimentale non testée, accompagnée d’une vidéo de démonstration de curseur d’âge. Elle ne précise ni architecture, ni plage d’intensité, ni rôle des autres fichiers.
  - Tâches : ref2va (omni-référence)
  - Licence déclarée : `apache-2.0`
- **rattrapé** · [SexGod1979/NaughtyTimes-MiniMax-H3](https://huggingface.co/SexGod1979/NaughtyTimes-MiniMax-H3) · Réentraînements et LoRA de SexGod1979 · adaptateur / LoRA · créée le 2026-09-07
  LoRA NSFW de rang 64 entraîné sur H3 FL2VA non élagué avec un mélange égal de T2V et I2V. L’auteur préfère l’adaptateur non élagué car l’entraînement inclut les projections AdaLN supprimées des modèles élagués.
  - Tâches : t2va (texte), i2va (première image)
  - Licence déclarée : `apache-2.0`
  - *présentée comme non censurée ou pour adultes*
- **rattrapé** · [malcolmrey/minimaxh3](https://huggingface.co/malcolmrey/minimaxh3) · LoRA par sujet de malcolmrey · adaptateur / LoRA · créée le 2026-09-05
  La carte ne contient aucun texte (seulement un en-tête avec une licence Apache-2.0). L'API liste de nombreux petits fichiers par sujet nommés minimaxh3_<nom>_v1_reflora.safetensors (environ 0,15 Go chacun) et minimaxh3_<nom>_v1_refmod.safetensors (presque vides), environ 146 Go au total.
  - Licence déclarée : `apache-2.0`
- **rattrapé** · [rzgar/minimax-h3_fl2v_8Step_motion_enhancer](https://huggingface.co/rzgar/minimax-h3_fl2v_8Step_motion_enhancer) · Renforcement du mouvement Rzgar · LoRA peu de pas · créée le 2026-09-04
  LoRA de mouvement et d’anatomie MiniMax-H3 construit à partir du LoRA LightX2V en huit pas, consacré aux contenus adultes. Le texte décrit la version en huit pas et propose aussi un fichier en quatre pas sans réglages complémentaires.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image)
  - Licence déclarée : `apache-2.0`
  - *présentée comme non censurée ou pour adultes*
- **rattrapé** · [vpakarinen/better-human-motion-h3-lora](https://huggingface.co/vpakarinen/better-human-motion-h3-lora) · Mouvement humain amélioré · adaptateur / LoRA · créée le 2026-09-02
  Un LoRA MiniMax H3 T2V/I2V présenté comme améliorant le réalisme des mouvements humains et la cohérence temporelle. La courte carte indique une force, une résolution et un nombre d’étapes recommandés et contient une vidéo de démonstration.
  - Tâches : t2va (texte), i2va (première image)
  - Licence déclarée : `apache-2.0`
- **rattrapé** · [JOKER141/MiniMax-H3-Combat-Base-V2](https://huggingface.co/JOKER141/MiniMax-H3-Combat-Base-V2) · LoRA d'action et curseurs · adaptateur / LoRA · créée le 2026-09-01
  Combat Base V2 est une LoRA de mouvement pour les scènes de combat et de dialogue, visant la continuité, les réactions aux coups, les déplacements et le jeu corporel. La carte décrit aussi des workflows de direction de combat général et à un contre plusieurs, et demande de préciser la chorégraphie dans le prompt.
  - Tâches : autre
  - Licence déclarée : `minimax-h3-community-license`
- **rattrapé** · [JOKER141/MiniMax-H3-General-Motion-Continuity-Repair](https://huggingface.co/JOKER141/MiniMax-H3-General-Motion-Continuity-Repair) · LoRA d'action et curseurs · adaptateur / LoRA · créée le 2026-09-01
  LoRA généraliste d'aide au mouvement (pas réservée au combat) visant les défaillances brèves de mouvement dans les clips MiniMax-H3 : ralentis indésirables, transitions manquantes, trajectoires de membres étranges, sauts périlleux et rotations. Entraînée sur 100 clips triés à la main ; la carte décrit V1 et V2. Carte bilingue anglais et chinois.
  - Tâches : autre (réparation de la continuité du mouvement ; la carte ne liste pas les tâches H3)
  - Licence déclarée : `minimax-h3-community-license`
- **rattrapé** · [Jojocodex/wushu-action-v7-minimax-h3-fl2va-ref2va-lora](https://huggingface.co/Jojocodex/wushu-action-v7-minimax-h3-fl2va-ref2va-lora) · LoRA d'espace et de caméra (Jojocodex) · adaptateur / LoRA · créée le 2026-08-30
  LoRA d’actions de wushu pour MiniMax H3, dont un modèle v7 E3 entraîné sur 924 clips d’arts martiaux avec le DiT INT8 ConvRot non élagué et l’encodeur texte BF16. Une section v8 décrit un entraînement sur des animations de modèles humains en trois vues, moins réalistes et susceptibles de produire des silhouettes blanches sur fond noir.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image)
  - Licence déclarée : `other`
- **rattrapé** · [Playtime-AI/Minimax_H3-Megan_Fox](https://huggingface.co/Playtime-AI/Minimax_H3-Megan_Fox) · LoRA de Playtime-AI · non précisé · créée le 2026-08-29
  La carte enregistrée contient uniquement une vidéo intégrée et un en-tête. Elle n’explique ni le type de modèle, ni son entraînement, ses tâches ou ses réglages.
  - Licence déclarée : `apache-2.0`
- **rattrapé** · [lovis93/studio-1939-old-animation-lora-minimax-h3](https://huggingface.co/lovis93/studio-1939-old-animation-lora-minimax-h3) · STUDIO 1939 · LoRA tiré d'un jeu de données · créée le 2026-08-25
  STUDIO 1939 est une LoRA de style pour MiniMax H3, entraînée sur une sélection d’un long métrage d’animation de 1939 présenté comme appartenant au domaine public. Deux rangs produisent un aspect de livre illustré peint ou des personnages en aplats sur fonds peints.
  - Vitesse : La carte rapporte 261 plans générés en 28 minutes et 108 en 21 minutes, ainsi qu’un flux accéléré d’environ 20 secondes par plan. Matériel, résolution, durée des plans et nombre de pas ne sont pas précisés.
  - Tâches : t2va (texte)
  - Licence déclarée : `minimax-h3-community-license`
- **rattrapé** · [Playtime-AI/Minimax_H3-Sydney_Sweeney](https://huggingface.co/Playtime-AI/Minimax_H3-Sydney_Sweeney) · LoRA de Playtime-AI · non précisé · créée le 2026-08-24
  La carte sauvegardée contient seulement des métadonnées et une vidéo intégrée ; elle ne décrit ni le modèle ni son utilisation. Le titre du dépôt mentionne Sydney Sweeney.
  - Licence déclarée : `apache-2.0`
- **rattrapé** · [ethanfel/H3_Cinematic_Multishot_Coverage](https://huggingface.co/ethanfel/H3_Cinematic_Multishot_Coverage) · Couverture cinématographique en plusieurs plans · non précisé · créée le 2026-08-24
  Workflow ComfyUI natif qui utilise une photographie comme référence sémantique Ref2VA pour demander huit vues de caméra fixes dans une seule vidéo H3. Il extrait une image au milieu de chaque plan et enregistre les vues séparées ainsi qu’une planche 4×2.
  - Tâches : ref2va (omni-référence), image
  - Licence déclarée : `minimax-h3-community-license`
- **rattrapé** · [SexGod1979/AfterMidnight-MiniMax-H3-NSFW](https://huggingface.co/SexGod1979/AfterMidnight-MiniMax-H3-NSFW) · Réentraînements et LoRA de SexGod1979 · adaptateur / LoRA · créée le 2026-08-18
  AfterMidnight est un LoRA de contenu adulte pour MiniMax H3 Ref2VA avec deux variantes entraînées sur le même jeu de données. La carte distingue sexytime, orientée mouvement, et une version plus douce orientée détail et style surréaliste, à utiliser séparément.
  - Tâches : ref2va (omni-référence)
  - Licence déclarée : `apache-2.0`
  - *présentée comme non censurée ou pour adultes*
- **rattrapé** · [Hearmeman/minimax-h3-loras](https://huggingface.co/Hearmeman/minimax-h3-loras) · LoRA d’anatomie et de mouvement Hearmeman · adaptateur / LoRA · créée le 2026-08-18
  Miroir des adaptateurs MiniMax-H3 de HearmemanAI publiés sur CivitAI, consacrés à l’anatomie adulte et au mouvement. La carte distingue les adaptateurs anatomiques entraînés sur images des adaptateurs d’action entraînés sur vidéos, fournit des réglages par version et des sommes de contrôle.
  - Tâches : t2va (texte), i2va (première image), ref2va (omni-référence), image
  - Licence déclarée : `minimax-h3-community-license`
  - *présentée comme non censurée ou pour adultes*
- **rattrapé** · [Jojocodex/minimax-h3-wushu-action-lora](https://huggingface.co/Jojocodex/minimax-h3-wushu-action-lora) · LoRA d'espace et de caméra (Jojocodex) · adaptateur / LoRA · créée le 2026-08-16
  LoRA de mouvement H3 entraînés pour les coups de poing, les coups de pied, le bâton et le combat. La carte décrit Wushu Action v5 à 3 000 pas d’entraînement et un adaptateur KungFu réentraîné séparément à 4 500 pas.
  - Tâches : t2va (texte)
  - Licence déclarée : `apache-2.0`
- **rattrapé** · [alvdansen/h3-keyframe-animation](https://huggingface.co/alvdansen/h3-keyframe-animation) · Animation par images clés Alvdansen · adaptateur / LoRA · créée le 2026-08-14
  La carte sauvegardée contient seulement ERROR HTTP 401 ; aucune description du modèle n’est disponible. Les métadonnées API identifient un dépôt d’adaptateurs MiniMax-H3, mais la carte ne permet pas d’en établir le fonctionnement.
  - Licence déclarée : `h3-keyframe-animation-adapter-license-1.0.0`
- **rattrapé** · [EllaPriest45/MinimaxH3_Actions](https://huggingface.co/EllaPriest45/MinimaxH3_Actions) · Archive Civitai EllaPriest45 · non précisé · créée le 2026-08-06
  Une collection de sauvegarde de contenus de Civitai, crédités à leurs artistes et créateurs de LoRA d’origine. La courte carte explique comment les noms de fichiers indiquent le modèle, la force de LoRA et les déclencheurs, sans documenter les adaptateurs individuellement.
  - Licence déclarée : `aucune déclarée`
- **rattrapé** · [SexGod1979/PinkCherry-NSFW_MiniMax-H3](https://huggingface.co/SexGod1979/PinkCherry-NSFW_MiniMax-H3) · Réentraînements et LoRA de SexGod1979 · réentraînement complet · créée le 2026-08-05
  Réentraînement NSFW PinkCherry de MiniMax H3 (la carte avertit que la discrétion du spectateur est conseillée). La carte indique seulement d'utiliser le modèle standard FL2VA de ComfyUI avec euler/simple pour la v1.5, avec une LoRA turbo LightX2V compatible.
  - Tâches : fl2va (première et dernière image)
  - Licence déclarée : `apache-2.0`
  - *présentée comme non censurée ou pour adultes*
- **rattrapé** · [SexGod1979/PinkFluffyBunny-MiniMax-H3](https://huggingface.co/SexGod1979/PinkFluffyBunny-MiniMax-H3) · Réentraînements et LoRA de SexGod1979 · adaptateur / LoRA · créée le 2026-08-05
  PinkFluffyBunny est une courte carte de LoRA de style et de pose en version alpha, formulée avec des allusions autour du lapin rose. Elle recommande une force de 0,5 sur un modèle FL2VA INT8 ConvRot élagué précis, sans expliquer l’entraînement ni les versions.
  - Tâches : fl2va (première et dernière image)
  - Licence déclarée : `apache-2.0`

## Branche image fixe

Familles nouvelles : **Générateur de planches de personnage**, **Correction du bruit H3 Image**, **H3-Image élagué (chemin avec référence)**, **LoRA H3-Image de SimpleTuner**, **Transfert de pose H3-Image**, **H3-Image EntroPack**, **H3-Image ARA1 de Devin Lai**, **Viggle Qwen-Image Turbo**, **H3-Image remplacement de personnage**, **H3 Image fidélité aux références**, **H3-Image pDMD de Linoyts**, **Poids image H3 non documentés de Klassas**, **Seedreamstyle de Nebsh**, **Expériences Image de T8star**, **Extension d’image AusBoss**, **H3 Image PE Heretic**, **Expériences Image de Siraxe**, **Workflows image Vyrekai**, **Style image ERO404**.

- **nouveau** · [banyenbkk/H3_Image_Reference_Fidelity](https://huggingface.co/banyenbkk/H3_Image_Reference_Fidelity) · H3 Image fidélité aux références · adaptateur / LoRA · créée le 2026-12-05
  Un LoRA d’édition pour MiniMax H3 Image vise à préserver les détails de référence tout en permettant des changements de pose, de cadrage et d’environnement. Il a été entraîné sur 292 paires directionnelles de photographies de 50 adultes ; l’époque 10 est recommandée.
  - Mémoire : Entraînement : NVIDIA RTX 5060 Ti de 16 Go, RAM de 64 Go. Aucune mémoire requise pour l’inférence n’est indiquée.
  - Tâches : image
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **nouveau** · [Alex240z/H3_Noise_Fix_v2](https://huggingface.co/Alex240z/H3_Noise_Fix_v2) · Correction du bruit H3 Image · adaptateur / LoRA · créée le 2026-12-01
  Une QLoRA par auto-distillation réduit le bruit de haute fréquence en génération texte-image sur les checkpoints élagués de MiniMax-H3-Image. Les derniers pas imitent le conditionnement par image vide, tandis que les premiers restent ancrés dans la composition texte-image.
  - Mémoire : Entraînement sur une NVIDIA RTX 5090 de 32 Go ; capacité nécessaire à l’inférence non précisée.
  - Tâches : image
  - Licence déclarée : `apache-2.0`
- **nouveau** · [Jianqiao1/MiniMax-H3-Image-Lossless-Pruned-ComfyUI](https://huggingface.co/Jianqiao1/MiniMax-H3-Image-Lossless-Pruned-ComfyUI) · H3-Image élagué (chemin avec référence) · quantification / reconditionnement · créée le 2026-11-25
  Deux checkpoints ComfyUI de MiniMax-H3-Image dont le réseau de modulation temporelle est remplacé par un encodeur one-hot compact (méthode WaveCut), avec une modulation captée sur le chemin à image de référence : un fichier BF16 (40,2 Go, annoncé identique pixel pour pixel au BF16 complet dans 5 tests sur 5) et un fichier INT8 ConvRot (21,0 Go).
  - Mémoire : Modèle de diffusion ramené d'environ 66,3 Go à 40,2 Go (BF16) ou environ 21,0 Go (INT8 ConvRot) ; déchargement CPU suggéré si la VRAM manque.
  - Tâches : image
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **nouveau** · [supermansundies/Minimax-H3-Image-Pose-Transfer-Lora](https://huggingface.co/supermansundies/Minimax-H3-Image-Pose-Transfer-Lora) · Transfert de pose H3-Image · adaptateur / LoRA · créée le 2026-11-25
  LoRA de transfert de pose pour Minimax H3 Image qui reporte la pose d'une image de référence sur une image cible. Le prompt d'exemple de la carte place la personne de l'image 2 dans la pose de l'image 1 en gardant le décor de l'image 2.
  - Tâches : image
  - Licence déclarée : `apache-2.0`
- **nouveau** · [klassas/h3-image-loras](https://huggingface.co/klassas/h3-image-loras) · Poids image H3 non documentés de Klassas · non précisé · créée le 2026-11-25
  Aucune carte de modèle n’est disponible dans la capture : le fichier contient uniquement ERROR HTTP 404. L’inventaire API existe, mais la carte ne fournit aucune description exploitable.
  - Licence déclarée : `aucune déclarée`
- **nouveau** · [ausboss/MiniMax-H3-Image-Outpaint-LoRA](https://huggingface.co/ausboss/MiniMax-H3-Image-Outpaint-LoRA) · Extension d’image AusBoss · adaptateur / LoRA · créée le 2026-11-25
  LoRA H3-Image de rang 16 pour étendre des images sur un fond gris et remplir les coins après rotation. Son workflow génère autour de 4 mégapixels puis recolle les pixels originaux afin de préserver l’image source.
  - Mémoire : Exemples d’inférence sur RTX 3090 ; entraînement d’environ cinq heures sur une RTX PRO 6000. Aucun minimum de VRAM/RAM indiqué.
  - Vitesse : Environ 11 à 13 s par image après chargement sur RTX 3090, modèle INT8, 6 pas, LCM, CFG 1, LoRA 1.0 autour de 4 mégapixels.
  - Tâches : image
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **nouveau** · [batsoupyu/h3-image-ero404-lora](https://huggingface.co/batsoupyu/h3-image-ero404-lora) · Style image ERO404 · LoRA tiré d'un jeu de données · créée le 2026-11-24
  LoRA de style MiniMax-H3-Image entraînée sur 62 images légendées de l’esthétique manhwa ERO404 / MILF Hunter. Treize points de contrôle aux époques paires permettent de choisir avant le surapprentissage des visages ou des compositions.
  - Tâches : image
  - Licence déclarée : `aucune déclarée`
- **nouveau** · [circlestone-labs/MiniMax-H3-Image-Undistill-Lora](https://huggingface.co/circlestone-labs/MiniMax-H3-Image-Undistill-Lora) · Adaptateur d'entraînement CircleStone · adaptateur d'entraînement · créée le 2026-11-19
  LoRA au format ComfyUI qui annule la distillation de H3-Image pour l’entraînement avec des temps continus. Elle a été entraînée sur 10 000 images légendées par Gemma-4-31b pendant 15 époques, en conservant la sélection des têtes PDD.
  - Tâches : image
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **nouveau** · [Nebsh/Seedreamstyle-H3-6K](https://huggingface.co/Nebsh/Seedreamstyle-H3-6K) · Seedreamstyle de Nebsh · adaptateur / LoRA · créée le 2026-11-19
  LoRA de style photographique pour MiniMax H3 Image, entraîné pour un rendu proche de Seedream dans des scènes humaines. La carte recommande le checkpoint d’entraînement 6K et documente une compatibilité vidéo expérimentale avec des comparaisons T2V et Ref2VA.
  - Tâches : image, t2va (texte), ref2va (omni-référence)
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **nouveau** · [AbrahamPJ/minimax-h3-image-q4_0-gguf](https://huggingface.co/AbrahamPJ/minimax-h3-image-q4_0-gguf) · MiniMax H3-Image · quantification / reconditionnement · créée le 2026-11-18
  Conversion Q4_0 GGUF du transformer H3-Image élagué de Comfy-Org pour le parcours Hexagon NPU de Nightmare Mobile. Les grandes matrices linéaires sont en Q4_0 et les autres tenseurs en F32.
  - Mémoire : Destiné au parcours Hexagon NPU de Nightmare Mobile ; aucun besoin de RAM/VRAM indiqué.
  - Tâches : image
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **nouveau** · [kabcnd/Kenzan-MiniMax-H3-Image-20B-PinGrid-GGUF](https://huggingface.co/kabcnd/Kenzan-MiniMax-H3-Image-20B-PinGrid-GGUF) · MiniMax H3-Image · quantification / reconditionnement · créée le 2026-11-16
  Une version GGUF Pin-Grid de MiniMax-H3-Image issue de Comfy-Org associe un DiT et un encodeur Qwen3-VL quantifiés à un VAE d’image FP16. La carte vise les machines Apple Silicon de 16 Go avec un moteur Metal spécialisé ou ComfyUI-GGUF.
  - Mémoire : La carte rapporte un Mac mini M6 Apple de 16 Go de mémoire unifiée : pic RSS de 11,88 Gio avec ComfyUI ; stable-diffusion.cpp tient dans 16 Go avec --offload-to-cpu.
  - Vitesse : Mesures de la carte sur Mac mini M6 16 Go, 1024×1024, 6 pas Euler/simple : ComfyUI MPS à 13,27 s/pas et 5,36 s de décodage VAE ; stable-diffusion.cpp Metal 4 à 7,20 à 8,24 s/pas et 2,43 à 2,59 s de décodage. Gains annoncés de 1,8× pour le DiT et 2,1× pour le VAE.
  - Tâches : image
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **nouveau** · [DiffSynth-Studio/MiniMax-H3-Image-EntroPack](https://huggingface.co/DiffSynth-Studio/MiniMax-H3-Image-EntroPack) · H3-Image EntroPack · quantification / reconditionnement · créée le 2026-11-16
  Paquets EntroPack du transformeur H3-Image élagué au niveau AdaLN, avec variantes DiT BF16 et quantifiées et VAE image INT8. La carte décrit un élagage sans perte uniquement pour le calendrier distillé à six pas.
  - Mémoire : La carte annonce d’abord 24 GB de VRAM, puis recommande le 7 bits sur 24 GB et le 4,5 bits sur 12 GB ou moins. INT8 GEMM exige Triton et une capacité de calcul CUDA >=8.0.
  - Tâches : image
  - Licence déclarée : `aucune déclarée`
- **nouveau** · [t8star/Minimax-H3-Image-Exp-Comfy](https://huggingface.co/t8star/Minimax-H3-Image-Exp-Comfy) · Expériences Image de T8star · adaptateur / LoRA · créée le 2026-11-16
  Conversion tierce du modèle H3-Image complet pour ComfyUI, accompagnée d’adaptateurs expérimentaux de correction des matières. L’adaptateur direct MLP100 privilégié utilise un nœud à tête unique et 50 pas ; le parcours PDD original à six pas reste disponible, et un adaptateur plus récent rejeté sert uniquement au diagnostic.
  - Mémoire : Tests sur RTX 4060 Ti de 16 Go et 128 Go de RAM, avec déchargement important des poids de 66 Go vers la RAM ; cela ne garantit pas un fonctionnement avec peu de RAM.
  - Tâches : image
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **nouveau** · [tuanlai001/H3-IMAGE-PE-HERETIC-NVFP4-COMFYUI](https://huggingface.co/tuanlai001/H3-IMAGE-PE-HERETIC-NVFP4-COMFYUI) · H3 Image PE Heretic · quantification / reconditionnement · créée le 2026-11-15
  Version du développeur de prompts H3-Image modifiée par abliteration, puis requantifiée dans un fichier NVFP4 natif pour ComfyUI. Elle réécrit les prompts et réduit les refus ; elle ne génère pas elle-même les images.
  - Mémoire : GPU doté de tensor cores FP4 recommandé pour la vitesse ; les cartes plus anciennes déquantifient à la volée. Aucune mémoire d’exécution chiffrée.
  - Tâches : autre
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
  - *présentée comme non censurée ou pour adultes*
- **nouveau** · [akhaliq/MiniMax-H3-Image-Character-Swap](https://huggingface.co/akhaliq/MiniMax-H3-Image-Character-Swap) · H3-Image remplacement de personnage · fusion · créée le 2026-11-14
  MiniMax-H3-Image avec le LoRA de remplacement de personnage d’Akatz Labs, entraîné sur vidéo, fusionné dans le transformeur d’image. Il remplace une personne désignée à partir d’une image de scène et d’une référence de personnage ; des adaptateurs séparés sont aussi fournis.
  - Mémoire : L’exécution Diffusers entièrement locale demande environ 140 Go de VRAM, dont 66 Go de DiT et 67 Go d’encodeur. Un encodage de texte distant laisse 66 Go de DiT et 2 Go de VAE sur le GPU ; la carte utilise un H200 pour ce parcours.
  - Tâches : image
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **nouveau** · [vyrekai/minimax-h3-image-comfyui-workflows](https://huggingface.co/vyrekai/minimax-h3-image-comfyui-workflows) · Workflows image Vyrekai · non précisé · créée le 2026-11-14
  Trois workflows ComfyUI à nœuds standard pour MiniMax-H3-Image ciblent 8, 12 et 16 GB de VRAM, avec sortie à 16 MP, brouillon à 4 MP et dix emplacements de référence. Le dépôt fournit des workflows, pas des poids.
  - Mémoire : GPU NVIDIA de 8 GB, au moins 24 GB de RAM, 32 GB conseillés ; environ 38 GB sur SSD sans enrichisseur de prompt. Test sur RTX 5070 Ti de 16 GB et 24 GB de RAM, mémoire limitée artificiellement à 8/12 GB ; jusqu’à 3,7 GB de VRAM ComfyUI pour une image de 16 MP.
  - Vitesse : RTX 5070 Ti avec budgets simulés de 16/12/8 GB, 24 GB de RAM, 6 pas, génération à 16 MP : 66/63/60 s au total, 4,4/4,8/5,7 s par pas. Quatre références à 8 GB simulés : 228 s à 16 MP, 156 s à 8 MP. Les GPU plus petits devraient être plus lents.
  - Tâches : image
  - Licence déclarée : `apache-2.0`
- **nouveau** · [nihui-szyl/h3-image-ncnn](https://huggingface.co/nihui-szyl/h3-image-ncnn) · MiniMax H3-Image · quantification / reconditionnement · créée le 2026-11-13
  Portage BF16 ncnn de H3-Image pour la génération et l’édition avec références visuelles. Le DiT est séparé en un cœur commun et des banques de conditionnement fixes, avec un producteur facultatif de conditionnement à la volée.
  - Mémoire : CPU et Vulkan utilisent les mêmes banques BF16 ; le moteur charge les poids progressivement si la VRAM est insuffisante. Aucun minimum chiffré de RAM/VRAM.
  - Tâches : image
  - Licence déclarée : `aucune déclarée`
- **nouveau** · [BennyDaBall/MiniMax-H3-Image-ComfyUI-NVFP4](https://huggingface.co/BennyDaBall/MiniMax-H3-Image-ComfyUI-NVFP4) · MiniMax H3-Image · quantification / reconditionnement · créée le 2026-11-13
  Quantification W4A4 NVFP4 native pour ComfyUI du reconditionnement BF16 élagué de MiniMax-H3-Image. Les 200 matrices du transformeur utilisent des poids et activations sur 4 bits, calibrés pour la génération et l’édition d’images.
  - Mémoire : L’accélération FP4 nécessite NVIDIA Blackwell (RTX 50, RTX PRO Blackwell ou DGX Spark). Construction sur deux RTX PRO 6000 Blackwell et une RTX 5090. Aucun pic de VRAM mesuré indiqué.
  - Vitesse : RTX 5090, ComfyUI 0.45.0 standard, Euler/simple/6 pas/CFG 1, médiane de 5 essais à chaud incluant échantillonnage, décodage et PNG : 3,07 s en 2048x2048 et 12,93 s en 4096x4096 ; W4A8 officiel 3,68/14,52 s, BF16 8,24/27,40 s.
  - Tâches : image
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **nouveau** · [SimpleTuner/minimax-h3-image-LoRA-experiments](https://huggingface.co/SimpleTuner/minimax-h3-image-LoRA-experiments) · LoRA H3-Image de SimpleTuner · non précisé · créée le 2026-11-13
  Journal d'expériences d'entraînement de LoRA sur MiniMax-H3-Image avec SimpleTuner : essais Domokun à 2048 px, 4096 px et mixte, et un assistant d'entraînement sur données variées de 30 000 mises à jour sur quatre H100. La page est un sommaire de chapitres et de recettes, pas un résultat final.
  - Mémoire : Matériel par entraînement seulement (1 H100, 4 H100) ; aucun chiffre de VRAM.
  - Tâches : image
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **nouveau** · [SimpleTuner/minimax-h3-image-domokun-2048](https://huggingface.co/SimpleTuner/minimax-h3-image-domokun-2048) · LoRA H3-Image de SimpleTuner · adaptateur / LoRA · créée le 2026-11-13
  Un LoRA PEFT de rang 32 dérivé de MiniMax-H3-Image et entraîné en 500 étapes avec SimpleTuner. La carte donne les réglages de validation d’images fixes et un exemple de chargement Diffusers ; elle ne décrit pas le jeu d’entraînement.
  - Mémoire : L’entraînement utilise un GPU, sans modèle ni capacité précisés.
  - Tâches : image
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **nouveau** · [devin-lai/MiniMax-H3-Image-ARA1-GGUF](https://huggingface.co/devin-lai/MiniMax-H3-Image-ARA1-GGUF) · H3-Image ARA1 de Devin Lai · quantification / reconditionnement · créée le 2026-11-13
  Conversion communautaire expérimentale Q8_0 du DiT H3-Image et de son encodeur de conditionnement, avec VAE original et six têtes PDD. L’encodeur intègre neuf modifications ARA publiées sur o_proj à une force de 1,0 ; aucun nouvel entraînement n’a été réalisé.
  - Mémoire : Test 4K natif sur L20 : pic de 20 790 MiB de mémoire GPU réservée par PyTorch, hors pilote. Capacité de RAM hôte non précisée. RTX 5090 non validée.
  - Tâches : image
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
  - *présentée comme non censurée ou pour adultes*
- **nouveau** · [linoyts/MiniMax-H3-Image-pDMD-2steps](https://huggingface.co/linoyts/MiniMax-H3-Image-pDMD-2steps) · H3-Image pDMD de Linoyts · LoRA peu de pas · créée le 2026-11-13
  LoRA de distillation pDMD de rang 128 entraîné à partir du modèle MiniMax-H3-Image en six pas pour la génération et l’édition d’images en deux pas. L’entraînement porte sur des images d’environ un mégapixel, pendant 1 000 pas sur un H100.
  - Mémoire : Le transformer et l’encodeur texte BF16 font chacun environ 62 Go ; le déchargement automatique utilise environ 140 Go de RAM CPU. L’entraînement utilisait un H100. Aucun minimum de VRAM pour l’inférence.
  - Tâches : image
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **nouveau** · [vantagewithai/MiniMax-H3-Image-ComfyUI-GGUF](https://huggingface.co/vantagewithai/MiniMax-H3-Image-ComfyUI-GGUF) · MiniMax H3-Image · quantification / reconditionnement · créée le 2026-11-12
  Quantifications GGUF de MiniMax H3 Image pour ComfyUI. La courte carte recommande un modèle d’enrichissement des prompts et indique les dossiers des composants, sans expliquer le chargement propre aux GGUF.
  - Tâches : image
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **nouveau** · [DeepNeuralNerd/Minimax_H3_Image_Prompt_Upsampler_Uncensored_Heretic](https://huggingface.co/DeepNeuralNerd/Minimax_H3_Image_Prompt_Upsampler_Uncensored_Heretic) · P-H3-Image · quantification / reconditionnement · créée le 2026-11-12
  Enrichisseur de prompt Qwen3.5-9B de P-H3-Image modifié avec Heretic, proposé en fichiers INT8 ConvRot et W4A8. Il développe les demandes d’image ou les consignes d’édition et ne génère pas d’images lui-même.
  - Tâches : autre
  - Licence déclarée : `apache-2.0`
  - *présentée comme non censurée ou pour adultes*
- **nouveau** · [siraxe/H3_Image_experiments](https://huggingface.co/siraxe/H3_Image_experiments) · Expériences Image de Siraxe · adaptateur / LoRA · créée le 2026-11-12
  LoRA expérimentaux H3-Image pour la fusion, la fusion de dessins au trait et les vues selfie. La carte donne les intensités de fusion par version et cite l’adaptateur d’entraînement Fizgig.
  - Tâches : image
  - Licence déclarée : `aucune déclarée`
- **rattrapé** · [Hearthscale/MiniMax-H3-Image-GGUF](https://huggingface.co/Hearthscale/MiniMax-H3-Image-GGUF) · MiniMax H3-Image · quantification / reconditionnement · créée le 2026-11-10
  Conversions GGUF du transformeur MiniMax H3-Image élagué pour stable-diffusion.cpp et Hearthscale. Elles prennent en charge la génération depuis un texte et l’édition avec images de référence jusqu’à 16 mégapixels, selon le calendrier distillé en six étapes.
  - Mémoire : Capacité GPU indiquée pour garder le modèle entier : Q8_0 24 Go, Q5_K_M/Q4_K_M 16 Go, Q3_K_M 12 Go. Tous les fichiers fonctionneraient avec transfert des poids depuis la RAM sur RTX 3080 de 10 Go et 32 Go de RAM.
  - Vitesse : RTX 3080 de 10 Go, 32 Go de RAM, Vulkan, encodeur Q2_K_M, auto-fit activé/max-vram 6, 1024², 6 étapes : total/échantillonnage Q8_0 285/265 s, Q5_K_M 98/76 s, Q4_K_M 61/38 s, Q3_K_M 52/31 s. Q4_K_M prend 77 s à 2048² et 76 s pour une édition à 1024².
  - Tâches : image
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **rattrapé** · [Abiray/MiniMax-H3-Image-GGUF](https://huggingface.co/Abiray/MiniMax-H3-Image-GGUF) · MiniMax H3-Image · quantification / reconditionnement · créée le 2026-11-10
  Quantifications GGUF du modèle MiniMax-H3-Image BF16 élagué de Comfy-Org. Les tenseurs sensibles de projection d’entrée, de sortie et d’AdaLN restent en FP32 ; les fichiers actuels incluent les métadonnées du programme natif à six pas.
  - Mémoire : VRAM recommandée : Q2_K, 8 à 10 GB ; Q3_K_M, 12 GB ; Q4_K_S, 12 à 16 GB ; Q4_K_M, 16 GB ; Q5_K_M, 16 à 24 GB. Aucun pic mesuré pour la chaîne complète.
  - Tâches : image
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **rattrapé** · [MiniMaxAI/MiniMax-H3-Image-PE](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image-PE) · MiniMax H3-Image · réentraînement complet · créée le 2026-11-08
  Développeur de prompts réentraîné à partir de Qwen3.8-27B et publié en FP4 pour H3-Image. Il produit une description détaillée et un rapport d’image ; le parcours d’édition est présenté comme en développement et initialement limité au prompt, tandis qu’une section ultérieure décrit l’édition via Modular Diffusers.
  - Mémoire : Modular Diffusers : environ 19 Gio de mémoire GPU ; NVFP4 natif sur les GPU compatibles, bitsandbytes FP4 sinon.
  - Tâches : autre
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **rattrapé** · [Comfy-Org/MiniMax-H3-Image](https://huggingface.co/Comfy-Org/MiniMax-H3-Image) · MiniMax H3-Image · quantification / reconditionnement · créée le 2026-11-08
  Reconditionnement de H3-Image pour ComfyUI avec fichiers de diffusion, encodeurs de texte, développeurs de prompts et VAE. La carte recommande le développeur de prompts 27B et renvoie à des workflows de génération, d’édition et de remplacement de personnage.
  - Tâches : image
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **rattrapé** · [PrunaAI/P-Image-OSS](https://huggingface.co/PrunaAI/P-Image-OSS) · P-H3-Image · réentraînement complet · créée le 2026-10-27
  Modèle d'image pour la génération texte vers image et la retouche avec jusqu'à 8 images en entrée, basé sur MiniMax-H3 : transformer de 33,1 Md de paramètres, encodeur de texte 4B, VAE et enrichisseur de prompt Qwen3.5-9B, en pipeline diffusers modulaire. Il produit des images de 8 Mpx en 8 pas sans CFG.
  - Mémoire : Environ 101 Go de mémoire GPU à 8 Mpx avec l'enrichisseur de prompt, 83 Go sans ; environ 76 Go au pic avec le déchargement automatique sur un GPU de 80 Go.
  - Vitesse : Environ 9 s pour du texte vers image à 8 Mpx sur une B200 (bf16, lot de 1, prompt tel quel) ; l'enrichisseur de prompt ajoute 6 à 11 s.
  - Tâches : image, autre (retouche d'image depuis 1 à 8 images)
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **rattrapé** · [Viggle/Qwen-Image-2.1-viggle-turbo](https://huggingface.co/Viggle/Qwen-Image-2.1-viggle-turbo) · Viggle Qwen-Image Turbo · LoRA peu de pas · créée le 2026-09-22
  La distillation à peu de pas de Qwen-Image-2.1 par Viggle permet de générer des images et de les modifier avec une à trois références. Elle comprend des LoRA de rang 256/128 et des transformers fusionnés quantifiés ; la carte n’établit aucune filiation H3.
  - Mémoire : Configuration ComfyUI par défaut avec INT8, LoRA r128 et réécriture du prompt : environ 26 Go de VRAM en 1248×832.
  - Vitesse : Annonce environ 5× d’accélération de bout en bout à 6 pas contre 40 ; le mode 9 pas prend 1,4 à 1,5× le temps du mode 6 pas, soit environ 3,5× plus rapide que la base. Matériel non précisé pour ces rapports.
  - Tâches : image
  - Licence déclarée : `qwen-research`
- **rattrapé** · [PoopMan333/H3_Character_Sheet_Generator](https://huggingface.co/PoopMan333/H3_Character_Sheet_Generator) · Générateur de planches de personnage · non précisé · créée le 2026-08-09
  Des workflows ComfyUI créent des planches de personnage en générant une vidéo en orbite puis en prélevant quatre ou six vues. La carte décrit aussi un workflow expérimental d’expressions faciales ; l’API ne recense aucun poids de modèle dans ce dépôt.
  - Vitesse : La carte revendique un gain de vitesse de 40 % pour quatre vues issues de 73 images contre six vues issues de 124 images ; ce comparatif ne précise ni GPU, ni résolution, ni nombre de pas, ni temps mesuré.
  - Tâches : ref2va (omni-référence), image
  - Licence déclarée : `minimax-h3-community-license`

## Composants : décodeurs, agrandisseurs, encodeurs

Familles nouvelles : **Composants expérimentaux Kijai**, **VAE multi-cycles de Lovart**, **Décodeur image unique d’iamkaikai**, **Adaptateur de conditionnement BUNNY**, **Encodeur de texte H3 Heretic**, **Encodeurs Plato’s Key d’Alissonerdx**, **Steppe H3 vers FLUX.2**, **VAE H3 pour image unique**, **Encodeur de texte Sakura**, **ClipProj**.

- **nouveau** · [ansteinhuynh/MiniMax-H3-TextEncoder-ComfyUI-Quants](https://huggingface.co/ansteinhuynh/MiniMax-H3-TextEncoder-ComfyUI-Quants) · Outils côté texte · quantification / reconditionnement · créée le 2026-12-01
  Six quantifications de l’encodeur Qwen3-VL-32B-Instruct utilisé par H3 dans ComfyUI : W6A8, W4A8 et variantes GGUF Q5. Les variantes Dynamic GGUF sélectionnent des tenseurs à conserver en Q8_0 selon des mesures d’erreur pondérées par les activations.
  - Mémoire : Essai sur RTX 4090 de 24 Go : pics W6A8 g32 23,19 Go, W4A8 g16 17,79 Go, Q5_K_M 21,05 Go, Dynamic-21G 22,89 Go, W6A8 g16 23,93 Go et Dynamic-24G 23,44 Go ; ces deux derniers débordent en RAM.
  - Vitesse : Encodage à chaud de 203 tokens sur RTX 4090 autrement libre : W6A8 g32 environ 1,19 s, W4A8 environ 1,29 s, Dynamic-21G 1,30 s, Q5_K_M 1,59/1,62/2,39 s. W6A8 g16 monte à 38 à 106 s ; Dynamic-24G à 14 à 26 s, après 18 minutes de préchauffage. Il s’agit d’encodage, pas de génération vidéo.
  - Tâches : autre
  - Licence déclarée : `apache-2.0`
- **nouveau** · [TensorForger/Steppe-H3-to-Flux.2](https://huggingface.co/TensorForger/Steppe-H3-to-Flux.2) · Steppe H3 vers FLUX.2 · VAE / décodeur · créée le 2026-11-30
  Steppe convertit les latents MiniMax-H3-Image en latents du VAE FLUX.2 à résolution identique, sans prompt ni second échantillonnage du modèle de base. Il fournit un modèle de flux et une version distillée en une étape pour décoder les images avec un VAE FLUX.2 séparé.
  - Mémoire : Mesures sur RTX 5090. L’entraînement du modèle de base utilise huit RTX 5090, six pour l’entraînement et deux pour l’encodage. La carte ne chiffre pas la VRAM d’inférence et indique que le décodage FLUX.2 en demande davantage aux grandes tailles.
  - Vitesse : RTX 5090, lot de 1, bf16, conversion du latent en pixels avec décodage FLUX.2 small : 97 ms à 1024 px et 467 ms à 2048 px pour le modèle en une étape ; 1 378 ms et 6 115 ms pour le modèle de base en 30 étapes. À 1024 px, la version en une étape est environ deux fois plus rapide que le décodage P-H3-Image et deux fois plus lente que le VAE H3 natif.
  - Tâches : image
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **nouveau** · [Alissonerdx/TE-PK-Minimax-H3](https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3) · Encodeurs Plato’s Key d’Alissonerdx · adaptateur / LoRA · créée le 2026-11-26
  Les adaptateurs Plato’s Key permettent à d’autres encodeurs LLM/VLM de conditionner MiniMax-H3 sans modifier son DiT. Le dépôt propose des clés linéaires, des adaptateurs de texte entraînés et des variantes visuelles, ainsi qu’une calibration locale et un ensemble visuel Qwen4 expérimental.
  - Mémoire : La calibration locale du modèle donneur est annoncée même sur un GPU de 8 Go de VRAM grâce aux cibles 32B précalculées, sans charger le modèle 32B ; aucune mémoire indiquée pour une génération vidéo complète.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image), ref2va (omni-référence), image
  - Licence déclarée : `apache-2.0`
- **nouveau** · [ostris/ostris_h3_image_vae](https://huggingface.co/ostris/ostris_h3_image_vae) · Décodeurs H3 distillés · VAE / décodeur · créée le 2026-11-25
  Réentraînement du seul décodeur du VAE de MiniMax-H3-Image. Il adoucit certains détails trop nets et améliore le petit texte et les visages. L'encodeur est inchangé : remplacement direct du VAE d'origine.
  - Tâches : image
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **nouveau** · [tuanlai001/gemma4-12b-h3-pe-heretic](https://huggingface.co/tuanlai001/gemma4-12b-h3-pe-heretic) · Outils côté texte · non précisé · créée le 2026-11-25
  Version ablatée (Heretic, Arbitrary-Rank Ablation) de l'enrichisseur de prompts MiniMax-H3 basé sur Gemma4-12B, en fichiers uniques BF16, INT8 ConvRot et NVFP4 pour ComfyUI. Les refus passent de 99/100 à 6/100 avec une divergence KL de 0,0801.
  - Mémoire : Tailles de 22,31, 12,16 et 7,71 GiB ; NVFP4 et BF16 restent sur le GPU, la version INT8 garde les poids en RAM système et déquantifie à la volée.
  - Tâches : autre (enrichissement de consigne pour H3)
  - Licence déclarée : `apache-2.0`
  - *présentée comme non censurée ou pour adultes*
- **nouveau** · [Alissonerdx/Qwen3.5-9B-Minimax-H3](https://huggingface.co/Alissonerdx/Qwen3.5-9B-Minimax-H3) · Outils côté texte · adaptateur / LoRA · créée le 2026-11-24
  Des poids de projection et de LoRA permettent à Qwen3.5-9B de conditionner MiniMax-H3 Ref2VA à partir de texte et d’images de référence. Ils alignent un encodeur plus petit sur Qwen3-VL-32B, avec des poids v2 par défaut et une version v1 conservée.
  - Vitesse : La carte annonce que la fusion du LoRA dans les poids linéaires au chargement n’ajoute aucun surcoût d’inférence ; aucun chronométrage n’est fourni.
  - Tâches : ref2va (omni-référence), autre
  - Licence déclarée : `apache-2.0`
- **nouveau** · [LeViAtHaN2K/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-FL2VA-heretic](https://huggingface.co/LeViAtHaN2K/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-FL2VA-heretic) · Outils côté texte · non précisé · créée le 2026-11-22
  Une version décensurée du réécriveur de prompts FL2VA Qwen3.8-27B de LightX2V, modifiée avec Heretic v2.1.0. Elle réécrit du texte et d’éventuelles images de début/fin en prompts pour la génération vidéo et audio de MiniMax-H3 ; elle ne génère pas elle-même ces médias.
  - Mémoire : Serveur vLLM avec prise en charge GPU ; les exemples utilisent le GPU 0. Aucune capacité VRAM/RAM indiquée.
  - Tâches : autre
  - Licence déclarée : `aucune déclarée`
  - *présentée comme non censurée ou pour adultes*
- **nouveau** · [mradermacher/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-FL2VA-heretic-GGUF](https://huggingface.co/mradermacher/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-FL2VA-heretic-GGUF) · Outils côté texte · quantification / reconditionnement · créée le 2026-11-22
  Quantifications GGUF statiques du réécriveur de prompts H3 FL2VA Heretic de LeViAtHaN2K, avec projecteurs multimodaux Q8_0 et F16. La carte fournit un tableau de quantifications et des liens d’utilisation génériques.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image), autre
  - Licence déclarée : `aucune déclarée`
  - *présentée comme non censurée ou pour adultes*
- **nouveau** · [mradermacher/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-FL2VA-heretic-i1-GGUF](https://huggingface.co/mradermacher/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-FL2VA-heretic-i1-GGUF) · Outils côté texte · quantification / reconditionnement · créée le 2026-11-22
  Quantifications GGUF pondérées par imatrix de LeViAtHaN2K/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-FL2VA-heretic, modèle multimodal de réécriture de prompts. La carte liste les fichiers quantifiés et renvoie à des instructions générales pour GGUF.
  - Tâches : autre
  - Licence déclarée : `aucune déclarée`
  - *présentée comme non censurée ou pour adultes*
- **nouveau** · [lovartai/H3-VAE-MT](https://huggingface.co/lovartai/H3-VAE-MT) · VAE multi-cycles de Lovart · VAE / décodeur · créée le 2026-11-20
  VAE vidéo et audio réentraînés côté décodeur pour stabiliser les encodages et décodages répétés. Les encodeurs restent gelés ; l’évaluation porte principalement sur 5 à 10 cycles.
  - Tâches : autre
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **nouveau** · [mradermacher/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA-heretic-i1-GGUF](https://huggingface.co/mradermacher/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA-heretic-i1-GGUF) · Outils côté texte · quantification / reconditionnement · créée le 2026-11-18
  Quantifications GGUF pondérées par imatrix du réécriveur de prompts H3 Ref2VA heretic de funnygeeker. La carte identifie un modèle visuel et renvoie au dépôt statique séparé pour les éventuels fichiers mmproj.
  - Tâches : autre
  - Licence déclarée : `apache-2.0`
  - *présentée comme non censurée ou pour adultes*
- **nouveau** · [mradermacher/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA-heretic-GGUF](https://huggingface.co/mradermacher/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA-heretic-GGUF) · Outils côté texte · quantification / reconditionnement · créée le 2026-11-18
  Quantifications GGUF statiques de funnygeeker/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA-heretic, modèle multimodal de réécriture de prompts. La carte liste les fichiers quantifiés et renvoie à des instructions générales pour GGUF.
  - Tâches : autre
  - Licence déclarée : `apache-2.0`
  - *présentée comme non censurée ou pour adultes*
- **nouveau** · [Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend](https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend) · Outils côté texte · réentraînement complet · créée le 2026-11-16
  Réentraînement de Gemma4-12B-IT pour enrichir les prompts destinés à la génération audiovisuelle MiniMax-H3. Un même jeu de poids sert FL2VA et Ref2VA au moyen de deux workflows ComfyUI, en BF16, FP8 ou INT8.
  - Tâches : autre
  - Licence déclarée : `apache-2.0`
- **nouveau** · [Merserk/MiniMax-H3-Image-Text-Encoder-INT4-ConvRot](https://huggingface.co/Merserk/MiniMax-H3-Image-Text-Encoder-INT4-ConvRot) · Outils côté texte · quantification / reconditionnement · créée le 2026-11-13
  Poids d’encodeur de texte et de développeur de prompts facultatif en INT4 ConvRot pour H3-Image dans ComfyUI. L’encodeur principal conserve l’extraction à 50 couches et associe W4A4, NVFP4, INT8 et BF16 selon les tenseurs.
  - Mémoire : Un badge annonce 13,25 Gio de VRAM maximale, sans conditions de mesure ; GPU CUDA et kernels comfy_kitchen compatibles requis.
  - Tâches : autre
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **nouveau** · [pytraveler/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA-GGUF](https://huggingface.co/pytraveler/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA-GGUF) · Outils côté texte · quantification / reconditionnement · créée le 2026-11-12
  Conversions GGUF (Q4_K_M et Q5_K_M, plus un projecteur de vision F16) du réécrivain de prompts Qwen3.8-27B Ref2VA de lightx2v, qui écrit des prompts MiniMax-H3 structurés à partir de références image ordonnées, d'images vidéo échantillonnées et de descriptions audio.
  - Mémoire : Tailles de téléchargement données ; la mémoire d'exécution inclut aussi le contexte, le traitement de l'image et les allocations du moteur (pas de total). Chargé sur une RTX 5090.
  - Tâches : ref2va (omni-référence)
  - Licence déclarée : `upstream-terms`
- **nouveau** · [pytraveler/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-FL2VA-GGUF](https://huggingface.co/pytraveler/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-FL2VA-GGUF) · Outils côté texte · quantification / reconditionnement · créée le 2026-11-12
  Conversions GGUF (Q4_K_M et Q5_K_M, plus un projecteur de vision F16) du réécrivain de prompts Qwen3.5-9B FL2VA de lightx2v, qui écrit des prompts MiniMax-H3 structurés pour les tâches texte, première image, dernière image et première et dernière images.
  - Mémoire : Tailles de téléchargement données ; la mémoire d'exécution inclut aussi le contexte, le traitement de l'image et les allocations du moteur (pas de total). Chargé sur une RTX 5090.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image), autre (L2VA, dernière image seule)
  - Licence déclarée : `apache-2.0`
- **nouveau** · [mradermacher/MiniMax-H3-Image-PE-GGUF](https://huggingface.co/mradermacher/MiniMax-H3-Image-PE-GGUF) · Outils côté texte · quantification / reconditionnement · créée le 2026-11-12
  Quantifications GGUF statiques (de Q2_K à Q8_0, plus deux fichiers mmproj) de MiniMaxAI/MiniMax-H3-Image-PE. La carte est le gabarit générique de mradermacher et ne décrit pas le modèle lui-même.
  - Tâches : autre (développement de consigne pour le modèle d'image, d'après les étiquettes)
  - Licence déclarée : `minimax-h3-image-community-license-agreement`
- **nouveau** · [pytraveler/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-FL2VA-GGUF](https://huggingface.co/pytraveler/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-FL2VA-GGUF) · Outils côté texte · quantification / reconditionnement · créée le 2026-11-12
  Conversions GGUF du réécriveur de prompts FL2VA 27B de LightX2V, avec projecteur visuel F16 séparé. Il transforme les demandes et les premières/dernières images ordonnées en descriptions structurées de vidéo et d’audio pour H3.
  - Mémoire : Q5_K_M et Q4_K_M ont été testés sur RTX 5090 ; la capacité mémoire nécessaire n’est pas donnée.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image), autre
  - Licence déclarée : `upstream-terms`
- **nouveau** · [MidFR-CAI/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-Ref2VA_w4a8_convrot](https://huggingface.co/MidFR-CAI/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-Ref2VA_w4a8_convrot) · Outils côté texte · quantification / reconditionnement · créée le 2026-11-12
  Quantification W4A8 ConvRot du réécriveur de prompts H3 Ref2VA Qwen3.5-9B de LightX2V, destinée à servir d’encodeur de texte dans ComfyUI.
  - Tâches : autre
  - Licence déclarée : `aucune déclarée`
- **nouveau** · [pytraveler/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-Ref2VA-GGUF](https://huggingface.co/pytraveler/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-Ref2VA-GGUF) · Outils côté texte · quantification / reconditionnement · créée le 2026-11-12
  Conversions GGUF du réécrivain de prompts Ref2VA Qwen3.5-9B de LightX2V, avec projecteur visuel F16 séparé. Il transforme le texte et les références visuelles en prompts H3 vidéo/audio structurés ; le son doit être décrit en texte, faute d’encodeur audio.
  - Mémoire : Les deux quantifications ont été testées sur RTX 5090 ; la mémoire d’exécution inclut aussi le contexte, le traitement visuel et les allocations du moteur. Aucun total mesuré.
  - Tâches : autre
  - Licence déclarée : `apache-2.0`
- **rattrapé** · [webmp3/Sakura-MiniMax-H3-Uncensored-GGUF](https://huggingface.co/webmp3/Sakura-MiniMax-H3-Uncensored-GGUF) · Encodeur de texte Sakura · quantification / reconditionnement · créée le 2026-10-13
  Encodeur de texte GGUF pour MiniMax-H3, composé des 50 premières couches de langage et de la tour visuelle d’un Qwen3-VL-32B-Instruct modifié par ablation. Il remplace l’encodeur, pas le débruiteur vidéo.
  - Mémoire : Machine testée : 32 GiB de mémoire graphique et 31,6 GiB de mémoire système. L’association débruiteur Q8_0 et encodeur Q8_0 a échoué par manque de mémoire graphique ; des combinaisons plus petites ont fonctionné.
  - Vitesse : 480x288, 22 images, 8 pas, Vulkan sur la machine à 32 GiB de mémoire graphique indiquée (GPU non précisé) : 57 s pour cet encodeur Q4_K_M avec un débruiteur Q4_K_M sans protection non publié ; 233/91/75 s pour Q8_0/Q6_K/Q5_K_M avec le débruiteur Q4_K_M publié. Les temps incluent le chargement.
  - Tâches : t2va (texte)
  - Licence déclarée : `minimax-h3-community-license-agreement`
  - *présentée comme non censurée ou pour adultes*
- **rattrapé** · [JOKER141/BUNNY_H3_Conditioning_Bridge](https://huggingface.co/JOKER141/BUNNY_H3_Conditioning_Bridge) · Adaptateur de conditionnement BUNNY · adaptateur / LoRA · créée le 2026-09-13
  Adaptateur de conditionnement sémantique H3 centré sur l’attribution des actions, les relations spatiales et la continuité entre personnages. V2 reconstruit l’entraînement autour de 133 200 entrées et de concepts dynamiques plus variés.
  - Tâches : t2va (texte)
  - Licence déclarée : `minimax-h3-community-license-agreement`
- **rattrapé** · [lightx2v/MiniMax-H3-Prompt-Rewriter-LoRA-Omni](https://huggingface.co/lightx2v/MiniMax-H3-Prompt-Rewriter-LoRA-Omni) · Outils côté texte · adaptateur / LoRA · créée le 2026-08-26
  Une LoRA PEFT pour Qwen2.5-Omni-7B réécrit les demandes et leurs éventuelles références image, vidéo ou audio en prompts structurés pour MiniMax-H3. Elle produit uniquement du texte, avec des schémas pour le texte seul, la première image, la dernière image, les deux images et les références multimodales.
  - Mémoire : Un GPU CUDA compatible BF16 est recommandé ; placement device_map auto. Aucune capacité indiquée.
  - Tâches : autre
  - Licence déclarée : `apache-2.0`
- **rattrapé** · [iamkaikai/MiniMax-H3-Single-Frame-VAE-500K](https://huggingface.co/iamkaikai/MiniMax-H3-Single-Frame-VAE-500K) · Décodeur image unique d’iamkaikai · VAE / décodeur · créée le 2026-08-20
  Décodeur expérimental entraîné sur 500 000 reconstructions d’images, initialisé depuis le VAE image H3 de Mamad8. Il décode une tranche latente H3 indépendante et ne prend pas en charge le décodage vidéo complet.
  - Mémoire : L’exemple de chargement utilise CUDA ; aucune capacité n’est précisée.
  - Tâches : image
  - Licence déclarée : `aucune déclarée`
- **rattrapé** · [lightx2v/MiniMax-H3-Prompt-Rewriter-LoRA-8B](https://huggingface.co/lightx2v/MiniMax-H3-Prompt-Rewriter-LoRA-8B) · Outils côté texte · adaptateur / LoRA · créée le 2026-08-18
  Adaptateur LoRA PEFT sur Qwen3-VL-8B-Instruct qui transforme des demandes courtes en prompts structurés pour MiniMax-H3, en texte seul et avec images clés (T2VA, I2VA, L2VA, FL2VA). Il ne gère pas Ref2VA et ne contient aucun poids H3.
  - Tâches : t2va (texte), i2va (première image), fl2va (première et dernière image), autre (L2VA, dernière image seule)
  - Licence déclarée : `aucune déclarée`
- **rattrapé** · [NicoLab28/ClipProj-MiniMax-H3](https://huggingface.co/NicoLab28/ClipProj-MiniMax-H3) · ClipProj · adaptateur / LoRA · créée le 2026-08-09
  Des matrices de projection permettent à Qwen3-VL-4B ou 8B de remplacer l’encodeur de texte 32B de MiniMax-H3 sans changer le modèle de diffusion. Les variantes combinent régression ridge et MLP résiduel optionnel ; v3.1 ajoute une calibration multilingue pour la parole.
  - Mémoire : Réduction annoncée de la VRAM de l’encodeur : de 15,7 à 4,5 GB. Matrice v3.1 4B recommandée : 26 MB, 4,6 GB avec l’encodeur. Le nœud 0.1.4 garde les anciens résidus FP16 à 240 MB (4B) ou 288 MB (8B). Tests sous Windows 11, NVIDIA, ComfyUI 0.31.0.
  - Tâches : t2va (texte), fl2va (première et dernière image), ref2va (omni-référence)
  - Licence déclarée : `mit`
- **rattrapé** · [Mamad8/MiniMax-H3-Image-VAE](https://huggingface.co/Mamad8/MiniMax-H3-Image-VAE) · VAE H3 pour image unique · VAE / décodeur · créée le 2026-08-08
  VAE MiniMax H3 expérimental dont le décodeur et post_quant_conv sont réentraînés pour reconstruire une image à partir d’un seul latent temporel. Le décodeur au pas 1597 est intégré dans un checkpoint VAE H3 standard ; la carte exclut son usage vidéo à cause d’une dégradation des reconstructions multi-images.
  - Tâches : image
  - Licence déclarée : `aucune déclarée`
- **rattrapé** · [lightx2v/MiniMax-H3-Prompt-Rewriter-LoRA](https://huggingface.co/lightx2v/MiniMax-H3-Prompt-Rewriter-LoRA) · Outils côté texte · adaptateur / LoRA · créée le 2026-08-07
  Adaptateur LoRA sur Qwen3.6-27B qui réécrit un prompt court, un format et une durée en un prompt structuré pour la génération texte vers audio-vidéo de MiniMax-H3 (découpage en plans, ambiance sonore, musique). Il ne réécrit que du texte ; la vidéo finale est générée avec LightX2V et les poids officiels de H3.
  - Mémoire : Non chiffré ; la carte demande assez de mémoire GPU/CPU pour Qwen3.6-27B et utilise device_map="auto".
  - Tâches : t2va (texte)
  - Licence déclarée : `aucune déclarée`
- **rattrapé** · [Momoking/Qwen3-VL-32B-Heretic-MiniMax-H3-NVFP4](https://huggingface.co/Momoking/Qwen3-VL-32B-Heretic-MiniMax-H3-NVFP4) · Encodeur de texte H3 Heretic · quantification / reconditionnement · créée le 2026-08-07
  Requantification NVFP4 mixte de l’encodeur de texte Heretic MiniMax-H3 d’ethanfel. Les poids INT8 ConvRot sont remis dans leur orientation initiale avant requantification ; les embeddings restent en INT8.
  - Mémoire : RTX PRO 2000 Blackwell de 16 GB : pic de génération d’environ 9,9 GB, encodeur chargé dynamiquement à 14,9 GB, environ 36 GB de RAM système pour ComfyUI. Support matériel NVFP4 nécessaire.
  - Tâches : fl2va (première et dernière image)
  - Licence déclarée : `apache-2.0`
  - *présentée comme non censurée ou pour adultes*
- **rattrapé** · [Kijai/MiniMax-H3-experimental](https://huggingface.co/Kijai/MiniMax-H3-experimental) · Composants expérimentaux Kijai · non précisé · créée le 2026-08-05
  Un dépôt expérimental rassemble des poids MiniMax-H3 quantifiés, des conversions de VAE, des LoRA à rang réduit et des adaptateurs extraits. La carte décrit W4A8/W6A8, l’accélération du décodage VAE, des conversions PDMD, une extraction de Singularity et un raffineur de régénération séparé.
  - Vitesse : La carte annonce environ 2× d’accélération du décodage VAE en int8_convrot et 1,3× pour le VAE léger LynnReal élagué et quantifié. Matériel, résolution, durée des clips et temps mesurés ne sont pas fournis.
  - Tâches : autre
  - Licence déclarée : `aucune déclarée`
- **rattrapé** · [Kijai/MiniMax-H3-TAE](https://huggingface.co/Kijai/MiniMax-H3-TAE) · Décodeurs H3 distillés · VAE / décodeur · créée le 2026-08-04
  VAE 2D entraîné rapidement pour prévisualiser les latents MiniMax-H3. La courte carte renvoie vers un TAEH3 ultérieur de madebyollin, compatible avec le même nœud.
  - Tâches : autre
  - Licence déclarée : `apache-2.0`
- **rattrapé** · [sakamakismile/Qwen3-VL-32B-Heretic-MiniMax-H3-NVFP4](https://huggingface.co/sakamakismile/Qwen3-VL-32B-Heretic-MiniMax-H3-NVFP4) · Encodeur de texte H3 Heretic · quantification / reconditionnement · créée le 2026-08-04
  Requantification mixte NVFP4/INT8 de l’encodeur de texte H3 Heretic d’ethanfel pour ComfyUI. Elle annule la rotation ConvRot avant de quantifier 350 couches linéaires et conserve les embeddings de tokens en INT8.
  - Mémoire : Test sur RTX PRO 2000 Blackwell 16 GB : environ 9,9 GB au pic de génération, 14,9 GB pour le chargement de l’encodeur et 36 GB de RAM du processus. Blackwell sm_120 utilisé ; prise en charge matérielle NVFP4 requise.
  - Tâches : fl2va (première et dernière image)
  - Licence déclarée : `apache-2.0`
  - *présentée comme non censurée ou pour adultes*

## Pages du 11 novembre 2026 qui ont changé

- [Alissonerdx/Minimax-H3-ComfyUI](https://huggingface.co/Alissonerdx/Minimax-H3-ComfyUI) · LoRA Alissonerdx · dernière modification 2026-11-16 : LoRA expérimentales pour ComfyUI : remplacement de personnages ou de têtes, transfert de mouvement, édition vidéo, transfert de style, restauration du détail et animation de fonds d’écran. Le dépôt contient aussi des variantes de remplacement sur image fixe, des conversions SolarRenderer et un agrandisseur latent.
- [Comfy-Org/MiniMax-H3](https://huggingface.co/Comfy-Org/MiniMax-H3) · Reconditionnement Comfy-Org · dernière modification 2026-11-15 : Reconditionnement de référence de MiniMax H3 pour ComfyUI, avec poids FL2VA/Ref2VA complets et élagués, encodeurs, VAE, LoRA, correctifs ControlNet et embeddings de prompt. La carte renvoie aux modèles de workflows natifs vidéo et image.
- [DeepBeepMeep/MiniMax-H3](https://huggingface.co/DeepBeepMeep/MiniMax-H3) · Poids DeepBeepMeep (Wan2GP) · dernière modification 2026-12-04 : Collection de poids MiniMax H3 utilisés par WanGP. La carte courte met en avant un adaptateur TaoMate H3 FL2VA de rang 128 en trois pas et le décodeur LightVAE Lite à douze couches associé à l’encodeur d’origine, en BF16 et INT8 ConvRot.
- [JOKER141/H3-Fight-Flow-Fight-Interaction-LoRA](https://huggingface.co/JOKER141/H3-Fight-Flow-Fight-Interaction-LoRA) · LoRA d'action et curseurs · dernière modification 2026-11-12 : Un LoRA expérimental d’interaction de combat pour H3, entraîné avec D-OPSD pour permettre au modèle enseignant de consulter la vidéo cible. Il vise la continuité entre attaques, réponses et actions suivantes ; l’annonce V2 indique moins d’armes déformées et de personnages flous.
- [junchaoh-cs/SolarWM-H3-33B](https://huggingface.co/junchaoh-cs/SolarWM-H3-33B) · SolarWM-H3 · dernière modification 2026-11-13 : La carte sauvegardée contient seulement ERROR HTTP 401 ; elle ne fournit aucune description lisible du modèle.
- [larryvrh/MiniMax-H3-Turbo-Lora](https://huggingface.co/larryvrh/MiniMax-H3-Turbo-Lora) · LarryVRH Turbo · dernière modification 2026-08-08 : LoRA MiniMax-H3 pour générer vidéo et son synchronisés en 4 à 8 pas, avec des nœuds ComfyUI de chargement et d’échantillonnage. La carte recommande v4 step600 EMA dans la plupart des cas et conserve v1 step850 pour les mouvements forts en quatre pas.
- [leejet/MiniMax-H3-GGUF](https://huggingface.co/leejet/MiniMax-H3-GGUF) · Quantifications GGUF · dernière modification 2026-11-14 : Conversions GGUF de MiniMax H3 réalisées avec stable-diffusion.cpp. La carte renvoie à sa documentation et demande la version ComfyUI-GGUF de leejet pour l’utilisation dans ComfyUI.
- [LiconStudio/Minimax-H3-VBVR](https://huggingface.co/LiconStudio/Minimax-H3-VBVR) · H3-VBVR · dernière modification 2026-11-20 : Licon VBVR est un LoRA image-vers-vidéo MiniMax-H3 entraîné sur des données VBVR-Pro-SFT-Video retravaillées pour améliorer la cohérence des objets, les interactions spatiales et la logique des actions. La carte annonce V2 et la compare à V1 et au modèle de base.
- [lightx2v/Minimax-h3-Turbo](https://huggingface.co/lightx2v/Minimax-h3-Turbo) · LightX2V Turbo / Turbo-SLA · dernière modification 2026-11-24 : Le dépôt LightX2V Turbo présente son service audio-vidéo hébergé et les liens d’inférence locale. La comparaison actualisée met en avant Turbo v1.2 à huit pas face à v1.1, Pika LoRA et H3 à 29 pas.
- [MiniMaxAI/MiniMax-H3](https://huggingface.co/MiniMaxAI/MiniMax-H3) · MiniMax H3 · dernière modification 2026-11-24 : MiniMax H3 est un modèle audio-vidéo multimodal avec des checkpoints FL2VA et Ref2VA distincts. Le modèle de base publié génère de la vidéo en 768p avec un son stéréo ; le workflow complet en 2K utilise aussi les services hébergés H3-Context-IR et H3-Regenerate-2K.
- [MiniMaxAI/MiniMax-H3-Image](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image) · MiniMax H3-Image · dernière modification 2026-11-16 : MiniMax-H3-Image réunit la génération depuis un texte et l’édition avec jusqu’à 16 images de référence dans un seul modèle à six pas. Son transformer de 33,1 milliards de paramètres reprend H3 sans les couches audio et produit directement des images d’environ 16 mégapixels.
- [multimodalart/MiniMax-H3-Pruned](https://huggingface.co/multimodalart/MiniMax-H3-Pruned) · Checkpoints élagués, fusionnés et hybrides · dernière modification 2026-08-15 : MiniMax-H3 au format Diffusers avec projections d’entrée AdaLN de rang 8 et encodeur de conditionnement BF16 tronqué. Il charge directement les LoRA entraînées sur le modèle élagué et projette les autres au chargement ; ConvRot permet un calcul optionnel sur 8 bits.
- [OpenVDN/vdn-minimax-h3-edge](https://huggingface.co/OpenVDN/vdn-minimax-h3-edge) · VDN-H3 · dernière modification 2026-11-26 : Ensembles VDN-H3 FP8 préparés et constantes AdaLN portables pour FreeVideo. Le logiciel sélectionne automatiquement le format par tenseur ou par canal selon le matériel ; la carte précise qu’aucun entraînement supplémentaire n’a été réalisé.
- [Pika-Labs/Pika-H3-Flex](https://huggingface.co/Pika-Labs/Pika-H3-Flex) · Pika H3 Flex · dernière modification 2026-11-07 : Pika H3 Flex est une famille H3 réentraînée avec des adaptateurs FL2VA et Ref2VA pour générer en six étapes de la vidéo et du son stéréo synchronisés. L’inférence locale produit du 480p/768p natif ; la vidéo de résolution supérieure, les pistes audio séparées et l’enrichissement des prompts relèvent de l’API hébergée.
- [Pika-Labs/Pika-H3-Flex-Turbo-LoRA](https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA) · Pika H3 Flex · dernière modification 2026-10-30 : Des LoRA standard combinent Pika Flex avec des adaptateurs H3 à peu de pas par concaténation de rang : brouillons à 2 pas, génération à 4 pas et HD à 8 pas. Des variantes allégées de rang 32 compressent les adaptateurs à 4 pas.
- [PrunaAI/P-H3-Image](https://huggingface.co/PrunaAI/P-H3-Image) · P-H3-Image · dernière modification 2026-11-19 : La carte présente désormais P-Image-OSS, modèle de génération et d’édition d’images fondé sur MiniMax-H3, en huit pas sans CFG. Il accepte jusqu’à huit images pour l’édition et inclut un enrichisseur de prompts Qwen3.5-9B activé par défaut.
- [PrunaAI/P-H3-Image-Comfy](https://huggingface.co/PrunaAI/P-H3-Image-Comfy) · P-H3-Image · dernière modification 2026-11-20 : Conditionnement ComfyUI de P-Image-OSS pour la génération et l’édition d’images avec jusqu’à huit images, en BF16, INT8 et W4A8. Le dépôt comprend un modèle d’enrichissement des prompts et un LoRA utilisable avec un transformer MiniMax-H3 FL2VA existant.
- [ShootTheSound/Fizgig-MiniMax-H3-Image-Training-Adapter](https://huggingface.co/ShootTheSound/Fizgig-MiniMax-H3-Image-Training-Adapter) · Adaptateur d'entraînement Fizgig · dernière modification 2026-11-11 : LoRA de rang 16 pour l’entraînement sur MiniMax-H3-Image, maintenue gelée pendant l’apprentissage d’une autre LoRA. Fizgig la télécharge automatiquement ; elle est désactivée lors de l’utilisation de la LoRA entraînée.
- [TaoLiveAIGC/TaoMate-H3-FL2VA](https://huggingface.co/TaoLiveAIGC/TaoMate-H3-FL2VA) · TaoMate-H3 / TaoMate-HD · dernière modification 2026-12-01 : Taomate-F1 produit des transitions audiovisuelles entre une première et une dernière image par blocs causaux, les images cibles successives servant d’images clés. La carte annonce des poids mis à jour le 1er décembre 2026 et un LoRA générateur de rang 128 pour la partition MiniMax H3 FL2VA.
- [TaoLiveAIGC/TaoMate-R1](https://huggingface.co/TaoLiveAIGC/TaoMate-R1) · TaoMate-H3 / TaoMate-HD · dernière modification 2026-11-11 : Adaptateurs audio-vidéo en flux continu conditionnés par références pour H3 Ref2VA, avec trois pas de débruitage par segment. Deux LoRA distincts traitent le premier segment puis les suivants à partir de l’historique audio-vidéo propre.
- [VideoRebirthAI/hyperflow-h3-flash](https://huggingface.co/VideoRebirthAI/hyperflow-h3-flash) · HyperFlow / H3 Flash · dernière modification 2026-11-14 : HyperFlow H3 Flash est un transformer MiniMax-H3 compressé par Video Rebirth pour générer ensemble vidéo et son stéréo en 4, 6 ou 8 pas. Il combine élagage, factorisation de faible rang et conditionnement à deux temps, avec des poids FL2VA et Ref2VA en INT8, GGUF et BF16.

## Pages du 11 novembre 2026 devenues inaccessibles

- [Perflow-Shuai/MiniMax-H3-3Step-LoRA](https://huggingface.co/Perflow-Shuai/MiniMax-H3-3Step-LoRA) · Perflow H3 AR / 3-Step
- [DANNY621/H3-World](https://huggingface.co/DANNY621/H3-World) · H3-World
