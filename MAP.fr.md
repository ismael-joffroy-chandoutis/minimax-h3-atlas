# Carte

Les familles et les liens que leurs propres pages écrivent, lus le 11 novembre 2026 et complétés le 6 décembre 2026. Un schéma par branche.

- Les flèches vont du parent à l'enfant. L'étiquette reprend ce que la page de l'enfant écrit du parent : `base` (construit dessus), `distillé`, `initialisé`, `fusionné`, `reconditionné`.
- Une flèche pointillée étiquetée `exécution` : la page demande le parent à l'exécution et n'écrit aucun autre lien.
- Une flèche étiquetée « champ base_model » ne repose que sur les métadonnées de la page.
- Une boîte en tirets n'a aucun lien écrit sur les pages lues.
- La date sous un nom est la date de création de la page la plus ancienne de la famille.
- Une boîte à trait bleu épais : famille apparue entre le 11 novembre 2026 et le 6 décembre 2026.

La phrase derrière chaque flèche est dans [SOURCES.md](SOURCES.md#relations) (en anglais).


## Vue d'ensemble

```mermaid
flowchart LR
  root["MiniMax H3"]
  b_hosted["Services hébergés<br>4 familles · 13 pages"]
  root --- b_hosted
  b_general["Réentraînements généraux, fusions et hybrides<br>17 familles · 37 pages"]
  root --- b_general
  b_speed["Peu de pas et accélération<br>31 familles · 79 pages"]
  root --- b_speed
  b_quant["Quantification et portages<br>8 familles · 22 pages"]
  root --- b_quant
  b_control["Contrôle, flux continu et modèles de monde<br>14 familles · 30 pages"]
  root --- b_control
  b_edit["Édition : personnes, régénération, propagation<br>15 familles · 24 pages"]
  root --- b_edit
  b_style["LoRA de style, de caméra et de mouvement<br>24 familles · 40 pages"]
  root --- b_style
  b_image["Branche image fixe<br>25 familles · 40 pages"]
  root --- b_image
  b_parts["Composants : décodeurs, agrandisseurs, encodeurs<br>13 familles · 42 pages"]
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
  classDef new stroke:#1f6feb,stroke-width:3px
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
  classDef new stroke:#1f6feb,stroke-width:3px
  class n_minimax_h3 root
  class n_hedra_physics open
```

## Réentraînements généraux, fusions et hybrides

```mermaid
flowchart LR
  n_lynnreal_omni["LynnReal-Omni<br>2026-09-13"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_singularity["Singularity<br>2026-09-05"]
  n_tenstrip_10eros["10Eros-Max de TenStrip<br>2026-08-04"]
  n_pika_h3_flex["Pika H3 Flex<br>2026-10-29"]
  n_lightx2v_turbo["LightX2V Turbo / Turbo-SLA<br>2026-08-07"]
  n_pdmd["PDMD<br>2026-09-23"]
  n_fused_hybrids["Checkpoints élagués, fusionnés et hybrides<br>2026-08-09"]
  n_comfy_org["Reconditionnement Comfy-Org<br>2026-07-30"]
  n_sulphur_3["Sulphur-3<br>2026-10-31"]
  n_javawock_comfy_workflows["Workflows ComfyUI de javawock7618<br>2026-08-06"]
  n_alissonerdx["LoRA Alissonerdx<br>2026-09-06"]
  n_ibyteohdear_sulphur_hybrid["Hybride Sulphur d’ibyteohdear<br>2026-11-26"]
  n_smhfacct_hybrids["Hybrides FL2VA/Ref2VA de smhfacct<br>2026-08-11"]
  n_agnes_h3_moe["MoE parcimonieux H3 d’Agnes<br>2026-11-20"]
  n_oliviarossi_merges["Fusions d'OliviaRossi<br>2026-11-22"]
  n_dmad["DMAD<br>2026-10-02"]
  n_prissetik_sulphur_singularity["Fusions Sulphur et Singularity de PRISSETIK<br>2026-11-24"]
  n_joeygambino_h3_z_image["H3 × Z-Image de joeygambino<br>2026-08-22"]
  n_denomix["DenoMix<br>2026-10-27"]
  n_aininja94_h3_unavailable["AiNinja94 H3 (carte indisponible)<br>2026-08-05"]
  n_plaguekind_workflows["Workflows H3 de PlagueKind<br>2026-08-03"]
  n_chdp207_undocumented["Poids H3 non documentés de Chdp207<br>2026-11-27"]
  n_minimax_h3 -->|base| n_lynnreal_omni
  n_minimax_h3 -->|base| n_singularity
  n_tenstrip_10eros -->|fusionné| n_singularity
  n_minimax_h3 -->|base| n_pika_h3_flex
  n_lightx2v_turbo -->|fusionné| n_pika_h3_flex
  n_singularity -->|champ base_model| n_pika_h3_flex
  n_pdmd -->|fusionné| n_pika_h3_flex
  n_minimax_h3 -->|base| n_fused_hybrids
  n_comfy_org -->|initialisé| n_fused_hybrids
  n_lightx2v_turbo -->|fusionné| n_fused_hybrids
  n_minimax_h3 -->|base| n_sulphur_3
  n_comfy_org -.->|exécution| n_javawock_comfy_workflows
  n_alissonerdx -.->|exécution| n_javawock_comfy_workflows
  n_fused_hybrids -->|base| n_ibyteohdear_sulphur_hybrid
  n_minimax_h3 -.->|exécution| n_ibyteohdear_sulphur_hybrid
  n_minimax_h3 -->|fusionné| n_smhfacct_hybrids
  n_minimax_h3 -->|base| n_agnes_h3_moe
  n_sulphur_3 -->|fusionné| n_oliviarossi_merges
  n_tenstrip_10eros -->|fusionné| n_oliviarossi_merges
  n_singularity -->|fusionné| n_oliviarossi_merges
  n_minimax_h3 -->|champ base_model| n_oliviarossi_merges
  n_dmad -->|fusionné| n_oliviarossi_merges
  n_sulphur_3 -->|fusionné| n_prissetik_sulphur_singularity
  n_singularity -->|fusionné| n_prissetik_sulphur_singularity
  n_comfy_org -->|base| n_prissetik_sulphur_singularity
  n_minimax_h3 -->|champ base_model| n_joeygambino_h3_z_image
  n_singularity -->|fusionné| n_denomix
  n_minimax_h3 -->|base| n_denomix
  n_minimax_h3 -->|champ base_model| n_plaguekind_workflows
  n_comfy_org -->|champ base_model| n_plaguekind_workflows
  n_sulphur_3 -->|fusionné| n_tenstrip_10eros
  n_minimax_h3 -->|champ base_model| n_tenstrip_10eros
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  classDef new stroke:#1f6feb,stroke-width:3px
  class n_agnes_h3_moe,n_aininja94_h3_unavailable,n_chdp207_undocumented,n_denomix,n_ibyteohdear_sulphur_hybrid,n_javawock_comfy_workflows,n_joeygambino_h3_z_image,n_oliviarossi_merges,n_plaguekind_workflows,n_prissetik_sulphur_singularity,n_smhfacct_hybrids,n_sulphur_3,n_tenstrip_10eros new
  class n_minimax_h3 root
  class n_aininja94_h3_unavailable,n_chdp207_undocumented open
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
  n_pika_h3_flex["Pika H3 Flex<br>2026-10-29"]
  n_fasth3["Famille FastH3<br>2026-08-27"]
  n_fastvideo_pika_qad["QAD FastVideo de Pika H3 Flex<br>2026-11-01"]
  n_vdn_h3["VDN-H3<br>2026-09-02"]
  n_veda["Prédicteurs Veda<br>2026-09-25"]
  n_dmad["DMAD<br>2026-10-02"]
  n_pdmd["PDMD<br>2026-09-23"]
  n_minimax_h3_image["MiniMax H3-Image<br>2026-11-03"]
  n_acc_loras_pdd["H3 Acc-LoRAs / PDD<br>2026-08-26"]
  n_longlive_plug["LongLive-Plug H3<br>2026-09-29"]
  n_flashgen["FlashGen 4-step<br>2026-08-24"]
  n_perflow["Perflow H3 AR / 3-Step<br>2026-11-03"]
  n_ptd_epfl["PTD (EPFL VITA Lab)<br>2026-10-10"]
  n_ptd_taobao["PTD et PTD + RefAsymOPD (Taobao Content AI)<br>2026-10-20"]
  n_smd["SMD<br>2026-10-07"]
  n_turboh3["TurboH3 FL2VA-I2VA<br>2026-08-07"]
  n_taomate["TaoMate-H3 / TaoMate-HD<br>2026-09-07"]
  n_raretutor_dual_turbo["Dual Turbo Raretutor<br>2026-11-18"]
  n_rediverse["ReDiverse<br>2026-11-16"]
  n_pi_h3["pi-H3<br>2026-11-12"]
  n_fused_hybrids["Checkpoints élagués, fusionnés et hybrides<br>2026-08-09"]
  n_mpeg_diffusion["MPEG-Diffusion pour H3<br>2026-11-12"]
  n_h3_tiny["H3-Tiny<br>2026-11-19"]
  n_anyflow2["AnyFlow 2.0<br>2026-12-04"]
  n_crown_hyperpdmd["CROWN HyperPDMD-HD<br>2026-11-14"]
  n_wuli_h3_turbo["Wuli H3 Turbo<br>2026-09-23"]
  n_winnougan_h3_moe["Experts H3 MoE<br>2026-11-30"]
  n_silveroxides_h3_tests["Expérimentations H3 Silveroxides<br>2026-08-07"]
  n_joyfox_turbo["H3 Turbo de Joyfox<br>2026-08-10"]
  n_codecopsd["CodecOPSD<br>2026-11-23"]
  n_comfy_org -->|base| n_larryvrh_turbo
  n_minimax_h3 -->|base| n_larryvrh_turbo
  n_comfy_org -->|champ base_model| n_turbo_conversions
  n_hyperflow -->|reconditionné| n_turbo_conversions
  n_lightx2v_turbo -->|reconditionné| n_turbo_conversions
  n_larryvrh_turbo -->|reconditionné| n_turbo_conversions
  n_minimax_h3 -.->|exécution| n_turbo_conversions
  n_minimax_h3 -->|distillé| n_lightx2v_turbo
  n_pika_h3_flex -->|fusionné| n_lightx2v_turbo
  n_larryvrh_turbo -->|fusionné| n_lightx2v_turbo
  n_minimax_h3 -->|base| n_fasth3
  n_pika_h3_flex -->|base| n_fastvideo_pika_qad
  n_minimax_h3 -->|initialisé| n_vdn_h3
  n_minimax_h3 -->|distillé| n_veda
  n_larryvrh_turbo -.->|exécution| n_veda
  n_minimax_h3 -->|base| n_dmad
  n_minimax_h3 -->|distillé| n_pdmd
  n_minimax_h3_image -->|base| n_pdmd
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
  n_minimax_h3 -->|base| n_taomate
  n_larryvrh_turbo -->|fusionné| n_raretutor_dual_turbo
  n_taomate -->|fusionné| n_raretutor_dual_turbo
  n_dmad -->|fusionné| n_raretutor_dual_turbo
  n_minimax_h3 -->|champ base_model| n_raretutor_dual_turbo
  n_lightx2v_turbo -->|champ base_model| n_rediverse
  n_pika_h3_flex -->|champ base_model| n_rediverse
  n_minimax_h3 -->|distillé| n_pi_h3
  n_fused_hybrids -.->|exécution| n_pi_h3
  n_minimax_h3 -->|base| n_mpeg_diffusion
  n_minimax_h3 -->|base| n_h3_tiny
  n_comfy_org -.->|exécution| n_h3_tiny
  n_minimax_h3 -.->|exécution| n_anyflow2
  n_minimax_h3 -->|base| n_crown_hyperpdmd
  n_comfy_org -->|champ base_model| n_crown_hyperpdmd
  n_minimax_h3 -.->|exécution| n_wuli_h3_turbo
  n_minimax_h3 -->|champ base_model| n_silveroxides_h3_tests
  n_comfy_org -.->|exécution| n_joyfox_turbo
  n_minimax_h3 -->|base| n_codecopsd
  n_minimax_h3_image -->|base| n_codecopsd
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  classDef new stroke:#1f6feb,stroke-width:3px
  class n_anyflow2,n_codecopsd,n_crown_hyperpdmd,n_h3_tiny,n_joyfox_turbo,n_mpeg_diffusion,n_pi_h3,n_raretutor_dual_turbo,n_rediverse,n_silveroxides_h3_tests,n_winnougan_h3_moe,n_wuli_h3_turbo new
  class n_minimax_h3 root
  class n_winnougan_h3_moe open
```

## Quantification et portages

```mermaid
flowchart LR
  n_gguf["Quantifications GGUF<br>2026-08-03"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_comfy_org["Reconditionnement Comfy-Org<br>2026-07-30"]
  n_nvfp4_int8["NVFP4, INT4 et INT8 ConvRot<br>2026-08-03"]
  n_singularity["Singularity<br>2026-09-05"]
  n_autoround["Intel AutoRound MXFP8<br>2026-10-14"]
  n_mlx["Portages MLX (Apple silicon)<br>2026-08-03"]
  n_larryvrh_turbo["LarryVRH Turbo<br>2026-08-05"]
  n_axera_ax8860["Portage AXERA AX8860<br>2026-11-30"]
  n_h3_ncnn["H3 ncnn Vulkan<br>2026-11-19"]
  n_pi_h3["pi-H3<br>2026-11-12"]
  n_ai_pod_duo["MiniMax H3 Duo pour AI Pod<br>2026-11-12"]
  n_minimini_h3["MiniMini-H3<br>2026-12-04"]
  n_minimax_h3 -->|reconditionné| n_gguf
  n_comfy_org -.->|exécution| n_gguf
  n_minimax_h3 -->|reconditionné| n_nvfp4_int8
  n_singularity -->|reconditionné| n_nvfp4_int8
  n_comfy_org -->|reconditionné| n_nvfp4_int8
  n_minimax_h3 -->|reconditionné| n_autoround
  n_minimax_h3 -->|reconditionné| n_mlx
  n_larryvrh_turbo -.->|exécution| n_mlx
  n_minimax_h3 -->|reconditionné| n_axera_ax8860
  n_minimax_h3 -->|reconditionné| n_h3_ncnn
  n_pi_h3 -->|reconditionné| n_h3_ncnn
  n_minimax_h3 -->|champ base_model| n_minimini_h3
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  classDef new stroke:#1f6feb,stroke-width:3px
  class n_ai_pod_duo,n_axera_ax8860,n_h3_ncnn,n_minimini_h3,n_pi_h3 new
  class n_minimax_h3 root
  class n_ai_pod_duo open
```

## Contrôle, flux continu et modèles de monde

```mermaid
flowchart LR
  n_fun_controlnet["Fun ControlNet-Union<br>2026-08-24"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_minimax_h3_image["MiniMax H3-Image<br>2026-11-03"]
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
  n_joeygambino_multishot["H3 Seamless Chain<br>2026-08-04"]
  n_smite79_longvideos["H3 Long Videos<br>2026-08-14"]
  n_lynnreal_hand["LynnReal Hand<br>2026-11-15"]
  n_viewnext["ViewNeXt<br>2026-12-03"]
  n_minimax_h3 -.->|exécution| n_fun_controlnet
  n_minimax_h3_image -->|champ base_model| n_fun_controlnet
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
  n_comfy_org -.->|exécution| n_joeygambino_multishot
  n_minimax_h3 -->|base| n_lynnreal_hand
  n_minimax_h3 -.->|exécution| n_viewnext
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  classDef new stroke:#1f6feb,stroke-width:3px
  class n_joeygambino_multishot,n_lynnreal_hand,n_smite79_longvideos,n_viewnext new
  class n_minimax_h3 root
  class n_smite79_longvideos open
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
  n_minimax_h3_image["MiniMax H3-Image<br>2026-11-03"]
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
  n_mtvedit["MTVEdit-H3<br>2026-11-20"]
  n_people_vehicle_removal["Suppression de personnes et véhicules<br>2026-11-15"]
  n_untmods_faceswap["FaceSwap UntMods<br>2026-09-15"]
  n_aptech_h3_character_swap["Aptech H3 remplacement de personnage<br>2026-11-30"]
  n_h3_retime["H3 Re-Time<br>2026-11-26"]
  n_reframe_video["ReFrameVideo<br>2026-11-18"]
  n_matlow_variable_clock["Horloge variable MATLOW<br>2026-11-26"]
  n_fused_hybrids["Checkpoints élagués, fusionnés et hybrides<br>2026-08-09"]
  n_h3remover["H3Remover<br>2026-11-18"]
  n_minimax_h3 -->|base| n_viggle
  n_comfy_org -.->|exécution| n_viggle
  n_minimax_h3 -->|base| n_alissonerdx
  n_latent_upscalers -->|initialisé| n_alissonerdx
  n_solar_renderer -->|base| n_alissonerdx
  n_minimax_h3_image -->|champ base_model| n_alissonerdx
  n_comfy_org -->|base| n_akatz
  n_minimax_h3_image -->|base| n_akatz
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
  n_minimax_h3 -->|base| n_mtvedit
  n_minimax_h3 -->|base| n_people_vehicle_removal
  n_minimax_h3 -->|base| n_untmods_faceswap
  n_minimax_h3 -->|base| n_aptech_h3_character_swap
  n_minimax_h3 -->|base| n_h3_retime
  n_minimax_h3 -->|base| n_reframe_video
  n_pika_h3_flex -.->|exécution| n_reframe_video
  n_fused_hybrids -->|base| n_matlow_variable_clock
  n_minimax_h3 -->|champ base_model| n_matlow_variable_clock
  n_minimax_h3 -->|champ base_model| n_h3remover
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  classDef new stroke:#1f6feb,stroke-width:3px
  class n_aptech_h3_character_swap,n_h3_retime,n_h3remover,n_matlow_variable_clock,n_mtvedit,n_people_vehicle_removal,n_reframe_video,n_untmods_faceswap new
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
  n_action_loras["LoRA d'action et curseurs<br>2026-09-01"]
  n_pika_h3_flex["Pika H3 Flex<br>2026-10-29"]
  n_ashmotv_style_transfer["Transfert de style Ashmotv<br>2026-11-25"]
  n_studio_1939["STUDIO 1939<br>2026-08-25"]
  n_ellapriest_actions_archive["Archive Civitai EllaPriest45<br>2026-08-06"]
  n_alvdansen_keyframe_animation["Animation par images clés Alvdansen<br>2026-08-14"]
  n_sexgod1979["Réentraînements et LoRA de SexGod1979<br>2026-08-05"]
  n_lightx2v_turbo["LightX2V Turbo / Turbo-SLA<br>2026-08-07"]
  n_malcolmrey_subject_loras["LoRA par sujet de malcolmrey<br>2026-09-05"]
  n_solricks_3d_animation["Style animation 3D de SOLRICKS<br>2026-09-27"]
  n_t8star_sulphur_mlp["LoRA MLP Sulphur de T8star<br>2026-12-03"]
  n_sulphur_3["Sulphur-3<br>2026-10-31"]
  n_playtime_ai["LoRA de Playtime-AI<br>2026-08-24"]
  n_kentskooking_animatediff["Mouvement H3 AnimateDiff<br>2026-11-22"]
  n_vpakarinen_human_motion["Mouvement humain amélioré<br>2026-09-02"]
  n_hearmeman_loras["LoRA d’anatomie et de mouvement Hearmeman<br>2026-08-18"]
  n_cinematic_multishot["Couverture cinématographique en plusieurs plans<br>2026-08-24"]
  n_rzgar_motion_enhancer["Renforcement du mouvement Rzgar<br>2026-09-04"]
  n_matlow_orb360["MATLOWAI ORB360 et CardSpin<br>2026-09-28"]
  n_waryusya_style["Style Waryusya<br>2026-11-19"]
  n_minimax_h3_image["MiniMax H3-Image<br>2026-11-03"]
  n_minimax_h3 -->|base| n_fal_realism
  n_minimax_h3 -->|base| n_lineart_anime
  n_minimax_h3 -->|champ base_model| n_looping_sketch
  n_comfy_org -->|champ base_model| n_looping_sketch
  n_comfy_org -->|base| n_jojocodex
  n_minimax_h3 -.->|exécution| n_jojocodex
  n_minimax_h3 -->|base| n_h3_vbvr
  n_minimax_h3 -->|base| n_orbit_crossview
  n_minimax_h3 -->|base| n_look_loras
  n_minimax_h3 -->|base| n_action_loras
  n_pika_h3_flex -.->|exécution| n_action_loras
  n_comfy_org -->|base| n_action_loras
  n_minimax_h3 -->|base| n_ashmotv_style_transfer
  n_minimax_h3 -->|base| n_studio_1939
  n_minimax_h3 -->|champ base_model| n_alvdansen_keyframe_animation
  n_lightx2v_turbo -.->|exécution| n_sexgod1979
  n_minimax_h3 -->|base| n_sexgod1979
  n_minimax_h3 -->|champ base_model| n_solricks_3d_animation
  n_sulphur_3 -.->|exécution| n_t8star_sulphur_mlp
  n_minimax_h3 -->|base| n_kentskooking_animatediff
  n_minimax_h3 -->|champ base_model| n_vpakarinen_human_motion
  n_minimax_h3 -->|base| n_hearmeman_loras
  n_comfy_org -.->|exécution| n_cinematic_multishot
  n_lightx2v_turbo -->|base| n_rzgar_motion_enhancer
  n_minimax_h3 -->|champ base_model| n_rzgar_motion_enhancer
  n_minimax_h3 -->|base| n_matlow_orb360
  n_minimax_h3 -->|base| n_waryusya_style
  n_minimax_h3_image -->|champ base_model| n_waryusya_style
  n_comfy_org -->|champ base_model| n_waryusya_style
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  classDef new stroke:#1f6feb,stroke-width:3px
  class n_alvdansen_keyframe_animation,n_ashmotv_style_transfer,n_cinematic_multishot,n_ellapriest_actions_archive,n_hearmeman_loras,n_kentskooking_animatediff,n_malcolmrey_subject_loras,n_matlow_orb360,n_playtime_ai,n_rzgar_motion_enhancer,n_sexgod1979,n_solricks_3d_animation,n_studio_1939,n_sulphur_3,n_t8star_sulphur_mlp,n_vpakarinen_human_motion,n_waryusya_style new
  class n_minimax_h3 root
  class n_ellapriest_actions_archive,n_malcolmrey_subject_loras,n_playtime_ai open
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
  n_character_sheet_generator["Générateur de planches de personnage<br>2026-08-09"]
  n_comfy_org["Reconditionnement Comfy-Org<br>2026-07-30"]
  n_h3_image_noise_fix["Correction du bruit H3 Image<br>2026-12-01"]
  n_h3_image_pruned_reference["H3-Image élagué (chemin avec référence)<br>2026-11-25"]
  n_simpletuner_h3_image["LoRA H3-Image de SimpleTuner<br>2026-11-13"]
  n_pose_transfer_h3_image["Transfert de pose H3-Image<br>2026-11-25"]
  n_h3_image_entropack["H3-Image EntroPack<br>2026-11-16"]
  n_devin_lai_h3_image_ara1["H3-Image ARA1 de Devin Lai<br>2026-11-13"]
  n_viggle_qwen_image_turbo["Viggle Qwen-Image Turbo<br>2026-09-22"]
  n_akhaliq_h3_image_character_swap["H3-Image remplacement de personnage<br>2026-11-14"]
  n_akatz["Character Swap et Person Remover d'akatz-ai<br>2026-09-25"]
  n_h3_image_reference_fidelity["H3 Image fidélité aux références<br>2026-12-05"]
  n_linoyts_image_pdmd["H3-Image pDMD de Linoyts<br>2026-11-13"]
  n_klassas_undocumented["Poids image H3 non documentés de Klassas<br>2026-11-25"]
  n_nebsh_seedreamstyle["Seedreamstyle de Nebsh<br>2026-11-19"]
  n_t8star_image_experiments["Expériences Image de T8star<br>2026-11-16"]
  n_ausboss_image_outpaint["Extension d’image AusBoss<br>2026-11-25"]
  n_h3_image_pe_heretic["H3 Image PE Heretic<br>2026-11-15"]
  n_siraxe_image_experiments["Expériences Image de Siraxe<br>2026-11-12"]
  n_vyrekai_image_workflows["Workflows image Vyrekai<br>2026-11-14"]
  n_ero404_image["Style image ERO404<br>2026-11-24"]
  n_minimax_h3 -->|base| n_minimax_h3_image
  n_minimax_h3_image -->|base| n_fizgig
  n_minimax_h3 -->|base| n_p_h3_image
  n_minimax_h3 -->|base| n_h3_turnaround
  n_minimax_h3 -->|base| n_chroma_h3
  n_minimax_h3 -->|base| n_circlestone
  n_minimax_h3_image -->|base| n_circlestone
  n_comfy_org -->|base| n_character_sheet_generator
  n_minimax_h3_image -->|base| n_h3_image_noise_fix
  n_minimax_h3_image -->|base| n_h3_image_pruned_reference
  n_minimax_h3_image -->|base| n_simpletuner_h3_image
  n_minimax_h3_image -->|champ base_model| n_pose_transfer_h3_image
  n_minimax_h3_image -->|reconditionné| n_devin_lai_h3_image_ara1
  n_minimax_h3 -->|champ base_model| n_devin_lai_h3_image_ara1
  n_akatz -->|fusionné| n_akhaliq_h3_image_character_swap
  n_minimax_h3_image -->|base| n_akhaliq_h3_image_character_swap
  n_minimax_h3_image -->|base| n_h3_image_reference_fidelity
  n_minimax_h3_image -->|distillé| n_linoyts_image_pdmd
  n_minimax_h3_image -->|base| n_nebsh_seedreamstyle
  n_minimax_h3_image -->|base| n_t8star_image_experiments
  n_minimax_h3_image -->|base| n_ausboss_image_outpaint
  n_minimax_h3_image -->|base| n_h3_image_pe_heretic
  n_minimax_h3_image -->|champ base_model| n_siraxe_image_experiments
  n_minimax_h3_image -.->|exécution| n_vyrekai_image_workflows
  n_minimax_h3_image -->|champ base_model| n_ero404_image
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  classDef new stroke:#1f6feb,stroke-width:3px
  class n_akhaliq_h3_image_character_swap,n_ausboss_image_outpaint,n_character_sheet_generator,n_devin_lai_h3_image_ara1,n_ero404_image,n_h3_image_entropack,n_h3_image_noise_fix,n_h3_image_pe_heretic,n_h3_image_pruned_reference,n_h3_image_reference_fidelity,n_klassas_undocumented,n_linoyts_image_pdmd,n_nebsh_seedreamstyle,n_pose_transfer_h3_image,n_simpletuner_h3_image,n_siraxe_image_experiments,n_t8star_image_experiments,n_viggle_qwen_image_turbo,n_vyrekai_image_workflows new
  class n_minimax_h3 root
  class n_h3_image_entropack,n_viggle_qwen_image_turbo,n_klassas_undocumented open
```

## Composants : décodeurs, agrandisseurs, encodeurs

```mermaid
flowchart LR
  n_decoders["Décodeurs H3 distillés<br>2026-08-04"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_fasth3["Famille FastH3<br>2026-08-27"]
  n_minimax_h3_image["MiniMax H3-Image<br>2026-11-03"]
  n_latent_upscalers["Adaptateurs et agrandisseurs de latents<br>2026-08-17"]
  n_encoder_tools["Outils côté texte<br>2026-08-07"]
  n_kijai_experimental["Composants expérimentaux Kijai<br>2026-08-05"]
  n_pdmd["PDMD<br>2026-09-23"]
  n_lovart_h3_mt_vae["VAE multi-cycles de Lovart<br>2026-11-20"]
  n_iamkaikai_single_frame_vae["Décodeur image unique d’iamkaikai<br>2026-08-20"]
  n_h3_single_image_vae["VAE H3 pour image unique<br>2026-08-08"]
  n_bunny_conditioning_bridge["Adaptateur de conditionnement BUNNY<br>2026-09-13"]
  n_heretic_h3_encoder["Encodeur de texte H3 Heretic<br>2026-08-04"]
  n_alissonerdx_platos_key["Encodeurs Plato’s Key d’Alissonerdx<br>2026-11-26"]
  n_steppe_h3_flux2["Steppe H3 vers FLUX.2<br>2026-11-30"]
  n_sakura_encoder["Encodeur de texte Sakura<br>2026-10-13"]
  n_clipproj["ClipProj<br>2026-08-09"]
  n_comfy_org["Reconditionnement Comfy-Org<br>2026-07-30"]
  n_minimax_h3 -->|base| n_decoders
  n_fasth3 -.->|exécution| n_decoders
  n_minimax_h3_image -->|base| n_decoders
  n_minimax_h3 -.->|exécution| n_latent_upscalers
  n_minimax_h3 -.->|exécution| n_encoder_tools
  n_minimax_h3_image -->|reconditionné| n_encoder_tools
  n_pdmd -->|reconditionné| n_kijai_experimental
  n_minimax_h3 -->|base| n_lovart_h3_mt_vae
  n_h3_single_image_vae -->|initialisé| n_iamkaikai_single_frame_vae
  n_minimax_h3 -->|champ base_model| n_iamkaikai_single_frame_vae
  n_minimax_h3 -->|champ base_model| n_bunny_conditioning_bridge
  n_minimax_h3_image -->|champ base_model| n_steppe_h3_flux2
  n_minimax_h3 -->|champ base_model| n_sakura_encoder
  n_comfy_org -->|champ base_model| n_clipproj
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  classDef new stroke:#1f6feb,stroke-width:3px
  class n_alissonerdx_platos_key,n_bunny_conditioning_bridge,n_clipproj,n_h3_single_image_vae,n_heretic_h3_encoder,n_iamkaikai_single_frame_vae,n_kijai_experimental,n_lovart_h3_mt_vae,n_sakura_encoder,n_steppe_h3_flux2 new
  class n_minimax_h3 root
  class n_heretic_h3_encoder,n_alissonerdx_platos_key,n_h3_single_image_vae open
```
