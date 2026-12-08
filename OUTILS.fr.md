# MiniMax H3 : outils, réglages et nouveautés du 11/11 au 06/12/2026

Relevé fait le 06/12/2026 entre 05h35 et 07h10 (Paris), par lecture directe (curl, API GitHub, API Hugging Face, API Civitai). Toute ligne sans URL lue porte la mention « non vérifié ». Les citations sont recopiées telles quelles, en anglais.

---

## (a) Ce qui est nouveau depuis le 11/11/2026, par source

### a.1 ComfyUI natif (dépôt Comfy-Org/ComfyUI et changelog officiel)

Changelog lu : https://docs.comfy.org/changelog/index.md (versions v0.45.2 du 12/11 à v0.47.1 du 02/12).

| Date | Version | Fait | Source |
|---|---|---|---|
| 19/11 (fusion), publié en v0.47.0 le 01/12 | v0.47.0 | Nœud **Model Merge MiniMax H3** : « Per-component merge of two MiniMax H3 models » | https://github.com/Comfy-Org/ComfyUI/pull/17843 |
| 23/11 (fusion), publié en v0.47.0 le 01/12 | v0.47.0 | Formats **w3a8 et w5a8** : « 3-bit and 5-bit grouped int8 weight formats », via comfy-kitchen v0.2.42 | https://github.com/Comfy-Org/ComfyUI/pull/17938 |
| 20/11 | v0.46.2 | Nœuds partenaires (API payante) **Creatify Boreal-H3** T2V et R2V | https://github.com/Comfy-Org/ComfyUI/pull/17851 |
| 02/12 | v0.47.1 | Nœud partenaire **VEED Fabric H3** (photo parlante, jusqu'à 2K) | https://github.com/Comfy-Org/ComfyUI/pull/18102 |
| 18/11 | v0.46.0 | Nœud **Video Deflicker** (cœur, utile en sortie H3) ; **Concatenate Video** aligne fps et audio sur le premier clip | changelog v0.46.0 |
| **06/12 02h38 UTC, sur master, pas encore dans une version** | non publié | **Context windows H3 en échauffement séquentiel** : nouveaux réglages `sequential_steps` (défaut 0) et `carry_frames` (17n+5, défaut 5). Problème corrigé, cité : « On long text-to-video, neighbouring windows pick different framing early, and the overlaps become ghosted cross-fades. » Tests de l'auteur : « 60 s and 3 min single-prompt shots at 576x320: no cuts at window joins. » (lcm 6 pas, 4 séquentiels + 2 conjoints) | https://github.com/Comfy-Org/ComfyUI/pull/17993 |
| **06/12 02h33 UTC, sur master** | non publié | **Vidéo de référence découpée par fenêtre** en Ref2VA avec context windows : « Allows for example upscaling with the open h3 regenerate IC lora. » | https://github.com/Comfy-Org/ComfyUI/pull/17989 |

À noter : le nœud `MiniMaxH3ContextWindows` lui-même (PR #17425) date de v0.44.0 (04/11), donc d'avant le 11/11 ; c'est sa documentation qui est nouvelle (voir a.2).

### a.2 Documentation officielle ComfyUI (docs.comfy.org)

Historique lu via l'API GitHub du dépôt Comfy-Org/docs.

- **30/11, page « native workflows »** (commit fea547f, PR #2579) : ajout de deux sections longues sur les context windows et d'une section sur l'enchaînement par `MiniMaxH3AddGuide`. Phrases clés :
  - « `MiniMaxH3ContextWindows` samples a take in overlapping windows, which carries a clip past the ~362 frames the model was trained on for a single pass. [...] It needs ComfyUI **0.44.0** or later. »
  - « A 1654-frame `length` (about 69 seconds at 24fps) run at **362 / 39** samples in five windows. »
  - « First/last-frame takes leave the middle windows unguided and they drift or hallucinate, so a long take that has to hold a character or a voice belongs in R2V »
  - « Clips generated separately do not share a scene [...] Chain the shots inside one workflow instead, anchoring the previous clip's last frames at `frame_idx` 0. »
  - Page : https://docs.comfy.org/tutorials/video/minimax/minimax-h3-native.md
- **01/12, même page** (commit 62d3251, PR #2589) : plancher audio. « Audio degrades below about **6** steps and is worst at **2**, so **4** steps is the floor for a final render. »
- **30/11, guide de prompt** (PR #2579) : section « Canvas size » et grammaire de mouvement caméra (types `Push In`, `Truck Left`, `Arc Shot`… ; amplitudes `with small amplitude` / `with large amplitude` ; vitesses `at slow speed` / `at fast speed`). Cité : « To keep a take that already works, upscale the finished clip instead of re-rendering it on a new canvas. » https://docs.comfy.org/tutorials/video/minimax/minimax-h3-prompt-guide.md
- **02/12, page d'ensemble H3** (commit 0567cb2, PR #2577) : refonte en six pages, table des précisions de poids, versions minimales de ComfyUI par template, mention d'un template de continuation I2V `video_minimax_h3_i2v_continuation`. https://docs.comfy.org/tutorials/video/minimax/minimax-h3.md
- **02/12, page FastH3** (PR #2577) : ajout de **FastH3 OmniRef** (référence vers vidéo en 8 pas, ComfyUI 0.43.0+). Réglages imposés, cités : « keep **Model Sparse Attention** on `vsa` with `keep_percent` 10, and **MiniMaxH3SigmaShift** at 12 for video and 3 for audio. The text-to-video recipe's video shift of 10 does not apply to this checkpoint ». https://docs.comfy.org/tutorials/video/minimax/minimax-h3-fastvideo.md

### a.3 Templates officiels (Comfy-Org/workflow_templates)

Commits depuis le 11/11 lus par API (82 commits) : aucun commit sur les templates **vidéo** H3. Les commits H3 concernent H3-Image (21/11 : défaut 16 MP ; 23/11 : template `image_minimax_h3_image_character_swap`), P-H3-Image (24/11, renommage), VEED Fabric H3 (01/12, partenaire) et Tripo H3.5 (30/11, 3D, sans rapport avec MiniMax). Le template `video_minimax_h3_i2v.json` n'a reçu que la mise en forme des liens le 22/11 (commit #1427). Il charge toujours le LoRA turbo **v1.0** 8 pas de lightx2v, alors que v1.2 existe depuis le 12/11 (voir a.6).

### a.4 comfyui-wiki.com (actualités datées depuis le 11/11 touchant H3 vidéo)

Liste tirée de https://comfyui-wiki.com/sitemap.xml, pages lues une à une.

| Date | Sujet | Ce qui compte pour l'I2V | URL |
|---|---|---|---|
| 12/11 | **Geiru Context Suite** v1.0.0 | Enchaînement long : « It holds clip 1's first frame into every later shot, renders two minutes in a single pass through overlapping windows » | https://comfyui-wiki.com/en/news/2026-11-12-geiru-context-suite |
| 17/11 | H3 V2V Temporal Window & Spatial Tiles v1.4.0 | V2V long en fenêtres + tuiles ; `window_frames` 124 ou 175, `overlap_frames` 22 (39 si un raccord se voit) | https://comfyui-wiki.com/en/news/2026-11-17-h3-temporal-tiles |
| 20/11 | **H3-MT-VAE** et MTVEdit-H3 (Lovart) | VAE vidéo/audio réentraînés côté décodeur pour les ré-encodages successifs ; après 10 tours PSNR 24,28 → 30,64 dB (chiffres des auteurs) | https://comfyui-wiki.com/en/news/2026-11-20-h3-mt-vae |
| 21/11 | **H3-Tiny** (17B sans entraînement, 14B distillé) | Fichiers uniques chargés par les nœuds H3 natifs | https://comfyui-wiki.com/en/news/2026-11-21-h3-tiny |
| 21/11 | **pi-H3** 1.0 | 2 ou 4 pas ; sur un B200, 5 s en 1344×768 : 3,81 s (2 pas) et 7,30 s (4 pas), chiffres des auteurs | https://comfyui-wiki.com/en/news/2026-11-21-pi-h3 |
| 23/11 | CodecOPSD-H3 | Ref2VA : environ 70 % des jetons de condition retirés, « 1.87x faster denoising » (auteurs) | https://comfyui-wiki.com/en/news/2026-11-23-codecopsd-h3 |
| 23/11 | **H3MD Director** 0.4 à 0.6.2 | « Chained Context Windows (0.4.0) runs the windows in time order [...] so overlaps are not averaged » ; sur RTX 5090, « a 2 min 20 s music video at 1920x1088 and 48 fps took 2 h 18 min with a compute VRAM peak of 11.1 GB » | https://comfyui-wiki.com/en/news/2026-11-23-h3md-director |
| 24/11 | **LightX2V Turbo Fusion** (Ref2VA) | Un seul LoRA 4 ou 8 pas, Euler, shift 12 / 3 | https://comfyui-wiki.com/en/news/2026-11-24-h3-turbo-fusion |
| 25/11 | H3 Face Fix (PixelAI Labs) | Reprise des visages lointains (< 110 px) d'un clip fini, audio intact ; ComfyUI 0.45.0+ | https://comfyui-wiki.com/en/news/2026-11-25-h3-facefix |
| 25/11 | H3 Style Transfer LoRA (Ref2VA) | Réglages testés : 28 pas, `res_multistep` / `beta` ; « At 8 steps the transfer mostly disappears next to 28. » | https://comfyui-wiki.com/en/news/2026-11-25-h3-style-transfer-lora |
| 26/11 | Plato's Key (encodeurs de texte de remplacement) | Qwen3.5 9B à 9,7 Go au lieu des 27,1 Go de l'encodeur natif int8 | https://comfyui-wiki.com/en/news/2026-11-26-h3-platos-key-text-encoders |
| 29/11 | **H3 Motion Context v0.8** | Chain Upscale : upscale ×2 ou ×4 d'une chaîne entière sans rouvrir les raccords | https://comfyui-wiki.com/en/news/2026-11-29-h3-motion-context-0-8 |
| 01/12 | h3-ncnn-vulkan | H3 sur tout GPU Vulkan, sans CUDA | https://comfyui-wiki.com/en/news/2026-12-01-h3-ncnn-vulkan |
| 02/12 | H3 Side-by-Side Chain | Échange de personnage sans LoRA, chaînage par les 22 dernières images en latent | https://comfyui-wiki.com/en/news/2026-12-02-h3-side-by-side-chain |
| 02/12 | **pi-H3 1.5** | Moins de dérive en I2V, moins de scintillement ; « lazy prompts can look worse than on 1.0 » | https://comfyui-wiki.com/en/news/2026-12-02-pi-h3-1-5 |
| 03/12 | **AnyFlow 2.0** (NVIDIA) | LoRA 4 pas pour H3 T2VA et Ref2VA ; VBench 85,45 contre 84,95 pour le maître à 32 pas (chiffres des auteurs) | https://comfyui-wiki.com/en/news/2026-12-03-anyflow-2 |

Hors H3 mais pertinent pour le choix d'outil : **PAN 2** (MBZUAI, 29B) intégré au cœur de ComfyUI le 15/11 ; « a 241-frame clip samples at 15.2 s/step on an RTX 5090 » (https://comfyui-wiki.com/en/news/2026-11-16-pan2-native-comfyui). PAN 2 n'apparaît pas au classement Artificial Analysis lu (section e).

### a.5 Wan2GP (deepbeepmeep/Wan2GP)

README lu : https://raw.githubusercontent.com/deepbeepmeep/Wan2GP/main/README.md ; 22 commits du 11/11 au 02/12 lus par API. Les dates ci-dessous sont celles des titres de section du README.

- **12/11, v19.292** : profil **HyperFlow Ref2VA 8 Steps** ; **H3 Regenerate 2K IC**, cité : « Finish at up to **2560x1440** in **3 extra steps**: **6 + 3** on **HyperFlow Flash Ref2VA**, or **8 + 3** through the **Ref2VA preset** » ; **accélérateurs DMAD 4 ou 8 pas** sur FL2VA et Ref2VA ; « Low RAM Continue Video » (prolonger une vidéo longue sans la charger entière en RAM, avec FlashVSR, SeedVR2, RIFE…).
- **17/11, v20.00** : **Smart Inputs Chunker**, cité : « generate **15 seconds of H3 video at 1080p with only 8 GB of VRAM!** [...] generation takes in the worst case **1-2% longer** » ; **Infinite Sliding Windows**, cité : « Say goodbye to the **3,000-frame limit**! [...] **RAM usage stays steady** as the video grows. » ; tuilage VAE automatique plus large (gain de qualité sur petites cartes) ; **BFS Character Swap v1.1 (Aligned Guide)** pour Ref2VA.
- **22/11, v20.12** : **pi-H3 FL2VA 2 Steps / 4 Steps** (avec ou sans DWD) ; **Extreme Chunker** (« **H3 1080 15s requires now 5.9 GB of VRAM !** », 10 à 30 % plus lent) ; **SageGP** pour RTX 50 (« **sage2 gp** [...] *10% speed boost* », « **sage3 gp** for sage 3 speed but at *twice the precision* »), option « Run the First Denoising Step in Precise » activée par défaut ; Showrunner « Go on from the shot before it ».
- **26/11, v20.21** : **Sol3** via le dépôt de noyaux **SparseGP**, « **10-20% speedup** », démarrage deux fois plus rapide, encodage vidéo matériel NVIDIA.
- **27/11, v20.30** : **H3 Self Refiner**, cité : « can improve composition and motion and reduce flicker by refining selected steps. Automatic mode adds about **50–80% to denoising time**. Requires **Euler** and **No Skipping** » ; **MAGI-2 Preview** (114B, 100 pas, 8 Go de VRAM si 96 Go de RAM).
- **02/12, v20.40** : **Lightx2v Turbo Fusion** 4 et 8 pas pour Ref2VA, Pruned Ref2VA et TTS ; « the **8-step** version is now recommended for Ref2VA » ; lecture directe des checkpoints sous Windows (NVMe ≥ 4 Go/s).
- **Après le dernier README** (dépôt de poids DeepBeepMeep/MiniMax-H3, commits HF lus) : 03/12 « Add pi-H3 1.5 2-step files » et « 4-step files » ; 04/12 « Add AnyFlow 2.0 four-step accelerator adapters » et « Add MiniMax-H3-FL2VA-SolarWM-pruned_rank8_int8_convrot.safetensors ». Leur intégration dans l'application n'est annoncée dans aucune note de version au 06/12 : **non vérifié** en usage. https://huggingface.co/api/models/DeepBeepMeep/MiniMax-H3/commits/main

Variantes H3 présentes dans `defaults/` au 06/12 (arbre du dépôt lu) : FL2VA et Ref2VA 33B et Pruned 20B, PDD, HyperFlow, Veda (sparse), VDN 8 pas, pi-H3 DWD 2 et 4 pas, pi-H3 World 20B (expérimental), FastH3 Omni et FastH3 Omni NVFP4, PTD RefAsymOPD, Singularity v1.3 et v2, Control, TTS Ref2VA. Le nom « H3-Tiny » n'apparaît pas dans `defaults/` (non intégré dans Wan2GP, d'après l'arbre).

Lanceur Pinokio de Wan2GP (pinokiofactory/wan) : commits 21/11, 23/11, 01/12 (« sagegp »), 02/12 (« wgp kernels 1.5.1 »). https://github.com/pinokiofactory/wan

### a.6 Hugging Face et GitHub : nouveaux poids et nœuds

| Date | Objet | Ce qu'il apporte | Source |
|---|---|---|---|
| 12/11 | **lightx2v Turbo FL2V 8 pas v1.2 768p** (et 4 pas v1.2, v1.3) | Fichiers `minimax_h3_fl2v_turbo_8step_v1.2_768p_comfyui_bf16.safetensors` présents ; cité : « **MiniMax-H3 Turbo v1.2** delivers better prompt adherence and visual clarity than Pika LoRA and v1.1, producing results closer to the **29-step base model with just 8 steps** » (exemples choisis par les auteurs) | https://huggingface.co/lightx2v/Minimax-h3-Turbo |
| 17/11 | Kijai : v1.2 8 pas réduit pour base Pruned | `minimax_h3_fl2v_turbo_8step_v1.2_768p_pruned_avg_rank_24_bf16.safetensors` | https://huggingface.co/Kijai/MiniMax-H3_comfy (commits) |
| 19-24/11 | **H3-Tiny** (fuyi25) | 17B Pruned Ref2VA et FL2VA sans entraînement (50 pas), 14B OKD Ref2VA, 17B FewStep Ref2VA (6 pas, nœuds dédiés) ; INT8 ComfyUI 15 à 18 Go le 24/11 | https://github.com/fuyi25/MiniMax-H3-Tiny |
| 21/11 puis 02/12 | **pi-H3 1.0 puis 1.5** (Stanford, Lakonik) | Adaptateurs 2 et 4 pas, texte + première + dernière image, DWD (pas de décodeur VAE), INT8 ConvRot pour ComfyUI. Cité : « pi-H3 1.5 improves image-to-video consistency and slightly reduces flickering over pi-H3 1.0 [...] pi-H3 1.5 is more sensitive to the prompt. » | https://huggingface.co/Lakonik/pi-H3 ; nœuds https://github.com/Lakonik/ComfyUI-piFlow/blob/main/docs/piH3.md |
| 24/11 | **LightX2V Turbo Fusion** (Ref2VA seulement) | LightX2V ×1,0 + Pika Ref2VA Flex ×0,4 + Larry Turbo v4 ×0,4 dans un seul LoRA, 4 ou 8 pas, variantes « Lite r32 » | https://huggingface.co/lightx2v/Minimax-H3-Turbo-Fusion |
| 29/11 (dépôt) | **tela** (sfumato-ai) | Moteur C++20/CUDA hors ComfyUI ; cité : « Faster than ComfyUI 0.45 across every modality » (mesuré par l'auteur en mode dense sur RTX 4090) ; poids INT4 11,8 Go et NVFP4 12,8 Go (Blackwell seulement, RTX 5090 comprise) | https://github.com/sfumato-ai/tela ; https://huggingface.co/sfumato-ai/MiniMax-H3-NVFP4 |
| 28/11 puis 05/12 | **H3 Motion Context v0.8.0 puis v0.9.0** | v0.8 : Chain Upscale, « masked hold », « Geiru drop ». v0.9 : « Masked hold is the default » ; 48 i/s par interpolation RIFE ou FILM ; chaque clip garde sa conditioning et ses LoRA pour l'upscale | https://github.com/NikoDemon80/ComfyUI-H3-Motion-Context/releases |
| 24/11 (réédition des archives) | **Spark-H3** v0.2.0 (publié le 06/11) | Attention creuse Spark pour H3, archives par architecture GPU dont SM120 (RTX 50) ; Spark-H3 annonce une compatibilité ComfyUI jusqu'à v0.44, testé par pi-H3 sur v0.46.0 | https://github.com/zechengtang/Spark-H3/releases |
| 02/12 | sfumato-ai/MiniMax-H3-NVFP4 | « **Blackwell-only (`sm_120` RTX 5090 / RTX PRO 6000 [...])** » ; runtime tela, pas ComfyUI (**non vérifié** dans ComfyUI) | https://huggingface.co/sfumato-ai/MiniMax-H3-NVFP4 |
| 04/12 | **AnyFlow 2.0** (NVIDIA, dc-ai) | LoRA 4 pas `H3-T2VA-33B` et `H3-Ref2VA-33B` au format `.pt` avec config d'inférence ; aucun FL2VA nommé ; intégration ComfyUI **non vérifiée** | https://huggingface.co/dc-ai/AnyFlow2-LoRA-Collections ; code https://github.com/NVlabs/AnyFlow |
| 04/12 | **SparkStreamer-H3** (Alibaba) | Génération par morceaux à partir d'une première image et d'une trajectoire caméra : « 20-second, 768×1344 @ 24 fps audio-video generation with a 4-step SGF+ sampler » ; pas de nœud ComfyUI cité, accès sur formulaire | https://huggingface.co/alibabagroup/SparkStreamer-H3-33B-158F-4Step-FP8 |
| 11/11 au 05/12 | ModelTC/LightX2V | Inférence « causal » en flux pour H3 (11/11, puis optimisations 16-18/11), historique audio étendu à 9 morceaux (23/11), « H3 draft regeneration » dans lightx2v_comfyui (18/11), guide de distillation H3 (25/11) | https://github.com/ModelTC/LightX2V/commits |
| 12-18/11 | kijai/ComfyUI-KJNodes | Nœud **MiniMaxH3 Prompt Weight** (pondération et mélange de prompts, début/fin) | https://github.com/kijai/ComfyUI-KJNodes/commits |

Dépôt officiel **MiniMax-AI/MiniMax-H3** sur GitHub : dernier commit le 28/10/2026, aucune release publiée (API releases vide). Dépôt Hugging Face MiniMaxAI/MiniMax-H3 : commits du 20/11 (README, commande de téléchargement corrigée) et du 24/11 (annulation d'une fusion accidentelle). **Aucune nouvelle version du modèle vidéo (pas de « H3.1 »), aucun nouveau checkpoint vidéo officiel depuis le 11/11.** Les seuls dépôts MiniMaxAI créés depuis sont MiniMax-H3-Image (03/11) et MiniMax-H3-Image-PE (08/11). https://huggingface.co/api/models?author=MiniMaxAI

---

## (b) Réglages recommandés par les sources officielles

### b.1 H3 non distillé (FL2VA, image vers vidéo)

| Paramètre | ComfyUI (doc et template I2V) | Wan2GP (code `minimax_h3_handler.py`) | MiniMax (fiche HF) |
|---|---|---|---|
| Pas | **20** par défaut ; 12-16 pour un plan simple ; jusqu'à environ 50 pour le détail fin ; « Most motion/prompt gains by step **16** » ; audio : « Speech and timbre need **12+** steps » | 20 | non précisé dans la fiche |
| Sampler / scheduler | `res_multistep` + `simple` | `euler` (au choix `res_multistep`, `ralston_2s`) | non précisé |
| Shift vidéo / audio | « Default H3 shifts are `shift` **12** and `audio_shift` **3** » | `flow_shift` 12 | non précisé |
| CFG | aucun : `BasicGuider` | `guidance_scale` 1.0 | « The released checkpoints are CFG-distilled Omni Transformer model weights. » |
| Résolution native | « For 16:9 native quality, set **Megapixels** to **0.98** or enter **1344 × 768** » ; multiples de 32 ; templates ouverts à 0,4 MP (864×480, ou 640×640 en I2V) | 832×480 dans les profils rapides | fiche : jusqu'à 2K en service hébergé |
| Durée | grille 17k+5 à 24 i/s ; plage entraînée « ~124–362 frames (~5–15 s) » ; entrée acceptée 5-3600 images | 124 images par défaut, fenêtre glissante 362, recouvrement 18 | « Output duration: 4–15 seconds » |

Sources : https://docs.comfy.org/tutorials/video/minimax/minimax-h3.md ; template https://github.com/Comfy-Org/workflow_templates/blob/main/templates/video_minimax_h3_i2v.json (valeurs relevées : `res_multistep`, `simple`, 20 pas, LoRA turbo désactivé, 1344×768 au nœud, pas turbo 8) ; https://raw.githubusercontent.com/deepbeepmeep/Wan2GP/main/models/minimax_h3/minimax_h3_handler.py ; https://huggingface.co/MiniMaxAI/MiniMax-H3

Poids : ComfyUI conseille les builds **pruned**. Tailles lues sur le dépôt Comfy-Org/MiniMax-H3 : `pruned_w6a8` 16,0 Go (ComfyUI 0.38+), `pruned_int8_convrot` et `pruned_fp8_scaled` 21,0 Go, `pruned_bf16` 40,2 Go, `bf16` complet 66,3 Go. Sur 32 Go, seuls les trois premiers tiennent sans délestage. Cité : « If VRAM is tight, step down a size: CPU offload costs more than precision tradeoffs. » Attention : « **Comfy Kitchen attention cannot run `int8_convrot` checkpoints** », et l'attention INT8 de Sage peut provoquer « End-of-clip morphing or garbled on-screen text ».

### b.2 Accélérateurs (réglages imposés par chaque source)

| Accélérateur | Pas | Sampler | Shift vidéo / audio | Source |
|---|---|---|---|---|
| lightx2v Turbo FL2V 8 pas (v1.0 dans le template ComfyUI) | 8 | `res_multistep` simple (template) | 12 / 3 (défaut ComfyUI) | template I2V ComfyUI |
| lightx2v Turbo FL2V 8 pas **v1.1 768p** (profil Wan2GP) | 8 | euler | **6** | https://github.com/deepbeepmeep/Wan2GP/blob/main/profiles/minimax_h3_fl2va/Lightx2v%20FL2V%208%20Steps%20v1.1%20768p.json |
| lightx2v Turbo FL2V **v1.2** (12/11) | 8 | non précisé sur la fiche | non précisé | https://huggingface.co/lightx2v/Minimax-h3-Turbo |
| Turbo 4 pas (fichier ComfyUI) | 4 (ou 6-8 pas à force ~0,8) | `res_multistep` | 12 / 3 | doc ComfyUI |
| **FastH3 8 pas V2** (T2V et FL2V) | 8, « Steps are fixed at 8 » | `res_multistep` simple (template) | **10 / 3** ; attention `vsa`, `keep_percent` 10 | doc FastH3 et template `video_fastvideo_fasth3_i2v` |
| FastH3 OmniRef (R2V) | 8 | idem | **12 / 3**, `vsa` 10 | doc FastH3 |
| **pi-H3 1.5** (2 ou 4 pas, DWD conseillé) | 2 ou 4 | Euler, `max_raw_t=1.0`, `final_step_size_scale=0.5` | 12 / 3 | https://huggingface.co/Lakonik/pi-H3 |
| pi-H3 (profil Wan2GP 4 pas, VAE classique) | 4 | euler, sigmas `0.99654,0.964451,0.899297,0.695652` | 12 | profil Wan2GP « pi-H3 FL2VA 4 Steps » |
| Pika H3 Flex FL2VA | 6 | `lcm` + `ManualSigmas`, CFG 1, adaptateur à 1,0, ne rien empiler dessus | 12 (Wan2GP) | https://docs.comfy.org/tutorials/video/pika/pika-h3-flex.md |
| DMAD 4 pas | 4 | `lcm` + `simple` | 12 / **2** | doc ComfyUI |
| DMAD 8 pas (Wan2GP) | 8 | `dmad_renoise` | 12 | profil Wan2GP « DMAD 8 Steps » |
| HyperFlow Flash (14B) | 4, 6 (défaut) ou 8 | Euler, pas de saut de pas | 12 | code Wan2GP |
| VDN 8 pas (Wan2GP, attention hybride pour vidéo longue) | 8 | euler | 12 | `defaults/minimax_h3_vdn.json` |
| Turbo Fusion (Ref2VA seulement) | 4 ou 8 | Euler | 12 / 3 | fiche lightx2v Turbo Fusion |
| AnyFlow 2.0 (T2VA, Ref2VA) | 4 | config fournie, non lue en détail | non relevé | fiche dc-ai |

Mises en garde citées par la doc ComfyUI : « Reference shots need more steps: reference tokens ride every step, so 4-step turbo can barely apply references » ; « Fast action and camera moves are the first thing a short turbo schedule softens » ; « Wrong video shift on distilled builds (e.g. **3** instead of **10** on 8-step) can show grid artifacts. »

---

## (c) Prise en charge par outil, versions

| Outil | Version au 06/12 | H3 vidéo | Nouveau depuis le 11/11 |
|---|---|---|---|
| ComfyUI natif | **v0.47.1** (02/12) ; master du 06/12 en avance | T2V, I2V FL2VA, R2V, Multiframe (0.34+), Fun ControlNet Union (0.35+), FastH3 (0.36+), FastH3 OmniRef (0.43+), context windows (0.44+), sparse attention `sol-attn` / `vsa` (0.35+), `w6a8` (0.38+) | Model Merge H3, w3a8 / w5a8 (v0.47.0) ; context windows séquentielles et découpage de la vidéo de référence (master, non publié) |
| Nœuds tiers ComfyUI | ComfyUI-piFlow (pi-H3 1.5, ComfyUI 0.45.0+) ; H3 Motion Context v0.9.1 (ComfyUI 0.34.0+) ; Spark-H3 v0.2.0 ; H3MD Director 0.6.2 ; Geiru Context Suite v1.0.0 ; H3-Tiny ; KJNodes | voir a.4 et a.6 | tous datés plus haut |
| Wan2GP | **v20.40** (02/12), gestionnaire WanGP Manager 0.1.22 (01/12) | FL2VA, Ref2VA, Pruned, Control, TTS, Veda, VDN, PDD, HyperFlow, pi-H3, FastH3 Omni (dont NVFP4), Singularity, DMAD, Pika, Turbo Fusion | Smart / Extreme Chunker, fenêtres glissantes infinies, Self Refiner, SageGP, Sol3, pi-H3, Turbo Fusion, Regenerate 2K IC |
| Pinokio | catalogue pinokio.co lu le 06/12 | lanceur Wan2GP (pinokiofactory/wan, mis à jour le 02/12) ; **MiniMax H3 Studio** (erdinoral/minimax-h3-studio v8.1, « 1-click MiniMax H3 video in ComfyUI plus H3 Studio: local T2V/I2V, references, continuation », mis en avant, mis à jour « 6d ago ») ; Forge Studio (8 Go, inclut H3) ; Phosphene 5.0.111 (Mac, « Hailuo H3 ») | les trois applis citées ont bougé dans la semaine ; date de création de MiniMax H3 Studio **non vérifiée** |

Pinokio : https://pinokio.co (page lue le 06/12). Aucun dépôt de cocktailpeanut consacré à H3 parmi ses 15 derniers dépôts mis à jour (API GitHub lue). Compte X de cocktailpeanut **non lu**.

---

## (d) Techniques de plan long et d'enchaînement sans couture

1. **Context windows natives (un seul échantillonnage, fenêtres recouvrantes)**. `MiniMaxH3ContextWindows`, ComfyUI 0.44+. Défauts : `context_length` 124, `context_overlap` 39, `fuse_method` `pyramid`, `freenoise` activé. Exemple de la doc : 1654 images (environ 69 s) en fenêtres 362 / 39. Limites citées : « A guide only conditions the windows whose frames it overlaps » ; « Every window receives the full prompt » ; « A camera move through a set [...] the joins show as morphing. For a clip like that, render shorter clips and join them. » Bon usage cité : « a locked-off camera, a steady subject, a background that does not change much ». Un prompt par segment : `ConditioningCombine` + `split_conds_to_windows`. Conseil cité : « A long clip is cheaper as two passes. Render a low-resolution pass with long windows to settle motion and sound, then a higher-resolution pass with short windows to add detail. » **Nouveau sur master (06/12)** : `sequential_steps` / `carry_frames` qui suppriment les fondus fantômes aux raccords (PR #17993, voir a.1).
2. **Enchaînement de clips I2V par la dernière image**. Template `video_minimax_h3_i2v_continuation` ; cité : « Errors compound (faces lose texture first); turbo/distilled schedules show burn sooner. » Contre la brûlure : H3-Anti-Burn-LoRA « on clips after the first at `strength_model` ~0.5 » (https://huggingface.co/Imagineer13/H3-Anti-Burn-LoRA, créé le 14/10).
3. **Ancrage par `MiniMaxH3AddGuide`** dans un seul workflow : dernières images du clip précédent posées à `frame_idx` 0, piste audio rognée d'autant (doc native, 30/11).
4. **Chaînage en latent sans repasser par les pixels** : H3 Motion Context (v0.9 : « masked hold » par défaut, Chain Upscale, 48 i/s), Geiru Context Suite (épingle la première image du clip 1 dans chaque plan), H3MD Director (fenêtres chaînées dans l'ordre du temps, mesuré sur RTX 5090, voir a.4), H3 Side-by-Side Chain (22 dernières images en latent).
5. **Wan2GP** : fenêtres glissantes (taille 362, recouvrement 18 par défaut, arrondi à 1, 18, 35…), « Infinite Sliding Windows » sans limite de 3 000 images (17/11), Showrunner « Go on from the shot before it » (22/11), Low RAM Continue Video (12/11), modèle **VDN** pour la vidéo longue (attention hybride fenêtre / linéaire, 8 pas).
6. **Bande son d'abord** (doc ComfyUI, mise à jour 01/12) : passe audio sur toile 32×32 à 40-50 pas sans LoRA turbo, puis R2V conditionné par `<Audio 1>` en `reference`, `fully_copy`, `partially_copy` ou `weak_reference`.
7. **Montée en définition après coup** : latent upscaler non officiel LBH-123-AI (×1 à ×4, puis raffinage `denoise` 0,1-0,5) ; Wan2GP Regenerate 2K IC (6 + 3 ou 8 + 3 pas, jusqu'à 2560×1440) ; Chain Upscale de Motion Context pour une chaîne entière ; H3 Face Fix pour les visages lointains.
8. **Génération en flux (non ComfyUI)** : LightX2V « causal » (depuis le 11/11) et SparkStreamer-H3 (04/12, 20 s par morceaux en 4 pas). Usage sur RTX 5090 **non vérifié** pour les deux.

---

## (e) Classements du jour (06/12/2026) : Artificial Analysis et arena.ai

Lu par curl (navigateur simulé) sur https://artificialanalysis.ai/video/leaderboard/image-to-video et https://artificialanalysis.ai/video/leaderboard/image-to-video/open-weights (même jeu de données, 46 modèles). Elo arrondi, date de sortie fournie par AA.

**Image vers vidéo, toutes catégories, top 12**

| Rang | Modèle | Éditeur | Elo | Sortie | Poids ouverts selon AA |
|---|---|---|---|---|---|
| 1 | MAGI-2 | Sand.ai | 1163 | 24/11/2026 | non |
| 2 | Dreamina Seedance 2.5 | ByteDance Seed | 1161 | 31/07/2026 | non |
| 3 | Utopai X | Utopai Studios | 1149 | 30/09/2026 | non |
| 4 | Boreal-H3 | Creatify | 1142 | 07/10/2026 | non (dérivé H3 hébergé) |
| 5 | Dreamina Seedance 2.0 | ByteDance Seed | 1140 | 18/03/2026 | non |
| 6 | Kling 4.0 | KlingAI | 1137 | 15/10/2026 | non |
| 7 | **MiniMax H3 (768p)** | MiniMax | **1135** | 30/07/2026 | **oui** |
| 8 | Seedance 2.5 Flash (720p) | ByteDance Seed | 1130 | 12/11/2026 | non |
| 9 | HiDream-O1-Video-1.1 | HiDream | 1128 | 25/11/2026 | non |
| 10 | SkyReels V4 | Skywork AI | 1124 | 18/03/2026 | non |
| 11 | HeyGen Video 1 | HeyGen | 1123 | 13/10/2026 | non |
| 12 | Bach 1.0 Pro | Video Rebirth | 1123 | 29/09/2026 | non |

**Image vers vidéo, poids ouverts seulement**

| Rang ouvert | Rang général | Modèle | Elo |
|---|---|---|---|
| 1 | 7 | MiniMax H3 (768p) | 1135 |
| 2 | 13 | Hyperflow H3 (Video Rebirth) | 1121 |
| 3 | 16 | Pika H3 Flex | 1116 |
| 4 | 38 | LTX-2.5 Fast | 916 |
| 5 | 39 | LTX-2.5 Pro | 912 |
| 6 | 44 | LTX-2.3 Pro | 836 |

Autres dérivés H3 : MiniMax H3 Max (hébergé par Fal), 15e, Elo 1116. Lecture : H3 768p reste le premier modèle ouvert en image vers vidéo, avec 219 points d'Elo d'avance sur le premier modèle ouvert non H3 (LTX-2.5 Fast). Les trois entrées ouvertes de tête sont toutes des H3. Entrés au classement depuis le 11/11 : MAGI-2 (1er), Seedance 2.5 Flash (8e), HiDream-O1-Video-1.1 (9e), tous fermés selon AA. Wan2GP propose pourtant un « MAGI-2 Preview » à poids ouverts (114B, README du 27/11) ; AA classe le MAGI-2 hébergé sans lien de poids, ce sont donc deux objets à ne pas confondre (**non vérifié** qu'il s'agisse des mêmes poids).

Pour mémoire, texte vers vidéo (https://artificialanalysis.ai/video/leaderboard/text-to-video) : H3 768p 3e (1164), Hyperflow H3 4e (1158), derrière Wan 3.0 (1174, fermé) et Utopai X (1173).

**arena.ai, image vers vidéo** (préférence humaine ; page datée du 01/12/2026, 51 modèles, 2 699 223 votes ; lue le 06/12 par Parallel, https://arena.ai/leaderboard/video/image-to-video)

| Rang | Modèle | Score |
|---|---|---|
| 1 | Gemini Omni 1.2 Flash | 1510 |
| 2 | kling-4.0-20261103 | 1498 |
| 3 | **MiniMax H3** | **1495** |
| 4 | Dreamina Seedance 2.5 (720p) | 1495 |
| 5 | Gemini Omni 1.1 Flash | 1488 |
| 6 | Wan 3.0 | 1483 |
| 7 | Dreamina Seedance 2.0 (720p) | 1479 |
| 8 | SkyReels V4 | 1477 |

La page désigne MiniMax H3 comme « Best open model », à « 99% of the frontier score ». Aucune variante distillée de H3 n'y est classée à part. Les deux classements s'accordent : H3 est le premier modèle ouvert en image vers vidéo au 06/12.

Tendance Hugging Face (`pipeline_tag=image-text-to-video`, tri trendingScore, lu le 06/12) : MiniMaxAI/MiniMax-H3, sand-ai/MAGI-2-preview, **Lakonik/pi-H3**, HikariDawn/CodecOPSD-H3-Ref2VA, TenStrip/10Eros-Max, VideoRebirthAI/hyperflow-h3-flash. En `image-to-video` : LTX-2.5, puis Ashmotv/H3-Style-Transfer-LoRA (25/11), Pika-H3-Flex.

---

## (f) Ce que je n'ai pas pu lire

- **Reddit** (r/StableDiffusion, r/comfyui) : old.reddit.com redirige vers une page de connexion (`/login/?reason=lor2`). Trou non comblé.
- **Compte X de cocktailpeanut** : non lu (pas de canal sans compte tenté).
- **Retours d'utilisateurs sur X** : non lus à la source ; aucun chrono d'utilisateur n'est repris ici.
- **Blog ComfyUI** : l'API `archive?sort=new&limit=40` rend `"limit" Invalid value` ; pas réessayé avec une autre limite. Les billets du blog ne sont donc pas dans ce relevé.
- **Vitesses mesurées sur RTX 5090** pour H3 FL2VA : aucune source officielle lue ne donne de chiffre 5090 pour l'I2V de base. Les seuls chiffres vus sont ceux de pi-H3 sur RTX 3090 débloquée (1344×768, 5 s : 34,6 s avec Spark-Attn), ceux de pi-H3 sur B200, ceux de tela sur RTX 4090 et RTX PRO 6000, et ceux de H3MD Director sur RTX 5090 (plan long). Toute estimation 5090 reste **non vérifiée**.
- **AnyFlow 2.0 dans ComfyUI** : la page wiki parle de conversions de Kijai pour pi-H3 1.5, pas pour AnyFlow ; prise en charge ComfyUI ou Wan2GP d'AnyFlow **non vérifiée**.
- **Fichiers de workflow pi-H3 1.5** (`pi-H3-1_5-DWD-Spark-SM120.json`) : non ouverts ; réglages internes non relevés au-delà de la doc.
- **FastH3 OmniRef dans un template à jour** : réglages lus dans la doc, template non ouvert.
- **Date de création exacte** de l'appli Pinokio MiniMax H3 Studio : non relevée.

---

## (g) Civitai (API publique, lue le 06/12/2026)

Recherche sur le modèle de base « MiniMax H3 », tri par nouveauté et par téléchargements. Date = publication de la dernière version. Téléchargements au 06/12.

| Objet | Type | Auteur | Dernière version | Téléchargements | Ce qu'il apporte (d'après sa fiche) |
|---|---|---|---|---|---|
| PlagueKind : Sparse Attention, Refmod, FaceID | workflows | Plaguekind | 28/11 | 30 000 | attention creuse, références modifiées, compatible Sulphur |
| Minimax H3 Turbo LoRas | LoRA | tsolful | 06/08 | 64 043 | LoRA turbo, le plus téléchargé des LoRA H3 du relevé |
| Lonecat's MiniMax H3 FL2VA / Ref2VA | workflows | lonecatone23 | 04/12 | 6 725 | optimisations basse VRAM, upscaler, postproduction |
| DaSiWa MiniMax H3 | checkpoint | Darksidewalker | 08/11 | 90 902 | réentraînement |
| SEED HUNTER | workflows | foxydits | 04/12 | 51 843 | upscaler latent, continuation sans couture, outil de dialogue, accélérations |
| FL2VA Refusion | checkpoint | Aki7777777 | 26/11 | 13 390 | hybride FL2VA renforcé par références |
| LongForge FL2VA & Ref2VA | workflows | AIBOB1199 | 04/12 | 16 018 | vidéo longue |
| MMH3 Realism Slider V2 | LoRA | voidhunter77 | 11/11 | 5 754 | curseur de réalisme, pour HyperFlow H3 Flash et H3 |
| PI-H3 DWD 2 et 4 pas sans VAE | workflows | aziib | 03/12 | 177 | image vers vidéo en 2 ou 4 pas |
| AV Latent Chaining | workflows | Aki7777777 | 03/12 | 262 | enchaînement audio et vidéo en latent |
| Subgraphed FastDerope | workflows | Canin17 | 04/12 | 96 | FastDerope en sous-graphes |
| Stereo-Stem AudioLock | LoRA | KadoBOT | 05/12 | 117 | Ref2VA, voix et rythme tenus par la référence audio |

Les fiches brutes ne sont pas versionnées ici. Aucune vitesse n'est reprise de Civitai : les fiches n'en donnent pas de mesurable.
