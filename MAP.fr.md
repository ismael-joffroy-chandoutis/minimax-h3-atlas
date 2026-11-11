# Carte

Les familles et les liens que leurs propres pages écrivent, lus le 2026-11-11. Un schéma par branche.

- Les flèches vont du parent à l'enfant. L'étiquette reprend ce que la page de l'enfant écrit du parent : `base` (construit dessus), `distillé`, `initialisé`, `fusionné`, `reconditionné`.
- Une flèche pointillée étiquetée `exécution` : la page demande le parent à l'exécution et n'écrit aucun autre lien.
- Une flèche étiquetée « champ base_model » ne repose que sur les métadonnées de la page.
- Une boîte en tirets n'a aucun lien écrit sur les pages lues.
- La date sous un nom est la date de création de la page la plus ancienne de la famille.

La phrase derrière chaque flèche est dans [SOURCES.md](SOURCES.md#relations) (en anglais).


## Vue d'ensemble

```mermaid
flowchart LR
  root["MiniMax H3"]
  b_hosted["Services hébergés<br>4 familles · 13 pages"]
  root --- b_hosted
  b_general["Réentraînements généraux, fusions et hybrides<br>4 familles · 15 pages"]
  root --- b_general
  b_speed["Peu de pas et accélération<br>19 familles · 42 pages"]
  root --- b_speed
  b_quant["Quantification et portages<br>4 familles · 8 pages"]
  root --- b_quant
  b_control["Contrôle, flux continu et modèles de monde<br>10 familles · 25 pages"]
  root --- b_control
  b_edit["Édition : personnes, régénération, propagation<br>7 familles · 13 pages"]
  root --- b_edit
  b_style["LoRA de style, de caméra et de mouvement<br>8 familles · 14 pages"]
  root --- b_style
  b_image["Branche image fixe<br>6 familles · 8 pages"]
  root --- b_image
  b_parts["Composants : décodeurs, agrandisseurs, encodeurs<br>3 familles · 10 pages"]
  root --- b_parts
  classDef root stroke:#FF4400,stroke-width:2px
  class root root
```

## Modèle de base et reconditionnements de référence

```mermaid
flowchart LR
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_comfy_org["Reconditionnement Comfy-Org<br>2026-07-30"]
  n_lightx2v_turbo["LightX2V Turbo / Turbo-SLA<br>2026-08-07"]
  n_fun_controlnet["Fun ControlNet-Union<br>2026-08-24"]
  n_wan2gp_weights["Poids DeepBeepMeep (Wan2GP)<br>2026-08-02"]
  n_minimax_h3 -->|reconditionné| n_comfy_org
  n_lightx2v_turbo -->|reconditionné| n_comfy_org
  n_fun_controlnet -->|reconditionné| n_comfy_org
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  class n_minimax_h3 root
  class n_wan2gp_weights open
```

## Services hébergés

```mermaid
flowchart LR
  n_fal_h3_max["Famille fal H3 Max"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_heygen_video_1["HeyGen Video 1"]
  n_p_video_2_pro["Famille P-Video-2-Pro"]
  n_hedra_physics["Modèles de physique H3 de Hedra"]
  n_minimax_h3 -->|base| n_fal_h3_max
  n_minimax_h3 -->|base| n_heygen_video_1
  n_minimax_h3 -->|base| n_p_video_2_pro
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  class n_minimax_h3 root
  class n_hedra_physics open
```

## Réentraînements généraux, fusions et hybrides

```mermaid
flowchart LR
  n_lynnreal_omni["LynnReal-Omni<br>2026-09-13"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_singularity["Singularity<br>2026-09-05"]
  n_pika_h3_flex["Pika H3 Flex<br>2026-10-29"]
  n_lightx2v_turbo["LightX2V Turbo / Turbo-SLA<br>2026-08-07"]
  n_pdmd["PDMD<br>2026-09-23"]
  n_fused_hybrids["Checkpoints élagués, fusionnés et hybrides<br>2026-08-09"]
  n_comfy_org["Reconditionnement Comfy-Org<br>2026-07-30"]
  n_minimax_h3 -->|base| n_lynnreal_omni
  n_minimax_h3 -->|base| n_singularity
  n_minimax_h3 -->|base| n_pika_h3_flex
  n_lightx2v_turbo -->|fusionné| n_pika_h3_flex
  n_singularity -->|champ base_model| n_pika_h3_flex
  n_pdmd -->|fusionné| n_pika_h3_flex
  n_minimax_h3 -->|reconditionné| n_fused_hybrids
  n_comfy_org -->|initialisé| n_fused_hybrids
  n_lightx2v_turbo -->|fusionné| n_fused_hybrids
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  class n_minimax_h3 root
```

## Peu de pas et accélération

```mermaid
flowchart LR
  n_larryvrh_turbo["LarryVRH Turbo<br>2026-08-05"]
  n_comfy_org["Reconditionnement Comfy-Org<br>2026-07-30"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_turbo_conversions["LoRA turbo convertis et redimensionnés<br>2026-08-06"]
  n_hyperflow["HyperFlow / H3 Flash<br>2026-09-17"]
  n_lightx2v_turbo["LightX2V Turbo / Turbo-SLA<br>2026-08-07"]
  n_fasth3["Famille FastH3<br>2026-08-27"]
  n_fastvideo_pika_qad["QAD FastVideo de Pika H3 Flex<br>2026-11-01"]
  n_pika_h3_flex["Pika H3 Flex<br>2026-10-29"]
  n_vdn_h3["VDN-H3<br>2026-09-02"]
  n_veda["Prédicteurs Veda<br>2026-09-25"]
  n_dmad["DMAD<br>2026-10-02"]
  n_pdmd["PDMD<br>2026-09-23"]
  n_acc_loras_pdd["H3 Acc-LoRAs / PDD<br>2026-08-26"]
  n_longlive_plug["LongLive-Plug H3<br>2026-09-29"]
  n_flashgen["FlashGen 4-step<br>2026-08-24"]
  n_perflow["Perflow H3 AR / 3-Step<br>2026-11-03"]
  n_ptd_epfl["PTD (EPFL VITA Lab)<br>2026-10-10"]
  n_ptd_taobao["PTD et PTD + RefAsymOPD (Taobao Content AI)<br>2026-10-20"]
  n_smd["SMD<br>2026-10-07"]
  n_turboh3["TurboH3 FL2VA-I2VA<br>2026-10-29"]
  n_taomate["TaoMate-H3 / TaoMate-HD<br>2026-09-07"]
  n_comfy_org -.->|exécution| n_larryvrh_turbo
  n_minimax_h3 -.->|exécution| n_larryvrh_turbo
  n_comfy_org -->|champ base_model| n_turbo_conversions
  n_hyperflow -->|reconditionné| n_turbo_conversions
  n_lightx2v_turbo -->|reconditionné| n_turbo_conversions
  n_larryvrh_turbo -->|reconditionné| n_turbo_conversions
  n_minimax_h3 -.->|exécution| n_turbo_conversions
  n_minimax_h3 -->|distillé| n_lightx2v_turbo
  n_minimax_h3 -->|base| n_fasth3
  n_pika_h3_flex -->|base| n_fastvideo_pika_qad
  n_minimax_h3 -->|initialisé| n_vdn_h3
  n_minimax_h3 -->|distillé| n_veda
  n_larryvrh_turbo -.->|exécution| n_veda
  n_minimax_h3 -->|base| n_dmad
  n_minimax_h3 -->|distillé| n_pdmd
  n_minimax_h3 -->|distillé| n_acc_loras_pdd
  n_minimax_h3 -.->|exécution| n_longlive_plug
  n_minimax_h3 -->|distillé| n_flashgen
  n_minimax_h3 -->|fusionné| n_perflow
  n_minimax_h3 -->|base| n_ptd_epfl
  n_minimax_h3 -->|distillé| n_ptd_taobao
  n_acc_loras_pdd -->|initialisé| n_ptd_taobao
  n_minimax_h3 -.->|exécution| n_smd
  n_comfy_org -.->|exécution| n_smd
  n_minimax_h3 -->|distillé| n_turboh3
  n_minimax_h3 -->|distillé| n_hyperflow
  n_minimax_h3 -.->|exécution| n_taomate
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  class n_minimax_h3 root
```

## Quantification et portages

```mermaid
flowchart LR
  n_gguf["Quantifications GGUF<br>2026-08-03"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_comfy_org["Reconditionnement Comfy-Org<br>2026-07-30"]
  n_nvfp4_int8["NVFP4, INT4 et INT8 ConvRot<br>2026-08-03"]
  n_autoround["Intel AutoRound MXFP8<br>2026-10-14"]
  n_mlx["Portages MLX (Apple silicon)<br>2026-08-03"]
  n_larryvrh_turbo["LarryVRH Turbo<br>2026-08-05"]
  n_minimax_h3 -->|reconditionné| n_gguf
  n_comfy_org -.->|exécution| n_gguf
  n_minimax_h3 -->|reconditionné| n_nvfp4_int8
  n_minimax_h3 -->|reconditionné| n_autoround
  n_minimax_h3 -->|reconditionné| n_mlx
  n_larryvrh_turbo -.->|exécution| n_mlx
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  class n_minimax_h3 root
```

## Contrôle, flux continu et modèles de monde

```mermaid
flowchart LR
  n_fun_controlnet["Fun ControlNet-Union<br>2026-08-24"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_raven["RAVEN-H3<br>2026-08-18"]
  n_streamrender["StreamRender-H3<br>2026-10-11"]
  n_solar_renderer["SolarRenderer<br>2026-10-13"]
  n_dmad["DMAD<br>2026-10-02"]
  n_solarwm["SolarWM-H3<br>2026-08-28"]
  n_h3_world["H3-World<br>2026-08-31"]
  n_code_world_model["Code World Model<br>2026-08-21"]
  n_xgen_jing["XGEN-JING<br>2026-09-16"]
  n_flashgen["FlashGen 4-step<br>2026-08-24"]
  n_anygamerenderer["AnyGameRenderer<br>2026-10-22"]
  n_comfy_org["Reconditionnement Comfy-Org<br>2026-07-30"]
  n_mvwm["Checkpoints MVWM<br>2026-10-12"]
  n_minimax_h3 -.->|exécution| n_fun_controlnet
  n_minimax_h3 -->|base| n_raven
  n_minimax_h3 -->|base| n_streamrender
  n_minimax_h3 -->|base| n_solar_renderer
  n_dmad -->|initialisé| n_solar_renderer
  n_minimax_h3 -->|base| n_solarwm
  n_minimax_h3 -->|base| n_h3_world
  n_minimax_h3 -->|base| n_code_world_model
  n_minimax_h3 -->|base| n_xgen_jing
  n_flashgen -->|base| n_xgen_jing
  n_minimax_h3 -->|base| n_anygamerenderer
  n_comfy_org -.->|exécution| n_anygamerenderer
  n_minimax_h3 -->|base| n_mvwm
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  class n_minimax_h3 root
```

## Édition : personnes, régénération, propagation

```mermaid
flowchart LR
  n_viggle["Modèles Viggle<br>2026-08-31"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_comfy_org["Reconditionnement Comfy-Org<br>2026-07-30"]
  n_alissonerdx["LoRA Alissonerdx<br>2026-09-06"]
  n_latent_upscalers["Adaptateurs et agrandisseurs de latents<br>2026-08-17"]
  n_solar_renderer["SolarRenderer<br>2026-10-13"]
  n_akatz["Character Swap et Person Remover d'akatz-ai<br>2026-09-25"]
  n_open_h3_regenerate["Open-H3-Regenerate-2K<br>2026-10-26"]
  n_lightx2v_turbo["LightX2V Turbo / Turbo-SLA<br>2026-08-07"]
  n_streamrender["StreamRender-H3<br>2026-10-11"]
  n_hyperflow["HyperFlow / H3 Flash<br>2026-09-17"]
  n_h3_ripple["H3 Ripple<br>2026-10-30"]
  n_pika_h3_flex["Pika H3 Flex<br>2026-10-29"]
  n_background_replace["Background Replace<br>2026-10-21"]
  n_look_loras["LoRA d'aspect et d'époque<br>2026-08-31"]
  n_fal_realism["fal Realism / Realism-People<br>2026-08-10"]
  n_anti_burn["LoRA H3 Anti-Burn<br>2026-10-14"]
  n_larryvrh_turbo["LarryVRH Turbo<br>2026-08-05"]
  n_minimax_h3 -->|base| n_viggle
  n_comfy_org -.->|exécution| n_viggle
  n_minimax_h3 -->|base| n_alissonerdx
  n_latent_upscalers -->|initialisé| n_alissonerdx
  n_solar_renderer -->|base| n_alissonerdx
  n_comfy_org -->|base| n_akatz
  n_minimax_h3 -->|base| n_open_h3_regenerate
  n_lightx2v_turbo -->|fusionné| n_open_h3_regenerate
  n_streamrender -.->|exécution| n_open_h3_regenerate
  n_hyperflow -->|fusionné| n_open_h3_regenerate
  n_minimax_h3 -->|base| n_h3_ripple
  n_pika_h3_flex -.->|exécution| n_h3_ripple
  n_minimax_h3 -->|champ base_model| n_background_replace
  n_look_loras -->|fusionné| n_background_replace
  n_akatz -->|fusionné| n_background_replace
  n_fal_realism -->|fusionné| n_background_replace
  n_alissonerdx -->|fusionné| n_background_replace
  n_minimax_h3 -.->|exécution| n_anti_burn
  n_larryvrh_turbo -->|base| n_anti_burn
  n_hyperflow -->|base| n_anti_burn
  n_lightx2v_turbo -->|base| n_anti_burn
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  class n_minimax_h3 root
```

## LoRA de style, de caméra et de mouvement

```mermaid
flowchart LR
  n_fal_realism["fal Realism / Realism-People<br>2026-08-10"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_lineart_anime["LineartAnime<br>2026-08-14"]
  n_looping_sketch["Looping Sketch Anime<br>2026-08-11"]
  n_comfy_org["Reconditionnement Comfy-Org<br>2026-07-30"]
  n_jojocodex["LoRA d'espace et de caméra (Jojocodex)<br>2026-08-16"]
  n_h3_vbvr["H3-VBVR<br>2026-10-23"]
  n_orbit_crossview["LoRA de caméra en orbite et en vues croisées<br>2026-09-20"]
  n_look_loras["LoRA d'aspect et d'époque<br>2026-08-31"]
  n_action_loras["LoRA d'action et curseurs<br>2026-10-07"]
  n_pika_h3_flex["Pika H3 Flex<br>2026-10-29"]
  n_minimax_h3 -->|base| n_fal_realism
  n_minimax_h3 -->|base| n_lineart_anime
  n_minimax_h3 -->|champ base_model| n_looping_sketch
  n_comfy_org -->|champ base_model| n_looping_sketch
  n_comfy_org -->|champ base_model| n_jojocodex
  n_minimax_h3 -.->|exécution| n_jojocodex
  n_minimax_h3 -->|base| n_h3_vbvr
  n_minimax_h3 -->|base| n_orbit_crossview
  n_minimax_h3 -->|base| n_look_loras
  n_minimax_h3 -.->|exécution| n_action_loras
  n_pika_h3_flex -.->|exécution| n_action_loras
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  class n_minimax_h3 root
```

## Branche image fixe

```mermaid
flowchart LR
  n_minimax_h3_image["MiniMax H3-Image<br>2026-11-03"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_fizgig["Adaptateur d'entraînement Fizgig<br>2026-11-10"]
  n_p_h3_image["P-H3-Image<br>2026-10-27"]
  n_h3_turnaround["H3 Turnaround<br>2026-08-08"]
  n_chroma_h3["chroma-h3<br>2026-10-31"]
  n_circlestone["Adaptateur d'entraînement CircleStone<br>2026-09-10"]
  n_minimax_h3 -.->|exécution| n_minimax_h3_image
  n_minimax_h3_image -.->|exécution| n_fizgig
  n_minimax_h3 -->|base| n_p_h3_image
  n_minimax_h3 -->|base| n_h3_turnaround
  n_minimax_h3 -->|base| n_chroma_h3
  n_minimax_h3 -->|base| n_circlestone
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  class n_minimax_h3 root
```

## Composants : décodeurs, agrandisseurs, encodeurs

```mermaid
flowchart LR
  n_decoders["Décodeurs H3 distillés<br>2026-09-25"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_fasth3["Famille FastH3<br>2026-08-27"]
  n_latent_upscalers["Adaptateurs et agrandisseurs de latents<br>2026-08-17"]
  n_encoder_tools["Outils côté texte<br>2026-09-05"]
  n_minimax_h3 -->|base| n_decoders
  n_fasth3 -.->|exécution| n_decoders
  n_minimax_h3 -.->|exécution| n_latent_upscalers
  n_minimax_h3 -.->|exécution| n_encoder_tools
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  class n_minimax_h3 root
```
