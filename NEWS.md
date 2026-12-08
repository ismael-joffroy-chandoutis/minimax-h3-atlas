# New since 11 November 2026

What appeared or moved on Hugging Face between the first reading (11 November 2026) and the second (6 December 2026). 86 new families (68 → 154); 107 pages created after 11 November 2026, 72 pages that existed on 11 November 2026 but were missed, 21 pages of 11 November 2026 whose content changed, 2 pages no longer reachable. Every row is detailed, with its quotes, in [SOURCES.md](SOURCES.md); the full tables are in [TABLES.md](TABLES.md).


## General fine-tunes, merges and hybrids

New families: **Sulphur-3**, **javawock7618 ComfyUI workflows**, **ibyteohdear Sulphur hybrid**, **smhfacct FL2VA/Ref2VA hybrids**, **Agnes H3 sparse MoE**, **OliviaRossi merges**, **PRISSETIK Sulphur à Singularity merges**, **joeygambino H3 × Z-Image**, **DenoMix**, **AiNinja94 H3 (unavailable card)**, **PlagueKind H3 workflows**, **Chdp207 undocumented H3 weights**, **TenStrip 10Eros-Max**.

- **new** · [ibyteohdear/Sulphur3-hybrid-vbvr-dmd-turbo-fl2va](https://huggingface.co/ibyteohdear/Sulphur3-hybrid-vbvr-dmd-turbo-fl2va) · ibyteohdear Sulphur hybrid · not stated · created 2026-11-30
  The card supplies two near-duplicate Python/Gradio inference scripts for an H3 FL2VA checkpoint, with a required first image and optional last image. It declares MiniMax-H3-Pruned as its base but does not document the hybrid merge recipe.
  - Memory: The scripts use CUDA with CPU text-encoder and transformer offloading; no capacity or GPU model is specified.
  - Tasks: i2va (first frame), fl2va (first and last frame)
  - Licence declared: `none declared`
  - *presented as uncensored or adult*
- **new** · [chdp207/minimax_h3_ref2va_LightX2V4step_Mystic05_NDE05mlp_W4A8_EdgeFP8](https://huggingface.co/chdp207/minimax_h3_ref2va_LightX2V4step_Mystic05_NDE05mlp_W4A8_EdgeFP8) · Chdp207 undocumented H3 weights · not stated · created 2026-11-27
  The saved card contains front matter only and no model description. Its contents do not establish the model type, parentage, supported tasks or sampling recipe.
  - Licence declared: `apache-2.0`
- **new** · [ibyteohdear/Sulphur-3-hybrid-dmd-turbo-fl2va](https://huggingface.co/ibyteohdear/Sulphur-3-hybrid-dmd-turbo-fl2va) · ibyteohdear Sulphur hybrid · not stated · created 2026-11-26
  The card supplies a Gradio/Diffusers inference script for a checkpoint named Sulphur-3-hybrid-dmd-turbo-fl2va. It requires a first image, accepts a last image, and produces video with audio; it does not document how the checkpoint was made.
  - Memory: The script uses CUDA and CPU offloading; no VRAM or RAM capacity is stated.
  - Tasks: i2va (first frame), fl2va (first and last frame)
  - Licence declared: `none declared`
  - *presented as uncensored or adult*
- **new** · [OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism-TurboFusion](https://huggingface.co/OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism-TurboFusion) · OliviaRossi merges · merge · created 2026-11-24
  Tri-PRISM merge of Sulphur-3, 10Eros-Max 8stepTurbo and Singularity V2 Ref2VA, with LightX2V Turbo-Fusion 8-step at 1.0 and Realism Slider at 1.5 baked in. It provides 50-block builds and depth-pruned 42-block H3-Tiny-style variants.
  - Memory: W6A8 variant recommends Ampere SM80+; no numeric memory requirement.
  - Tasks: t2va, i2va (first frame), ref2va (omni-reference)
  - Licence declared: `minimax-h3-community-license`
- **new** · [OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism](https://huggingface.co/OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism) · OliviaRossi merges · merge · created 2026-11-24
  Tri-PRISM merge of Sulphur-3, 10Eros-Max 8stepTurbo and Singularity V2 Ref2VA with rank-8 AdaLN folding. DMAD at 0.85, PDMD at 0.333 and Realism Slider at 1.5 are baked in sequentially; BF16 and INT8 ConvRot builds are described.
  - Tasks: t2va, i2va (first frame), ref2va (omni-reference)
  - Licence declared: `minimax-h3-community-license`
- **new** · [PRISSETIK/Minimax-H3-Sulphur3-Singularity13-Merge](https://huggingface.co/PRISSETIK/Minimax-H3-Sulphur3-Singularity13-Merge) · PRISSETIK Sulphur à Singularity merges · merge · created 2026-11-24
  Task-arithmetic merge adding Sulphur-3 and Singularity v1.3 deltas at full strength to either a Ref2VA or FL2VA trunk. Both released files are pruned INT8 ConvRot with AdaLN mapped into the target trunk’s table basis.
  - Tasks: ref2va (omni-reference), fl2va (first and last frame)
  - Licence declared: `none declared`
- **new** · [chinmankokumin/Sulphur-3_ref2va_w4a8](https://huggingface.co/chinmankokumin/Sulphur-3_ref2va_w4a8) · Sulphur-3 · quantization/repack · created 2026-11-22
  The one-line card identifies a W4A8 quantization of Sulphur-3’s s3_ref2va.safetensors. It provides no usage instructions or benchmark.
  - Tasks: ref2va (omni-reference)
  - Licence declared: `none declared`
- **new** · [chdp207/Sulphur-3](https://huggingface.co/chdp207/Sulphur-3) · Sulphur-3 · full fine-tune · created 2026-11-22
  The card presents Sulphur 3 as an uncensored H3-based video model runnable as a regular H3 checkpoint. It also describes a version without the RL LoRA, an untrained Ref2VA variant, a raw LoRA, an optional corrector and experimental files.
  - Memory: Lower-VRAM options are mentioned in quantized/, without amounts or hardware.
  - Tasks: other, ref2va (omni-reference)
  - Licence declared: `minimax-h3-community-license`
  - *presented as uncensored or adult*
- **new** · [OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-Merge](https://huggingface.co/OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-Merge) · OliviaRossi merges · merge · created 2026-11-22
  Half-and-half merge of Sulphur-3 and 10Eros-Max v1.0 hybrid with DMAD and PDMD LoRAs baked in sequentially. Both BF16 and ComfyUI INT8 ConvRot versions are described.
  - Tasks: t2va, i2va (first frame)
  - Licence declared: `minimax-h3-community-license`
- **new** · [Agnes-AI/Agnes-Video-H3-MoE](https://huggingface.co/Agnes-AI/Agnes-Video-H3-MoE) · Agnes H3 sparse MoE · not stated · created 2026-11-20
  Experimental composite H3 FL2VA package converting FFNs in blocks 15–34 into token-level sparse MoE with one shared and one of eight private experts. It combines frozen original weights, expert initialization and trained Router/rank-64 LoRA weights from step 60; the exact public package is not validated end to end.
  - Memory: CUDA reference script uses CPU offloading and may need substantial CPU RAM, GPU memory and disk; no numeric inference memory requirement. Training used two GPUs, unspecified models.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame), other
  - Licence declared: `minimax-h3-community-license-agreement`
- **new** · [ibyteohdear/MiniMax-H3-Pruned-DMD-FL2VA-Turbo-Fused](https://huggingface.co/ibyteohdear/MiniMax-H3-Pruned-DMD-FL2VA-Turbo-Fused) · Pruned, fused and hybrid checkpoints · not stated · created 2026-11-19
  The card consists of a Gradio/Diffusers inference script for this pruned FL2VA checkpoint, with first-frame input and an optional last frame. It loads a quantized Qwen3-VL text encoder, quantizes transformer linear layers to INT8 and uses CPU offloading.
  - Memory: The script uses CUDA and CPU group offloading; no VRAM or RAM capacity is stated.
  - Tasks: i2va (first frame), fl2va (first and last frame)
  - Licence declared: `none declared`
  - *presented as uncensored or adult*
- **new** · [ibyteohdear/MiniMax-H3-Pruned-LightX8-hybrid-Fused](https://huggingface.co/ibyteohdear/MiniMax-H3-Pruned-LightX8-hybrid-Fused) · Pruned, fused and hybrid checkpoints · not stated · created 2026-11-16
  The card text is a single Python Gradio application ("MiniMax-H3 FL2VA Generator") that loads this repository's diffusers transformer, a quantized Qwen3-VL text encoder and an optional prompt enhancer. It contains no prose description of the checkpoint.
  - Memory: The script offloads the transformer by block groups to the CPU and loads the transformer with int8 weight-only quantization (torchao); no VRAM figure is stated.
  - Tasks: i2va (first frame, required), fl2va (last frame optional)
  - Licence declared: `none declared`
  - *presented as uncensored or adult*
- **caught up** · [SulphurAI/Sulphur-3](https://huggingface.co/SulphurAI/Sulphur-3) · Sulphur-3 · not stated · created 2026-10-31
  H3-derived video model described as uncensored, with a recommended s3 checkpoint, a raw version without the RL LoRA and an untrained Ref2VA variant. It also supplies an optional corrector and a raw LoRA.
  - Tasks: ref2va (omni-reference)
  - Licence declared: `minimax-h3-community-license`
  - *presented as uncensored or adult*
- **caught up** · [Deno2026/MiniMax-H3-DenoMix](https://huggingface.co/Deno2026/MiniMax-H3-DenoMix) · DenoMix · merge · created 2026-10-27
  DenoMix is a single-file pruned INT8 ConvRot H3 reference-to-video model merging Singularity and additional unspecified weights with the original R2V model. Two ComfyUI workflows combine low-resolution generation, latent enlargement and refinement.
  - Memory: Tiled workflow tested on RTX 4060 Ti 16 GB and 32 GB system RAM for a 15-second 24 fps clip, generating at 960x544 then refining at 1920x1088.
  - Tasks: ref2va (omni-reference)
  - Licence declared: `minimax-h3-community-license-agreement`
- **caught up** · [OliviaRossi/Minimax-h3_Singularity-x-10Eros-Max_PRISM](https://huggingface.co/OliviaRossi/Minimax-h3_Singularity-x-10Eros-Max_PRISM) · Singularity · merge · created 2026-10-24
  PRISM merges of Singularity and 10Eros-Max Ref2VA fine-tunes, with additional Pika Flex and DMAD/PDMD combinations. The card describes spectral denoising, polar interpolation, sign-conflict mediation and magnitude re-anchoring.
  - Memory: W6A8 g32 variant is described for low-VRAM GPUs; no capacity or hardware specified.
  - Tasks: ref2va (omni-reference)
  - Licence declared: `other`
- **caught up** · [Winnougan/Cobijada_Minimax-H3_Hybrid_Pruned_ComfyUI](https://huggingface.co/Winnougan/Cobijada_Minimax-H3_Hybrid_Pruned_ComfyUI) · Pruned, fused and hybrid checkpoints · merge · created 2026-09-22
  Cobijada is a tensor-selection merge of pruned, uncensored MiniMax-H3 FL and REF checkpoints. It keeps FL weights except for adaln_proj in blocks 25-49, taken from REF, and supplies BF16 plus INT8 and W4A8 conversions without additional training.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame), ref2va (omni-reference), audio reference
  - Licence declared: `apache-2.0`
  - *presented as uncensored or adult*
- **caught up** · [joeygambino/MiniMax-H3-x-Z-Image-native](https://huggingface.co/joeygambino/MiniMax-H3-x-Z-Image-native) · joeygambino H3 × Z-Image · quantization/repack · created 2026-08-22
  ComfyUI-native formats of the author’s H3 × Z-Image spatial-attention graft. The card describes pruned H3 builds with late-block gains at dose 0.5 and points to its GGUF sibling for demonstrations and verification.
  - Memory: 4-bit family targets 16 GB cards; NVFP4 Blackwell-native, emulated elsewhere; MXFP8 specialized for Blackwell.
  - Speed: Card claims the GGUF sibling is 4–8× faster than any 4-bit native build on Ampere; no resolution, clip length, steps or exact GPU benchmark.
  - Tasks: t2va, fl2va (first and last frame), ref2va (omni-reference)
  - Licence declared: `minimax-h3-community-license`
- **caught up** · [smhfacct/Minimax-H3-fl2va-ref2va-hybrid-models](https://huggingface.co/smhfacct/Minimax-H3-fl2va-ref2va-hybrid-models) · smhfacct FL2VA/Ref2VA hybrids · merge · created 2026-08-11
  Weight-selection merges of pruned INT8 ConvRot FL2VA and Ref2VA checkpoints. Later-block Ref2VA AdaLN projections are inserted into an FL2VA base to trade reference adherence against audio/video fidelity, without additional training.
  - Tasks: t2va, ref2va (omni-reference), audio reference
  - Licence declared: `other`
- **caught up** · [javawock7618/comfy-MiniMax-H3-workflows](https://huggingface.co/javawock7618/comfy-MiniMax-H3-workflows) · javawock7618 ComfyUI workflows · not stated · created 2026-08-06
  A collection of ComfyUI workflow files (INT8 FLF/I2V, R2V, Context Chain Ref2VA, Refiner, All-in-One Video Edit, Bridge, Face Refine, TTS) that chain optional accelerations and refinement stages around MiniMax-H3. The repository holds workflows, no weights.
  - Memory: No figure; the card only says INT8 weights are suitable for systems with limited VRAM relative to full-precision configurations.
  - Tasks: i2va (first frame), fl2va (first and last frame), ref2va (omni-reference), video edit, other (bridge between two clips, extend, face and hand refinement, audio-only TTS, V2V ControlNet)
  - Licence declared: `none declared`
- **caught up** · [AiNinja94/MiniMax-H3](https://huggingface.co/AiNinja94/MiniMax-H3) · AiNinja94 H3 (unavailable card) · not stated · created 2026-08-05
  The saved card contains only ERROR HTTP 404; no model description can be read from it.
  - Licence declared: `none declared`
- **caught up** · [TenStrip/10Eros-Max](https://huggingface.co/TenStrip/10Eros-Max) · TenStrip 10Eros-Max · merge · created 2026-08-04
  H3 hybrid merge line combining base behavior, grafted LoRA data, turbo variants and Sulphur3 data. The current v1.0 combines beta5, beta7 and Sulphur3 for image-reference and keyframe generation, with optional audio reference for vocal timbre.
  - Memory: Beta5 TURBO fusion claims to save 4.2 GB compared with loading both reference and FL turbo adapters; no total hardware requirement stated.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame), ref2va (omni-reference), audio reference
  - Licence declared: `minimax-h3-community-license-agreement`
  - *presented as uncensored or adult*
- **caught up** · [Plaguekind/Minimax-H3](https://huggingface.co/Plaguekind/Minimax-H3) · PlagueKind H3 workflows · not stated · created 2026-08-03
  PlagueKind’s evolving ComfyUI workflow collection for MiniMax H3, combining generation, reference handling, sparse attention and upscaling. The current instructions use an external quantized Eros/Singularity/PRISM/Pika hybrid, a Lokken text encoder and a LynnReal light VAE.
  - Memory: Historical V5 and V2 notes mention the author using 16 GB VRAM and slowing down above memory-chunk values around 2-4; no current V13 minimum is given.
  - Speed: Historical V5 claims up to 2.5× speedup from its sparse-attention node; V5.5 claims 15-20% faster at sparse density 0.9 than 0.85. Hardware, resolution, clip length and step count are not supplied for these comparisons.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame), ref2va (omni-reference), audio reference, video edit
  - Licence declared: `mit`

## Few-step and acceleration

New families: **Raretutor Dual Turbo**, **ReDiverse**, **pi-H3**, **MPEG-Diffusion for H3**, **H3-Tiny**, **AnyFlow 2.0**, **CROWN HyperPDMD-HD**, **Wuli H3 Turbo**, **H3 MoE experts**, **Silveroxides H3 experiments**, **Joyfox H3 Turbo**, **CodecOPSD**.

- **new** · [dc-ai/AnyFlow2-LoRA-Collections](https://huggingface.co/dc-ai/AnyFlow2-LoRA-Collections) · AnyFlow 2.0 · few-step LoRA · created 2026-12-04
  Collection of five BF16 EMA LoRA adapters distilled with distributional trajectory regression. Two adapters target H3 T2VA and Ref2VA with stereo audio at four sampling steps; the others target FLUX and Wan.
  - Memory: Inference weights can be sharded across GPUs; example launches four processes. No GPU model or VRAM requirement stated.
  - Tasks: t2va, ref2va (omni-reference)
  - Licence declared: `apache-2.0`
- **new** · [Winnougan/MiniMax-H3-MoE-Experts](https://huggingface.co/Winnougan/MiniMax-H3-MoE-Experts) · H3 MoE experts · not stated · created 2026-11-30
  Pre-built expert files for the H3 MoE ComfyUI pack apply an Agnes shared expert and eight routed experts to H3 blocks 15–34. Each file must be paired with its matching dense base; it is not a standalone diffusion checkpoint.
  - Memory: About 17 GB system RAM is retained while the experts are in use. No inference VRAM capacity is given.
  - Tasks: fl2va (first and last frame), ref2va (omni-reference)
  - Licence declared: `other`
- **new** · [lightx2v/Minimax-H3-Turbo-Fusion](https://huggingface.co/lightx2v/Minimax-H3-Turbo-Fusion) · LightX2V Turbo / Turbo-SLA · few-step LoRA · created 2026-11-24
  LightX2V fuses its Ref2VA distillation checkpoint with Pika Ref2VA Flex and Larry Turbo v4 step-600 EMA into one adapter. Four- and eight-step releases come in Full and SVD-compressed Lite r32 variants.
  - Tasks: ref2va (omni-reference)
  - Licence declared: `minimax-h3-community-license-agreement`
- **new** · [HikariDawn/CodecOPSD-H3-Ref2VA](https://huggingface.co/HikariDawn/CodecOPSD-H3-Ref2VA) · CodecOPSD · adapter/LoRA · created 2026-11-23
  CodecOPSD LoRA for MiniMax-H3 prunes redundant reference tokens with a video codec and uses on-policy self-distillation on the retained tokens. It accelerates reference-conditioned video generation.
  - Memory: Short-film denoising reported on one B200; no VRAM requirement stated.
  - Speed: Average 70% condition-token removal and 1.87x denoising speed-up; up to 8.4x with heavier reference conditions. Five-part short film: 768x1344, 737 frames total, 348.0 s denoising on one B200; step count unspecified.
  - Tasks: ref2va (omni-reference)
  - Licence declared: `minimax-h3-community-license-agreement`
- **new** · [HikariDawn/CodecOPSD-H3-Image](https://huggingface.co/HikariDawn/CodecOPSD-H3-Image) · CodecOPSD · adapter/LoRA · created 2026-11-23
  CodecOPSD LoRA for MiniMax-H3-Image prunes redundant reference tokens with a video codec and uses on-policy self-distillation on the retained tokens. It accelerates reference-conditioned image generation.
  - Speed: About 65% of reference tokens removed, about 2x faster denoising; hardware, resolution and step count unspecified.
  - Tasks: image
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **new** · [infosave/MiniMax-H3-Tiny-FewStep-cmf](https://huggingface.co/infosave/MiniMax-H3-Tiny-FewStep-cmf) · H3-Tiny · quantization/repack · created 2026-11-22
  One CMF bundle of the H3-Tiny 17B MeanFlow FewStep student for cortiq. It combines a 4-bit DiT, a 4-bit Qwen3-VL-4B encoder with ClipProj, video VAE and stereo audio decoder.
  - Memory: RTX 3060 12 GB: CUDA peak 10.5–11.4 GiB across listed tests; Vulkan peak 9.4 GiB. MacBook Air M4 24 GB: process resident memory 5.7 GB, rest memory-mapped.
  - Speed: RTX 3060 12 GB at 120 W, i9-11900K, CUDA: 512x288/39 frames T2VA takes 24.1 s at 4 steps or 30.4 s at 6; two references take 32.5/40.9 s. 768x448/73 frames/6 steps/two references: 144.7 s. Vulkan 512x288/39: 34.7 s (4, text) or 63.2 s (6, two refs). M4 Metal: 148/265 s for those latter settings. Times include written AVI.
  - Tasks: t2va, ref2va (omni-reference)
  - Licence declared: `minimax-h3-community`
- **new** · [H3-Tiny/MiniMax-H3-Tiny-ComfyUI](https://huggingface.co/H3-Tiny/MiniMax-H3-Tiny-ComfyUI) · H3-Tiny · quantization/repack · created 2026-11-21
  Single-file ComfyUI repacks of the H3-Tiny structurally pruned transformers for joint video and audio. Four model lines are supplied in BF16 and INT8, including a 17B few-step Ref2VA checkpoint that needs custom endpoint-conditioning nodes.
  - Memory: At 1344×768 and 243 frames on one H200, the card reports about 17 GB DiT VRAM with INT8 versus 33 GB in BF16; this is not total pipeline memory.
  - Speed: INT8 sampling is described as as fast as BF16 at 1344×768 and 243 frames on one H200; no duration or numerical speedup is given.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame), ref2va (omni-reference)
  - Licence declared: `minimax-h3-community-license`
- **new** · [hoidhxd/HyperFlow-H3-Flash-INT8-ComfyUI-Hybrid](https://huggingface.co/hoidhxd/HyperFlow-H3-Flash-INT8-ComfyUI-Hybrid) · HyperFlow / H3 Flash · merge · created 2026-11-20
  Community hybrid of HyperFlow Flash INT8 FL2VA and Ref2VA. Source blocks 25–49 adopt Ref2VA AdaLN modulation re-fitted to the FL2VA time embedder, while other INT8 weights stay unchanged.
  - Memory: RTX 5060 Ti 16 GB, system RAM 64 GB: peak VRAM 14.1–15.8 GB in listed tests; about 9.5 GB of weights streamed from system RAM.
  - Speed: RTX 5060 Ti 16 GB, 1344x768, 124 frames, 6 steps: dense T2V/FL2VA total 395/584 s; Sol sparse T2V/FL2VA/Ref2VA 301/284/262 s. HDD loading adds 80–90 s on first run.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame), ref2va (omni-reference)
  - Licence declared: `minimax-h3-community-license-agreement`
- **new** · [H3-Tiny/MiniMax-H3-Tiny-17B-Pruned-FL2VA](https://huggingface.co/H3-Tiny/MiniMax-H3-Tiny-17B-Pruned-FL2VA) · H3-Tiny · not stated · created 2026-11-20
  Training-free structured pruning of the H3 FL2VA transformer to 17.07B parameters. AdaLN rank is reduced to 8 and eight of 50 blocks are removed; this repository contains only the transformer.
  - Tasks: t2va, fl2va (first and last frame)
  - Licence declared: `minimax-h3-community-license`
- **new** · [ModelsLab/MiniMax-H3-Turbo-RL](https://huggingface.co/ModelsLab/MiniMax-H3-Turbo-RL) · LarryVRH Turbo · few-step LoRA · created 2026-11-19
  One LoRA file for MiniMax-H3 Ref2VA that stores larryvrh's Turbo LoRA V4 (8-step distillation) and a rank-64 LoRA trained by ModelsLab on top of it with online Flow-DPO as separate branches (rank 128 total). Recommended sampler E4a uses 10 forwards.
  - Speed: No wall-clock time. Recommended E4a sampler: 10 transformer forwards against 8 for plain Turbo V4 Euler; the card attributes almost all the measured gain to the sampler.
  - Tasks: ref2va (omni-reference)
  - Licence declared: `minimax-h3-community-license-agreement`
- **new** · [kabachuha/ReDiverse-MiniMax-H3-Comfy](https://huggingface.co/kabachuha/ReDiverse-MiniMax-H3-Comfy) · ReDiverse · quantization/repack · created 2026-11-19
  A ComfyUI conversion of the ReDiverse MiniMax-H3 LoRA intended to restore generation diversity after distillation. It is applied over the LightX2V four-step adapter, activated on the first step before regular sampling.
  - Licence declared: `minimax-h3-community-license-agreement`
- **new** · [kabachuha/ReDiverse-Pika-H3-Flex-Comfy](https://huggingface.co/kabachuha/ReDiverse-Pika-H3-Flex-Comfy) · ReDiverse · adapter/LoRA · created 2026-11-19
  ComfyUI-compatible conversion of the ReDiverse/ReDiverse-Pika-H3-Flex LoRA, applied on top of the Pika-Labs distilled adapter for MiniMax-H3 to restore generation diversity after distillation.
  - Licence declared: `minimax-h3-community-license-agreement`
- **new** · [H3-Tiny/MiniMax-H3-Tiny-14B-OKD-Ref2VA-v0.1](https://huggingface.co/H3-Tiny/MiniMax-H3-Tiny-14B-OKD-Ref2VA-v0.1) · H3-Tiny · full fine-tune · created 2026-11-19
  Structurally pruned MiniMax-H3 Ref2VA transformer (33B to 17B to 14B, 13.99B parameters): every block's FFN narrowed from 14336 to 9792 channels, then recovered by OKD distillation from the 33B teacher. Transformer only, diffusers layout; 50 sampling steps.
  - Tasks: ref2va (omni-reference)
  - Licence declared: `minimax-h3-community-license`
- **new** · [H3-Tiny/MiniMax-H3-Tiny-17B-Pruned-Ref2VA](https://huggingface.co/H3-Tiny/MiniMax-H3-Tiny-17B-Pruned-Ref2VA) · H3-Tiny · not stated · created 2026-11-19
  Training-free structured pruning of the H3 Ref2VA transformer to 17.07B parameters. AdaLN rank is reduced to 8 and eight of 50 blocks are removed; this repository contains only the transformer.
  - Tasks: ref2va (omni-reference)
  - Licence declared: `minimax-h3-community-license`
- **new** · [H3-Tiny/MiniMax-H3-Tiny-17B-FewStep-Ref2VA-v0.1](https://huggingface.co/H3-Tiny/MiniMax-H3-Tiny-17B-FewStep-Ref2VA-v0.1) · H3-Tiny · distilled few-step model · created 2026-11-19
  17.08B few-step distilled H3-Tiny Ref2VA transformer derived from a structurally pruned H3 model. It generates joint video and audio from text and reference images, with official H3 companion components loaded separately.
  - Tasks: ref2va (omni-reference)
  - Licence declared: `minimax-h3-community-license`
- **new** · [Kevin67456/minimax-h3-image-pdmd-2step](https://huggingface.co/Kevin67456/minimax-h3-image-pdmd-2step) · PDMD · quantization/repack · created 2026-11-18
  This repository packages the upstream pDMD 2-NFE LoRA for MiniMax-H3-Image in diffusers and ComfyUI layouts, together with a premerged ComfyUI checkpoint and a converted transformer. The card documents two-step image generation and optional same-model or in-context detail passes.
  - Memory: One H200 (141 GB), peak 84 GB for the P-H3-stack BF16 grids; heavyweight IC refinement peaks at 95 GB. ComfyUI tests use H200 with BF16 DiT and INT8 text encoder.
  - Speed: BF16/FA3 on one H200 at 4096×4096: stock 6 steps ~25.1 s, pDMD 2 steps ~17.4 s (1.4×); another grid reports ~17.7 s. Heavy IC refinement adds ~33 s. ComfyUI 2048² BF16 DiT/INT8 encoder: ~20 s. ZeroGPU RTX PRO 6000 FP8/Triton demo: ~4.6 s at 2048² including lightweight refinement, ~1-1.5 s for ~1 MP two-step previews.
  - Tasks: image
  - Licence declared: `apache-2.0`
- **new** · [Raretutor/MiniMax-H3-Dual-Turbo-Lora-ComfyUI](https://huggingface.co/Raretutor/MiniMax-H3-Dual-Turbo-Lora-ComfyUI) · Raretutor Dual Turbo · merge · created 2026-11-18
  A complementary pair of merged LoRA adapters combines LarryVRH Turbo, TaoMate-H3 and DMAD weights for few-step audio-video generation. Both files must be loaded together.
  - Tasks: t2va
  - Licence declared: `minimax-h3-community-license-agreement`
- **new** · [ReDiverse/ReDiverse-MiniMax-H3](https://huggingface.co/ReDiverse/ReDiverse-MiniMax-H3) · ReDiverse · not stated · created 2026-11-16
  The saved card contains only ERROR HTTP 401; its intended behavior cannot be read from this file.
  - Licence declared: `minimax-h3-community`
- **new** · [ReDiverse/ReDiverse-Pika-H3-Flex](https://huggingface.co/ReDiverse/ReDiverse-Pika-H3-Flex) · ReDiverse · not stated · created 2026-11-16
  The saved card contains only an HTTP 401 error, so its description cannot be read. API metadata identifies a Pika-H3-Flex adapter, but the card provides no verifiable model claims.
  - Licence declared: `minimax-h3-community`
- **new** · [BennyDaBall/HyperFlow-H3-Flash-NVFP4-ComfyUI](https://huggingface.co/BennyDaBall/HyperFlow-H3-Flash-NVFP4-ComfyUI) · HyperFlow / H3 Flash · quantization/repack · created 2026-11-15
  NVFP4 W4A4 ComfyUI conversions of both HyperFlow H3 Flash transformers, calibrated for text, keyframes and reference pictures. Dense block matrices are quantized while low-rank pairs and embedders retain their upstream values.
  - Memory: FP4 acceleration requires NVIDIA Blackwell (RTX 50 series, RTX PRO Blackwell or DGX Spark). Built on three RTX PRO 6000 Blackwell cards and one RTX 5090; timings use one RTX 5090. No peak VRAM or RAM requirement stated.
  - Speed: RTX 5090, ComfyUI 0.45.0, FL2VA 1344×768, 124 frames, Euler CFG 1, warm complete prompt including decode/save: 45.8 s at 6 steps, 36.6/55.7 s at 4/8. MAX SPEED with sparse attention and Sol INT8 VAE: 23.4/29.4/39.5 s at 4/6/8 steps. NVFP4 timings are single warm runs.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame), ref2va (omni-reference)
  - Licence declared: `minimax-h3-community-license-agreement`
- **new** · [S3ckn11g0r/CROWN-MiniMax-H3-HyperPDMD-HD-3-4Step-LoRA](https://huggingface.co/S3ckn11g0r/CROWN-MiniMax-H3-HyperPDMD-HD-3-4Step-LoRA) · CROWN HyperPDMD-HD · few-step LoRA · created 2026-11-14
  NineCrowns’ HyperPDMD-HD LoRA suite targets three- or four-step H3 generation with sharpness and quantization-error compensation across BF16, ConvRot INT8 and GGUF Q4_K_M. Separate FL2VA and Ref2VA adapters are supplied at compressed average rank 38 and full rank 64.
  - Memory: Claims <9 GiB VRAM with UnetLoaderGGUFAdvanced patch_dtype=target; recommends pruned INT8 for 16–24 GB and BF16 for workstation/cloud. Distillation used 8 NVIDIA B200 GPUs.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame), ref2va (omni-reference)
  - Licence declared: `apache-2.0`
- **new** · [moonbox-dev/hyperflow-h3-flash-GGUF](https://huggingface.co/moonbox-dev/hyperflow-h3-flash-GGUF) · HyperFlow / H3 Flash · quantization/repack · created 2026-11-12
  Moonbox mirrors four publisher-made HyperFlow H3 Flash FL2VA GGUF files unchanged apart from their names. Only the transformer is included; the card then reproduces upstream documentation covering additional formats and tasks.
  - Memory: Q4_K_M is stated to run on a 24 GB GPU. The reproduced upstream GGUF tests use 24/32 GB GPUs with 16 GB or more system RAM and --fast-disk on 16/32 GB PCs; 16 GB GPUs are unmeasured.
  - Speed: Reproduced upstream ComfyUI Q4_K_M benchmark, at 1344×768, 6 steps, ≥64 GB RAM: RTX 5090 takes 99/575 s for 5.2/15 s clips; RTX 4090 takes 157/830 s. These are upstream timings, not a separate mirror test.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame)
  - Licence declared: `minimax-h3-community-license`
- **new** · [moonbox-dev/hyperflow-h3-flash-ref2va-GGUF](https://huggingface.co/moonbox-dev/hyperflow-h3-flash-ref2va-GGUF) · HyperFlow / H3 Flash · quantization/repack · created 2026-11-12
  Moonbox mirrors four publisher-produced GGUF quantizations of the HyperFlow H3 Flash Ref2VA transformer, renamed but otherwise unchanged. The appended upstream card describes additional formats and tasks that are not included in this mirror.
  - Memory: Upstream GGUF tests use 24 GB and 32 GB RTX GPUs with 16 GB+ system RAM; 16 GB GPUs are not measured. On 16/32 GB RAM PCs, use --fast-disk.
  - Speed: Upstream Ref2VA GGUF, two images, match mode, 1344×768, 6 steps: 135/660 s on RTX 5090, 194/885 s on RTX 4090, 401/2059 s on RTX 3090 for 5.2/15 s clips. These are upstream measurements, not separate mirror tests.
  - Tasks: ref2va (omni-reference)
  - Licence declared: `minimax-h3-community-license`
- **new** · [Lakonik/pi-H3](https://huggingface.co/Lakonik/pi-H3) · pi-H3 · distilled few-step model · created 2026-11-12
  2-step and 4-step adapters of MiniMax H3 combining pi-Flow v2 few-step distillation with DWD (Decoding Without a Decoder), which predicts video frames directly at the last step so the VAE decoder is skipped. Version 1.5 improves image-to-video consistency and slightly reduces flicker over 1.0.
  - Speed: No timings given; the card calls it the fastest way to generate MiniMax H3 videos with synchronized audio (2 or 4 steps).
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame)
  - Licence declared: `minimax-h3-community-license-agreement`
- **new** · [johndpope/MiniMax-H3-MPEG-Diffusion](https://huggingface.co/johndpope/MiniMax-H3-MPEG-Diffusion) · MPEG-Diffusion for H3 · not stated · created 2026-11-12
  Research weights for two-track mixed-resolution sampling on the MiniMax H3 DiT: fitted K/V up-maps and region heads that give a full-resolution region (such as a face) while the rest renders at half resolution. The LoRA described by the method is not published.
  - Speed: 1.94 times the speed of full resolution on 22-frame 1344x768 video (RTX 5090).
  - Tasks: other (mixed-resolution video sampling; task coverage not stated)
  - Licence declared: `minimax-h3-community-license`
- **caught up** · [akhaliq/minimax-h3-image-pdmd-2step](https://huggingface.co/akhaliq/minimax-h3-image-pdmd-2step) · PDMD · merge · created 2026-11-10
  This repository applies the pDMD 2-NFE LoRA to MiniMax-H3-Image for two-evaluation image generation and editing up to native 16 MP. It supplies both LoRA layouts, a pre-merged ComfyUI checkpoint and a converted Diffusers transformer, plus optional detail-pass recipes.
  - Memory: Grid runs use one H200 141 GB with peak GPU memory 84 GB using the Pruna 4B encoder stack; the heavyweight IC refiner peaks at 95 GB. The demo uses a ZeroGPU RTX PRO 6000 slice.
  - Speed: At 4096x4096, bf16/FA3 on one H200: ~17.4 s at 2 steps versus ~25.1 s at the stock 6 steps (1.4x); IC refinement adds ~33 s. A separate grid reports ~17.7 s/image. ComfyUI at 2048² reports ~20 s on H200 with bf16 DiT/int8 encoder. The FP8/Triton demo reports ~4.6 s at 2048² including lightweight refinement and ~1–1.5 s for ~1 MP two-step previews.
  - Tasks: image
  - Licence declared: `apache-2.0`
- **caught up** · [BennyDaBall/HyperFlow-H3-Flash-INT8-ComfyUI](https://huggingface.co/BennyDaBall/HyperFlow-H3-Flash-INT8-ComfyUI) · HyperFlow / H3 Flash · quantization/repack · created 2026-11-07
  Third-party INT8 ConvRot quantization of HyperFlow H3 Flash for native ComfyUI kernels. The November 15 update replaces the original copied INT8 values with a new solve from the BF16 release and adds official HyperFlow Loader compatibility.
  - Memory: RTX 5090 32 GB, 64 GB system RAM tested; 23.6 GiB whole-GPU peak in the legacy run; weights require 15.9–16.3 GB.
  - Speed: 46.1 s mean warm end-to-end for 1344×768, 124 frames (5.2 s, 24 fps), audio, 6 steps, CFG 1, RTX 5090, CK attention, legacy patcher; about 38 s with sol-attn tau 1.25. Five seeds; cold start excluded.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame), ref2va (omni-reference)
  - Licence declared: `minimax-h3-community-license-agreement`
- **caught up** · [FastVideo/FastH3-Omni-Comfy](https://huggingface.co/FastVideo/FastH3-Omni-Comfy) · FastH3 family · quantization/repack · created 2026-10-20
  ComfyUI BF16 and INT8 ConvRot repacks of the final FastH3 Omni release for video and synchronized audio generation from ordered image, video and audio references. The repository also supplies compatible encoders and VAEs.
  - Memory: Accelerated NVFP4 text encoding requires Blackwell; BF16 or INT8 encoders are recommended for other devices. No VRAM amount for this package.
  - Tasks: ref2va (omni-reference), audio reference
  - Licence declared: `minimax-h3-community-license-agreement`
- **caught up** · [FastVideo/FastVideo-FastH3-Trim-Comfy](https://huggingface.co/FastVideo/FastVideo-FastH3-Trim-Comfy) · FastH3 family · quantization/repack · created 2026-10-06
  ComfyUI repack of experimental FastH3 Trim, with 42 transformer blocks and rank-16 timestep conditioning, sampled in eight steps. Four diffusion-model precisions are described alongside encoders and VAEs.
  - Memory: NVFP4: Blackwell RTX 50, RTX PRO 6000 or DGX Spark; FP8: Ada/RTX 40 or newer; INT8: recent NVIDIA. No VRAM capacity specified.
  - Tasks: t2va
  - Licence declared: `minimax-h3-community-license-agreement`
- **caught up** · [Wuli-art/MiniMax-H3-Turbo](https://huggingface.co/Wuli-art/MiniMax-H3-Turbo) · Wuli H3 Turbo · distilled few-step model · created 2026-09-23
  Wuli MiniMax-H3 Turbo provides four-, six- and eight-step T2VA/FL2VA and eight-step Ref2VA with joint audio. Six/eight-step releases are full transformers; the four-step release is an adapter with a backbone LoRA and fused video/audio output projections.
  - Memory: CUDA-enabled PyTorch required; Ref runtime enables CPU offload by default. No VRAM or RAM capacity is stated.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame), ref2va (omni-reference), audio reference
  - Licence declared: `minimax-h3-community-license-agreement`
- **caught up** · [Robert1212star/TaoMate-H3-3Step-ComfyUI](https://huggingface.co/Robert1212star/TaoMate-H3-3Step-ComfyUI) · TaoMate-H3 / TaoMate-HD · quantization/repack · created 2026-09-13
  Unofficial ComfyUI format conversions of two separate TaoMate H3 three-step LoRAs. The FL2VA checkpoint is converted from FP32 to BF16 with rank and matrix orientation preserved; no retraining or pruning is reported.
  - Tasks: fl2va (first and last frame)
  - Licence declared: `minimax-h3-community`
- **caught up** · [aptech0081/MiniMax-H3-PDD-ComfyUI](https://huggingface.co/aptech0081/MiniMax-H3-PDD-ComfyUI) · H3 Acc-LoRAs / PDD · quantization/repack · created 2026-08-26
  ComfyUI conversions of Alibaba PAI PDD acceleration weights, including standalone LoRAs and Ref2VA INT8 checkpoints with the trunk merged. With-heads variants embed 32 video and 32 audio heads for native loading.
  - Tasks: fl2va (first and last frame), ref2va (omni-reference)
  - Licence declared: `minimax-h3-community-license-agreement`
- **caught up** · [joyfox/MiniMax-H3-Turbo](https://huggingface.co/joyfox/MiniMax-H3-Turbo) · Joyfox H3 Turbo · few-step LoRA · created 2026-08-10
  Four-step joint audio-video acceleration LoRA for the ComfyUI BF16 H3 FL2VA model, supporting text, first-frame and optional last-frame conditioning. The card also documents a compatibility node for an audio regression in ComfyUI v0.31.0.
  - Speed: 175–180 s in three comparisons, 10-second video, approximately 0.9 MP/frame, 4 steps, strength 1.0; hardware unspecified. All comparison arms also use four steps.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame)
  - Licence declared: `none declared`
- **caught up** · [Kijai/MiniMax-H3_comfy](https://huggingface.co/Kijai/MiniMax-H3_comfy) · TurboH3 FL2VA-I2VA · quantization/repack · created 2026-08-07
  Brief collection card describes TurboH3-FL2VA-I2VA converted and pruned to ComfyUI INT8 ConvRot, and links a LightX2V distillation LoRA. It supplies four-step settings for the TurboH3 conversion.
  - Tasks: fl2va (first and last frame), i2va (first frame)
  - Licence declared: `none declared`
- **caught up** · [silveroxides/MiniMax-H3_tests](https://huggingface.co/silveroxides/MiniMax-H3_tests) · Silveroxides H3 experiments · few-step LoRA · created 2026-08-07
  An experiment repository whose short card points to current full and pruned turbo LoRAs in silver_official_releases. It says v2 adds inference-optimized attention configuration layers and needs no attention-backend patcher.
  - Licence declared: `none declared`
- **caught up** · [Abiray/MiniMax-H3-Turbo-Lora-Pruned-ComfyUI](https://huggingface.co/Abiray/MiniMax-H3-Turbo-Lora-Pruned-ComfyUI) · LarryVRH Turbo · few-step LoRA · created 2026-08-06
  Pruned and reformatted ComfyUI version of LarryVRH’s H3 Turbo LoRA, intended for pruned or curve-form H3 checkpoints. It uses standard LoRA loading for accelerated video with synchronized 32 kHz stereo audio.
  - Tasks: t2va, i2va (first frame), video edit
  - Licence declared: `minimax-h3-community-license-agreement`
- **caught up** · [t8star/minimax-h3-4step-turbo-loras-comfyui-exp](https://huggingface.co/t8star/minimax-h3-4step-turbo-loras-comfyui-exp) · LarryVRH Turbo · few-step LoRA · created 2026-08-06
  ComfyUI adaptation of LarryVRH’s H3 Turbo LoRA. The short card reports audio clipping at four steps and recommends 8–10 steps or the author’s dual-clock sampler.
  - Tasks: fl2va (first and last frame)
  - Licence declared: `none declared`

## Quantization and ports

New families: **AXERA AX8860 port**, **H3 ncnn Vulkan**, **MiniMax H3 Duo for AI Pod**, **MiniMini-H3**.

- **new** · [OrientLuna/MiniMini-H3-FL2VA](https://huggingface.co/OrientLuna/MiniMini-H3-FL2VA) · MiniMini-H3 · quantization/repack · created 2026-12-04
  MiniMini-H3-FL2VA v1.0 combines mixed W3A8/W4A8 quantization and rank-32 SVDQuant residuals with motion distillation. It retains all 50 blocks, full FFN width and attention heads in an OrbitX2V-specific checkpoint.
  - Memory: Targets 12–16 GiB consumer GPUs; RTX 4090 tests peak at 12.10–12.16 GiB with all blocks resident. Streaming options provided for lower budgets.
  - Speed: RTX 4090, 1024x576, 124 frames, 20 steps: denoising 147.42–161.25 s across four scenes, versus 139.80–152.39 s for official INT8 with keep=24. Card states about 5–15% slower.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame)
  - Licence declared: `minimax-h3-community-license-agreement`
- **new** · [sfumato-ai/MiniMax-H3-NVFP4](https://huggingface.co/sfumato-ai/MiniMax-H3-NVFP4) · NVFP4, INT4 and INT8 ConvRot · quantization/repack · created 2026-12-02
  Pre-calibrated native Blackwell NVFP4 weights (12.83 GB per file) of the MiniMax-H3 diffusion transformer for Ref2VA, FL2VA and MiniMax-H3-Image, built by Sfumato for its tela engine. Blackwell GPUs only.
  - Memory: Peak VRAM 16.2 to 16.4 GiB for Ref2VA swaps (RTX PRO 6000) and 14.1 to 14.3 GiB for H3-Image at 16.82 MP; the card's 4090 comparison columns (W4A8, 6 GB Stream) belong to other formats.
  - Speed: DiT time 17.5 to 18.2 s on 3 s Ref2VA swaps (RTX PRO 6000, sm_120) against 20.6 s for the 21 GB INT8 reference; 7.3 to 8.2 s DiT for a 16.82 MP still.
  - Tasks: t2va, fl2va (first and last frame), ref2va (omni-reference), image
  - Licence declared: `minimax-h3-license`
- **new** · [AXERA-TECH/MiniMax-H3-AX8860](https://huggingface.co/AXERA-TECH/MiniMax-H3-AX8860) · AXERA AX8860 port · quantization/repack · created 2026-11-30
  An AX8860 port of MiniMax-H3 runs the text encoder, vision encoder, DiT and both VAEs on the NPU with fixed four-step distilled sampling. Separate complete directories serve text/keyframe and reference-image generation, using a C++ CLI, HTTP server and web interface.
  - Memory: AX8860 SDK 0.6.0, four NPU cores. Resident NPU memory about 29.5 GiB; at 768p 16:9 for 5 s, peaks are 39.0 GiB text, 42.0 GiB first-frame, 41.4 GiB one reference. System process peak about 1.1 GiB at 768p; lower-resolution NPU peaks 31 to 36 GiB.
  - Speed: AX8860, 4 NPU cores, 4 steps, first request: 1344×768 5 s/124 frames takes 520 s text-to-video, 576 s first-frame, 575 s one reference. Text at 360p/240p takes 39/19 s for 3 s and 59/33 s for 5 s. Startup about 26 s.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame), ref2va (omni-reference)
  - Licence declared: `other`
- **new** · [sfumato-ai/MiniMax-H3-INT4](https://huggingface.co/sfumato-ai/MiniMax-H3-INT4) · NVFP4, INT4 and INT8 ConvRot · quantization/repack · created 2026-11-29
  Calibrated W4A8 DiT packages for H3 Ref2VA, FL2VA and H3-Image, intended for the tela C++ runtime. Calibration combines audio/video Hessians, SmoothQuant, a rank-32 BF16 branch and Hadamard GPTQ.
  - Memory: CUDA RTX 30/40-series and Blackwell. W4A8 on RTX 4090: Ref2VA swaps peak at 15.3–17.1 GiB; 3552×4736 stills at 13.3 GiB. A 6 GB streaming budget is demonstrated.
  - Speed: RTX 4090 W4A8 DiT timings: 73.8 s for 5.17 s/124 frames at 736×1312; 33.6 s for 3 s/73 frames at 736×1312; 34.4 s at 1120×864 and 41.7 s at 1280×736 for 3 s clips. Steps are unspecified; these are DiT times, not end-to-end.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame), ref2va (omni-reference), video edit, image
  - Licence declared: `minimax-h3-license`
- **new** · [nvidia/MiniMax-H3-NVFP4](https://huggingface.co/nvidia/MiniMax-H3-NVFP4) · NVFP4, INT4 and INT8 ConvRot · quantization/repack · created 2026-11-25
  NVIDIA’s Model Optimizer NVFP4 conversion of the MiniMax-H3 T2VA pipeline in diffusers format. It quantizes 248 attention and feed-forward linear layers while retaining sensitive layers and AdaLN in higher precision; text encoder, VAEs and schedulers are unchanged, and FL2VA/Ref2VA variants are excluded.
  - Memory: Linux and NVIDIA Blackwell B300/GB300 are listed; tests use GB300 and TensorRT-LLM. No peak VRAM or RAM figure is given.
  - Tasks: t2va
  - Licence declared: `nvidia-open-model-agreement`
- **new** · [AbstractFramework/minimax-h3-8bit](https://huggingface.co/AbstractFramework/minimax-h3-8bit) · MLX ports (Apple silicon) · quantization/repack · created 2026-11-22
  The saved card contains only ERROR HTTP 401; no model description can be read from it.
  - Licence declared: `minimax-h3-community-license-agreement`
- **new** · [nihui-szyl/h3-ncnn](https://huggingface.co/nihui-szyl/h3-ncnn) · H3 ncnn Vulkan · quantization/repack · created 2026-11-19
  Converted MiniMax H3 graphs, weights and tokenizer data for h3-ncnn-vulkan support text, keyframes and multimodal reference conditioning with stereo audio. The release includes portable BF16 modulation banks and optional pi-H3 banks for two- and four-step VAE adapters.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame), ref2va (omni-reference), audio reference
  - Licence declared: `minimax-h3-community-license`
- **new** · [yichengup/minimax_h3-tyc-zs05-ltxqnorm-int8-convrot](https://huggingface.co/yichengup/minimax_h3-tyc-zs05-ltxqnorm-int8-convrot) · NVFP4, INT4 and INT8 ConvRot · quantization/repack · created 2026-11-12
  Single-file INT8 ConvRot ComfyUI variant of the official pruned H3 release, tuned by Yicheng without retraining. The card targets stronger fast motion and warns of tearing, blending and nearby-object drift.
  - Tasks: i2va (first frame)
  - Licence declared: `minimax-h3-community-license`
- **new** · [manateelazycat/MiniMax-H3-Duo-AIPod](https://huggingface.co/manateelazycat/MiniMax-H3-Duo-AIPod) · MiniMax H3 Duo for AI Pod · not stated · created 2026-11-12
  Deployment package of MiniMax-H3 for the AI Pod app store: a dual-machine sequence-parallel port to two Jetson AGX Thor linked by four 25 Gbps optical ports, exposed through an HTTP video-generation API. Chinese card; current version 0.2.1 with AI Pod/Agent 2.3.304.
  - Memory: Two Jetson AGX Thor machines; no memory figure on the card.
  - Speed: Median full generation 39.14 s, of which 20-step sampling 33.70 s, for 832x480, 56 frames at 24 fps (about 2.33 s of video); the final installed package reports a median of 37.77 s (sampling 33.38 s). First request on an empty CUDA cache took 222.66 s.
  - Tasks: t2va
  - Licence declared: `minimax-h3-community-license`
- **caught up** · [coolthor/MiniMax-H3-pruned-NVFP4](https://huggingface.co/coolthor/MiniMax-H3-pruned-NVFP4) · NVFP4, INT4 and INT8 ConvRot · quantization/repack · created 2026-08-04
  The saved card is unavailable: it contains only an HTTP 401 error. API metadata identifies a quantized MiniMax-H3 repository, but card-level usage and performance claims cannot be recorded.
  - Licence declared: `minimax-h3-community-license-agreement`
- **caught up** · [molbal/MiniMax-H3-GGUF](https://huggingface.co/molbal/MiniMax-H3-GGUF) · GGUF quantizations · quantization/repack · created 2026-08-03
  GGUF quantizations of MiniMax H3 FL2VA and Ref2VA with standard and custom quantization formats. The card says FL2VA is pruned to FP8 before GGUF conversion and that Q8_CR/U16G require the publisher’s ComfyUI-GGUF fork.
  - Memory: U16G is described as sized for 16 GB VRAM cards; no total pipeline memory or RAM measurement.
  - Speed: U16G is claimed faster than Q4_0 on the card’s ambiguously written 16GB> VRAM cards; no GPU model, timing or generation settings accompany the claim.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame), ref2va (omni-reference), audio reference
  - Licence declared: `minimax-h3-community-license-agreement`
- **caught up** · [Abiray/MiniMax-H3-GGUF](https://huggingface.co/Abiray/MiniMax-H3-GGUF) · GGUF quantizations · quantization/repack · created 2026-08-03
  GGUF quantizations of the H3 FL2VA and Ref2VA base models with text encoders and audio/video VAEs. The card describes first/last-frame and multimodal reference inputs, 4–15-second output and native stereo audio.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame), ref2va (omni-reference), audio reference
  - Licence declared: `minimax-h3-community-license-agreement`
- **caught up** · [lilcheaty/MiniMax-H3-NVFP4](https://huggingface.co/lilcheaty/MiniMax-H3-NVFP4) · NVFP4, INT4 and INT8 ConvRot · quantization/repack · created 2026-08-03
  NVFP4 quantizations of MiniMax-H3 FL2VA and Ref2VA for ComfyUI, derived from Comfy-Org repacks. The repository includes pruned and unpruned diffusion models plus mirrored mixed-precision weights, an encoder and VAEs.
  - Memory: Native NVFP4 requires Blackwell. Pruned DiT staged memory is 11,944 MB; card suggests RTX 5090 32 GB with encoder CPU offload. On RTX PRO 6000 96 GB, 362 frames at 1152x640 or 768x960 passed, but 1344x768 was hard-killed; 1344x768 is stated safe at 124 frames.
  - Speed: RTX PRO 6000 Blackwell 96 GB, ComfyUI 0.30.0, Ref2VA, 864x480, 39 frames, 20 steps, res_multistep/beta: pruned NVFP4 1.90 s/iteration versus 2.17 for INT8 (12.4% less sampling time). These measurements predate the single-pass rebuild and have not been repeated. At 362 frames/20 steps the card reports 29.51 s/iteration at 768x960 and 28.73 at 1152x640.
  - Tasks: i2va (first frame), fl2va (first and last frame), ref2va (omni-reference), audio reference
  - Licence declared: `minimax-h3-community-license-agreement`
- **caught up** · [Merserk/MiniMax-H3-INT4-ConvRot](https://huggingface.co/Merserk/MiniMax-H3-INT4-ConvRot) · NVFP4, INT4 and INT8 ConvRot · quantization/repack · created 2026-08-03
  INT4 ConvRot community conversions of MiniMax H3 for ComfyUI, with full and pruned FL2VA and Ref2VA checkpoints and an INT4 text encoder. The card recommends pruned checkpoints and offloading for 12 GB GPUs.
  - Memory: For 12 GB GPUs, start with a pruned checkpoint and ComfyUI offloading; 32 GB+ system RAM and a fast NVMe SSD are recommended.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame), ref2va (omni-reference), audio reference
  - Licence declared: `minimax-h3-community-license`

## Control, streaming and world models

New families: **H3 Seamless Chain**, **H3 Long Videos**, **LynnReal Hand**, **ViewNeXt**.

- **new** · [Journey9ni/ViewNeXt](https://huggingface.co/Journey9ni/ViewNeXt) · ViewNeXt · control adapter · created 2026-12-03
  ViewNeXt synthesises novel views from one or a few posed scene images. Its adapters produce sparse target-camera images or videos following a camera trajectory; a PDMD-distilled variant supports six-step video sampling.
  - Tasks: image, other
  - Licence declared: `apache-2.0`
- **new** · [akhaliq/MiniMax-H3-Image-Fun-Controlnet-Union-2.0](https://huggingface.co/akhaliq/MiniMax-H3-Image-Fun-Controlnet-Union-2.0) · Fun ControlNet-Union · control adapter · created 2026-11-17
  Community package of H3-Image and Fun ControlNet-Union 2.0 with validation scripts. Its working controls use the H3 video model; the card explicitly reports failure to steer the six-step H3-Image model, and uses repeated video frames for still-image control.
  - Memory: One H200 used for official-demo reproduction; no minimum VRAM or RAM specified.
  - Speed: Repeated 22-frame still control: about 8 min on H200; all nine demos about 1 hour including downloads. Demos use 40 steps and 704×1280 budget at 24 fps.
  - Tasks: video edit, image
  - Licence declared: `minimax-h3-community-license-agreement`
- **new** · [shaohao011/LynnReal-Hand-Base-1.0](https://huggingface.co/shaohao011/LynnReal-Hand-Base-1.0) · LynnReal Hand · world-model checkpoint · created 2026-11-15
  Hand-controlled video world model using an initial image, text, aligned hand-motion video and camera poses. Its sampling-specialized 33B backbone performs bidirectional full-sequence generation with packaged AdaLN tables tied to one schedule.
  - Memory: CUDA Hopper GPU with FlashAttention-3 required; reference setup uses one H200. Linux, Python 3.10, PyTorch 2.9.1 CUDA 12.8.
  - Tasks: i2va (first frame), other
  - Licence declared: `minimax-h3-community`
- **caught up** · [Smite79/MiniMax-H3-Longvideos](https://huggingface.co/Smite79/MiniMax-H3-Longvideos) · H3 Long Videos · not stated · created 2026-08-14
  A ComfyUI node pack creates long MiniMax-H3 videos with audio from a paragraph-based story, continuing each shot from the previous last frame. It uses character references, Whisper dialogue checks, retries and local repairs, and colour matching across shots.
  - Tasks: t2va, i2va (first frame), ref2va (omni-reference)
  - Licence declared: `gpl-3.0`
- **caught up** · [joeygambino/MiniMax-H3-Multishot-Workflow](https://huggingface.co/joeygambino/MiniMax-H3-Multishot-Workflow) · H3 Seamless Chain · not stated · created 2026-08-04
  A ComfyUI node pack and workflows chain MiniMax-H3 clips into a continuous video with audio. Version 2.7.0 adds per-subject voice references, fixes boundary-plate chaining and adds a post-chain texture and colour leveller; this repository contains no model weights.
  - Memory: Defaults target 16–24 GB GPUs. GGUF guide: Q8_0 for 32 GB, Q5_1 for 24–32 GB, Q4_0 for 16 GB. low_ram_master streams completed shots to disk and keeps peak host RAM near two shots; the remote encoder moves 15+ GB off the render card.
  - Speed: The card reports roughly 2-second full-resolution draft decoding with the 9 MB TAE, versus about one minute per shot with the real VAE. It reports 14–29% time savings for some caches, with visible distortion of people; hardware and full benchmark conditions are not given for these claims.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame), ref2va (omni-reference), audio reference
  - Licence declared: `apache-2.0`

## Editing: people, regeneration, propagation

New families: **MTVEdit-H3**, **People and Vehicle Removal**, **UntMods FaceSwap**, **Aptech H3 Character Swap**, **H3 Re-Time**, **ReFrameVideo**, **MATLOW Variable Clock**, **H3Remover**.

- **new** · [aptech0081/h3_ref_char_replace_v1](https://huggingface.co/aptech0081/h3_ref_char_replace_v1) · Aptech H3 Character Swap · adapter/LoRA · created 2026-11-30
  A MiniMax H3 Ref2VA LoRA replaces one or two people in a short source video with reference characters while following the scene, camera, motion and sound. Version 1.1 ships a full adapter and a smaller Frobenius-rank-reduced version with softer output.
  - Tasks: ref2va (omni-reference), video edit, audio reference
  - Licence declared: `minimax-h3-community-license-agreement`
- **new** · [Alex240z/H3-Re-Time-v1](https://huggingface.co/Alex240z/H3-Re-Time-v1) · H3 Re-Time · adapter/LoRA · created 2026-11-26
  A rank-16 FL2VA LoRA adapts H3 to temporally uncompressed single-frame image-VAE latents for rolling-window video restoration. It targets attention, AdaLN and MLP blocks while excluding final-layer weights for compatibility with PDD/turbo adapters.
  - Tasks: video edit
  - Licence declared: `other`
- **new** · [MATLOWAI/MiniMax-H3-Variable-Clock](https://huggingface.co/MATLOWAI/MiniMax-H3-Variable-Clock) · MATLOW Variable Clock · adapter/LoRA · created 2026-11-26
  Experimental rank-16 LoRAs and workflows give H3 a variable temporal clock for slow motion and video retiming. The Stage-2 K=3 release combines two-pass denoising with optional damped RYS looping and dedicated LoRAs, alongside legacy K=2 models.
  - Memory: Legacy training: one RTX PRO 6000; no inference VRAM or RAM requirement stated.
  - Speed: Legacy Pika Stage-2 workflow: 90 s on an unspecified test machine; source frames 20–92, inject 0.45, last three Pika knots. This is not a K=3 timing.
  - Tasks: t2va, video edit
  - Licence declared: `mit`
- **new** · [akatz-ai/MiniMax-H3-Image-Character-Swap-LoRA](https://huggingface.co/akatz-ai/MiniMax-H3-Image-Character-Swap-LoRA) · akatz-ai Character Swap and Person Remover · dataset-derived LoRA · created 2026-11-20
  Rank-16 H3 Image LoRA for replacing a person with a character from a reference sheet while retaining source pose, framing and lighting. The final training stage used 140 paired edits and 18 separate validation examples.
  - Memory: Tested in ComfyUI 0.45.0 on RTX 4090 with dynamic VRAM; no capacity requirement stated.
  - Tasks: image
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **new** · [lovartai/MTVEdit-H3](https://huggingface.co/lovartai/MTVEdit-H3) · MTVEdit-H3 · adapter/LoRA · created 2026-11-20
  MTVEdit-H3 is a Ref2VA LoRA trained to reduce visual and audio degradation across successive instruction-based video edits. The card separates DiT editing loss from VAE reconstruction loss and recommends a separate H3-MT-VAE for workflows that repeatedly decode and re-encode.
  - Tasks: ref2va (omni-reference), video edit
  - Licence declared: `minimax-h3-community-license-agreement`
- **new** · [VoidEclipseAI/MiniMax-H3-ReFrame-VideoInpainting-LoRA](https://huggingface.co/VoidEclipseAI/MiniMax-H3-ReFrame-VideoInpainting-LoRA) · ReFrameVideo · adapter/LoRA · created 2026-11-18
  ReFrameVideo is a Ref2VA LoRA that regenerates rough video edits, filling RGB-128 grey gaps and blending moved subjects. A companion layer-based editor prepares the rough cut, redraw mask, references and prompt; a clean first-frame reference is optional.
  - Memory: RTX 4090 is used for the reported generation time; no numeric VRAM requirement is stated.
  - Speed: Roughly 4-5 minutes for a ~5 s clip on RTX 4090 at 768p, 6 steps with the recommended Pika speed-up LoRA.
  - Tasks: video edit, ref2va (omni-reference)
  - Licence declared: `minimax-h3-community-license-agreement`
- **new** · [chenkangjie1123/H3Remover](https://huggingface.co/chenkangjie1123/H3Remover) · H3Remover · not stated · created 2026-11-18
  The saved card contains only an HTTP 401 error; no model description can be read from it. API metadata separately identifies a gated H3 adapter with video-object-removal tags.
  - Licence declared: `minimax-h3-community-license-agreement`
- **new** · [jialidddh/MiniMax-H3-People-Vehicle-Removal-LoRA](https://huggingface.co/jialidddh/MiniMax-H3-People-Vehicle-Removal-LoRA) · People and Vehicle Removal · adapter/LoRA · created 2026-11-15
  A MiniMax-H3 Ref2VA LoRA removes people and vehicles from perspective and 360-degree panoramic scenes using temporally ordered image references. Training combines panoramic reconstruction and perspective removal pairs, without paired panoramic removal targets.
  - Tasks: ref2va (omni-reference), video edit
  - Licence declared: `minimax-h3-community-license-agreement`
- **caught up** · [Viggle/Viggle-Image-Swap](https://huggingface.co/Viggle/Viggle-Image-Swap) · Viggle models · adapter/LoRA · created 2026-10-27
  Rank-256 LoRA for Qwen/Qwen-Image-2.1 that replaces each person in a picture with a character from a character sheet, keeping pose, expression, framing, background and lighting. Samples in 6 steps without CFG, or with an optional Turbo hand-over (2 + 6 steps).
  - Memory: Measured on one B200: 46 GB peak (55 GB, 51.3 GiB, with `--turbo`).
  - Speed: About 2.2 s per image (1344x768 output, one sheet, bf16, B200, models loaded); about 4.1 s with `--turbo`.
  - Tasks: image
  - Licence declared: `qwen-research`
- **caught up** · [UntMods/FaceSwap_MiniMaxH3_REF2VA](https://huggingface.co/UntMods/FaceSwap_MiniMaxH3_REF2VA) · UntMods FaceSwap · adapter/LoRA · created 2026-09-15
  A pruned MiniMax H3 Ref2VA LoRA replaces the face identity in a reference video with reference identities. The card mentions a shared CRT-Nodes workflow and a Faceswap trigger.
  - Tasks: ref2va (omni-reference), video edit
  - Licence declared: `apache-2.0`
- **caught up** · [drbaph/Viggle-Animate-ComfyUI](https://huggingface.co/drbaph/Viggle-Animate-ComfyUI) · Viggle models · quantization/repack · created 2026-09-05
  ComfyUI conversions of Viggle-Animate for replacing a person in a driving video using one reference still. Conditioning uses a frozen embedding instead of a text encoder, with a DMD2 four-step sampler.
  - Tasks: video edit
  - Licence declared: `minimax-h3-community-license`

## Style, camera and motion LoRAs

New families: **Ashmotv Style Transfer**, **STUDIO 1939**, **EllaPriest45 Civitai archive**, **Alvdansen keyframe animation**, **SexGod1979 fine-tunes and LoRAs**, **malcolmrey per-subject LoRAs**, **SOLRICKS 3D animation style**, **T8star Sulphur MLP LoRAs**, **Playtime-AI LoRAs**, **H3 AnimateDiff motion**, **Better human motion**, **Hearmeman anatomy and motion LoRAs**, **Cinematic Multishot Coverage**, **Rzgar motion enhancer**, **MATLOWAI ORB360 and CardSpin**, **Waryusya style**.

- **new** · [t8star/Minimax-H3-Sulphur3-MLP-Loars-Comfy](https://huggingface.co/t8star/Minimax-H3-Sulphur3-MLP-Loars-Comfy) · T8star Sulphur MLP LoRAs · adapter/LoRA · created 2026-12-03
  Independent MLP/FFN-only conversions of existing H3 LoRAs for Sulphur-3 in ComfyUI, without retraining. Original-rank and adaptive SVD variants capped at rank 8 remove non-MLP patches as a compatibility experiment.
  - Tasks: i2va (first frame)
  - Licence declared: `per-file-upstream-terms`
- **new** · [Ashmotv/H3-Style-Transfer-LoRA](https://huggingface.co/Ashmotv/H3-Style-Transfer-LoRA) · Ashmotv Style Transfer · adapter/LoRA · created 2026-11-25
  Ref2VA style-transfer LoRAs generate a new video from a content prompt and an image or video style reference. The repository includes two main adapters, two rank-concatenated experimental merges and two v3 test checkpoints.
  - Memory: Training recipe mentions an H100; no inference VRAM/RAM requirement.
  - Tasks: ref2va (omni-reference)
  - Licence declared: `minimax-community-license`
- **new** · [kentskooking/MiniMax-H3-AnimateDiff-LoRAs](https://huggingface.co/kentskooking/MiniMax-H3-AnimateDiff-LoRAs) · H3 AnimateDiff motion · adapter/LoRA · created 2026-11-22
  Two rank-16 motion LoRAs for H3 FL2VA provide endpoint-conditioned motion and single-image looping motion. Both can run with an empty prompt and with or without a Turbo LoRA.
  - Tasks: i2va (first frame), fl2va (first and last frame)
  - Licence declared: `none declared`
- **new** · [waryusya/waryusya_MiniMaxH3](https://huggingface.co/waryusya/waryusya_MiniMaxH3) · Waryusya style · adapter/LoRA · created 2026-11-19
  MiniMax-H3 anime and illustration style LoRA built around bold linework and character/kemono/boy aesthetics. Separate image and video variants include files with audio weight layers removed.
  - Tasks: image, t2va, i2va (first frame)
  - Licence declared: `apache-2.0`
- **new** · [JOKER141/H3-Dance-LoRA_Beat-Sync-Concept-Slider](https://huggingface.co/JOKER141/H3-Dance-LoRA_Beat-Sync-Concept-Slider) · Action LoRAs and sliders · adapter/LoRA · created 2026-11-17
  Two stackable MiniMax-H3 adapters target dance choreography and beat-synchronised motion. The choreography LoRA addresses body movement and hand poses; the concept slider adjusts sharp beat accents versus smooth movement.
  - Tasks: other
  - Licence declared: `minimax-h3-community-license`
- **caught up** · [MATLOWAI/MiniMax-H3-ORB360-CardSpin](https://huggingface.co/MATLOWAI/MiniMax-H3-ORB360-CardSpin) · MATLOWAI ORB360 and CardSpin · adapter/LoRA · created 2026-09-28
  Rank-32 Ref2VA LoRAs generate clockwise 360-degree orbits around a frozen subject or rotate the source photograph as a thin card. ORB360 step 1500 is recommended for orbit detail; both CardSpin versions soften the image.
  - Memory: Training used one NVIDIA RTX PRO 6000 (96 GB); inference memory is not stated.
  - Tasks: ref2va (omni-reference)
  - Licence declared: `minimax-h3-community-license-agreement`
- **caught up** · [SOLRICKS/3D-Animation-Style-MiniMax-H3](https://huggingface.co/SOLRICKS/3D-Animation-Style-MiniMax-H3) · SOLRICKS 3D animation style · adapter/LoRA · created 2026-09-27
  The saved card is empty (the fetch returned an HTTP 401 error text). From the API: one rank-16 LoRA file, 3dsrx_minimax_h3_rank16-step00001250.safetensors, tagged 3d-animation, text-to-video and image-to-video, with base_model MiniMaxAI/MiniMax-H3.
  - Tasks: t2va, i2va (first frame)
  - Licence declared: `minimax-h3-community-license-agreement`
- **caught up** · [Playtime-AI/Minimax_H3-Age_Slider](https://huggingface.co/Playtime-AI/Minimax_H3-Age_Slider) · Playtime-AI LoRAs · not stated · created 2026-09-10
  Very short card announcing an untested experimental Ref2VA version, with an age-slider demonstration video. It gives no architecture, strength range or explanation of the other files.
  - Tasks: ref2va (omni-reference)
  - Licence declared: `apache-2.0`
- **caught up** · [SexGod1979/NaughtyTimes-MiniMax-H3](https://huggingface.co/SexGod1979/NaughtyTimes-MiniMax-H3) · SexGod1979 fine-tunes and LoRAs · adapter/LoRA · created 2026-09-07
  Rank-64 NSFW LoRA trained on the unpruned H3 FL2VA base with a 50/50 T2V/I2V mix. The author prefers the unpruned adapter because training included AdaLN projections removed from pruned models.
  - Tasks: t2va, i2va (first frame)
  - Licence declared: `apache-2.0`
  - *presented as uncensored or adult*
- **caught up** · [malcolmrey/minimaxh3](https://huggingface.co/malcolmrey/minimaxh3) · malcolmrey per-subject LoRAs · adapter/LoRA · created 2026-09-05
  The card has no text (front matter with an Apache-2.0 licence only). The API lists many small per-subject files named minimaxh3_<name>_v1_reflora.safetensors (about 0.15 GB each) and minimaxh3_<name>_v1_refmod.safetensors (near-empty), about 146 GB in all.
  - Licence declared: `apache-2.0`
- **caught up** · [rzgar/minimax-h3_fl2v_8Step_motion_enhancer](https://huggingface.co/rzgar/minimax-h3_fl2v_8Step_motion_enhancer) · Rzgar motion enhancer · few-step LoRA · created 2026-09-04
  A MiniMax-H3 motion and anatomy LoRA built on the LightX2V eight-step LoRA, focused on adult content. The body describes the eight-step version and also links a four-step file without further settings.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame)
  - Licence declared: `apache-2.0`
  - *presented as uncensored or adult*
- **caught up** · [vpakarinen/better-human-motion-h3-lora](https://huggingface.co/vpakarinen/better-human-motion-h3-lora) · Better human motion · adapter/LoRA · created 2026-09-02
  A MiniMax H3 T2V/I2V LoRA presented as improving realistic human movement and temporal consistency. The short card gives strength, resolution and step recommendations and links one demonstration video.
  - Tasks: t2va, i2va (first frame)
  - Licence declared: `apache-2.0`
- **caught up** · [JOKER141/MiniMax-H3-Combat-Base-V2](https://huggingface.co/JOKER141/MiniMax-H3-Combat-Base-V2) · Action LoRAs and sliders · adapter/LoRA · created 2026-09-01
  Combat Base V2 is a motion LoRA for combat and dialogue scenes, targeting continuity, hit reactions, spatial movement and body performance. The card also describes general and one-versus-many combat-director workflows and requires explicit choreography in the prompt.
  - Tasks: other
  - Licence declared: `minimax-h3-community-license`
- **caught up** · [JOKER141/MiniMax-H3-General-Motion-Continuity-Repair](https://huggingface.co/JOKER141/MiniMax-H3-General-Motion-Continuity-Repair) · Action LoRAs and sliders · adapter/LoRA · created 2026-09-01
  General-purpose motion-support LoRA (not combat-only) that targets brief motion failures in MiniMax-H3 clips: unwanted slow motion, missing transitions, odd limb paths, flips and spins. Trained on 100 hand-screened clips; the card describes V1 and V2. Bilingual English and Chinese card.
  - Tasks: other (motion continuity repair for dynamic scenes; the card does not list H3 tasks)
  - Licence declared: `minimax-h3-community-license`
- **caught up** · [Jojocodex/wushu-action-v7-minimax-h3-fl2va-ref2va-lora](https://huggingface.co/Jojocodex/wushu-action-v7-minimax-h3-fl2va-ref2va-lora) · Spatial and camera LoRAs (Jojocodex) · adapter/LoRA · created 2026-08-30
  Wushu action LoRAs for MiniMax H3, with a v7 E3 model trained on 924 selected martial-arts clips using the unpruned INT8 ConvRot DiT and BF16 text encoder. A separate v8 section describes training on three-view human-model animations, with reduced realism and a tendency toward white figures on black backgrounds.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame)
  - Licence declared: `other`
- **caught up** · [Playtime-AI/Minimax_H3-Megan_Fox](https://huggingface.co/Playtime-AI/Minimax_H3-Megan_Fox) · Playtime-AI LoRAs · not stated · created 2026-08-29
  The saved card contains a video embed and front matter only. It does not explain the repository’s model type, training, tasks or settings.
  - Licence declared: `apache-2.0`
- **caught up** · [lovis93/studio-1939-old-animation-lora-minimax-h3](https://huggingface.co/lovis93/studio-1939-old-animation-lora-minimax-h3) · STUDIO 1939 · dataset-derived LoRA · created 2026-08-25
  STUDIO 1939 is a MiniMax H3 style LoRA trained on a curated selection from a public-domain 1939 animated feature. Two ranks produce a painterly storybook look or flat-shaded cel characters over painted backgrounds.
  - Speed: Card reports 261 shots generated in 28 minutes and 108 shots in 21 minutes, plus an approximately 20-seconds-per-shot accelerated endpoint workflow. Hardware, resolution, clip duration and sampling steps are not specified.
  - Tasks: t2va
  - Licence declared: `minimax-h3-community-license`
- **caught up** · [Playtime-AI/Minimax_H3-Sydney_Sweeney](https://huggingface.co/Playtime-AI/Minimax_H3-Sydney_Sweeney) · Playtime-AI LoRAs · not stated · created 2026-08-24
  The saved card contains only metadata and an embedded video; it does not describe the model or its use. The repository title names Sydney Sweeney.
  - Licence declared: `apache-2.0`
- **caught up** · [ethanfel/H3_Cinematic_Multishot_Coverage](https://huggingface.co/ethanfel/H3_Cinematic_Multishot_Coverage) · Cinematic Multishot Coverage · not stated · created 2026-08-24
  A native ComfyUI workflow that uses one photograph as a semantic Ref2VA reference to request eight static camera views in one H3 video. It extracts frames from the middle of each shot and saves individual views and a 4×2 contact sheet.
  - Tasks: ref2va (omni-reference), image
  - Licence declared: `minimax-h3-community-license`
- **caught up** · [SexGod1979/AfterMidnight-MiniMax-H3-NSFW](https://huggingface.co/SexGod1979/AfterMidnight-MiniMax-H3-NSFW) · SexGod1979 fine-tunes and LoRAs · adapter/LoRA · created 2026-08-18
  AfterMidnight is an adult-content LoRA for MiniMax H3 Ref2VA with two training variants from the same dataset. The card distinguishes a motion-focused sexytime variant and a softer detail/surreal-style variant, to be used separately.
  - Tasks: ref2va (omni-reference)
  - Licence declared: `apache-2.0`
  - *presented as uncensored or adult*
- **caught up** · [Hearmeman/minimax-h3-loras](https://huggingface.co/Hearmeman/minimax-h3-loras) · Hearmeman anatomy and motion LoRAs · adapter/LoRA · created 2026-08-18
  A mirror of HearmemanAI’s CivitAI MiniMax-H3 adapters for adult anatomy and motion. The card separates still-image-trained anatomy adapters from video-trained action adapters, describes version-specific settings and lists checksums.
  - Tasks: t2va, i2va (first frame), ref2va (omni-reference), image
  - Licence declared: `minimax-h3-community-license`
  - *presented as uncensored or adult*
- **caught up** · [Jojocodex/minimax-h3-wushu-action-lora](https://huggingface.co/Jojocodex/minimax-h3-wushu-action-lora) · Spatial and camera LoRAs (Jojocodex) · adapter/LoRA · created 2026-08-16
  H3 martial-arts motion LoRAs trained for punches, kicks, staff work and combat. The card describes Wushu Action v5 at 3,000 training steps and a separately retrained KungFu adapter at 4,500 training steps.
  - Tasks: t2va
  - Licence declared: `apache-2.0`
- **caught up** · [alvdansen/h3-keyframe-animation](https://huggingface.co/alvdansen/h3-keyframe-animation) · Alvdansen keyframe animation · adapter/LoRA · created 2026-08-14
  The saved card contains only ERROR HTTP 401, so no model description can be recovered from it. API metadata identifies a MiniMax-H3 adapter repository, but its intended behavior cannot be established from the card.
  - Licence declared: `h3-keyframe-animation-adapter-license-1.0.0`
- **caught up** · [EllaPriest45/MinimaxH3_Actions](https://huggingface.co/EllaPriest45/MinimaxH3_Actions) · EllaPriest45 Civitai archive · not stated · created 2026-08-06
  A backup collection of material from Civitai, credited to the original artists and LoRA creators. The short card explains how filenames encode model, LoRA strength and trigger phrases, but does not document individual adapters.
  - Licence declared: `none declared`
- **caught up** · [SexGod1979/PinkCherry-NSFW_MiniMax-H3](https://huggingface.co/SexGod1979/PinkCherry-NSFW_MiniMax-H3) · SexGod1979 fine-tunes and LoRAs · full fine-tune · created 2026-08-05
  The PinkCherry NSFW MiniMax H3 fine-tune (card: viewer discretion is advised). The card only says to use the euler/simple ComfyUI standard FL2VA template for v1.5, with a compatible LightX2V turbo LoRA.
  - Tasks: fl2va (first and last frame)
  - Licence declared: `apache-2.0`
  - *presented as uncensored or adult*
- **caught up** · [SexGod1979/PinkFluffyBunny-MiniMax-H3](https://huggingface.co/SexGod1979/PinkFluffyBunny-MiniMax-H3) · SexGod1979 fine-tunes and LoRAs · adapter/LoRA · created 2026-08-05
  PinkFluffyBunny is a short, alpha-stage style-and-pose LoRA card using suggestive bunny-themed wording. It recommends strength 0.5 on a specific pruned FL2VA INT8 ConvRot base without explaining training or individual releases.
  - Tasks: fl2va (first and last frame)
  - Licence declared: `apache-2.0`

## Still-image branch

New families: **Character Sheet Generator**, **H3 Image Noise Fix**, **H3-Image pruned (reference path)**, **SimpleTuner H3-Image LoRAs**, **H3-Image pose transfer**, **H3-Image EntroPack**, **Devin Lai H3-Image ARA1**, **Viggle Qwen-Image Turbo**, **H3-Image Character Swap**, **H3 Image Reference Fidelity**, **Linoyts H3-Image pDMD**, **Klassas undocumented H3 image weights**, **Nebsh Seedreamstyle**, **T8star Image experiments**, **AusBoss Image Outpaint**, **H3 Image PE Heretic**, **Siraxe Image experiments**, **Vyrekai image workflows**, **ERO404 image style**.

- **new** · [banyenbkk/H3_Image_Reference_Fidelity](https://huggingface.co/banyenbkk/H3_Image_Reference_Fidelity) · H3 Image Reference Fidelity · adapter/LoRA · created 2026-12-05
  An image-editing LoRA for MiniMax H3 Image intended to preserve reference details while allowing changes in pose, framing and environment. It was trained on 292 directional image pairs from photographs of 50 adult subjects, with epoch 10 recommended.
  - Memory: Training: NVIDIA RTX 5060 Ti 16 GB, system RAM 64 GB. No inference memory requirement is stated.
  - Tasks: image
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **new** · [Alex240z/H3_Noise_Fix_v2](https://huggingface.co/Alex240z/H3_Noise_Fix_v2) · H3 Image Noise Fix · adapter/LoRA · created 2026-12-01
  A self-distillation QLoRA reduces high-frequency noise in pure text-to-image generation on pruned MiniMax-H3-Image checkpoints. Late detail steps imitate empty-image conditioning while early steps remain anchored to pure text-to-image composition.
  - Memory: Training used one NVIDIA RTX 5090 (32 GB); inference capacity not specified.
  - Tasks: image
  - Licence declared: `apache-2.0`
- **new** · [Jianqiao1/MiniMax-H3-Image-Lossless-Pruned-ComfyUI](https://huggingface.co/Jianqiao1/MiniMax-H3-Image-Lossless-Pruned-ComfyUI) · H3-Image pruned (reference path) · quantization/repack · created 2026-11-25
  Two ComfyUI checkpoints of MiniMax-H3-Image with the time-modulation network replaced by a compact one-hot encoder (WaveCut method), with modulation captured from the reference-image path: a BF16 file (40.2 GB, stated pixel-identical to Full BF16 in 5 of 5 tests) and an INT8 ConvRot file (21.0 GB).
  - Memory: Diffusion model reduced from about 66.3 GB to 40.2 GB (BF16) or about 21.0 GB (INT8 ConvRot); CPU offloading suggested when VRAM is insufficient.
  - Tasks: image
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **new** · [supermansundies/Minimax-H3-Image-Pose-Transfer-Lora](https://huggingface.co/supermansundies/Minimax-H3-Image-Pose-Transfer-Lora) · H3-Image pose transfer · adapter/LoRA · created 2026-11-25
  Pose-transfer LoRA for Minimax H3 Image that transfers a pose from a reference image to a target image. The card's widget prompt puts the person from Picture 2 into the pose of Picture 1 and keeps the background of Picture 2.
  - Tasks: image
  - Licence declared: `apache-2.0`
- **new** · [klassas/h3-image-loras](https://huggingface.co/klassas/h3-image-loras) · Klassas undocumented H3 image weights · not stated · created 2026-11-25
  No model card was available in the saved snapshot: the card file contains only ERROR HTTP 404. The API inventory is present, but no descriptive claims can be extracted from the card.
  - Licence declared: `none declared`
- **new** · [ausboss/MiniMax-H3-Image-Outpaint-LoRA](https://huggingface.co/ausboss/MiniMax-H3-Image-Outpaint-LoRA) · AusBoss Image Outpaint · adapter/LoRA · created 2026-11-25
  Rank-16 H3-Image LoRA for extending gray-padded canvases and filling corners after rotation. Its workflow generates near 4 MP and pastes the original pixels back to preserve the source picture.
  - Memory: Inference examples use RTX 3090; training took about five hours on one RTX PRO 6000. No VRAM/RAM minimum specified.
  - Speed: About 11–13 s per image once loaded on RTX 3090, INT8 model, 6 steps, LCM, CFG 1, LoRA 1.0 at about 4 MP.
  - Tasks: image
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **new** · [batsoupyu/h3-image-ero404-lora](https://huggingface.co/batsoupyu/h3-image-ero404-lora) · ERO404 image style · dataset-derived LoRA · created 2026-11-24
  MiniMax-H3-Image style LoRA trained on 62 captioned images of the ERO404 / MILF Hunter manhwa look. Thirteen even-epoch checkpoints allow selection before the style overfits faces or composition.
  - Tasks: image
  - Licence declared: `none declared`
- **new** · [circlestone-labs/MiniMax-H3-Image-Undistill-Lora](https://huggingface.co/circlestone-labs/MiniMax-H3-Image-Undistill-Lora) · CircleStone training adapter · training adapter · created 2026-11-19
  ComfyUI-format LoRA that undistills H3-Image for training with continuous timesteps. It was trained on 10,000 images with Gemma-4-31b captions for 15 epochs, retaining the original PDD-head selection architecture.
  - Tasks: image
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **new** · [Nebsh/Seedreamstyle-H3-6K](https://huggingface.co/Nebsh/Seedreamstyle-H3-6K) · Nebsh Seedreamstyle · adapter/LoRA · created 2026-11-19
  Photographic style LoRA for MiniMax H3 Image, trained for a Seedream-like rendering of human scenes. The card recommends the 6K training checkpoint and documents experimental video compatibility with T2V and Ref2VA comparisons.
  - Tasks: image, t2va, ref2va (omni-reference)
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **new** · [AbrahamPJ/minimax-h3-image-q4_0-gguf](https://huggingface.co/AbrahamPJ/minimax-h3-image-q4_0-gguf) · MiniMax H3-Image · quantization/repack · created 2026-11-18
  Q4_0 GGUF conversion of the Comfy-Org pruned H3-Image diffusion transformer for Nightmare Mobile’s Hexagon NPU route. Large linear weights are Q4_0 and remaining tensors are F32.
  - Memory: Intended for the Hexagon NPU route of Nightmare Mobile; no RAM/VRAM requirement.
  - Tasks: image
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **new** · [kabcnd/Kenzan-MiniMax-H3-Image-20B-PinGrid-GGUF](https://huggingface.co/kabcnd/Kenzan-MiniMax-H3-Image-20B-PinGrid-GGUF) · MiniMax H3-Image · quantization/repack · created 2026-11-16
  A Pin-Grid GGUF release of MiniMax-H3-Image from Comfy-Org, combining quantized DiT and Qwen3-VL encoder with an FP16 image VAE. The card targets 16 GB Apple Silicon through a specialized Metal runtime or ComfyUI-GGUF.
  - Memory: Card reports Apple Mac mini M6, 16 GB unified memory: ComfyUI peak RSS 11.88 GiB; stable-diffusion.cpp fits 16 GB with --offload-to-cpu.
  - Speed: Card benchmark on Mac mini M6 16 GB, 1024×1024, 6 steps Euler/simple: ComfyUI MPS 13.27 s/step and 5.36 s VAE decode; Metal 4 stable-diffusion.cpp 7.20 to 8.24 s/step and 2.43 to 2.59 s decode. Claimed 1.8× DiT and 2.1× VAE speed-up.
  - Tasks: image
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **new** · [DiffSynth-Studio/MiniMax-H3-Image-EntroPack](https://huggingface.co/DiffSynth-Studio/MiniMax-H3-Image-EntroPack) · H3-Image EntroPack · quantization/repack · created 2026-11-16
  EntroPack packages of the AdaLN-pruned H3-Image transformer, with BF16 and quantized DiT variants and an INT8 image VAE. The card states that lookup-table pruning is lossless only on the distilled six-step schedule.
  - Memory: Card first states 24 GB VRAM; its recommendation also specifies 7-bit on 24 GB and 4.5-bit on GPUs of 12 GB or less. INT8 GEMM requires Triton and CUDA compute capability >=8.0.
  - Tasks: image
  - Licence declared: `none declared`
- **new** · [t8star/Minimax-H3-Image-Exp-Comfy](https://huggingface.co/t8star/Minimax-H3-Image-Exp-Comfy) · T8star Image experiments · adapter/LoRA · created 2026-11-16
  Third-party ComfyUI conversion of the full H3-Image backbone with experimental material-correction adapters. The preferred direct MLP100 adapter uses a single-head node and 50-step sampling; the original six-step PDD path remains available, and a newer rejected adapter is diagnostic only.
  - Memory: Tests use RTX 4060 Ti 16 GB and 128 GB RAM, with substantial CPU offloading for the 66 GB weights; not a low-RAM guarantee.
  - Tasks: image
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **new** · [tuanlai001/H3-IMAGE-PE-HERETIC-NVFP4-COMFYUI](https://huggingface.co/tuanlai001/H3-IMAGE-PE-HERETIC-NVFP4-COMFYUI) · H3 Image PE Heretic · quantization/repack · created 2026-11-15
  Abliterated version of the H3-Image prompt enhancer, re-quantized as one ComfyUI-native NVFP4 file. It rewrites prompts and reduces refusals; it is not itself an image-generation checkpoint.
  - Memory: FP4 tensor-core GPU recommended for speed; older cards dequantize on the fly. No runtime memory figure given.
  - Tasks: other
  - Licence declared: `minimax-h3-image-community-license-agreement`
  - *presented as uncensored or adult*
- **new** · [akhaliq/MiniMax-H3-Image-Character-Swap](https://huggingface.co/akhaliq/MiniMax-H3-Image-Character-Swap) · H3-Image Character Swap · merge · created 2026-11-14
  MiniMax-H3-Image with Akatz Labs’ video-trained character-swap LoRA fused into the image transformer. It replaces a selected person using a scene image and a character reference, with standalone adapters also supplied.
  - Memory: Full local Diffusers run needs ~140 GB VRAM (66 GB DiT + 67 GB encoder). Remote text encoding leaves 66 GB DiT + 2 GB VAE on the GPU; the card uses one H200 for this path.
  - Tasks: image
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **new** · [vyrekai/minimax-h3-image-comfyui-workflows](https://huggingface.co/vyrekai/minimax-h3-image-comfyui-workflows) · Vyrekai image workflows · not stated · created 2026-11-14
  Three stock-node ComfyUI workflows for MiniMax-H3-Image target 8, 12 and 16 GB VRAM, with 16 MP output, 4 MP drafts and ten reference slots. This is a workflow repository, not a weight release.
  - Memory: 8 GB NVIDIA GPU, at least 24 GB RAM, 32 GB safer; about 38 GB SSD space without optional upsampler. Test used RTX 5070 Ti 16 GB and 24 GB RAM, artificially limited to simulate 8/12 GB; observed up to 3.7 GB ComfyUI VRAM for a 16 MP image.
  - Speed: RTX 5070 Ti with simulated 16/12/8 GB budgets, 24 GB RAM, 6 steps, 16 MP T2I: 66/63/60 s total, 4.4/4.8/5.7 s per step. Four references at simulated 8 GB: 228 s at 16 MP, 156 s at 8 MP. Real smaller GPUs expected slower.
  - Tasks: image
  - Licence declared: `apache-2.0`
- **new** · [nihui-szyl/h3-image-ncnn](https://huggingface.co/nihui-szyl/h3-image-ncnn) · MiniMax H3-Image · quantization/repack · created 2026-11-13
  BF16 ncnn port of H3-Image for generation and reference-image editing. It splits the DiT into a shared core and fixed conditioning banks, with an optional producer for online conditioning.
  - Memory: CPU and Vulkan use shared BF16 banks; runtime streams weights when VRAM is insufficient. No numeric RAM/VRAM minimum.
  - Tasks: image
  - Licence declared: `none declared`
- **new** · [BennyDaBall/MiniMax-H3-Image-ComfyUI-NVFP4](https://huggingface.co/BennyDaBall/MiniMax-H3-Image-ComfyUI-NVFP4) · MiniMax H3-Image · quantization/repack · created 2026-11-13
  Native ComfyUI W4A4 NVFP4 quantization of the pruned MiniMax-H3-Image BF16 repack. All 200 transformer matrices use 4-bit weights and activations, calibrated for text-to-image and editing.
  - Memory: FP4 acceleration requires NVIDIA Blackwell (RTX 50, RTX PRO Blackwell or DGX Spark). Built on two RTX PRO 6000 Blackwell cards and one RTX 5090. No peak VRAM measurement stated.
  - Speed: RTX 5090, stock ComfyUI 0.45.0, Euler/simple/6 steps/CFG 1, warm median of 5 including sampling, decode and PNG save: 3.07 s at 2048x2048 and 12.93 s at 4096x4096; official W4A8 3.68/14.52 s, BF16 8.24/27.40 s.
  - Tasks: image
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **new** · [SimpleTuner/minimax-h3-image-LoRA-experiments](https://huggingface.co/SimpleTuner/minimax-h3-image-LoRA-experiments) · SimpleTuner H3-Image LoRAs · not stated · created 2026-11-13
  Experiment journal for training LoRAs on MiniMax-H3-Image with SimpleTuner: Domokun runs at 2048 px, 4096 px and mixed, and a 30,000-update broad-data training assistant on four H100. The page is an index of chapters and recipes, not a finished result.
  - Memory: Hardware per run only (1 H100, 4 H100); no VRAM figure.
  - Tasks: image
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **new** · [SimpleTuner/minimax-h3-image-domokun-2048](https://huggingface.co/SimpleTuner/minimax-h3-image-domokun-2048) · SimpleTuner H3-Image LoRAs · adapter/LoRA · created 2026-11-13
  A rank-32 PEFT LoRA derived from MiniMax-H3-Image and trained for 500 steps with SimpleTuner. The card supplies still-image validation settings and a Diffusers loading example; it does not describe the training dataset.
  - Memory: Training used one GPU; model and capacity are unspecified.
  - Tasks: image
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **new** · [devin-lai/MiniMax-H3-Image-ARA1-GGUF](https://huggingface.co/devin-lai/MiniMax-H3-Image-ARA1-GGUF) · Devin Lai H3-Image ARA1 · quantization/repack · created 2026-11-13
  Experimental community Q8_0 conversion of H3-Image’s DiT and conditioning encoder, bundled with the original VAE and six PDD heads. The encoder includes nine published ARA o_proj edits at strength 1.0; no new training was performed.
  - Memory: L20 native 4K check: 20,790 MiB peak PyTorch reserved GPU memory, excluding driver overhead. Host RAM capacity unspecified. RTX 5090 unvalidated.
  - Tasks: image
  - Licence declared: `minimax-h3-image-community-license-agreement`
  - *presented as uncensored or adult*
- **new** · [linoyts/MiniMax-H3-Image-pDMD-2steps](https://huggingface.co/linoyts/MiniMax-H3-Image-pDMD-2steps) · Linoyts H3-Image pDMD · few-step LoRA · created 2026-11-13
  A rank-128 pDMD distillation LoRA trained specifically on MiniMax-H3-Image’s six-step teacher for two-step text-to-image and reference-image editing. It was trained around one megapixel for 1000 steps on one H100.
  - Memory: BF16 transformer and text encoder are about 62 GB each; automatic CPU offloading uses about 140 GB CPU RAM. Training used one H100. No inference VRAM minimum stated.
  - Tasks: image
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **new** · [vantagewithai/MiniMax-H3-Image-ComfyUI-GGUF](https://huggingface.co/vantagewithai/MiniMax-H3-Image-ComfyUI-GGUF) · MiniMax H3-Image · quantization/repack · created 2026-11-12
  GGUF quantizations of MiniMax H3 Image for ComfyUI. The short card recommends a prompt-enhancement model and gives a component-folder layout, without GGUF-specific loading instructions.
  - Tasks: image
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **new** · [DeepNeuralNerd/Minimax_H3_Image_Prompt_Upsampler_Uncensored_Heretic](https://huggingface.co/DeepNeuralNerd/Minimax_H3_Image_Prompt_Upsampler_Uncensored_Heretic) · P-H3-Image · quantization/repack · created 2026-11-12
  Heretic-modified Qwen3.5-9B prompt upsampler from P-H3-Image, offered as INT8 ConvRot and W4A8 single-file checkpoints. It expands image requests or editing briefs and does not generate images itself.
  - Tasks: other
  - Licence declared: `apache-2.0`
  - *presented as uncensored or adult*
- **new** · [siraxe/H3_Image_experiments](https://huggingface.co/siraxe/H3_Image_experiments) · Siraxe Image experiments · adapter/LoRA · created 2026-11-12
  H3-Image experimental LoRAs for fusion, line-art fusion and selfie views. The card gives version-specific blending strengths and credits the Fizgig training adapter.
  - Tasks: image
  - Licence declared: `none declared`
- **caught up** · [Hearthscale/MiniMax-H3-Image-GGUF](https://huggingface.co/Hearthscale/MiniMax-H3-Image-GGUF) · MiniMax H3-Image · quantization/repack · created 2026-11-10
  GGUF conversions of the pruned MiniMax H3-Image transformer for stable-diffusion.cpp and Hearthscale. They support text-to-image and reference-image editing up to 16 megapixels using the six-step distilled schedule.
  - Memory: Whole-model GPU capacity guide: Q8_0 24 GB, Q5_K_M/Q4_K_M 16 GB, Q3_K_M 12 GB. All files reportedly run with streaming on RTX 3080 10 GB plus 32 GB host RAM.
  - Speed: RTX 3080 10 GB, 32 GB RAM, Vulkan, Q2_K_M encoder, auto-fit on/max-vram 6, 1024², 6 steps: total/sampling Q8_0 285/265 s, Q5_K_M 98/76 s, Q4_K_M 61/38 s, Q3_K_M 52/31 s. Q4_K_M at 2048² takes 77 s; 1024² editing takes 76 s.
  - Tasks: image
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **caught up** · [Abiray/MiniMax-H3-Image-GGUF](https://huggingface.co/Abiray/MiniMax-H3-Image-GGUF) · MiniMax H3-Image · quantization/repack · created 2026-11-10
  GGUF quantizations of the Comfy-Org pruned MiniMax-H3-Image BF16 checkpoint. Sensitive patchifier, output-head and AdaLN tensors remain FP32; current files carry the native six-step schedule metadata.
  - Memory: Card recommends Q2_K: 8–10 GB VRAM; Q3_K_M: 12 GB; Q4_K_S: 12–16 GB; Q4_K_M: 16 GB; Q5_K_M: 16–24 GB. These are recommendations without a measured full-stack peak.
  - Tasks: image
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **caught up** · [MiniMaxAI/MiniMax-H3-Image-PE](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image-PE) · MiniMax H3-Image · full fine-tune · created 2026-11-08
  Prompt expander fine-tuned from Qwen3.8-27B and released in FP4 for H3-Image. It outputs an expanded image description and aspect ratio; the image-editing path is described as under development and initially prompt-only, while a later section documents editing through Modular Diffusers.
  - Memory: Modular Diffusers: about 19 GiB GPU memory; native NVFP4 on supported GPUs, bitsandbytes FP4 otherwise.
  - Tasks: other
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **caught up** · [Comfy-Org/MiniMax-H3-Image](https://huggingface.co/Comfy-Org/MiniMax-H3-Image) · MiniMax H3-Image · quantization/repack · created 2026-11-08
  ComfyUI repack of H3-Image with diffusion, text-encoder, prompt-enhancer and VAE files. The card recommends the 27B prompt enhancer and links generation, editing and character-swap workflows.
  - Tasks: image
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **caught up** · [PrunaAI/P-Image-OSS](https://huggingface.co/PrunaAI/P-Image-OSS) · P-H3-Image · full fine-tune · created 2026-10-27
  Image model for text-to-image generation and image editing with up to 8 input images, based on MiniMax-H3: 33.1B-parameter transformer, 4B text encoder, VAE and a Qwen3.5-9B prompt upsampler, as a diffusers modular pipeline. It renders 8 MP images in 8 steps without CFG.
  - Memory: About 101 GB GPU memory at 8 MP with the prompt upsampler, 83 GB without; about 76 GB peak with auto offloading on one 80 GB GPU.
  - Speed: About 9 s for text-to-image at 8 MP on one B200 (bf16, batch 1, prompt as written); the prompt upsampler adds 6 to 11 s.
  - Tasks: image, other (image editing with 1 to 8 input images)
  - Licence declared: `minimax-h3-community-license-agreement`
- **caught up** · [Viggle/Qwen-Image-2.1-viggle-turbo](https://huggingface.co/Viggle/Qwen-Image-2.1-viggle-turbo) · Viggle Qwen-Image Turbo · few-step LoRA · created 2026-09-22
  Viggle’s few-step distillation of Qwen-Image-2.1 supports text-to-image and editing with one to three references. It includes rank-256/rank-128 LoRAs and merged quantized transformers; the card establishes no H3 derivation.
  - Memory: Default ComfyUI INT8, r128 LoRA and prompt enhancer: approximately 26 GB VRAM at 1248×832.
  - Speed: Claims about 5× end-to-end speed-up for 6 versus 40 steps; 9-step mode takes 1.4–1.5× the 6-step time, about 3.5× faster than base. Hardware not specified for these ratios.
  - Tasks: image
  - Licence declared: `qwen-research`
- **caught up** · [PoopMan333/H3_Character_Sheet_Generator](https://huggingface.co/PoopMan333/H3_Character_Sheet_Generator) · Character Sheet Generator · not stated · created 2026-08-09
  ComfyUI workflows create character reference sheets by generating an orbit video and extracting four or six views. An experimental facial-expression sheet workflow is also described; this repository contains no model weights in the API snapshot.
  - Speed: The card claims a 40% speed-up for 73-frame four-panel versus 124-frame six-panel output; no GPU, resolution, step count or measured time accompanies that comparison.
  - Tasks: ref2va (omni-reference), image
  - Licence declared: `minimax-h3-community-license`

## Components: decoders, upscalers, encoders

New families: **Kijai experimental components**, **Lovart multi-round VAEs**, **iamkaikai single-frame decoder**, **BUNNY conditioning bridge**, **Heretic H3 text encoder**, **Alissonerdx Plato’s Key encoders**, **Steppe H3 to FLUX.2**, **H3 single-image VAE**, **Sakura text encoder**, **ClipProj**.

- **new** · [ansteinhuynh/MiniMax-H3-TextEncoder-ComfyUI-Quants](https://huggingface.co/ansteinhuynh/MiniMax-H3-TextEncoder-ComfyUI-Quants) · Text-side tools · quantization/repack · created 2026-12-01
  Six ComfyUI text-encoder quantizations of Qwen3-VL-32B-Instruct as used by H3: W6A8, W4A8 and GGUF Q5 variants. Dynamic GGUF variants select tensors for Q8_0 using activation-weighted error measurements.
  - Memory: Tested on RTX 4090 24 GB: peaks W6A8 g32 23.19 GB, W4A8 g16 17.79 GB, Q5_K_M 21.05 GB, Dynamic-21G 22.89 GB, W6A8 g16 23.93 GB, Dynamic-24G 23.44 GB; last two page to RAM.
  - Speed: Warm 203-token encoding on otherwise empty RTX 4090: W6A8 g32 ~1.19 s, W4A8 ~1.29 s, Dynamic-21G 1.30 s, Q5_K_M 1.59/1.62/2.39 s. W6A8 g16 grows to 38–106 s; Dynamic-24G 14–26 s, with an 18-minute warm-up. These are encoder timings, not video generation.
  - Tasks: other
  - Licence declared: `apache-2.0`
- **new** · [TensorForger/Steppe-H3-to-Flux.2](https://huggingface.co/TensorForger/Steppe-H3-to-Flux.2) · Steppe H3 to FLUX.2 · VAE/decoder · created 2026-11-30
  Steppe translates MiniMax-H3-Image latents into FLUX.2 VAE latents at the same resolution, without a prompt or a second base-model sampling pass. It supplies a base flow model and a one-step distilled version for image decoding through a separate FLUX.2 VAE.
  - Memory: Benchmarked on RTX 5090. Base training used eight RTX 5090s, six for training and two for online encoding. The card gives no inference VRAM figure and says FLUX.2 decoding needs more VRAM at large sizes.
  - Speed: RTX 5090, batch 1, bf16, latent-to-pixels including FLUX.2 small decode: one-step model 97 ms at 1024 px and 467 ms at 2048 px; 30-step base 1378 ms and 6115 ms. At 1024 px this is about 2x faster than P-H3-Image decoding but about 2x slower than the native H3 VAE.
  - Tasks: image
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **new** · [Alissonerdx/TE-PK-Minimax-H3](https://huggingface.co/Alissonerdx/TE-PK-Minimax-H3) · Alissonerdx Plato’s Key encoders · adapter/LoRA · created 2026-11-26
  Plato’s Key adapters let alternative LLM/VLM encoders condition MiniMax-H3 without changing its DiT. The repository offers linear keys, trained text adapters and vision variants, plus a local calibration workflow and an experimental Qwen4 vision bundle.
  - Memory: Local donor calibration is advertised even on an 8 GB VRAM GPU using cached 32B targets, without loading the 32B model; no full video-generation memory figure.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame), ref2va (omni-reference), image
  - Licence declared: `apache-2.0`
- **new** · [ostris/ostris_h3_image_vae](https://huggingface.co/ostris/ostris_h3_image_vae) · Distilled H3 decoders · VAE/decoder · created 2026-11-25
  Fine-tune of only the decoder of the MiniMax-H3-Image VAE. It smooths some overly sharp details and improves small text and faces. The encoder is unchanged, so it is a drop-in replacement for the stock VAE.
  - Tasks: image
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **new** · [tuanlai001/gemma4-12b-h3-pe-heretic](https://huggingface.co/tuanlai001/gemma4-12b-h3-pe-heretic) · Text-side tools · not stated · created 2026-11-25
  Abliterated (Heretic, Arbitrary-Rank Ablation) build of the Gemma4-12B MiniMax-H3 prompt enhancer, in BF16, INT8 ConvRot and NVFP4 single files for ComfyUI. Refusals go from 99/100 to 6/100 with a KL divergence of 0.0801.
  - Memory: Sizes 22.31, 12.16 and 7.71 GiB; NVFP4 and BF16 sit on the GPU, the INT8 build keeps weights in system RAM and dequantizes on the fly.
  - Tasks: other (prompt enhancement for H3)
  - Licence declared: `apache-2.0`
  - *presented as uncensored or adult*
- **new** · [Alissonerdx/Qwen3.5-9B-Minimax-H3](https://huggingface.co/Alissonerdx/Qwen3.5-9B-Minimax-H3) · Text-side tools · adapter/LoRA · created 2026-11-24
  Projection and LoRA weights allow Qwen3.5-9B to condition MiniMax-H3 Ref2VA from text and reference images. They align a smaller encoder to H3’s Qwen3-VL-32B teacher, with v2 default weights and a retained v1 baseline.
  - Speed: The card claims zero extra inference overhead from merging the LoRA into base linear weights at load time; it gives no timed benchmark.
  - Tasks: ref2va (omni-reference), other
  - Licence declared: `apache-2.0`
- **new** · [LeViAtHaN2K/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-FL2VA-heretic](https://huggingface.co/LeViAtHaN2K/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-FL2VA-heretic) · Text-side tools · not stated · created 2026-11-22
  A decensored version of LightX2V’s Qwen3.8-27B FL2VA prompt rewriter, modified using Heretic v2.1.0. It rewrites text and optional first/last-frame inputs into prompts for MiniMax-H3 video and audio generation; it is not itself a media generator.
  - Memory: vLLM server with GPU support; examples use GPU 0. No VRAM/RAM capacity given.
  - Tasks: other
  - Licence declared: `none declared`
  - *presented as uncensored or adult*
- **new** · [mradermacher/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-FL2VA-heretic-GGUF](https://huggingface.co/mradermacher/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-FL2VA-heretic-GGUF) · Text-side tools · quantization/repack · created 2026-11-22
  Static GGUF quantizations of LeViAtHaN2K’s Heretic H3 FL2VA prompt rewriter, with Q8_0 and F16 multimodal projectors. The card supplies a quantization table and generic usage links.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame), other
  - Licence declared: `none declared`
  - *presented as uncensored or adult*
- **new** · [mradermacher/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-FL2VA-heretic-i1-GGUF](https://huggingface.co/mradermacher/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-FL2VA-heretic-i1-GGUF) · Text-side tools · quantization/repack · created 2026-11-22
  Weighted/imatrix GGUF quantizations of LeViAtHaN2K/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-FL2VA-heretic, a multimodal prompt-rewriter model. The card lists quantization files and points to general GGUF usage instructions.
  - Tasks: other
  - Licence declared: `none declared`
  - *presented as uncensored or adult*
- **new** · [lovartai/H3-VAE-MT](https://huggingface.co/lovartai/H3-VAE-MT) · Lovart multi-round VAEs · VAE/decoder · created 2026-11-20
  Video and audio VAEs fine-tuned on the decoder side for stability over repeated encoding and decoding. Encoders remain frozen, with evaluation focused on 5–10 reconstruction rounds.
  - Tasks: other
  - Licence declared: `minimax-h3-community-license-agreement`
- **new** · [mradermacher/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA-heretic-i1-GGUF](https://huggingface.co/mradermacher/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA-heretic-i1-GGUF) · Text-side tools · quantization/repack · created 2026-11-18
  Weighted/imatrix GGUF quantizations of funnygeeker’s heretic H3 Ref2VA prompt rewriter. The card identifies a vision model and points to the separate static repository for any mmproj files.
  - Tasks: other
  - Licence declared: `apache-2.0`
  - *presented as uncensored or adult*
- **new** · [mradermacher/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA-heretic-GGUF](https://huggingface.co/mradermacher/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA-heretic-GGUF) · Text-side tools · quantization/repack · created 2026-11-18
  Static GGUF quantizations of funnygeeker/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA-heretic, a multimodal prompt-rewriter model. The card lists quantization files and points to general GGUF usage instructions.
  - Tasks: other
  - Licence declared: `apache-2.0`
  - *presented as uncensored or adult*
- **new** · [Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend](https://huggingface.co/Wuli-art/Gemma4-for-MiniMax-H3-Prompt-Extend) · Text-side tools · full fine-tune · created 2026-11-16
  A Gemma4-12B-IT fine-tune that expands prompts for MiniMax-H3 audiovisual generation. One set of prompt-enhancement weights serves both FL2VA and Ref2VA through separate ComfyUI workflows, in BF16, FP8 or INT8.
  - Tasks: other
  - Licence declared: `apache-2.0`
- **new** · [Merserk/MiniMax-H3-Image-Text-Encoder-INT4-ConvRot](https://huggingface.co/Merserk/MiniMax-H3-Image-Text-Encoder-INT4-ConvRot) · Text-side tools · quantization/repack · created 2026-11-13
  INT4 ConvRot ComfyUI text encoder and optional prompt-enhancer weights for H3-Image. The main encoder retains the 50-layer extraction layout and mixes W4A4 with NVFP4, INT8 and BF16 for selected tensors.
  - Memory: Badge reports 13.25 GiB peak VRAM, without benchmark conditions; CUDA GPU and compatible comfy_kitchen kernels required.
  - Tasks: other
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **new** · [pytraveler/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA-GGUF](https://huggingface.co/pytraveler/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-Ref2VA-GGUF) · Text-side tools · quantization/repack · created 2026-11-12
  GGUF conversions (Q4_K_M and Q5_K_M, plus an F16 vision projector) of lightx2v's Qwen3.8-27B Ref2VA prompt rewriter, which writes structured MiniMax-H3 prompts from ordered image references, sampled video frames and audio descriptions.
  - Memory: Download sizes given; runtime memory also includes context, vision processing and backend allocations (no total). Loaded on an RTX 5090.
  - Tasks: ref2va (omni-reference)
  - Licence declared: `upstream-terms`
- **new** · [pytraveler/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-FL2VA-GGUF](https://huggingface.co/pytraveler/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-FL2VA-GGUF) · Text-side tools · quantization/repack · created 2026-11-12
  GGUF conversions (Q4_K_M and Q5_K_M, plus an F16 vision projector) of lightx2v's Qwen3.5-9B FL2VA prompt rewriter, which writes structured MiniMax-H3 prompts for text, first-frame, last-frame and first-and-last-frame tasks.
  - Memory: Download sizes given; runtime memory also includes context, vision processing and backend allocations (no total). Loaded on an RTX 5090.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame), other (last-frame-only L2VA)
  - Licence declared: `apache-2.0`
- **new** · [mradermacher/MiniMax-H3-Image-PE-GGUF](https://huggingface.co/mradermacher/MiniMax-H3-Image-PE-GGUF) · Text-side tools · quantization/repack · created 2026-11-12
  Static GGUF quantizations (Q2_K to Q8_0, plus two mmproj files) of MiniMaxAI/MiniMax-H3-Image-PE. The card is the generic mradermacher template and does not describe the model itself.
  - Tasks: other (prompt expansion for the image model, per tags)
  - Licence declared: `minimax-h3-image-community-license-agreement`
- **new** · [pytraveler/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-FL2VA-GGUF](https://huggingface.co/pytraveler/MiniMax-H3-Prompt-Rewriter-Qwen3.8-27B-FL2VA-GGUF) · Text-side tools · quantization/repack · created 2026-11-12
  GGUF conversions of LightX2V’s 27B FL2VA prompt rewriter, with a separate F16 vision projector. It rewrites requests and ordered first/last-frame inputs into structured H3 video and audio descriptions.
  - Memory: Q5_K_M and Q4_K_M were smoke-tested on RTX 5090; runtime memory capacity is not stated.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame), other
  - Licence declared: `upstream-terms`
- **new** · [MidFR-CAI/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-Ref2VA_w4a8_convrot](https://huggingface.co/MidFR-CAI/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-Ref2VA_w4a8_convrot) · Text-side tools · quantization/repack · created 2026-11-12
  W4A8 ConvRot quantization of LightX2V’s Qwen3.5-9B H3 Ref2VA prompt rewriter, intended as a ComfyUI text encoder.
  - Tasks: other
  - Licence declared: `none declared`
- **new** · [pytraveler/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-Ref2VA-GGUF](https://huggingface.co/pytraveler/MiniMax-H3-Prompt-Rewriter-Qwen3.5-9B-Ref2VA-GGUF) · Text-side tools · quantization/repack · created 2026-11-12
  GGUF conversions of LightX2V’s Qwen3.5-9B Ref2VA prompt rewriter, with a separate F16 vision projector. It turns text and visual references into structured H3 video/audio prompts; audio must be described in text because there is no audio encoder.
  - Memory: Both quantizations tested on RTX 5090; runtime memory additionally includes context, vision processing and backend allocations. No measured memory total.
  - Tasks: other
  - Licence declared: `apache-2.0`
- **caught up** · [webmp3/Sakura-MiniMax-H3-Uncensored-GGUF](https://huggingface.co/webmp3/Sakura-MiniMax-H3-Uncensored-GGUF) · Sakura text encoder · quantization/repack · created 2026-10-13
  GGUF text encoder for MiniMax-H3, using the first 50 language layers and vision tower of an abliterated Qwen3-VL-32B-Instruct checkpoint. It replaces the encoder, not the video denoiser.
  - Memory: Test machine: 32 GiB graphics memory and 31.6 GiB system memory. Q8_0 denoiser plus Q8_0 encoder failed with out-of-device-memory; smaller combinations ran.
  - Speed: 480x288, 22 frames, 8 steps, Vulkan on the stated 32 GiB GPU machine (GPU model unspecified): 57 s for this Q4_K_M encoder with an unpublished unprotected Q4_K_M denoiser; 233/91/75 s for Q8_0/Q6_K/Q5_K_M with the published Q4_K_M denoiser. Wall-clock includes loading.
  - Tasks: t2va
  - Licence declared: `minimax-h3-community-license-agreement`
  - *presented as uncensored or adult*
- **caught up** · [JOKER141/BUNNY_H3_Conditioning_Bridge](https://huggingface.co/JOKER141/BUNNY_H3_Conditioning_Bridge) · BUNNY conditioning bridge · adapter/LoRA · created 2026-09-13
  Semantic conditioning adapter for H3, focused on action ownership, spatial relationships and multi-character continuity. V2 rebuilds the training pipeline around 133,200 records and broader dynamic concepts.
  - Tasks: t2va
  - Licence declared: `minimax-h3-community-license-agreement`
- **caught up** · [lightx2v/MiniMax-H3-Prompt-Rewriter-LoRA-Omni](https://huggingface.co/lightx2v/MiniMax-H3-Prompt-Rewriter-LoRA-Omni) · Text-side tools · adapter/LoRA · created 2026-08-26
  A PEFT LoRA for Qwen2.5-Omni-7B that rewrites requests and optional image, video or audio references into structured MiniMax-H3 prompts. It outputs text only and supports text, first-frame, last-frame, first/last-frame and omni-reference prompt schemas.
  - Memory: A CUDA GPU with BF16 support is recommended; device_map auto. No capacity given.
  - Tasks: other
  - Licence declared: `apache-2.0`
- **caught up** · [iamkaikai/MiniMax-H3-Single-Frame-VAE-500K](https://huggingface.co/iamkaikai/MiniMax-H3-Single-Frame-VAE-500K) · iamkaikai single-frame decoder · VAE/decoder · created 2026-08-20
  Experimental decoder-only checkpoint trained on 500,000 image reconstructions, initialized from Mamad8’s H3 image VAE. It independently decodes one H3 latent slice and does not support full-sequence video decoding.
  - Memory: The loading example uses CUDA; no capacity is stated.
  - Tasks: image
  - Licence declared: `none declared`
- **caught up** · [lightx2v/MiniMax-H3-Prompt-Rewriter-LoRA-8B](https://huggingface.co/lightx2v/MiniMax-H3-Prompt-Rewriter-LoRA-8B) · Text-side tools · adapter/LoRA · created 2026-08-18
  PEFT LoRA adapter on Qwen3-VL-8B-Instruct that turns short requests into structured MiniMax-H3 prompts, for text-only and keyframe-conditioned tasks (T2VA, I2VA, L2VA, FL2VA). It does not support Ref2VA and contains no H3 weights.
  - Tasks: t2va, i2va (first frame), fl2va (first and last frame), other (last-frame-only L2VA)
  - Licence declared: `none declared`
- **caught up** · [NicoLab28/ClipProj-MiniMax-H3](https://huggingface.co/NicoLab28/ClipProj-MiniMax-H3) · ClipProj · adapter/LoRA · created 2026-08-09
  Projection matrices let Qwen3-VL-4B or 8B replace the MiniMax-H3 32B text encoder without changing the diffusion model. Linear ridge maps and optional residual MLP variants include v3.1 multilingual speech calibration.
  - Memory: Headline encoder VRAM reduction: 15.7 GB to 4.5 GB. Recommended v3.1 4B map: 26 MB, 4.6 GB with encoder. Node 0.1.4 keeps older FP16 residuals at 240 MB (4B) or 288 MB (8B). Tested Windows 11, NVIDIA, ComfyUI 0.31.0.
  - Tasks: t2va, fl2va (first and last frame), ref2va (omni-reference)
  - Licence declared: `mit`
- **caught up** · [Mamad8/MiniMax-H3-Image-VAE](https://huggingface.co/Mamad8/MiniMax-H3-Image-VAE) · H3 single-image VAE · VAE/decoder · created 2026-08-08
  An experimental MiniMax H3 VAE whose decoder and post_quant_conv were fine-tuned to reconstruct one image directly from one temporal latent. The step1597 decoder is merged into a standard H3 VAE checkpoint; the card explicitly excludes video use because multi-frame reconstruction regresses.
  - Tasks: image
  - Licence declared: `none declared`
- **caught up** · [lightx2v/MiniMax-H3-Prompt-Rewriter-LoRA](https://huggingface.co/lightx2v/MiniMax-H3-Prompt-Rewriter-LoRA) · Text-side tools · adapter/LoRA · created 2026-08-07
  LoRA adapter on Qwen3.6-27B that rewrites a short prompt, aspect ratio and duration into a structured MiniMax-H3 text-to-audio-video prompt (shot timeline, soundscape, music). It rewrites text only; the final video is generated with LightX2V and the official H3 weights.
  - Memory: Not quantified; the card says the machine needs enough GPU/CPU memory for Qwen3.6-27B and uses device_map="auto".
  - Tasks: t2va
  - Licence declared: `none declared`
- **caught up** · [Momoking/Qwen3-VL-32B-Heretic-MiniMax-H3-NVFP4](https://huggingface.co/Momoking/Qwen3-VL-32B-Heretic-MiniMax-H3-NVFP4) · Heretic H3 text encoder · quantization/repack · created 2026-08-07
  Mixed-precision NVFP4 requantization of ethanfel’s Heretic MiniMax-H3 text encoder. It unrotates upstream INT8 ConvRot weights before requantization, retaining embeddings in INT8.
  - Memory: RTX PRO 2000 Blackwell 16 GB: ~9.9 GB peak during generation, 14.9 GB encoder staged with dynamic loading, ~36 GB ComfyUI system RAM. NVFP4 hardware support required.
  - Tasks: fl2va (first and last frame)
  - Licence declared: `apache-2.0`
  - *presented as uncensored or adult*
- **caught up** · [Kijai/MiniMax-H3-experimental](https://huggingface.co/Kijai/MiniMax-H3-experimental) · Kijai experimental components · not stated · created 2026-08-05
  A mixed experimental repository of MiniMax-H3 quantized weights, VAE conversions, reduced-rank LoRAs and extracted adapters. The card documents W4A8/W6A8, VAE decode acceleration, PDMD conversions, a Singularity extraction and a standalone regeneration refiner.
  - Speed: Card claims approximately 2× VAE decode acceleration for int8_convrot and 1.3× for the quantized pruned LynnReal light VAE. Hardware, resolution, clip length and measured times are not supplied.
  - Tasks: other
  - Licence declared: `none declared`
- **caught up** · [Kijai/MiniMax-H3-TAE](https://huggingface.co/Kijai/MiniMax-H3-TAE) · Distilled H3 decoders · VAE/decoder · created 2026-08-04
  Quickly trained 2D VAE for MiniMax-H3 latent previews. The short card points to madebyollin’s later TAEH3 as an alternative compatible with the same node.
  - Tasks: other
  - Licence declared: `apache-2.0`
- **caught up** · [sakamakismile/Qwen3-VL-32B-Heretic-MiniMax-H3-NVFP4](https://huggingface.co/sakamakismile/Qwen3-VL-32B-Heretic-MiniMax-H3-NVFP4) · Heretic H3 text encoder · quantization/repack · created 2026-08-04
  Mixed NVFP4/INT8 requantization of ethanfel’s Heretic H3 text encoder for ComfyUI. It reverses ConvRot rotation before quantizing 350 linear layers and retains INT8 token embeddings.
  - Memory: RTX PRO 2000 Blackwell 16 GB test: about 9.9 GB peak during generation, 14.9 GB encoder staging, about 36 GB process RAM. Blackwell sm_120 used; NVFP4 hardware support required.
  - Tasks: fl2va (first and last frame)
  - Licence declared: `apache-2.0`
  - *presented as uncensored or adult*

## Pages of 11 November 2026 that changed

- [Alissonerdx/Minimax-H3-ComfyUI](https://huggingface.co/Alissonerdx/Minimax-H3-ComfyUI) · Alissonerdx LoRAs · last change 2026-11-16: Experimental ComfyUI LoRAs for character/head swaps, motion transfer, video editing, style transfer, detail restoration and wallpaper animation. The repository also includes still-image swap variants, SolarRenderer conversions and a latent upscaler.
- [Comfy-Org/MiniMax-H3](https://huggingface.co/Comfy-Org/MiniMax-H3) · Comfy-Org repack · last change 2026-11-15: Reference ComfyUI repack of MiniMax H3 with full and pruned FL2VA/Ref2VA diffusion files, text encoders, VAEs, LoRAs, ControlNet patches and prompt embeddings. The card links native video and image workflow templates.
- [DeepBeepMeep/MiniMax-H3](https://huggingface.co/DeepBeepMeep/MiniMax-H3) · DeepBeepMeep weights (Wan2GP) · last change 2026-12-04: A collection of MiniMax H3 model weights used by WanGP. The short card highlights a rank-128 TaoMate H3 FL2VA three-step adapter and a twelve-layer LightVAE Lite decoder paired with the original encoder, in BF16 and INT8 ConvRot.
- [JOKER141/H3-Fight-Flow-Fight-Interaction-LoRA](https://huggingface.co/JOKER141/H3-Fight-Flow-Fight-Interaction-LoRA) · Action LoRAs and sliders · last change 2026-11-12: An experimental combat-interaction LoRA for H3, trained with D-OPSD so the teacher can reference the target video. It targets continuity between attacks, responses and subsequent actions; the V2 notice reports fewer distorted weapons and blurred characters.
- [junchaoh-cs/SolarWM-H3-33B](https://huggingface.co/junchaoh-cs/SolarWM-H3-33B) · SolarWM-H3 · last change 2026-11-13: The saved card contains only ERROR HTTP 401; it supplies no readable description of this checkpoint.
- [larryvrh/MiniMax-H3-Turbo-Lora](https://huggingface.co/larryvrh/MiniMax-H3-Turbo-Lora) · LarryVRH Turbo · last change 2026-08-08: A MiniMax-H3 LoRA for synchronized audio-video generation in 4-8 steps, with custom ComfyUI loading and sampling nodes. The card recommends v4 step600 EMA for most work, while retaining v1 step850 for heavy motion at four steps.
- [leejet/MiniMax-H3-GGUF](https://huggingface.co/leejet/MiniMax-H3-GGUF) · GGUF quantizations · last change 2026-11-14: GGUF conversions of MiniMax H3 made with stable-diffusion.cpp. The card links its runtime documentation and requires leejet’s ComfyUI-GGUF fork for ComfyUI use.
- [LiconStudio/Minimax-H3-VBVR](https://huggingface.co/LiconStudio/Minimax-H3-VBVR) · H3-VBVR · last change 2026-11-20: Licon VBVR is an image-to-video MiniMax-H3 LoRA trained on rebuilt VBVR-Pro-SFT-Video data to improve object consistency, spatial interactions and action logic. The card announces V2 and compares it with V1 and the base model.
- [lightx2v/Minimax-h3-Turbo](https://huggingface.co/lightx2v/Minimax-h3-Turbo) · LightX2V Turbo / Turbo-SLA · last change 2026-11-24: LightX2V Turbo repository presents its hosted audio-video service and local inference links. Its updated comparison highlights Turbo v1.2 at eight steps against v1.1, Pika LoRA and the 29-step H3 base.
- [MiniMaxAI/MiniMax-H3](https://huggingface.co/MiniMaxAI/MiniMax-H3) · MiniMax H3 · last change 2026-11-24: MiniMax H3 is an omni-modal audio-video model with separate FL2VA and Ref2VA checkpoints. The released base generates 768p video with stereo audio; the documented full 2K workflow additionally uses hosted H3-Context-IR and H3-Regenerate-2K services.
- [MiniMaxAI/MiniMax-H3-Image](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image) · MiniMax H3-Image · last change 2026-11-16: MiniMax-H3-Image unifies text-to-image generation and editing with up to 16 reference images in one six-step checkpoint. It uses a 33.1B H3-derived transformer without audio layers and generates about 16-megapixel images directly.
- [multimodalart/MiniMax-H3-Pruned](https://huggingface.co/multimodalart/MiniMax-H3-Pruned) · Pruned, fused and hybrid checkpoints · last change 2026-08-15: Diffusers-format MiniMax-H3 with rank-8 AdaLN input projections and a truncated BF16 conditioner. It supports pruned-trained LoRAs directly and projects released-trained LoRAs at load time; optional runtime ConvRot enables 8-bit computation.
- [OpenVDN/vdn-minimax-h3-edge](https://huggingface.co/OpenVDN/vdn-minimax-h3-edge) · VDN-H3 · last change 2026-11-26: Prepared VDN-H3 FP8 engine packages and portable AdaLN constants for FreeVideo. Separate per-tensor and rowwise formats are selected automatically by hardware; the card states that no additional training was performed.
- [Pika-Labs/Pika-H3-Flex](https://huggingface.co/Pika-Labs/Pika-H3-Flex) · Pika H3 Flex · last change 2026-11-07: Pika H3 Flex is a post-trained H3 family with FL2VA and Ref2VA adapters for six-step video and synchronized stereo audio. Local inference produces native 480p/768p output; higher-resolution video, audio stems and prompt enhancement are separate hosted API features.
- [Pika-Labs/Pika-H3-Flex-Turbo-LoRA](https://huggingface.co/Pika-Labs/Pika-H3-Flex-Turbo-LoRA) · Pika H3 Flex · last change 2026-10-30: Standard LoRAs combine Pika Flex with few-step H3 adapters by rank concatenation, offering 2-step drafts, 4-step generation and 8-step HD. Rank-32 lite variants compress the 4-step adapters.
- [PrunaAI/P-H3-Image](https://huggingface.co/PrunaAI/P-H3-Image) · P-H3-Image · last change 2026-11-19: The card now presents P-Image-OSS, a MiniMax-H3-based image generation and editing model using eight steps without CFG. It edits with up to eight input images and includes an enabled-by-default Qwen3.5-9B prompt upsampler.
- [PrunaAI/P-H3-Image-Comfy](https://huggingface.co/PrunaAI/P-H3-Image-Comfy) · P-H3-Image · last change 2026-11-20: ComfyUI packaging of P-Image-OSS for text-to-image and editing with up to eight images, with BF16, INT8 and W4A8 components. It includes a prompt upsampler and a LoRA alternative for an existing MiniMax-H3 FL2VA transformer.
- [ShootTheSound/Fizgig-MiniMax-H3-Image-Training-Adapter](https://huggingface.co/ShootTheSound/Fizgig-MiniMax-H3-Image-Training-Adapter) · Fizgig training adapter · last change 2026-11-11: Training-only rank-16 LoRA for MiniMax-H3-Image, used frozen while learning another LoRA. Fizgig downloads it automatically; it is disabled when the trained LoRA is used.
- [TaoLiveAIGC/TaoMate-H3-FL2VA](https://huggingface.co/TaoLiveAIGC/TaoMate-H3-FL2VA) · TaoMate-H3 / TaoMate-HD · last change 2026-12-01: Taomate-F1 generates audio-visual transitions between first and last frames in causal blocks, allowing successive target images to act as keyframes. The card announces updated weights on December 1, 2026 and a rank-128 generator LoRA for the MiniMax H3 FL2VA partition.
- [TaoLiveAIGC/TaoMate-R1](https://huggingface.co/TaoLiveAIGC/TaoMate-R1) · TaoMate-H3 / TaoMate-HD · last change 2026-11-11: Reference-conditioned streaming audio-video adapters for H3 Ref2VA, using three denoising steps per chunk. Separate opening and continuation LoRAs handle the first chunk and subsequent chunks with clean audiovisual history.
- [VideoRebirthAI/hyperflow-h3-flash](https://huggingface.co/VideoRebirthAI/hyperflow-h3-flash) · HyperFlow / H3 Flash · last change 2026-11-14: HyperFlow H3 Flash is Video Rebirth’s compressed MiniMax-H3 transformer for joint video and stereo audio generation in 4, 6 or 8 steps. It combines pruning, low-rank factorization and two-time conditioning, with FL2VA and Ref2VA weights in INT8, GGUF and BF16.

## Pages of 11 November 2026 no longer reachable

- [Perflow-Shuai/MiniMax-H3-3Step-LoRA](https://huggingface.co/Perflow-Shuai/MiniMax-H3-3Step-LoRA) · Perflow H3 AR / 3-Step
- [DANNY621/H3-World](https://huggingface.co/DANNY621/H3-World) · H3-World
