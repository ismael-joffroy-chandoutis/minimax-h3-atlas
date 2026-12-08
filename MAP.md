# Map

Families and the links their own pages state, read on 11 November 2026 and completed on 6 December 2026. One diagram per branch.

- Arrows go from parent to child. The label says what the child's page writes about the parent: `base` (built on it), `distilled`, `initialised`, `merged in`, `repacked`.
- A dotted arrow labelled `runtime` means the page asks for the parent at run time and states no other link.
- An arrow labelled `base_model field` rests on the page's metadata only.
- A dashed box has no stated link on the pages we read.
- The date under a name is the creation date of the family's earliest page.
- A thick blue box is a family that appeared between 11 November 2026 and 6 December 2026.

The sentence behind each arrow is in [SOURCES.md](SOURCES.md#relations).


## Overview

```mermaid
flowchart LR
  root["MiniMax H3"]
  b_hosted["Hosted services<br>4 families · 13 pages"]
  root --- b_hosted
  b_general["General fine-tunes, merges and hybrids<br>17 families · 37 pages"]
  root --- b_general
  b_speed["Few-step and acceleration<br>31 families · 79 pages"]
  root --- b_speed
  b_quant["Quantization and ports<br>8 families · 22 pages"]
  root --- b_quant
  b_control["Control, streaming and world models<br>14 families · 30 pages"]
  root --- b_control
  b_edit["Editing: people, regeneration, propagation<br>15 families · 24 pages"]
  root --- b_edit
  b_style["Style, camera and motion LoRAs<br>24 families · 40 pages"]
  root --- b_style
  b_image["Still-image branch<br>25 families · 40 pages"]
  root --- b_image
  b_parts["Components: decoders, upscalers, encoders<br>13 families · 42 pages"]
  root --- b_parts
  classDef root stroke:#FF4400,stroke-width:2px
  class root root
```

## Base model and reference repacks

```mermaid
flowchart LR
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_comfy_org["Comfy-Org repack<br>2026-07-30"]
  n_lightx2v_turbo["LightX2V Turbo / Turbo-SLA<br>2026-08-07"]
  n_fun_controlnet["Fun ControlNet-Union<br>2026-08-24"]
  n_wan2gp_weights["DeepBeepMeep weights (Wan2GP)<br>2026-08-02"]
  n_minimax_h3 -->|repacked| n_comfy_org
  n_lightx2v_turbo -->|repacked| n_comfy_org
  n_fun_controlnet -->|repacked| n_comfy_org
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  classDef new stroke:#1f6feb,stroke-width:3px
  class n_minimax_h3 root
  class n_wan2gp_weights open
```

## Hosted services

```mermaid
flowchart LR
  n_fal_h3_max["fal H3 Max family"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_heygen_video_1["HeyGen Video 1"]
  n_p_video_2_pro["P-Video-2-Pro family"]
  n_hedra_physics["Hedra H3 physics models"]
  n_minimax_h3 -->|base| n_fal_h3_max
  n_minimax_h3 -->|base| n_heygen_video_1
  n_minimax_h3 -->|base| n_p_video_2_pro
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  classDef new stroke:#1f6feb,stroke-width:3px
  class n_minimax_h3 root
  class n_hedra_physics open
```

## General fine-tunes, merges and hybrids

```mermaid
flowchart LR
  n_lynnreal_omni["LynnReal-Omni<br>2026-09-13"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_singularity["Singularity<br>2026-09-05"]
  n_tenstrip_10eros["TenStrip 10Eros-Max<br>2026-08-04"]
  n_pika_h3_flex["Pika H3 Flex<br>2026-10-29"]
  n_lightx2v_turbo["LightX2V Turbo / Turbo-SLA<br>2026-08-07"]
  n_pdmd["PDMD<br>2026-09-23"]
  n_fused_hybrids["Pruned, fused and hybrid checkpoints<br>2026-08-09"]
  n_comfy_org["Comfy-Org repack<br>2026-07-30"]
  n_sulphur_3["Sulphur-3<br>2026-10-31"]
  n_javawock_comfy_workflows["javawock7618 ComfyUI workflows<br>2026-08-06"]
  n_alissonerdx["Alissonerdx LoRAs<br>2026-09-06"]
  n_ibyteohdear_sulphur_hybrid["ibyteohdear Sulphur hybrid<br>2026-11-26"]
  n_smhfacct_hybrids["smhfacct FL2VA/Ref2VA hybrids<br>2026-08-11"]
  n_agnes_h3_moe["Agnes H3 sparse MoE<br>2026-11-20"]
  n_oliviarossi_merges["OliviaRossi merges<br>2026-11-22"]
  n_dmad["DMAD<br>2026-10-02"]
  n_prissetik_sulphur_singularity["PRISSETIK Sulphur à Singularity merges<br>2026-11-24"]
  n_joeygambino_h3_z_image["joeygambino H3 × Z-Image<br>2026-08-22"]
  n_denomix["DenoMix<br>2026-10-27"]
  n_aininja94_h3_unavailable["AiNinja94 H3 (unavailable card)<br>2026-08-05"]
  n_plaguekind_workflows["PlagueKind H3 workflows<br>2026-08-03"]
  n_chdp207_undocumented["Chdp207 undocumented H3 weights<br>2026-11-27"]
  n_minimax_h3 -->|base| n_lynnreal_omni
  n_minimax_h3 -->|base| n_singularity
  n_tenstrip_10eros -->|merged in| n_singularity
  n_minimax_h3 -->|base| n_pika_h3_flex
  n_lightx2v_turbo -->|merged in| n_pika_h3_flex
  n_singularity -->|base_model field| n_pika_h3_flex
  n_pdmd -->|merged in| n_pika_h3_flex
  n_minimax_h3 -->|base| n_fused_hybrids
  n_comfy_org -->|initialised| n_fused_hybrids
  n_lightx2v_turbo -->|merged in| n_fused_hybrids
  n_minimax_h3 -->|base| n_sulphur_3
  n_comfy_org -.->|runtime| n_javawock_comfy_workflows
  n_alissonerdx -.->|runtime| n_javawock_comfy_workflows
  n_fused_hybrids -->|base| n_ibyteohdear_sulphur_hybrid
  n_minimax_h3 -.->|runtime| n_ibyteohdear_sulphur_hybrid
  n_minimax_h3 -->|merged in| n_smhfacct_hybrids
  n_minimax_h3 -->|base| n_agnes_h3_moe
  n_sulphur_3 -->|merged in| n_oliviarossi_merges
  n_tenstrip_10eros -->|merged in| n_oliviarossi_merges
  n_singularity -->|merged in| n_oliviarossi_merges
  n_minimax_h3 -->|base_model field| n_oliviarossi_merges
  n_dmad -->|merged in| n_oliviarossi_merges
  n_sulphur_3 -->|merged in| n_prissetik_sulphur_singularity
  n_singularity -->|merged in| n_prissetik_sulphur_singularity
  n_comfy_org -->|base| n_prissetik_sulphur_singularity
  n_minimax_h3 -->|base_model field| n_joeygambino_h3_z_image
  n_singularity -->|merged in| n_denomix
  n_minimax_h3 -->|base| n_denomix
  n_minimax_h3 -->|base_model field| n_plaguekind_workflows
  n_comfy_org -->|base_model field| n_plaguekind_workflows
  n_sulphur_3 -->|merged in| n_tenstrip_10eros
  n_minimax_h3 -->|base_model field| n_tenstrip_10eros
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  classDef new stroke:#1f6feb,stroke-width:3px
  class n_agnes_h3_moe,n_aininja94_h3_unavailable,n_chdp207_undocumented,n_denomix,n_ibyteohdear_sulphur_hybrid,n_javawock_comfy_workflows,n_joeygambino_h3_z_image,n_oliviarossi_merges,n_plaguekind_workflows,n_prissetik_sulphur_singularity,n_smhfacct_hybrids,n_sulphur_3,n_tenstrip_10eros new
  class n_minimax_h3 root
  class n_aininja94_h3_unavailable,n_chdp207_undocumented open
```

## Few-step and acceleration

```mermaid
flowchart LR
  n_larryvrh_turbo["LarryVRH Turbo<br>2026-08-05"]
  n_comfy_org["Comfy-Org repack<br>2026-07-30"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_turbo_conversions["Converted and resized turbo LoRAs<br>2026-08-06"]
  n_hyperflow["HyperFlow / H3 Flash<br>2026-09-17"]
  n_lightx2v_turbo["LightX2V Turbo / Turbo-SLA<br>2026-08-07"]
  n_pika_h3_flex["Pika H3 Flex<br>2026-10-29"]
  n_fasth3["FastH3 family<br>2026-08-27"]
  n_fastvideo_pika_qad["FastVideo QAD of Pika H3 Flex<br>2026-11-01"]
  n_vdn_h3["VDN-H3<br>2026-09-02"]
  n_veda["Veda predictors<br>2026-09-25"]
  n_dmad["DMAD<br>2026-10-02"]
  n_pdmd["PDMD<br>2026-09-23"]
  n_minimax_h3_image["MiniMax H3-Image<br>2026-11-03"]
  n_acc_loras_pdd["H3 Acc-LoRAs / PDD<br>2026-08-26"]
  n_longlive_plug["LongLive-Plug H3<br>2026-09-29"]
  n_flashgen["FlashGen 4-step<br>2026-08-24"]
  n_perflow["Perflow H3 AR / 3-Step<br>2026-11-03"]
  n_ptd_epfl["PTD (EPFL VITA Lab)<br>2026-10-10"]
  n_ptd_taobao["PTD and PTD + RefAsymOPD (Taobao Content AI)<br>2026-10-20"]
  n_smd["SMD<br>2026-10-07"]
  n_turboh3["TurboH3 FL2VA-I2VA<br>2026-08-07"]
  n_taomate["TaoMate-H3 / TaoMate-HD<br>2026-09-07"]
  n_raretutor_dual_turbo["Raretutor Dual Turbo<br>2026-11-18"]
  n_rediverse["ReDiverse<br>2026-11-16"]
  n_pi_h3["pi-H3<br>2026-11-12"]
  n_fused_hybrids["Pruned, fused and hybrid checkpoints<br>2026-08-09"]
  n_mpeg_diffusion["MPEG-Diffusion for H3<br>2026-11-12"]
  n_h3_tiny["H3-Tiny<br>2026-11-19"]
  n_anyflow2["AnyFlow 2.0<br>2026-12-04"]
  n_crown_hyperpdmd["CROWN HyperPDMD-HD<br>2026-11-14"]
  n_wuli_h3_turbo["Wuli H3 Turbo<br>2026-09-23"]
  n_winnougan_h3_moe["H3 MoE experts<br>2026-11-30"]
  n_silveroxides_h3_tests["Silveroxides H3 experiments<br>2026-08-07"]
  n_joyfox_turbo["Joyfox H3 Turbo<br>2026-08-10"]
  n_codecopsd["CodecOPSD<br>2026-11-23"]
  n_comfy_org -->|base| n_larryvrh_turbo
  n_minimax_h3 -->|base| n_larryvrh_turbo
  n_comfy_org -->|base_model field| n_turbo_conversions
  n_hyperflow -->|repacked| n_turbo_conversions
  n_lightx2v_turbo -->|repacked| n_turbo_conversions
  n_larryvrh_turbo -->|repacked| n_turbo_conversions
  n_minimax_h3 -.->|runtime| n_turbo_conversions
  n_minimax_h3 -->|distilled| n_lightx2v_turbo
  n_pika_h3_flex -->|merged in| n_lightx2v_turbo
  n_larryvrh_turbo -->|merged in| n_lightx2v_turbo
  n_minimax_h3 -->|base| n_fasth3
  n_pika_h3_flex -->|base| n_fastvideo_pika_qad
  n_minimax_h3 -->|initialised| n_vdn_h3
  n_minimax_h3 -->|distilled| n_veda
  n_larryvrh_turbo -.->|runtime| n_veda
  n_minimax_h3 -->|base| n_dmad
  n_minimax_h3 -->|distilled| n_pdmd
  n_minimax_h3_image -->|base| n_pdmd
  n_minimax_h3 -->|distilled| n_acc_loras_pdd
  n_minimax_h3 -.->|runtime| n_longlive_plug
  n_minimax_h3 -->|distilled| n_flashgen
  n_minimax_h3 -->|merged in| n_perflow
  n_minimax_h3 -->|base| n_ptd_epfl
  n_minimax_h3 -->|distilled| n_ptd_taobao
  n_acc_loras_pdd -->|initialised| n_ptd_taobao
  n_minimax_h3 -.->|runtime| n_smd
  n_comfy_org -.->|runtime| n_smd
  n_minimax_h3 -->|distilled| n_turboh3
  n_minimax_h3 -->|distilled| n_hyperflow
  n_minimax_h3 -->|base| n_taomate
  n_larryvrh_turbo -->|merged in| n_raretutor_dual_turbo
  n_taomate -->|merged in| n_raretutor_dual_turbo
  n_dmad -->|merged in| n_raretutor_dual_turbo
  n_minimax_h3 -->|base_model field| n_raretutor_dual_turbo
  n_lightx2v_turbo -->|base_model field| n_rediverse
  n_pika_h3_flex -->|base_model field| n_rediverse
  n_minimax_h3 -->|distilled| n_pi_h3
  n_fused_hybrids -.->|runtime| n_pi_h3
  n_minimax_h3 -->|base| n_mpeg_diffusion
  n_minimax_h3 -->|base| n_h3_tiny
  n_comfy_org -.->|runtime| n_h3_tiny
  n_minimax_h3 -.->|runtime| n_anyflow2
  n_minimax_h3 -->|base| n_crown_hyperpdmd
  n_comfy_org -->|base_model field| n_crown_hyperpdmd
  n_minimax_h3 -.->|runtime| n_wuli_h3_turbo
  n_minimax_h3 -->|base_model field| n_silveroxides_h3_tests
  n_comfy_org -.->|runtime| n_joyfox_turbo
  n_minimax_h3 -->|base| n_codecopsd
  n_minimax_h3_image -->|base| n_codecopsd
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  classDef new stroke:#1f6feb,stroke-width:3px
  class n_anyflow2,n_codecopsd,n_crown_hyperpdmd,n_h3_tiny,n_joyfox_turbo,n_mpeg_diffusion,n_pi_h3,n_raretutor_dual_turbo,n_rediverse,n_silveroxides_h3_tests,n_winnougan_h3_moe,n_wuli_h3_turbo new
  class n_minimax_h3 root
  class n_winnougan_h3_moe open
```

## Quantization and ports

```mermaid
flowchart LR
  n_gguf["GGUF quantizations<br>2026-08-03"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_comfy_org["Comfy-Org repack<br>2026-07-30"]
  n_nvfp4_int8["NVFP4, INT4 and INT8 ConvRot<br>2026-08-03"]
  n_singularity["Singularity<br>2026-09-05"]
  n_autoround["Intel AutoRound MXFP8<br>2026-10-14"]
  n_mlx["MLX ports (Apple silicon)<br>2026-08-03"]
  n_larryvrh_turbo["LarryVRH Turbo<br>2026-08-05"]
  n_axera_ax8860["AXERA AX8860 port<br>2026-11-30"]
  n_h3_ncnn["H3 ncnn Vulkan<br>2026-11-19"]
  n_pi_h3["pi-H3<br>2026-11-12"]
  n_ai_pod_duo["MiniMax H3 Duo for AI Pod<br>2026-11-12"]
  n_minimini_h3["MiniMini-H3<br>2026-12-04"]
  n_minimax_h3 -->|repacked| n_gguf
  n_comfy_org -.->|runtime| n_gguf
  n_minimax_h3 -->|repacked| n_nvfp4_int8
  n_singularity -->|repacked| n_nvfp4_int8
  n_comfy_org -->|repacked| n_nvfp4_int8
  n_minimax_h3 -->|repacked| n_autoround
  n_minimax_h3 -->|repacked| n_mlx
  n_larryvrh_turbo -.->|runtime| n_mlx
  n_minimax_h3 -->|repacked| n_axera_ax8860
  n_minimax_h3 -->|repacked| n_h3_ncnn
  n_pi_h3 -->|repacked| n_h3_ncnn
  n_minimax_h3 -->|base_model field| n_minimini_h3
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  classDef new stroke:#1f6feb,stroke-width:3px
  class n_ai_pod_duo,n_axera_ax8860,n_h3_ncnn,n_minimini_h3,n_pi_h3 new
  class n_minimax_h3 root
  class n_ai_pod_duo open
```

## Control, streaming and world models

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
  n_comfy_org["Comfy-Org repack<br>2026-07-30"]
  n_mvwm["MVWM checkpoints<br>2026-10-12"]
  n_joeygambino_multishot["H3 Seamless Chain<br>2026-08-04"]
  n_smite79_longvideos["H3 Long Videos<br>2026-08-14"]
  n_lynnreal_hand["LynnReal Hand<br>2026-11-15"]
  n_viewnext["ViewNeXt<br>2026-12-03"]
  n_minimax_h3 -.->|runtime| n_fun_controlnet
  n_minimax_h3_image -->|base_model field| n_fun_controlnet
  n_minimax_h3 -->|base| n_raven
  n_minimax_h3 -->|base| n_streamrender
  n_minimax_h3 -->|base| n_solar_renderer
  n_dmad -->|initialised| n_solar_renderer
  n_minimax_h3 -->|base| n_solarwm
  n_minimax_h3 -->|base| n_h3_world
  n_minimax_h3 -->|base| n_code_world_model
  n_minimax_h3 -->|base| n_xgen_jing
  n_flashgen -->|base| n_xgen_jing
  n_minimax_h3 -->|base| n_anygamerenderer
  n_comfy_org -.->|runtime| n_anygamerenderer
  n_minimax_h3 -->|base| n_mvwm
  n_comfy_org -.->|runtime| n_joeygambino_multishot
  n_minimax_h3 -->|base| n_lynnreal_hand
  n_minimax_h3 -.->|runtime| n_viewnext
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  classDef new stroke:#1f6feb,stroke-width:3px
  class n_joeygambino_multishot,n_lynnreal_hand,n_smite79_longvideos,n_viewnext new
  class n_minimax_h3 root
  class n_smite79_longvideos open
```

## Editing: people, regeneration, propagation

```mermaid
flowchart LR
  n_viggle["Viggle models<br>2026-08-31"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_comfy_org["Comfy-Org repack<br>2026-07-30"]
  n_alissonerdx["Alissonerdx LoRAs<br>2026-09-06"]
  n_latent_upscalers["Latent adapters and upscalers<br>2026-08-17"]
  n_solar_renderer["SolarRenderer<br>2026-10-13"]
  n_minimax_h3_image["MiniMax H3-Image<br>2026-11-03"]
  n_akatz["akatz-ai Character Swap and Person Remover<br>2026-09-25"]
  n_open_h3_regenerate["Open-H3-Regenerate-2K<br>2026-10-26"]
  n_lightx2v_turbo["LightX2V Turbo / Turbo-SLA<br>2026-08-07"]
  n_streamrender["StreamRender-H3<br>2026-10-11"]
  n_hyperflow["HyperFlow / H3 Flash<br>2026-09-17"]
  n_h3_ripple["H3 Ripple<br>2026-10-30"]
  n_pika_h3_flex["Pika H3 Flex<br>2026-10-29"]
  n_background_replace["Background Replace<br>2026-10-21"]
  n_look_loras["Look and period LoRAs<br>2026-08-31"]
  n_fal_realism["fal Realism / Realism-People<br>2026-08-10"]
  n_anti_burn["H3 Anti-Burn LoRA<br>2026-10-14"]
  n_larryvrh_turbo["LarryVRH Turbo<br>2026-08-05"]
  n_mtvedit["MTVEdit-H3<br>2026-11-20"]
  n_people_vehicle_removal["People and Vehicle Removal<br>2026-11-15"]
  n_untmods_faceswap["UntMods FaceSwap<br>2026-09-15"]
  n_aptech_h3_character_swap["Aptech H3 Character Swap<br>2026-11-30"]
  n_h3_retime["H3 Re-Time<br>2026-11-26"]
  n_reframe_video["ReFrameVideo<br>2026-11-18"]
  n_matlow_variable_clock["MATLOW Variable Clock<br>2026-11-26"]
  n_fused_hybrids["Pruned, fused and hybrid checkpoints<br>2026-08-09"]
  n_h3remover["H3Remover<br>2026-11-18"]
  n_minimax_h3 -->|base| n_viggle
  n_comfy_org -.->|runtime| n_viggle
  n_minimax_h3 -->|base| n_alissonerdx
  n_latent_upscalers -->|initialised| n_alissonerdx
  n_solar_renderer -->|base| n_alissonerdx
  n_minimax_h3_image -->|base_model field| n_alissonerdx
  n_comfy_org -->|base| n_akatz
  n_minimax_h3_image -->|base| n_akatz
  n_minimax_h3 -->|base| n_open_h3_regenerate
  n_lightx2v_turbo -->|merged in| n_open_h3_regenerate
  n_streamrender -.->|runtime| n_open_h3_regenerate
  n_hyperflow -->|merged in| n_open_h3_regenerate
  n_minimax_h3 -->|base| n_h3_ripple
  n_pika_h3_flex -.->|runtime| n_h3_ripple
  n_minimax_h3 -->|base_model field| n_background_replace
  n_look_loras -->|merged in| n_background_replace
  n_akatz -->|merged in| n_background_replace
  n_fal_realism -->|merged in| n_background_replace
  n_alissonerdx -->|merged in| n_background_replace
  n_minimax_h3 -.->|runtime| n_anti_burn
  n_larryvrh_turbo -->|base| n_anti_burn
  n_hyperflow -->|base| n_anti_burn
  n_lightx2v_turbo -->|base| n_anti_burn
  n_minimax_h3 -->|base| n_mtvedit
  n_minimax_h3 -->|base| n_people_vehicle_removal
  n_minimax_h3 -->|base| n_untmods_faceswap
  n_minimax_h3 -->|base| n_aptech_h3_character_swap
  n_minimax_h3 -->|base| n_h3_retime
  n_minimax_h3 -->|base| n_reframe_video
  n_pika_h3_flex -.->|runtime| n_reframe_video
  n_fused_hybrids -->|base| n_matlow_variable_clock
  n_minimax_h3 -->|base_model field| n_matlow_variable_clock
  n_minimax_h3 -->|base_model field| n_h3remover
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  classDef new stroke:#1f6feb,stroke-width:3px
  class n_aptech_h3_character_swap,n_h3_retime,n_h3remover,n_matlow_variable_clock,n_mtvedit,n_people_vehicle_removal,n_reframe_video,n_untmods_faceswap new
  class n_minimax_h3 root
```

## Style, camera and motion LoRAs

```mermaid
flowchart LR
  n_fal_realism["fal Realism / Realism-People<br>2026-08-10"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_lineart_anime["LineartAnime<br>2026-08-14"]
  n_looping_sketch["Looping Sketch Anime<br>2026-08-11"]
  n_comfy_org["Comfy-Org repack<br>2026-07-30"]
  n_jojocodex["Spatial and camera LoRAs (Jojocodex)<br>2026-08-16"]
  n_h3_vbvr["H3-VBVR<br>2026-10-23"]
  n_orbit_crossview["Orbit and cross-view camera LoRAs<br>2026-09-20"]
  n_look_loras["Look and period LoRAs<br>2026-08-31"]
  n_action_loras["Action LoRAs and sliders<br>2026-09-01"]
  n_pika_h3_flex["Pika H3 Flex<br>2026-10-29"]
  n_ashmotv_style_transfer["Ashmotv Style Transfer<br>2026-11-25"]
  n_studio_1939["STUDIO 1939<br>2026-08-25"]
  n_ellapriest_actions_archive["EllaPriest45 Civitai archive<br>2026-08-06"]
  n_alvdansen_keyframe_animation["Alvdansen keyframe animation<br>2026-08-14"]
  n_sexgod1979["SexGod1979 fine-tunes and LoRAs<br>2026-08-05"]
  n_lightx2v_turbo["LightX2V Turbo / Turbo-SLA<br>2026-08-07"]
  n_malcolmrey_subject_loras["malcolmrey per-subject LoRAs<br>2026-09-05"]
  n_solricks_3d_animation["SOLRICKS 3D animation style<br>2026-09-27"]
  n_t8star_sulphur_mlp["T8star Sulphur MLP LoRAs<br>2026-12-03"]
  n_sulphur_3["Sulphur-3<br>2026-10-31"]
  n_playtime_ai["Playtime-AI LoRAs<br>2026-08-24"]
  n_kentskooking_animatediff["H3 AnimateDiff motion<br>2026-11-22"]
  n_vpakarinen_human_motion["Better human motion<br>2026-09-02"]
  n_hearmeman_loras["Hearmeman anatomy and motion LoRAs<br>2026-08-18"]
  n_cinematic_multishot["Cinematic Multishot Coverage<br>2026-08-24"]
  n_rzgar_motion_enhancer["Rzgar motion enhancer<br>2026-09-04"]
  n_matlow_orb360["MATLOWAI ORB360 and CardSpin<br>2026-09-28"]
  n_waryusya_style["Waryusya style<br>2026-11-19"]
  n_minimax_h3_image["MiniMax H3-Image<br>2026-11-03"]
  n_minimax_h3 -->|base| n_fal_realism
  n_minimax_h3 -->|base| n_lineart_anime
  n_minimax_h3 -->|base_model field| n_looping_sketch
  n_comfy_org -->|base_model field| n_looping_sketch
  n_comfy_org -->|base| n_jojocodex
  n_minimax_h3 -.->|runtime| n_jojocodex
  n_minimax_h3 -->|base| n_h3_vbvr
  n_minimax_h3 -->|base| n_orbit_crossview
  n_minimax_h3 -->|base| n_look_loras
  n_minimax_h3 -->|base| n_action_loras
  n_pika_h3_flex -.->|runtime| n_action_loras
  n_comfy_org -->|base| n_action_loras
  n_minimax_h3 -->|base| n_ashmotv_style_transfer
  n_minimax_h3 -->|base| n_studio_1939
  n_minimax_h3 -->|base_model field| n_alvdansen_keyframe_animation
  n_lightx2v_turbo -.->|runtime| n_sexgod1979
  n_minimax_h3 -->|base| n_sexgod1979
  n_minimax_h3 -->|base_model field| n_solricks_3d_animation
  n_sulphur_3 -.->|runtime| n_t8star_sulphur_mlp
  n_minimax_h3 -->|base| n_kentskooking_animatediff
  n_minimax_h3 -->|base_model field| n_vpakarinen_human_motion
  n_minimax_h3 -->|base| n_hearmeman_loras
  n_comfy_org -.->|runtime| n_cinematic_multishot
  n_lightx2v_turbo -->|base| n_rzgar_motion_enhancer
  n_minimax_h3 -->|base_model field| n_rzgar_motion_enhancer
  n_minimax_h3 -->|base| n_matlow_orb360
  n_minimax_h3 -->|base| n_waryusya_style
  n_minimax_h3_image -->|base_model field| n_waryusya_style
  n_comfy_org -->|base_model field| n_waryusya_style
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  classDef new stroke:#1f6feb,stroke-width:3px
  class n_alvdansen_keyframe_animation,n_ashmotv_style_transfer,n_cinematic_multishot,n_ellapriest_actions_archive,n_hearmeman_loras,n_kentskooking_animatediff,n_malcolmrey_subject_loras,n_matlow_orb360,n_playtime_ai,n_rzgar_motion_enhancer,n_sexgod1979,n_solricks_3d_animation,n_studio_1939,n_sulphur_3,n_t8star_sulphur_mlp,n_vpakarinen_human_motion,n_waryusya_style new
  class n_minimax_h3 root
  class n_ellapriest_actions_archive,n_malcolmrey_subject_loras,n_playtime_ai open
```

## Still-image branch

```mermaid
flowchart LR
  n_minimax_h3_image["MiniMax H3-Image<br>2026-11-03"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_fizgig["Fizgig training adapter<br>2026-11-10"]
  n_p_h3_image["P-H3-Image<br>2026-10-27"]
  n_h3_turnaround["H3 Turnaround<br>2026-08-08"]
  n_chroma_h3["chroma-h3<br>2026-10-31"]
  n_circlestone["CircleStone training adapter<br>2026-09-10"]
  n_character_sheet_generator["Character Sheet Generator<br>2026-08-09"]
  n_comfy_org["Comfy-Org repack<br>2026-07-30"]
  n_h3_image_noise_fix["H3 Image Noise Fix<br>2026-12-01"]
  n_h3_image_pruned_reference["H3-Image pruned (reference path)<br>2026-11-25"]
  n_simpletuner_h3_image["SimpleTuner H3-Image LoRAs<br>2026-11-13"]
  n_pose_transfer_h3_image["H3-Image pose transfer<br>2026-11-25"]
  n_h3_image_entropack["H3-Image EntroPack<br>2026-11-16"]
  n_devin_lai_h3_image_ara1["Devin Lai H3-Image ARA1<br>2026-11-13"]
  n_viggle_qwen_image_turbo["Viggle Qwen-Image Turbo<br>2026-09-22"]
  n_akhaliq_h3_image_character_swap["H3-Image Character Swap<br>2026-11-14"]
  n_akatz["akatz-ai Character Swap and Person Remover<br>2026-09-25"]
  n_h3_image_reference_fidelity["H3 Image Reference Fidelity<br>2026-12-05"]
  n_linoyts_image_pdmd["Linoyts H3-Image pDMD<br>2026-11-13"]
  n_klassas_undocumented["Klassas undocumented H3 image weights<br>2026-11-25"]
  n_nebsh_seedreamstyle["Nebsh Seedreamstyle<br>2026-11-19"]
  n_t8star_image_experiments["T8star Image experiments<br>2026-11-16"]
  n_ausboss_image_outpaint["AusBoss Image Outpaint<br>2026-11-25"]
  n_h3_image_pe_heretic["H3 Image PE Heretic<br>2026-11-15"]
  n_siraxe_image_experiments["Siraxe Image experiments<br>2026-11-12"]
  n_vyrekai_image_workflows["Vyrekai image workflows<br>2026-11-14"]
  n_ero404_image["ERO404 image style<br>2026-11-24"]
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
  n_minimax_h3_image -->|base_model field| n_pose_transfer_h3_image
  n_minimax_h3_image -->|repacked| n_devin_lai_h3_image_ara1
  n_minimax_h3 -->|base_model field| n_devin_lai_h3_image_ara1
  n_akatz -->|merged in| n_akhaliq_h3_image_character_swap
  n_minimax_h3_image -->|base| n_akhaliq_h3_image_character_swap
  n_minimax_h3_image -->|base| n_h3_image_reference_fidelity
  n_minimax_h3_image -->|distilled| n_linoyts_image_pdmd
  n_minimax_h3_image -->|base| n_nebsh_seedreamstyle
  n_minimax_h3_image -->|base| n_t8star_image_experiments
  n_minimax_h3_image -->|base| n_ausboss_image_outpaint
  n_minimax_h3_image -->|base| n_h3_image_pe_heretic
  n_minimax_h3_image -->|base_model field| n_siraxe_image_experiments
  n_minimax_h3_image -.->|runtime| n_vyrekai_image_workflows
  n_minimax_h3_image -->|base_model field| n_ero404_image
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  classDef new stroke:#1f6feb,stroke-width:3px
  class n_akhaliq_h3_image_character_swap,n_ausboss_image_outpaint,n_character_sheet_generator,n_devin_lai_h3_image_ara1,n_ero404_image,n_h3_image_entropack,n_h3_image_noise_fix,n_h3_image_pe_heretic,n_h3_image_pruned_reference,n_h3_image_reference_fidelity,n_klassas_undocumented,n_linoyts_image_pdmd,n_nebsh_seedreamstyle,n_pose_transfer_h3_image,n_simpletuner_h3_image,n_siraxe_image_experiments,n_t8star_image_experiments,n_viggle_qwen_image_turbo,n_vyrekai_image_workflows new
  class n_minimax_h3 root
  class n_h3_image_entropack,n_viggle_qwen_image_turbo,n_klassas_undocumented open
```

## Components: decoders, upscalers, encoders

```mermaid
flowchart LR
  n_decoders["Distilled H3 decoders<br>2026-08-04"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_fasth3["FastH3 family<br>2026-08-27"]
  n_minimax_h3_image["MiniMax H3-Image<br>2026-11-03"]
  n_latent_upscalers["Latent adapters and upscalers<br>2026-08-17"]
  n_encoder_tools["Text-side tools<br>2026-08-07"]
  n_kijai_experimental["Kijai experimental components<br>2026-08-05"]
  n_pdmd["PDMD<br>2026-09-23"]
  n_lovart_h3_mt_vae["Lovart multi-round VAEs<br>2026-11-20"]
  n_iamkaikai_single_frame_vae["iamkaikai single-frame decoder<br>2026-08-20"]
  n_h3_single_image_vae["H3 single-image VAE<br>2026-08-08"]
  n_bunny_conditioning_bridge["BUNNY conditioning bridge<br>2026-09-13"]
  n_heretic_h3_encoder["Heretic H3 text encoder<br>2026-08-04"]
  n_alissonerdx_platos_key["Alissonerdx Plato’s Key encoders<br>2026-11-26"]
  n_steppe_h3_flux2["Steppe H3 to FLUX.2<br>2026-11-30"]
  n_sakura_encoder["Sakura text encoder<br>2026-10-13"]
  n_clipproj["ClipProj<br>2026-08-09"]
  n_comfy_org["Comfy-Org repack<br>2026-07-30"]
  n_minimax_h3 -->|base| n_decoders
  n_fasth3 -.->|runtime| n_decoders
  n_minimax_h3_image -->|base| n_decoders
  n_minimax_h3 -.->|runtime| n_latent_upscalers
  n_minimax_h3 -.->|runtime| n_encoder_tools
  n_minimax_h3_image -->|repacked| n_encoder_tools
  n_pdmd -->|repacked| n_kijai_experimental
  n_minimax_h3 -->|base| n_lovart_h3_mt_vae
  n_h3_single_image_vae -->|initialised| n_iamkaikai_single_frame_vae
  n_minimax_h3 -->|base_model field| n_iamkaikai_single_frame_vae
  n_minimax_h3 -->|base_model field| n_bunny_conditioning_bridge
  n_minimax_h3_image -->|base_model field| n_steppe_h3_flux2
  n_minimax_h3 -->|base_model field| n_sakura_encoder
  n_comfy_org -->|base_model field| n_clipproj
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  classDef new stroke:#1f6feb,stroke-width:3px
  class n_alissonerdx_platos_key,n_bunny_conditioning_bridge,n_clipproj,n_h3_single_image_vae,n_heretic_h3_encoder,n_iamkaikai_single_frame_vae,n_kijai_experimental,n_lovart_h3_mt_vae,n_sakura_encoder,n_steppe_h3_flux2 new
  class n_minimax_h3 root
  class n_heretic_h3_encoder,n_alissonerdx_platos_key,n_h3_single_image_vae open
```
