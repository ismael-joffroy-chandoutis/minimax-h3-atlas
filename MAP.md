# Map

Families and the links their own pages state, read on 2026-11-11. One diagram per branch.

- Arrows go from parent to child. The label says what the child's page writes about the parent: `base` (built on it), `distilled`, `initialised`, `merged in`, `repacked`.
- A dotted arrow labelled `runtime` means the page asks for the parent at run time and states no other link.
- An arrow labelled `base_model field` rests on the page's metadata only.
- A dashed box has no stated link on the pages we read.
- The date under a name is the creation date of the family's earliest page.

The sentence behind each arrow is in [SOURCES.md](SOURCES.md#relations).


## Overview

```mermaid
flowchart LR
  root["MiniMax H3"]
  b_hosted["Hosted services<br>4 families · 13 pages"]
  root --- b_hosted
  b_general["General fine-tunes, merges and hybrids<br>4 families · 15 pages"]
  root --- b_general
  b_speed["Few-step and acceleration<br>19 families · 42 pages"]
  root --- b_speed
  b_quant["Quantization and ports<br>4 families · 8 pages"]
  root --- b_quant
  b_control["Control, streaming and world models<br>10 families · 25 pages"]
  root --- b_control
  b_edit["Editing: people, regeneration, propagation<br>7 families · 13 pages"]
  root --- b_edit
  b_style["Style, camera and motion LoRAs<br>8 families · 14 pages"]
  root --- b_style
  b_image["Still-image branch<br>6 families · 8 pages"]
  root --- b_image
  b_parts["Components: decoders, upscalers, encoders<br>3 families · 10 pages"]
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
  class n_minimax_h3 root
  class n_hedra_physics open
```

## General fine-tunes, merges and hybrids

```mermaid
flowchart LR
  n_lynnreal_omni["LynnReal-Omni<br>2026-09-13"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_singularity["Singularity<br>2026-09-05"]
  n_pika_h3_flex["Pika H3 Flex<br>2026-10-29"]
  n_lightx2v_turbo["LightX2V Turbo / Turbo-SLA<br>2026-08-07"]
  n_pdmd["PDMD<br>2026-09-23"]
  n_fused_hybrids["Pruned, fused and hybrid checkpoints<br>2026-08-09"]
  n_comfy_org["Comfy-Org repack<br>2026-07-30"]
  n_minimax_h3 -->|base| n_lynnreal_omni
  n_minimax_h3 -->|base| n_singularity
  n_minimax_h3 -->|base| n_pika_h3_flex
  n_lightx2v_turbo -->|merged in| n_pika_h3_flex
  n_singularity -->|base_model field| n_pika_h3_flex
  n_pdmd -->|merged in| n_pika_h3_flex
  n_minimax_h3 -->|repacked| n_fused_hybrids
  n_comfy_org -->|initialised| n_fused_hybrids
  n_lightx2v_turbo -->|merged in| n_fused_hybrids
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  class n_minimax_h3 root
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
  n_fasth3["FastH3 family<br>2026-08-27"]
  n_fastvideo_pika_qad["FastVideo QAD of Pika H3 Flex<br>2026-11-01"]
  n_pika_h3_flex["Pika H3 Flex<br>2026-10-29"]
  n_vdn_h3["VDN-H3<br>2026-09-02"]
  n_veda["Veda predictors<br>2026-09-25"]
  n_dmad["DMAD<br>2026-10-02"]
  n_pdmd["PDMD<br>2026-09-23"]
  n_acc_loras_pdd["H3 Acc-LoRAs / PDD<br>2026-08-26"]
  n_longlive_plug["LongLive-Plug H3<br>2026-09-29"]
  n_flashgen["FlashGen 4-step<br>2026-08-24"]
  n_perflow["Perflow H3 AR / 3-Step<br>2026-11-03"]
  n_ptd_epfl["PTD (EPFL VITA Lab)<br>2026-10-10"]
  n_ptd_taobao["PTD and PTD + RefAsymOPD (Taobao Content AI)<br>2026-10-20"]
  n_smd["SMD<br>2026-10-07"]
  n_turboh3["TurboH3 FL2VA-I2VA<br>2026-10-29"]
  n_taomate["TaoMate-H3 / TaoMate-HD<br>2026-09-07"]
  n_comfy_org -.->|runtime| n_larryvrh_turbo
  n_minimax_h3 -.->|runtime| n_larryvrh_turbo
  n_comfy_org -->|base_model field| n_turbo_conversions
  n_hyperflow -->|repacked| n_turbo_conversions
  n_lightx2v_turbo -->|repacked| n_turbo_conversions
  n_larryvrh_turbo -->|repacked| n_turbo_conversions
  n_minimax_h3 -.->|runtime| n_turbo_conversions
  n_minimax_h3 -->|distilled| n_lightx2v_turbo
  n_minimax_h3 -->|base| n_fasth3
  n_pika_h3_flex -->|base| n_fastvideo_pika_qad
  n_minimax_h3 -->|initialised| n_vdn_h3
  n_minimax_h3 -->|distilled| n_veda
  n_larryvrh_turbo -.->|runtime| n_veda
  n_minimax_h3 -->|base| n_dmad
  n_minimax_h3 -->|distilled| n_pdmd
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
  n_minimax_h3 -.->|runtime| n_taomate
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  class n_minimax_h3 root
```

## Quantization and ports

```mermaid
flowchart LR
  n_gguf["GGUF quantizations<br>2026-08-03"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_comfy_org["Comfy-Org repack<br>2026-07-30"]
  n_nvfp4_int8["NVFP4, INT4 and INT8 ConvRot<br>2026-08-03"]
  n_autoround["Intel AutoRound MXFP8<br>2026-10-14"]
  n_mlx["MLX ports (Apple silicon)<br>2026-08-03"]
  n_larryvrh_turbo["LarryVRH Turbo<br>2026-08-05"]
  n_minimax_h3 -->|repacked| n_gguf
  n_comfy_org -.->|runtime| n_gguf
  n_minimax_h3 -->|repacked| n_nvfp4_int8
  n_minimax_h3 -->|repacked| n_autoround
  n_minimax_h3 -->|repacked| n_mlx
  n_larryvrh_turbo -.->|runtime| n_mlx
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  class n_minimax_h3 root
```

## Control, streaming and world models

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
  n_comfy_org["Comfy-Org repack<br>2026-07-30"]
  n_mvwm["MVWM checkpoints<br>2026-10-12"]
  n_minimax_h3 -.->|runtime| n_fun_controlnet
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
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  class n_minimax_h3 root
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
  n_minimax_h3 -->|base| n_viggle
  n_comfy_org -.->|runtime| n_viggle
  n_minimax_h3 -->|base| n_alissonerdx
  n_latent_upscalers -->|initialised| n_alissonerdx
  n_solar_renderer -->|base| n_alissonerdx
  n_comfy_org -->|base| n_akatz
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
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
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
  n_action_loras["Action LoRAs and sliders<br>2026-10-07"]
  n_pika_h3_flex["Pika H3 Flex<br>2026-10-29"]
  n_minimax_h3 -->|base| n_fal_realism
  n_minimax_h3 -->|base| n_lineart_anime
  n_minimax_h3 -->|base_model field| n_looping_sketch
  n_comfy_org -->|base_model field| n_looping_sketch
  n_comfy_org -->|base_model field| n_jojocodex
  n_minimax_h3 -.->|runtime| n_jojocodex
  n_minimax_h3 -->|base| n_h3_vbvr
  n_minimax_h3 -->|base| n_orbit_crossview
  n_minimax_h3 -->|base| n_look_loras
  n_minimax_h3 -.->|runtime| n_action_loras
  n_pika_h3_flex -.->|runtime| n_action_loras
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  class n_minimax_h3 root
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
  n_minimax_h3 -.->|runtime| n_minimax_h3_image
  n_minimax_h3_image -.->|runtime| n_fizgig
  n_minimax_h3 -->|base| n_p_h3_image
  n_minimax_h3 -->|base| n_h3_turnaround
  n_minimax_h3 -->|base| n_chroma_h3
  n_minimax_h3 -->|base| n_circlestone
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  class n_minimax_h3 root
```

## Components: decoders, upscalers, encoders

```mermaid
flowchart LR
  n_decoders["Distilled H3 decoders<br>2026-09-25"]
  n_minimax_h3["MiniMax H3<br>2026-07-28"]
  n_fasth3["FastH3 family<br>2026-08-27"]
  n_latent_upscalers["Latent adapters and upscalers<br>2026-08-17"]
  n_encoder_tools["Text-side tools<br>2026-09-05"]
  n_minimax_h3 -->|base| n_decoders
  n_fasth3 -.->|runtime| n_decoders
  n_minimax_h3 -.->|runtime| n_latent_upscalers
  n_minimax_h3 -.->|runtime| n_encoder_tools
  classDef root stroke:#FF4400,stroke-width:2px
  classDef open stroke-dasharray:5 4
  class n_minimax_h3 root
```
