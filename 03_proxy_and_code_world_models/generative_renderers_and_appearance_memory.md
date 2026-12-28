# Proxy-Conditioned Generative Renderers & Persistent Appearance Memory

[<- Back to Branch Overview](./README.md) | [<- Back to Repository Overview](../README_en.md)

This subtopic covers the transformation of video diffusion models into **controllable neural renderers with persistent long-horizon appearance memory** (2025.01-2026.12, **52** papers). Building on 3D tracking, intrinsic G-buffer, and spatial-blocking renderers (`Diffusion as Shader`, `DiffusionRenderer`, `X2Video`, `FrameDiffuser`, `RenderFlow`, `Generative World Renderer`, `TRON`, `LooseControlVideo`, `LightCrafter`, `DAR`, `RGBX-Next`, `NeuRender`, `RenderWeave`), the field branched into two fast-moving axes: (1) **generalizable, few-step, real-time streaming renderers and runtime stacks** (`AlayaRenderer-Flash`, `Magpie`, `LynnReal-Omni 1.0/2.0`, `AgentGarten`, `Matrix-Game 4.0`, `SolarRenderer`, `AnyGameRenderer`, `UniWorld`, `PlayGen2`, `GameWM`, `ContextRenderer`, `Zing-1.0`, `LuxAvatar`, `NeurCo`, `MaLiang`, `Vidu S3`, `EdenLive`, `CSVR`, `Roblox Reality`, `StreamRender-H3`, `PixRenderer`); and (2) **persistent appearance memory across camera revisits and dynamic motion** (`Closing the Loop`, `WorldWeave`, `CoCode-World`, `Paintress`, `Lyris`, `M2R`, `CamCanvas`, `MemoRenderer`, `Ref-Renderer`, `MemCWM`, `Onto`, `WorldBind`, `WorldRender`, `Object Anchor`, `Code as Memory`, `WorldGPT`).

---

## Quick Index (Chronological Order, 52 Papers)

| # | ID | Date | Short Name | Venue | Core Renderer Interface / Memory Mechanism | Key Highlight | Links |
|---:|:---:|:---:|---|---|---|---|---|
| 1 | [CV-034](#CV-034) | `2025-01-07` | **Diffusion as Shader** | `SIGGRAPH 2025` | 3D Tracking Proxy + Video Diffusion | 3D point-tracking videos unifying mesh-to-video, camera control, motion transfer & object manipulation | [Paper](https://arxiv.org/abs/2501.03847) · [Code/Page](https://igl-hkust.github.io/das/) |
| 2 | [CV-482](#CV-482) | `2025-01-30` | **DiffusionRenderer** | `CVPR 2025` | G-Buffer Forward/Inverse Video Rendering Diffusion | Dual inverse-to-G-buffer and forward G-buffer-to-video diffusion rendering for relighting & material edits | [Paper](https://arxiv.org/abs/2501.18590) |
| 3 | [CV-500](#CV-500) | `2025-10-09` | **X2Video** | `arXiv` | Intrinsic PBR Channels (Albedo/Normal/Roughness) -> Video Diffusion | Intrinsic PBR channels (albedo/normal/roughness/irradiance) + Hybrid Self-Attention (+InteriorVideo) | [Paper](https://arxiv.org/abs/2510.08530) · [Code/Page](https://luckyhzt.github.io/x2video) |
| 4 | [CV-503](#CV-503) | `2025-12-18` | **FrameDiffuser** | `arXiv` | Interactive 3D G-Buffer Stream -> Autoregressive Frame Diffusion | Autoregressive frame-by-frame G-buffer neural forward rendering via ControlNet + ControlLoRA | [Paper](https://arxiv.org/abs/2512.16670) · [Code/Page](https://framediffuser.jdihlmann.com/) |
| 5 | [CV-506](#CV-506) | `2026-01-11` | **RenderFlow** | `CVPR 2026` | 3D G-Buffers + PBR Keyframes -> Single-Step Flow Matching Render | Deterministic single-step flow-matching G-buffer neural rendering with sparse PBR keyframes | [Paper](https://arxiv.org/abs/2601.06928) |
| 6 | [CV-509](#CV-509) | `2026-04-02` | **Generative World Renderer** | `arXiv` | AAA Game G-Buffers -> Generative Forward/Inverse Rendering | 4M-frame AAA game RGB + 5-channel G-buffer corpus for bidirectional forward/inverse world rendering | [Paper](https://arxiv.org/abs/2604.02329) · [Code/Page](https://alaya-studio.github.io/renderer/) |
| 7 | [CV-521](#CV-521) | `2026-06-09` | **TRON** | `arXiv` | 3D Gaussian Ray Tracing -> Orchestrated Neural Video Rendering | 3D Gaussian ray-tracing radiometric scaffold orchestrating a lightweight neural renderer (2.1M frames) | [Paper](https://arxiv.org/abs/2606.11314) · [Code/Page](https://research.nvidia.com/labs/sil/projects/tron/) |
| 8 | [CV-150](#CV-150) | `2026-06-17` | **LooseControlVideo** | `ECCV 2026` | 3D/4D Scene Programs | Sparse 3D oriented bounding boxes + DNOCS encoding for directorial spatial blocking | [Paper](https://arxiv.org/abs/2606.19495) · [Code/Page](https://shariqfarooq123.github.io/LooseControlVideo/) |
| 9 | [CV-526](#CV-526) | `2026-07-09` | **LightCrafter** | `arXiv` | PBR Intrinsic Buffers -> Video Diffusion Relighting | Target-lit PBR proxy video translation preserving light transport & long-form temporal consistency | [Paper](https://arxiv.org/abs/2607.08016) · [Code/Page](https://www.zixinguo.me/lightcrafter) |
| 10 | [CV-528](#CV-528) | `2026-07-21` | **AlayaRenderer-Flash** | `arXiv` | Physics Engine World States -> 30 FPS Generative Video Renderer | Few-step causal AlayaRenderer-Flash reaching 31.54 FPS (30 FPS playable physics world) | [Paper](https://arxiv.org/abs/2607.18703) · [Code/Page](https://alaya-renderer-flash.alayalab.ai/) |
| 11 | [CV-530](#CV-530) | `2026-07-23` | **Closing the Loop** | `arXiv` | 3D Engine Depth/Geometry Proxies -> Revisit-Consistent Video | Training-free temporal KV retrieval + spatial pose/depth reprojection for autoregressive loop closure | [Paper](https://arxiv.org/abs/2607.21848) · [Code/Page](https://wenchao-m.github.io/ClosetheLoop.github.io/) |
| 12 | [CV-170](#CV-170) | `2026-07-30` | **DAR** | `arXiv` | Executable Code World Model + Video Renderer | Neural 4D G-buffer (surface tracks + world coordinates + normals) decoupling camera vs object motion (+DAR-4D) | [Paper](https://arxiv.org/abs/2608.00094) |
| 13 | [CV-532](#CV-532) | `2026-08-14` | **RGBX-Next** | `arXiv` | 3D G-Buffers -> Generative Forward & Inverse Video Rendering | Unified DiT fine-tuning recipe for G-buffer forward and inverse rendering across images, videos & streams | [Paper](https://arxiv.org/abs/2608.13929) |
| 14 | [CV-536](#CV-536) | `2026-08-27` | **Magpie** | `arXiv` | Game Engine Loop + Prototype Proxy -> Real-Time World Renderer | Independent Render Server translating game-engine white-box loops into real-time playable video | [Paper](https://arxiv.org/abs/2608.27168) · [Code/Page](https://zhanxy.xyz/Magpie-website) |
| 15 | [CV-188](#CV-188) | `2026-09-14` | **LynnReal-Omni** | `arXiv` | Editable 3D Renders / Game States -> Video Diffusion | 32B/27B-Flash unified multimodal DiT combining 3D renders, game footage & references (377 ms Flash) | [Paper](https://arxiv.org/abs/2609.15863) · [Code/Page](https://github.com/LynnReal-AI/LynnReal-Omni) |
| 16 | [CV-443](#CV-443) | `2026-09-28` | **WorldWeave** | `arXiv` | Deterministic 3D Geometry Compilation -> Depth Proxy Video | Terrain outpainting + deterministic 3D scene compilation + strictly read-only depth proxy interface | [Paper](https://arxiv.org/abs/2609.34221) · [Code/Page](https://laiyindagm.github.io/WorldWeave/) |
| 17 | [CV-225](#CV-225) | `2026-10-08` | **AgentGarten** | `arXiv` | Executable Simulation & Game Engines -> Neural Video Renderer | Adversarial Forcing history-prefilling distillation connecting code worlds to shared real-time renderers | [Paper](https://arxiv.org/abs/2610.12374) · [Code/Page](https://mirros-lab.github.io/agent-garten) |
| 18 | [CV-242](#CV-242) | `2026-10-20` | **Matrix-Game 4.0** | `arXiv` | Game Engine Code / Low-Poly Proxy -> Streaming Video Renderer | 1-2 step 4-frame chunk-causal game renderer hitting 60-83 FPS and 112 ms latency on RTX 5090 | [Paper](https://arxiv.org/abs/2610.27999) · [Code/Page](https://github.com/SkyworkAI/Matrix-Game) |
| 19 | [CV-245](#CV-245) | `2026-10-20` | **SolarRenderer** | `arXiv` | Engine / Coding-Agent Proxy -> Video Renderer | Dual-LoRA type-agnostic 4-step structural renderer (12.3x speedup, 11 unseen proxy types zero-shot) | [Paper](https://arxiv.org/abs/2610.28630) · [Code/Page](https://github.com/Enderfga/SolarRenderer) |
| 20 | [CV-249](#CV-249) | `2026-10-22` | **AnyGameRenderer** | `arXiv` | Agent-Built Game Blockouts -> Video Renderer | Pure RGB programmer-art blockout rendering across game genres reducing hallucination & missed entities | [Paper](https://arxiv.org/abs/2610.31466) · [Code/Page](https://alaya-lab.github.io/AnyGameRenderer) |
| 21 | [CV-556](#CV-556) | `2026-10-23` | **UniWorld** | `arXiv` | Physics-Simulator Depth Stream -> Stateful Causal Video Renderer | Four-way synchronization + Boundary Clean-Latent guidance for stateful streaming depth rendering | [Paper](https://arxiv.org/abs/2610.32381) · [Code/Page](https://zephipage.github.io/UniWorld) |
| 22 | [CV-266](#CV-266) | `2026-11-05` | **PlayGen2** | `arXiv` | Executable Code World Model + Video Renderer | Voxel occupancy + ID-indexed 3D entity memory decoupled from rendering (~160 ms on Apple M4 Pro) | [Paper](https://arxiv.org/abs/2611.07867) · [Code/Page](https://github.com/MajorDavidZhang/PlayGen-2) |
| 23 | [CV-277](#CV-277) | `2026-11-11` | **CoCode-World** | `arXiv` | Executable Code World Model + Video Renderer | Spatially tiled dual-player 3D proxy + reference layout for single-pass multi-view identity consistency | [Paper](https://arxiv.org/abs/2611.15602) · [Code/Page](https://iapple233.github.io/CCW/) |
| 24 | [CV-282](#CV-282) | `2026-11-14` | **GameWM** | `arXiv` | GameWM-Engine Proxy Video -> Video Model | Interaction-centric split: engine guarantees rules/layout while GameWM-VM generates rich interaction physics | [Paper](https://arxiv.org/abs/2611.19247) · [Code/Page](https://github.com/hebing-sjtu/GameWM) |
| 25 | [CV-294](#CV-294) | `2026-11-19` | **ContextRenderer** | `arXiv` | Engine / Agent-Built Proxies -> Autoregressive Video Diffusion | Dynamic Context Learning + Recurrent History Compression + Cross-Representation Flow Alignment (+WorldPrism) | [Paper](https://arxiv.org/abs/2611.25838) · [Code/Page](https://rainzor.github.io/contextrenderer/) |
| 26 | [CV-296](#CV-296) | `2026-11-20` | **Zing-1.0** | `arXiv` | WorldKit Executable Proxy Engine -> Streaming Video Renderer | Full-stack Controllable Rendering spec + WorldKit engine + compressed-KV runtime (23.82 FPS at 480p) | [Paper](https://arxiv.org/abs/2611.27336) · [Code/Page](https://zing.loopit.me/) |
| 27 | [CV-298](#CV-298) | `2026-11-21` | **Paintress (Eidetic CWM)** | `arXiv` | Executable Geometric Proxy + 3DGS Memory -> Video Renderer | Read/write-decoupled 3DGS appearance memory paired with metric geometric proxies (+Expedition-33) | [Paper](https://arxiv.org/abs/2611.28878) · [Code/Page](https://gabrielinger.github.io/Eidetic-Code-World-Model/) |
| 28 | [CV-563](#CV-563) | `2026-11-23` | **Lyris** | `arXiv` | Persistent 3D Point-Cloud Memory + VLM 3D Box Layout -> Video | Persistent point-cloud memory + VLM-authored 3D box layouts for 3-minute, 50m walkthrough revisits | [Paper](https://arxiv.org/abs/2611.31239) · [Code/Page](http://research.nvidia.com/labs/sil/projects/lyris) |
| 29 | [CV-303](#CV-303) | `2026-11-24` | **M2R (A Mesh to Remember)** | `arXiv` | Coding-Agent 3D Mesh World + Surface-Memory Video Renderer | 3D mesh surface-addressable feature memory moving with dynamic objects at 720p 40 FPS | [Paper](https://arxiv.org/abs/2611.32445) · [Code/Page](https://research.nvidia.com/labs/sil/projects/m2r/) |
| 30 | [CV-312](#CV-312) | `2026-11-25` | **Neural Rendering Compiler (NeurCo)** | `arXiv` | Declarative Scene Program -> Frozen Video Model | Automated model capability probing + declarative scene IR compiler (+VComBench 380 tasks) | [Paper](https://arxiv.org/abs/2611.34680) · [Code/Page](https://github.com/OpenRaiser/NeurCo) |
| 31 | [CV-567](#CV-567) | `2026-11-25` | **LuxAvatar** | `arXiv` | Animatable 3D Intrinsic Gaussian Proxy -> Causal Neural Shader | Animatable 3D intrinsic Gaussian PBR proxy + 2-step causal neural shader for real-time portrait relighting | [Paper](https://arxiv.org/abs/2611.34940) · [Code/Page](https://sypj-98.github.io/luxavatar/) |
| 32 | [CV-316](#CV-316) | `2026-11-26` | **MaLiang** | `arXiv` | Numerical Canvas Game-State Code -> Video Renderer | Native integer-ID 'Numerical Canvas' conditioning bypassing proxy rendering & VAE encoding (22 FPS) | [Paper](https://arxiv.org/abs/2611.35782) · [Code/Page](https://github.com/YeyingLab/MaLiang) |
| 33 | [CV-568](#CV-568) | `2026-11-26` | **CamCanvas** | `arXiv` | Rendered 3D Panorama/Point-Cloud Canvas -> Video World Model | Outside-window panorama & point-cloud canvas supplying noise-free views for instant camera jumps (+Return Test) | [Paper](https://arxiv.org/abs/2611.36476) |
| 34 | [CV-323](#CV-323) | `2026-11-27` | **MemoRenderer** | `arXiv` | Engine/Code Proxy + Geometry-Aligned Memory Renderer | World/Canonical Coordinate Maps (WCM/CCM) + deduplicated instance KV memory bank (+CodeMemBench) | [Paper](https://arxiv.org/abs/2611.37359) · [Code/Page](https://dantargaryen.github.io/memorenderer-project-page/) |
| 35 | [CV-341](#CV-341) | `2026-11-30` | **Ref-Renderer** | `arXiv` | Code World Model Geometric Proxy + Appearance Renderer | Decoupled geometric streams + 3D RoPE single-frame asset anchors cutting appearance tokens 38x | [Paper](https://arxiv.org/abs/2611.41277) · [Code/Page](https://aawangas.github.io/ref-renderer/) |
| 36 | [CV-346](#CV-346) | `2026-12-01` | **ProxyCam** | `arXiv` | Executable Code World Model + Video Renderer | MLLM-built 3D primitive proxies paired along source & target views for extreme camera reshooting | [Paper](https://arxiv.org/abs/2612.00794) · [Code/Page](https://github.com/SeonggwanKo/ProxyCam) |
| 37 | [CV-363](#CV-363) | `2026-12-03` | **Vidu S3** | `arXiv` | Real-Time Code-Driven Gaming & Interactive Video | Large MoE 1080p real-time consumer-GPU model family with native stereo views & live code gaming | [Paper](https://arxiv.org/abs/2612.05429) · [Code/Page](https://github.com/shengshu-ai/Vidu-S3) |
| 38 | [CV-367](#CV-367) | `2026-12-03` | **MemCWM** | `arXiv` | Depth-Proxy Code World Model -> Causal Video Renderer | Zero-extra-token proxy depth reprojection into reference channels + revisit gating (1/7th overhead) | [Paper](https://arxiv.org/abs/2612.06486) · [Code/Page](https://github.com/leduy99/MemCWM) |
| 39 | [CV-371](#CV-371) | `2026-12-04` | **Onto (Being Before Seeing)** | `arXiv` | Coding-Agent 3D Scaffold / Scene Harness + Video World | Explicit pre-built 3D geometric scaffolds anchoring camera paths, surface appearance memory & Scene Harness | [Paper](https://arxiv.org/abs/2612.07009) · [Code/Page](https://yihua7.github.io/OnTo-website/) |
| 40 | [CV-379](#CV-379) | `2026-12-07` | **LynnReal-Omni 2.0** | `arXiv` | White-Box 3D Authoring Proxies -> 1080p Multimodal Video DiT | 27B Omni-Director (RLOO) + 32B/27B-Flash renderers + 1-step 1080p Omni-Refiner (#1 on WorldDraft) | [Paper](https://arxiv.org/abs/2612.11071) · [Code/Page](https://github.com/LynnReal-AI/LynnReal) |
| 41 | [CV-384](#CV-384) | `2026-12-07` | **WorldBind** | `arXiv` | Blender 4D Authoring Agent + XYZ-Guided Video Gen | Paired RGB + shared world-coordinate XYZ inputs with cross-time reprojection self-supervision | [Paper](https://arxiv.org/abs/2612.11686) · [Code/Page](https://worldbind.github.io/) |
| 42 | [CV-385](#CV-385) | `2026-12-07` | **WorldRender** | `arXiv` | Executable Code World Model + Video Renderer | Multi-LOD colored/whitebox proxy + G-buffer loop-closure dataset & geometry-guided memory renderer | [Paper](https://arxiv.org/abs/2612.11702) · [Code/Page](https://github.com/TencentARC/WorldRender) |
| 43 | [CV-386](#CV-386) | `2026-12-07` | **EdenLive** | `arXiv` | Coding-Agent / Game-Engine Proxy Videos -> Real-Time Video Renderer | Shared leakage-suppressing feature space + one-chunk lookahead streaming at 720p >24 FPS on 1 GPU | [Paper](https://arxiv.org/abs/2612.11880) · [Code/Page](https://vast-eden.ai/?p=edenlive) |
| 44 | [CV-389](#CV-389) | `2026-12-09` | **Object Anchor** | `arXiv` | Executable Code World Model + Video Renderer | InstRoPE (instance ID + 6-DoF camera-to-anchor transform) + HyperScene artist-modeled dataset | [Paper](https://arxiv.org/abs/2612.14777) · [Code/Page](https://genuxtech.com/research/object-anchor/) |
| 45 | [CV-408](#CV-408) | `2026-12-15` | **CSVR** | `arXiv` | Code 3D World Simulator + Real-Time LTX Video Renderer | Shaded coarse RGB vs whitebox proxy ablation + early-step LTX-2.5 streaming at 24-25.45 FPS | [Paper](https://arxiv.org/abs/2612.25010) · [Code/Page](https://yisuanwang.github.io/CSVR) |
| 46 | [CV-577](#CV-577) | `2026-12-16` | **Roblox Reality** | `Technical Report` | Roblox Game Engine Simulation Stream -> Autoregressive Video World Model | Authoritative Roblox Game Engine paired with a 17B autoregressive Video World Model for live preview | [Paper](https://about.roblox.com/newsroom/2026/12/inside-roblox-realitys-first-player-preview) · [Code/Page](https://about.roblox.com/newsroom/2026/12/inside-roblox-realitys-first-player-preview) |
| 47 | [CV-582](#CV-582) | `2026-12-18` | **NeuRender** | `arXiv` | Game-Engine G-Buffers & Renders -> Streaming Neural Renderer | Unified causal few-step renderer accepting both engine G-buffers and renders (+NeuRender-Unreal) | [Paper](https://arxiv.org/abs/2612.31579) |
| 48 | [CV-591](#CV-591) | `2026-12-21` | **RenderWeave** | `arXiv` | Unreal Engine Depth & Object-ID Buffers -> Object-Centric Neural Renderer | Object-routed attention + canvas guidance over UE depth & object-ID buffers (+RenderWeave Worlds) | [Paper](https://arxiv.org/abs/2612.35623) |
| 49 | [CV-593](#CV-593) | `2026-12-22` | **Code as Memory** | `arXiv` | Compact Scene Code Memory -> Proxy Video -> Frozen Video Diffusion | Training-free compact scene code as Implicit World Memory (22.46 KiB avg, 2-4 orders smaller) | [Paper](https://arxiv.org/abs/2612.36366) |
| 50 | [CV-600](#CV-600) | `2026-12-23` | **StreamRender-H3** | `arXiv` | Code Game Engine Semantic Maps -> Real-Time Streaming Diffusion Renderer | Flat semantic-map engine interface + 2-step DMD + agent-optimized Fast Causal H3 VAE (218ms/step on GB200) | [Paper](https://arxiv.org/abs/2612.39090) · [Code/Page](https://github.com/NVlabs/Sana/tree/sol-engine/models/streamrender_h3) |
| 51 | [CV-609](#CV-609) | `2026-12-24` | **WorldGPT** | `arXiv` | Executable 3D Scene Programs -> Geometry-Grounded Video Synthesis | Region-aware flow matching + geometry-addressed appearance memory with validity filtering (+24K suite) | [Paper](https://arxiv.org/abs/2612.41293) |
| 52 | [CV-610](#CV-610) | `2026-12-24` | **PixRenderer** | `arXiv` | Game-Engine / Simulator Render Proxies -> 25.65 FPS VAE-Free Renderer | 5B VAE-free streaming renderer with Feature-Coupled Streaming Decoder hitting 25.65 FPS (2.3x faster response) | [Paper](https://arxiv.org/abs/2612.41443) · [Code/Page](https://github.com/Enderfga/PixRenderer) |

---

## Detailed Paper Entries (52 Papers)

<a id="CV-034"></a>
### 1. Diffusion as Shader: 3D-aware Video Diffusion for Versatile Video Generation Control (Diffusion as Shader)
- **Metadata**: `2025-01-07` | `SIGGRAPH 2025` | [Paper](https://arxiv.org/abs/2501.03847) | [Code/Page](https://igl-hkust.github.io/das/) | `Hybrid Code->Proxy->Video` · `3D Tracking Proxy + Video Diffusion` | `ID: arxiv:2501.03847`
- **Pain Point**: Existing controllable video diffusion methods rely on isolated 2D cues (optical flow, edges) and lack a unified 3D interface spanning camera control, mesh rendering, motion transfer, and object manipulation.
- **Core Method & Insight**: Diffusion as Shader (DaS) treats video as a 2D projection of dynamic 3D content, using 3D tracking videos as a universal 3D-aware conditioning signal for video diffusion acting as a neural shader. Editing point trajectories and viewpoints inside tracking videos seamlessly covers mesh-to-video, camera control, motion transfer, and object manipulation within one architecture.
- **Key Results & Positioning**: SIGGRAPH 2025 landmark achieving cross-task controllability with <10K training videos (3 days on 8x H800), establishing the 'video diffusion as 3D neural shader' paradigm.

<a id="CV-482"></a>
### 2. DiffusionRenderer: Neural Inverse and Forward Rendering with Video Diffusion Models (DiffusionRenderer)
- **Metadata**: `2025-01-30` | `CVPR 2025` | [Paper](https://arxiv.org/abs/2501.18590) | `Hybrid Code->Proxy->Video` · `G-Buffer Forward/Inverse Video Rendering Diffusion` | `ID: arxiv:2501.18590`
- **Pain Point**: Classical physically-based rendering requires explicit 3D geometry, materials, and lighting that are impractical to acquire for real-world scenes.
- **Core Method & Insight**: DiffusionRenderer solves inverse and forward rendering jointly with video diffusion priors: an inverse model estimates G-buffers from real videos (supplying editing interfaces and training pairs), while a forward neural renderer synthesizes photorealistic relit videos directly from G-buffers without explicit light transport.
- **Key Results & Positioning**: CVPR 2025 paper outperforming prior inverse/forward rendering baselines and enabling relighting, material editing, and object insertion from a single input video.

<a id="CV-500"></a>
### 3. X2Video: Adapting Diffusion Models for Multimodal Controllable Neural Video Rendering (X2Video)
- **Metadata**: `2025-10-09` | `arXiv` | [Paper](https://arxiv.org/abs/2510.08530) | [Code/Page](https://luckyhzt.github.io/x2video) | `Hybrid Code->Proxy->Video` · `Intrinsic PBR Channels (Albedo/Normal/Roughness) -> Video Diffusion` | `ID: arxiv:2510.08530`
- **Pain Point**: Video diffusion models lack parametric disentangled control over color, material, geometry, and lighting, and struggle with long-range consistency under intrinsic guidance.
- **Core Method & Insight**: X2Video conditions video diffusion on intrinsic PBR channels (albedo, normal, roughness, metallicity, irradiance) alongside reference images and global/local text via Hybrid Self-Attention, Masked Cross-Attention, and Recursive Sampling, trained on the newly assembled InteriorVideo dataset (1,154 rooms across 295 scenes).
- **Key Results & Positioning**: Generates long, temporally consistent, photorealistic videos supporting parametric tuning and multi-modal editing of color, material, geometry, and illumination.

<a id="CV-503"></a>
### 4. FrameDiffuser: G-Buffer-Conditioned Diffusion for Neural Forward Frame Rendering (FrameDiffuser)
- **Metadata**: `2025-12-18` | `arXiv` | [Paper](https://arxiv.org/abs/2512.16670) | [Code/Page](https://framediffuser.jdihlmann.com/) | `Hybrid Code->Proxy->Video` · `Interactive 3D G-Buffer Stream -> Autoregressive Frame Diffusion` | `ID: arxiv:2512.16670`
- **Pain Point**: Single-image G-buffer renderers flicker over time, while full-sequence video renderers like DiffusionRenderer require entire sequences upfront and are too heavy for interactive games.
- **Core Method & Insight**: FrameDiffuser introduces an autoregressive frame-by-frame neural renderer conditioned on incoming 3D G-buffer streams and its own previously generated frame using dual ControlNet (structure) + ControlLoRA (temporal coherence) with a three-stage training schedule specialized per environment.
- **Key Results & Positioning**: Sustains stable temporal consistency over hundreds to thousands of interactive frames with accurate lighting, shadows, and reflections.

<a id="CV-506"></a>
### 5. RenderFlow: Single-Step Neural Rendering via Flow Matching (RenderFlow)
- **Metadata**: `2026-01-11` | `CVPR 2026` | [Paper](https://arxiv.org/abs/2601.06928) | `Hybrid Code->Proxy->Video` · `3D G-Buffers + PBR Keyframes -> Single-Step Flow Matching Render` | `ID: arxiv:2601.06928`
- **Pain Point**: Multi-step diffusion G-buffer renderers introduce high latency and stochasticity that compromise physical accuracy and temporal consistency.
- **Core Method & Insight**: RenderFlow formulates forward G-buffer neural rendering as an end-to-end deterministic single-step flow-matching model with optional sparse PBR keyframe guidance, plus a lightweight adapter repurposing the model for inverse intrinsic decomposition.
- **Key Results & Positioning**: CVPR 2026 paper achieving near real-time photorealistic rendering that bridges generative efficiency with PBR precision.

<a id="CV-509"></a>
### 6. Generative World Renderer (Generative World Renderer)
- **Metadata**: `2026-04-02` | `arXiv` | [Paper](https://arxiv.org/abs/2604.02329) | [Code/Page](https://alaya-studio.github.io/renderer/) | `Hybrid Code->Proxy->Video` · `AAA Game G-Buffers -> Generative Forward/Inverse Rendering` | `ID: arxiv:2604.02329`
- **Pain Point**: Scaling generative forward and inverse rendering to real-world domains is bottlenecked by the limited visual realism and temporal coherence of synthetic training datasets.
- **Core Method & Insight**: Generative World Renderer curates 4M continuous 720p/30 FPS frames of synchronized RGB and 5 G-buffer channels from visually complex AAA games (including adverse weather and motion blur) via dual-screen capture, plus a VLM evaluation protocol for label-free inverse rendering.
- **Key Results & Positioning**: Substantially boosts cross-dataset inverse rendering generalization and enables prompt-driven style editing of AAA game G-buffer streams.

<a id="CV-521"></a>
### 7. TRON: Tracing Rays to Orchestrate a Neural Renderer for 3D Gaussian Reconstructions (TRON)
- **Metadata**: `2026-06-09` | `arXiv` | [Paper](https://arxiv.org/abs/2606.11314) | [Code/Page](https://research.nvidia.com/labs/sil/projects/tron/) | `Hybrid Code->Proxy->Video` · `3D Gaussian Ray Tracing -> Orchestrated Neural Video Rendering` | `ID: arxiv:2606.11314`
- **Pain Point**: Pure PBR on reconstructed 3D Gaussians fails relighting under imperfect geometry/materials, while pure neural renderers lack explicit 3D scene handles for interactive editing.
- **Core Method & Insight**: TRON regularizes 3D Gaussian material fields with inverse-rendering priors and repurposes ray tracing to emit a structured radiometric 3D scaffold rather than final pixels, driving a lightweight neural renderer pretrained and fine-tuned on 2.1M synthetic and captured frames.
- **Key Results & Positioning**: Outperforms Gaussian relighting in realism and prior neural renderers in editability and speed, enabling interactive relighting, object motion, insertion, and material edits.

<a id="CV-150"></a>
### 8. LooseControlVideo: Directorial Video Control using Spatial Blocking (LooseControlVideo)
- **Metadata**: `2026-06-17` | `ECCV 2026` | [Paper](https://arxiv.org/abs/2606.19495) | [Code/Page](https://shariqfarooq123.github.io/LooseControlVideo/) | `Hybrid Code->Proxy->Video` · `3D/4D Scene Programs` | `ID: arxiv:2606.19495`
- **Pain Point**: Depth-conditioned video models require painstaking frame-by-frame dense depth authoring in multi-object deformable scenes, limiting directorial iteration.
- **Core Method & Insight**: LooseControlVideo borrows theatrical spatial blocking using sparse 3D oriented bounding boxes encoded via DNOCS (capturing 3D size, orientation, and depth-ordered occlusion) to fine-tune Wan 2.2, letting creators revise trajectories locally while diffusion fills realistic occlusions and deformations.
- **Key Results & Positioning**: ECCV 2026 paper achieving 1.2x-3x lower trajectory error, 2x rigid-body motion consistency, and 1.5x-2x occlusion accuracy over 2D box and flow baselines on nuScenes, HO-3D, and BEHAVE.

<a id="CV-526"></a>
### 9. LightCrafter: PBR-Conditioned Video Diffusion Refinement for Controllable and Consistent Relighting (LightCrafter)
- **Metadata**: `2026-07-09` | `arXiv` | [Paper](https://arxiv.org/abs/2607.08016) | [Code/Page](https://www.zixinguo.me/lightcrafter) | `Hybrid Code->Proxy->Video` · `PBR Intrinsic Buffers -> Video Diffusion Relighting` | `ID: arxiv:2607.08016`
- **Pain Point**: Inverse-then-PBR relighting fails on global illumination, whereas direct video-to-video relighting struggles to teach diffusion models environment maps and loses long-form stability.
- **Core Method & Insight**: LightCrafter reformulates video relighting as proxy translation: it renders a PBR proxy under target illumination—baking lighting targets directly into pixels—and post-trains CogVideoX on paired synthetic and unpaired real clips to synthesize global illumination and photorealism.
- **Key Results & Positioning**: Outperforms prior SOTA on real-world video relighting benchmarks and contributes an accompanying synthetic relighting benchmark.

<a id="CV-528"></a>
### 10. Generative World Renderer at the Speed of Play (AlayaRenderer-Flash)
- **Metadata**: `2026-07-21` | `arXiv` | [Paper](https://arxiv.org/abs/2607.18703) | [Code/Page](https://alaya-renderer-flash.alayalab.ai/) | `Hybrid Code->Proxy->Video` · `Physics Engine World States -> 30 FPS Generative Video Renderer` | `ID: arxiv:2607.18703`
- **Pain Point**: The original AlayaRenderer operated at 0.56 FPS, prohibiting real-time interactive gameplay from physics-engine G-buffer streams.
- **Core Method & Insight**: AlayaRenderer-Flash converts AlayaRenderer into a few-step causal autoregressive streaming model with lightweight distilled codecs for fast latent encoding/decoding while preserving G-buffer and text-prompt interfaces over unbounded streams.
- **Key Results & Positioning**: Accelerates inference by ~56x from 0.56 FPS to 31.54 FPS, powering a fully playable physics-engine generative world at 30 FPS.

<a id="CV-530"></a>
### 11. Closing the Loop: Training-Free Revisit Consistency for Autoregressive Generative Rendering (Closing the Loop)
- **Metadata**: `2026-07-23` | `arXiv` | [Paper](https://arxiv.org/abs/2607.21848) | [Code/Page](https://wenchao-m.github.io/ClosetheLoop.github.io/) | `Hybrid Code->Proxy->Video` · `3D Engine Depth/Geometry Proxies -> Revisit-Consistent Video` | `ID: arxiv:2607.21848`
- **Pain Point**: Autoregressive engine-to-video renderers with bounded KV caches regenerate inconsistent textures when cameras revisit locations after prior context is evicted.
- **Core Method & Insight**: Closing the Loop exploits correspondences the 3D engine already computes—training-free—by retrieving pose-matched historical latent chunks into the KV cache and biasing token attention via camera-pose and depth reprojection toward geometrically matching surface patches.
- **Key Results & Positioning**: Outperforms training-free revisit baselines on TartanAir and TartanGround loop-closure trajectories without degrading overall video quality.

<a id="CV-170"></a>
### 12. Video Models as Native 4D Renderers: World-Grounded Conditioning from Animated Mesh (DAR)
- **Metadata**: `2026-07-30` | `arXiv` | [Paper](https://arxiv.org/abs/2608.00094) | `Hybrid Code->Proxy->Video` · `Executable Code World Model + Video Renderer` | `ID: arxiv:2608.00094`
- **Pain Point**: Using depth maps and camera rays for 4D mesh rendering entangles camera motion with object motion in camera-dependent coordinates.
- **Core Method & Insight**: DAR extends Wan2.2 Plucker-ray camera conditioning into a joint camera+geometry interface projecting a neural 4D G-buffer (surface tracking maps, camera-independent world-coordinate maps, and surface normals) via widened control adapters that preserve I2V priors.
- **Key Results & Positioning**: On the 68-case DAR-4D benchmark, LoRA DAR reaches PSNR 23.22 / SSIM 0.895 / LPIPS 0.134 (+1.54 dB over Wan2.2-Depth) and full fine-tuning reaches 25.36 / 0.917.

<a id="CV-532"></a>
### 13. RGBX-Next: Towards Realistic Generative Rendering from G-Buffers (RGBX-Next)
- **Metadata**: `2026-08-14` | `arXiv` | [Paper](https://arxiv.org/abs/2608.13929) | `Hybrid Code->Proxy->Video` · `3D G-Buffers -> Generative Forward & Inverse Video Rendering` | `ID: arxiv:2608.13929`
- **Pain Point**: Traditional 3D rendering lacks generative flexibility while diffusion models lack pixel-exact G-buffer forward/inverse controllability across static, video, and streaming modalities.
- **Core Method & Insight**: RGBX-Next provides a unified DiT fine-tuning recipe enabling both inverse G-buffer estimation from images, videos, and streams and forward photorealistic rendering from G-buffers within a consistent generative framework.
- **Key Results & Positioning**: Achieves strong photorealistic forward rendering and intrinsic decomposition quality with planned public model releases.

<a id="CV-536"></a>
### 14. Magpie: Real-Time World Renderer for Interactive Games (Magpie)
- **Metadata**: `2026-08-27` | `arXiv` | [Paper](https://arxiv.org/abs/2608.27168) | [Code/Page](https://zhanxy.xyz/Magpie-website) | `Hybrid Code->Proxy->Video` · `Game Engine Loop + Prototype Proxy -> Real-Time World Renderer` | `ID: arxiv:2608.27168`
- **Pain Point**: Game prototyping requires costly bespoke 3D art, materials, and lighting, whereas end-to-end video models fail to enforce reproducible gameplay state and rules.
- **Core Method & Insight**: Magpie decouples gameplay execution from visual synthesis at the system level: designers define scenes and rules in a standard game engine that resolves player actions and maintains state, while an independent Render Server synthesizes photorealistic frames from engine white-box streams in real time.
- **Key Results & Positioning**: Preserves deterministic gameplay designability and reproducibility while removing early prototype dependence on full 3D art production.

<a id="CV-188"></a>
### 15. LynnReal-Omni: Native multi-modal Video Generation for Agentic Visual Workflows (LynnReal-Omni)
- **Metadata**: `2026-09-14` | `arXiv` | [Paper](https://arxiv.org/abs/2609.15863) | [Code/Page](https://github.com/LynnReal-AI/LynnReal-Omni) | `Hybrid Code->Proxy->Video` · `Editable 3D Renders / Game States -> Video Diffusion` | `ID: arxiv:2609.15863`
- **Pain Point**: Agentic visual workflows need reproducible 3D/game control plus photorealistic rendering, yet existing models fragment T2V, I2V, editing, and structural rendering across separate backbones.
- **Core Method & Insight**: LynnReal-Omni builds a 32B unified multimodal DiT supporting heterogeneous agent inputs (appearance references, editable 3D renders, game captures) alongside a 27B Flash streaming variant with lightweight VAE decoding and the 100-prompt, 20-metric MSAVP benchmark.
- **Key Results & Positioning**: Synthesizes and decodes 22 540p frames on a single H100 in 843 ms (Omni) and 377 ms (Flash), establishing an integrated low-latency agentic rendering backbone.

<a id="CV-443"></a>
### 16. WorldWeave: Growing Persistent Geometric Worlds for Video Generation (WorldWeave)
- **Metadata**: `2026-09-28` | `arXiv` | [Paper](https://arxiv.org/abs/2609.34221) | [Code/Page](https://laiyindagm.github.io/WorldWeave/) | `Hybrid Code->Proxy->Video` · `Deterministic 3D Geometry Compilation -> Depth Proxy Video` | `ID: arxiv:2609.34221`
- **Pain Point**: Video world models lack persistent global structural memory, causing layout drift and geometric distortion during unbounded roaming and viewpoint revisits.
- **Core Method & Insight**: WorldWeave cleanly separates scalable 3D structure compilation from video synthesis: diffusion outpainting grows metric terrain elevation maps, an agent compiles deterministic 3D scene geometry under connectivity constraints, and camera trajectories query geometry strictly through a read-only depth-proxy interface preventing pixel feedback corruption.
- **Key Results & Positioning**: Supports unbounded world growth beyond preset map boundaries while guaranteeing stable geometric consistency across loop closures.

<a id="CV-225"></a>
### 17. AgentGarten: Code Worlds for Evolving Agents (AgentGarten)
- **Metadata**: `2026-10-08` | `arXiv` | [Paper](https://arxiv.org/abs/2610.12374) | [Code/Page](https://mirros-lab.github.io/agent-garten) | `Hybrid Code->Proxy->Video` · `Executable Simulation & Game Engines -> Neural Video Renderer` | `ID: arxiv:2610.12374`
- **Pain Point**: Evolving agents require environments that combine deterministic rule/state consistency with realistic visual observations at real-time interaction speeds.
- **Core Method & Insight**: AgentGarten routes heterogeneous simulators and game engines through a unified structural proxy into a shared neural renderer distilled via Adversarial Forcing—making history prefilling end-to-end differentiable via exact replay plus adversarial real-data supervision—so agents learn tasks and distill policy playbooks in visual loops.
- **Key Results & Positioning**: Enables agents to master visual tasks in just 4 interactive episodes (versus millions in standard RL), demonstrating co-scaling code worlds for evolving agents.

<a id="CV-242"></a>
### 18. Matrix-Game 4.0: Harnessing Video Models for Real-Time Playable Game Worlds (Matrix-Game 4.0)
- **Metadata**: `2026-10-20` | `arXiv` | [Paper](https://arxiv.org/abs/2610.27999) | [Code/Page](https://github.com/SkyworkAI/Matrix-Game) | `Hybrid Code->Proxy->Video` · `Game Engine Code / Low-Poly Proxy -> Streaming Video Renderer` | `ID: arxiv:2610.27999`
- **Pain Point**: Transitioning from controllable video to genuinely playable games requires persistent state, exact rules, and ~100 ms keypress-to-display latency on consumer GPUs.
- **Core Method & Insight**: Matrix-Game 4.0 pairs a lightweight executable game harness and multimodal coding agent with an autoregressive causal video renderer distilled to 4-frame chunks and 1-2 denoising steps over low-poly proxies, dynamic captions, and memory references.
- **Key Results & Positioning**: Achieves 480p 60 FPS playable gameplay (112 ms latency) and 83 FPS steady-state single-step throughput on RTX 5090 (18.2 GiB peak VRAM; 67 FPS on RTX 5080, 58 FPS on RTX 5070Ti), with open code, weights, and assets.

<a id="CV-245"></a>
### 19. SolarRenderer: Few-Step Generative Reference Rendering (SolarRenderer)
- **Metadata**: `2026-10-20` | `arXiv` | [Paper](https://arxiv.org/abs/2610.28630) | [Code/Page](https://github.com/Enderfga/SolarRenderer) | `Hybrid Code->Proxy->Video` · `Engine / Coding-Agent Proxy -> Video Renderer` | `ID: arxiv:2610.28630`
- **Pain Point**: Existing proxy renderers hardcode single-engine formats, require tens of sampling steps or costly per-type distillation, and suffer frame-misalignment during training.
- **Core Method & Insight**: SolarRenderer adapts frozen MiniMax-H3 (33B) with two lightweight LoRAs, injecting arbitrary structural proxies directly into native reference-video slots with natural-language proxy descriptions (no rigid type tokens) and distilling via 4-step structure-guided distribution matching on a 136K-frame engine/YouTube corpus.
- **Key Results & Positioning**: Runs 12.3x faster than 50-step sampling with 768p real-time streaming, achieves SOTA across 16 structural representations, and generalizes zero-shot to 11 unseen formats (skeletons, sketches, point clouds).

<a id="CV-249"></a>
### 20. AnyGameRenderer: Entity-Consistent Generative Rendering Across Games and an Entity-Level Benchmark (AnyGameRenderer)
- **Metadata**: `2026-10-22` | `arXiv` | [Paper](https://arxiv.org/abs/2610.31466) | [Code/Page](https://alaya-lab.github.io/AnyGameRenderer) | `Hybrid Code->Proxy->Video` · `Agent-Built Game Blockouts -> Video Renderer` | `ID: arxiv:2610.31466`
- **Pain Point**: Coding agents build playable blockout games in minutes, but generic video models miscount crowds, drop entities, or hallucinate spurious characters when rendering raw graybox RGB.
- **Core Method & Insight**: AnyGameRenderer fine-tunes MiniMax-H3 (33B) via LoRA directly on plain RGB blockouts (graybox, colored primitives, semantic maps, wireframes) without engine G-buffers or class labels, mixing ~10K paired clips across 38 agent-built games, Unreal crowd sweeps, and 3D-box-reconstructed gameplay.
- **Key Results & Positioning**: On a 59-case, 753-entity benchmark, raises temporal matching from 50.9% to 62.9% and cuts missed-entity count rate from 34.7% to 21.3% across tower defense, auto-battlers, survivors, and karting.

<a id="CV-556"></a>
### 21. UniWorld: Stateful Depth-Conditioned Rendering and Synchronized Continuation for Visual World Models (UniWorld)
- **Metadata**: `2026-10-23` | `arXiv` | [Paper](https://arxiv.org/abs/2610.32381) | [Code/Page](https://zephipage.github.io/UniWorld) | `Hybrid Code->Proxy->Video` · `Physics-Simulator Depth Stream -> Stateful Causal Video Renderer` | `ID: arxiv:2610.32381`
- **Pain Point**: Streaming depth-conditioned renderers must react immediately to new control actions without modifying previously emitted frames or introducing visible chunk-boundary seams.
- **Core Method & Insight**: UniWorld processes simulator depth streams in bounded-lookahead overlapping windows with independent reference/prompt styling, introducing a four-way synchronization protocol (history projection, shared noise, rolling depth, suffix-only decoding) and training-free Boundary Clean-Latent (BC) Guidance.
- **Key Results & Positioning**: Delivers responsive action control without altering emitted history while reducing boundary discontinuities in interactive physics and robotic grasping.

<a id="CV-266"></a>
### 22. PlayGen2: Learning Real-Time Playable Worlds with Explicit 3D State (PlayGen2)
- **Metadata**: `2026-11-05` | `arXiv` | [Paper](https://arxiv.org/abs/2611.07867) | [Code/Page](https://github.com/MajorDavidZhang/PlayGen-2) | `Hybrid Code->Proxy->Video` · `Executable Code World Model + Video Renderer` | `ID: arxiv:2611.07867`
- **Pain Point**: Using generated RGB frames as the sole recurrent world state couples dynamics with appearance, causing spatial drift and entity amnesia over long play sessions.
- **Core Method & Insight**: PlayGen2 isolates learned explicit 3D state evolution (static voxel occupancy + identity-indexed 3D entity states) from neural rendering—forbidding pixel feedback—and renders first-person RGB purely from depth and semantic projections while exposing states to external programmable game rules.
- **Key Results & Positioning**: Runs end-to-end in ~160 ms on an Apple M4 Pro laptop in Doom, supporting unseen-map zero-shot transfer, composable multiplayer, and programmable mechanics.

<a id="CV-277"></a>
### 23. CoCode-World: Shared 3D Proxy Representation for Multi-Player World Models (CoCode-World)
- **Metadata**: `2026-11-11` | `arXiv` | [Paper](https://arxiv.org/abs/2611.15602) | [Code/Page](https://iapple233.github.io/CCW/) | `Hybrid Code->Proxy->Video` · `Executable Code World Model + Video Renderer` | `ID: arxiv:2611.15602`
- **Pain Point**: Multi-player world models require shared entities to look identical across distinct player viewpoints and occlusions, which shared geometry proxies alone cannot guarantee.
- **Core Method & Insight**: CoCode-World spatially tiles two players' paired 3D proxy streams, appearance references, and target views into a single pretrained video model so native self-attention enforces cross-view alignment in one branch, trained via LoRA on paired dual-player GTA V data.
- **Key Results & Positioning**: Transfers zero-shot to unseen characters and styles, surpassing baselines on both video quality and cross-player identity consistency.

<a id="CV-282"></a>
### 24. GameWM: Toward Next-Generation Video Games with Interaction-Centric World Models (GameWM)
- **Metadata**: `2026-11-14` | `arXiv` | [Paper](https://arxiv.org/abs/2611.19247) | [Code/Page](https://github.com/hebing-sjtu/GameWM) | `Hybrid Code->Proxy->Video` · `GameWM-Engine Proxy Video -> Video Model` | `ID: arxiv:2611.19247`
- **Pain Point**: Engine+video hybrids often demote video models to pure reskinning shaders over rigid engine animations, wasting generative expressivity for fine-grained player interactions.
- **Core Method & Insight**: GameWM proposes an interaction-centric split: GameWM-engine handles strict rules, state, cameras, and layout, while GameWM-VM (5B-33B family + real-time causal variants) synthesizes expensive world visuals and fine-grained player interactions from character sheets, art, and skill prompts under identical rule timing.
- **Key Results & Positioning**: Enables distinct visual and physical interaction expressions per player atop shared deterministic engine mechanics.

<a id="CV-294"></a>
### 25. ContextRenderer: Dynamic-Context Video Generation for Interactive Game Worlds (ContextRenderer)
- **Metadata**: `2026-11-19` | `arXiv` | [Paper](https://arxiv.org/abs/2611.25838) | [Code/Page](https://rainzor.github.io/contextrenderer/) | `Hybrid Code->Proxy->Video` · `Engine / Agent-Built Proxies -> Autoregressive Video Diffusion` | `ID: arxiv:2611.25838`
- **Pain Point**: During live gameplay, prompts, subject references, and proxy formats evolve continuously, challenging bounded-context renderers to stay coherent and proxy-agnostic.
- **Core Method & Insight**: ContextRenderer combines Dynamic Context Learning (chunk-level interactive supervision), Recurrent History Compression (fixed token budget), and Cross-Representation Flow Alignment (bridging proxy formats and appearance shifts via shared reconstruction) over the WorldPrism chunk-annotated dataset.
- **Key Results & Positioning**: Improves reconstruction fidelity and visual quality on GWM-Bench and Solar-Bench, demonstrating minute-scale interactive rendering under dynamic prompt and reference switches.

<a id="CV-296"></a>
### 26. Zing-1.0: A Playable World System Built on Controllable Rendering (Zing-1.0)
- **Metadata**: `2026-11-20` | `arXiv` | [Paper](https://arxiv.org/abs/2611.27336) | [Code/Page](https://zing.loopit.me/) | `Hybrid Code->Proxy->Video` · `WorldKit Executable Proxy Engine -> Streaming Video Renderer` | `ID: arxiv:2611.27336`
- **Pain Point**: Playable world systems couple world authoring, execution, streaming rendering, and runtime scheduling without a clean implementation-independent systems specification.
- **Core Method & Insight**: Zing-1.0 defines a full-stack Controllable Rendering specification featuring WorldKit (AI-native proxy engine with reusable actors/cameras/controls), a chunk-causal few-step MiniMax-H3 renderer with hot-swappable scene/subject references, and a compressed-KV sparse-attention runtime.
- **Key Results & Positioning**: Leads streaming baselines on OpenVE (3.90), LongV2VBench (3.44), and StreamEval (57.86 instruction / 54.06 reference), sustaining 23.82 FPS at 832x480 across 1x H200 + 2x H100.

<a id="CV-298"></a>
### 27. Eidetic Code World Model (Paintress (Eidetic CWM))
- **Metadata**: `2026-11-21` | `arXiv` | [Paper](https://arxiv.org/abs/2611.28878) | [Code/Page](https://gabrielinger.github.io/Eidetic-Code-World-Model/) | `Hybrid Code->Proxy->Video` · `Executable Geometric Proxy + 3DGS Memory -> Video Renderer` | `ID: arxiv:2611.28878`
- **Pain Point**: Code proxies preserve layout, yet renderers forget and hallucinate altered surface textures whenever the camera looks away and revisits a scene.
- **Core Method & Insight**: Paintress anchors executable geometric proxies and parameterized 3D Gaussian Splatting (3DGS) appearance memory in a shared metric frame, using a read/write-decoupled memory loop—confidence-gated incremental writes plus background global refinement of read clones—rendered back with coverage masks, evaluated on the 165-setup Expedition-33 benchmark.
- **Key Results & Positioning**: Across 10 systems (1,650 videos), achieves 0.1220 ROI-LPIPS, 0.0613 MAE, and 52.12% detail retention (vs CWM 0.2731 / 0.1401 / 10.91%), beating 15s baselines even at 60s.

<a id="CV-563"></a>
### 28. Lyris: Layout-Guided Long Video Generation with Persistent 3D Memory (Lyris)
- **Metadata**: `2026-11-23` | `arXiv` | [Paper](https://arxiv.org/abs/2611.31239) | [Code/Page](http://research.nvidia.com/labs/sil/projects/lyris) | `Hybrid Code->Proxy->Video` · `Persistent 3D Point-Cloud Memory + VLM 3D Box Layout -> Video` | `ID: arxiv:2611.31239`
- **Pain Point**: Memory-based video generators anchor visited regions but drift in unexplored space, whereas layout-conditioned models rely on manually authored 3D layouts.
- **Core Method & Insight**: Lyris keeps the video model continuously anchored: persistent 3D point-cloud memory grounds observed/generated regions, while a VLM authors coarse per-object labeled 3D bounding-box layouts ahead of exploration into unseen rooms and doorways.
- **Key Results & Positioning**: Generates 3+ minute, 50-meter walkthroughs from one photo across unseen rooms, cutting camera error by 3.8x and improving return consistency by 22% across four datasets.

<a id="CV-303"></a>
### 29. A Mesh to Remember: Persistent Appearance for Interactive Video Worlds (M2R (A Mesh to Remember))
- **Metadata**: `2026-11-24` | `arXiv` | [Paper](https://arxiv.org/abs/2611.32445) | [Code/Page](https://research.nvidia.com/labs/sil/projects/m2r/) | `Hybrid Code->Proxy->Video` · `Coding-Agent 3D Mesh World + Surface-Memory Video Renderer` | `ID: arxiv:2611.32445`
- **Pain Point**: Coarse proxies specify where objects are but not how they look, while frame-history memory scales linearly with video length and breaks when objects move or multiple agents observe them.
- **Core Method & Insight**: M2R uses 3D meshes as invariant surface addresses across frames, viewpoints, and object motion: a few-step causal renderer writes generated visual features onto local mesh surfaces and rasterizes them back upon revisit, motion, or multi-agent observation so memory scales with surface area rather than frame count.
- **Key Results & Positioning**: Trained solely on synthetic data, transfers zero-shot to real indoor scans and agent worlds, more than doubling object persistence, nearly doubling cross-agent consistency, and running at 720p 40 FPS.

<a id="CV-312"></a>
### 30. Neural Rendering Compiler: Generative Video Models as Programmable Renderers (Neural Rendering Compiler (NeurCo))
- **Metadata**: `2026-11-25` | `arXiv` | [Paper](https://arxiv.org/abs/2611.34680) | [Code/Page](https://github.com/OpenRaiser/NeurCo) | `Hybrid Code->Proxy->Video` · `Declarative Scene Program -> Frozen Video Model` | `ID: arxiv:2611.34680`
- **Pain Point**: Video models lack predictable compiler-like contracts (unlike HTML/CSS or Blender), leaving developers unsure which compositional constraints a frozen model can satisfy.
- **Core Method & Insight**: NeurCo probes frozen video models offline to build a model-specific capability handbook, then compiles model-agnostic declarative scene IR (objects, constraints, events, cameras) into tailored execution plans—passing reliable constraints through and rewriting unreliable ones—evaluated on the 380-task VComBench.
- **Key Results & Positioning**: Raises VComBench requirement satisfaction on Wan (46.8%->52.3%) and MiniMax H3 (66.5%->69.3%), stacking additively with prompt enhancers and Seedance 2.5.

<a id="CV-567"></a>
### 31. LuxAvatar: Real-Time Relightable Head Avatars via Causal Neural Shading of 3D Intrinsic Proxies (LuxAvatar)
- **Metadata**: `2026-11-25` | `arXiv` | [Paper](https://arxiv.org/abs/2611.34940) | [Code/Page](https://sypj-98.github.io/luxavatar/) | `Hybrid Code->Proxy->Video` · `Animatable 3D Intrinsic Gaussian Proxy -> Causal Neural Shader` | `ID: arxiv:2611.34940`
- **Pain Point**: Single-portrait head avatars require both fine 3D animation control and complex facial light transport at real-time streaming speeds.
- **Core Method & Insight**: LuxAvatar factorizes portrait synthesis into an animatable 3D intrinsic Gaussian proxy rasterizing view/motion-consistent PBR buffers and a 2-step causal autoregressive neural shader distilled from a bidirectional relighting teacher and fine-tuned on hybrid relighting captures.
- **Key Results & Positioning**: Outperforms prior art in visual fidelity, motion control, and lighting accuracy while running at real-time streaming speed.

<a id="CV-316"></a>
### 32. MaLiang: Painting Playable Game Worlds from Numbers (MaLiang)
- **Metadata**: `2026-11-26` | `arXiv` | [Paper](https://arxiv.org/abs/2611.35782) | [Code/Page](https://github.com/YeyingLab/MaLiang) | `Hybrid Code->Proxy->Video` · `Numerical Canvas Game-State Code -> Video Renderer` | `ID: arxiv:2611.35782`
- **Pain Point**: Rendering low-poly RGB proxies and encoding them through a video VAE adds latency and introduces color-coding ambiguity in playable video worlds.
- **Core Method & Insight**: MaLiang eliminates proxy rendering and VAE encoding via Native Numerical Conditioning: a lightweight 9.4M-param class-pooling encoder maps per-pixel integer maps ('Numerical Canvas' encoding scenes, actors, body parts, and VFX) directly into DiT latent space so game rules reflect immediately in the next step.
- **Key Results & Positioning**: Distilled causal student streams at 22 FPS on a single GPU, generalizes to unseen procedural worlds, and slashes FVD from 391 (33B baseline) to 154 without losing semantic accuracy.

<a id="CV-568"></a>
### 33. CamCanvas: Absolute Camera Placement in Video World Models (CamCanvas)
- **Metadata**: `2026-11-26` | `arXiv` | [Paper](https://arxiv.org/abs/2611.36476) | `Hybrid Code->Proxy->Video` · `Rendered 3D Panorama/Point-Cloud Canvas -> Video World Model` | `ID: arxiv:2611.36476`
- **Pain Point**: Relative pose encodings and finite attention windows prevent interactive world models from executing large camera jumps or preserving views that exited the window.
- **Core Method & Insight**: CamCanvas treats returning to a visited pose as content retrieval: it stores the model's generated world outside the attention window as a panorama (rotation) and point cloud (translation) from first visits and renders noise-free views at every commanded pose as per-frame conditioning, measured by the Return Test.
- **Key Results & Positioning**: Raises Return AUC from 0 to 94.7 on 90-degree jumps, 0.5 to 96.2 on real video, and 0 to 96.3 on real indoor scenes, transferring cleanly to SANA-WM.

<a id="CV-323"></a>
### 34. MemoRenderer: Code-Driven Generative World Rendering with Geometry-Aligned Memory (MemoRenderer)
- **Metadata**: `2026-11-27` | `arXiv` | [Paper](https://arxiv.org/abs/2611.37359) | [Code/Page](https://dantargaryen.github.io/memorenderer-project-page/) | `Hybrid Code->Proxy->Video` · `Engine/Code Proxy + Geometry-Aligned Memory Renderer` | `ID: arxiv:2611.37359`
- **Pain Point**: Once static revisits or moving objects leave a streaming renderer's recent context window, appearance drifts while brute-force full-history retrieval slows down linearly.
- **Core Method & Insight**: MemoRenderer enforces geometry via normals and instance maps while using World Coordinate Maps (WCM) and instance Canonical Coordinate Maps (CCM) to establish exact surface correspondence across camera roaming and object motion, retrieving compact historical patches from a deduplicated per-instance KV memory bank.
- **Key Results & Positioning**: Introduces CodeMemBench for static/dynamic code-driven memory and outperforms learnable-memory baselines and recent generative renderers in appearance consistency.

<a id="CV-341"></a>
### 35. Ref-Renderer: Beyond Geometric Proxies for Appearance-Aware Video Worlds (Ref-Renderer)
- **Metadata**: `2026-11-30` | `arXiv` | [Paper](https://arxiv.org/abs/2611.41277) | [Code/Page](https://aawangas.github.io/ref-renderer/) | `Hybrid Code->Proxy->Video` · `Code World Model Geometric Proxy + Appearance Renderer` | `ID: arxiv:2611.41277`
- **Pain Point**: Geometry-only proxies assume frame one plus text specifies all appearances, failing when cameras reveal new regions or multiple instances share a category.
- **Core Method & Insight**: Ref-Renderer pairs continuous geometric streams with an independent cached appearance asset library: instead of warping per-frame reference canvases, each asset claims its proxy via a single-frame anchor mapped directly into the backbone's native 3D RoPE space, propagating appearance via unmodified joint self-attention.
- **Key Results & Positioning**: Across 266 real videos, matches dense per-frame canvas reference fidelity using 38x fewer appearance tokens while supporting modular asset swapping and coarse-proxy camera control.

<a id="CV-346"></a>
### 36. ProxyCam: Extreme-View Video Reshooting with Proxy Representation (ProxyCam)
- **Metadata**: `2026-12-01` | `arXiv` | [Paper](https://arxiv.org/abs/2612.00794) | [Code/Page](https://github.com/SeonggwanKo/ProxyCam) | `Hybrid Code->Proxy->Video` · `Executable Code World Model + Video Renderer` | `ID: arxiv:2612.00794`
- **Pain Point**: Extreme viewpoint video reshooting must relocate content across wide baselines and hallucinate occluded regions where pure camera conditioning or sparse 3D reconstruction fails.
- **Core Method & Insight**: ProxyCam shows coarse 3D-primitive dynamic proxies built automatically by an MLLM suffice: it renders paired proxy videos along source and target camera paths to LoRA-fine-tune a video generator, stabilizing geometric correspondence and allowing explicit proxy completion in newly revealed regions.
- **Key Results & Positioning**: Substantially outperforms prior methods on extreme-view camera precision and systematically quantifies proxy simplification and completion effects.

<a id="CV-363"></a>
### 37. Vidu S3: Real-Time Interaction, Editing, and Code-Driven Gaming (Vidu S3)
- **Metadata**: `2026-12-03` | `arXiv` | [Paper](https://arxiv.org/abs/2612.05429) | [Code/Page](https://github.com/shengshu-ai/Vidu-S3) | `Hybrid Code->Proxy->Video` · `Real-Time Code-Driven Gaming & Interactive Video` | `ID: arxiv:2612.05429`
- **Pain Point**: Running interactive avatars, streaming video editing, and code-driven gameplay at native 1080p with binocular spatial views on consumer GPUs demands extreme architectural efficiency.
- **Core Method & Insight**: Vidu S3 introduces three MoE-based 1080p real-time models with native left/right-eye stereo output: Vidu S3-Avatar, Vidu S3-Editing, and Vidu S3-Game—where an agent continuously writes and updates game code while the streaming renderer turns low-fidelity RGB captures into stylized live gameplay.
- **Key Results & Positioning**: Achieves native 1080p real-time streaming code-driven gaming and stereo spatial output on consumer GPUs, with weights and code released on Hugging Face and GitHub.

<a id="CV-367"></a>
### 38. MemCWM: Memory for Revisits in Code World Models (MemCWM)
- **Metadata**: `2026-12-03` | `arXiv` | [Paper](https://arxiv.org/abs/2612.06486) | [Code/Page](https://github.com/leduy99/MemCWM) | `Hybrid Code->Proxy->Video` · `Depth-Proxy Code World Model -> Causal Video Renderer` | `ID: arxiv:2612.06486`
- **Pain Point**: Streaming renderers forget building facades within seconds, while extra memory tokens or per-scene 3D optimization break real-time budgets.
- **Core Method & Insight**: MemCWM exploits the proxy's exact per-pixel depth and known world-state camera poses to reproject pixels onto historical keyframes, writing surface-consistent colors directly into existing reference channels—adding zero attention tokens, zero trainable parameters, and zero per-scene optimization—gated only on revisiting surfaces.
- **Key Results & Positioning**: Integrated into 4-step causal LTX-2.3 on CARLA-Revisit, lowers revisit LPIPS from 0.542 to 0.474 at just 8% extra compute (outperforming 2x longer context at ~1/7th the cost) over 2-minute loops.

<a id="CV-371"></a>
### 39. Being Before Seeing: Persistent Video Worlds on Geometric Scaffolds (Onto (Being Before Seeing))
- **Metadata**: `2026-12-04` | `arXiv` | [Paper](https://arxiv.org/abs/2612.07009) | [Code/Page](https://yihua7.github.io/OnTo-website/) | `Hybrid Code->Proxy->Video` · `Coding-Agent 3D Scaffold / Scene Harness + Video World` | `ID: arxiv:2612.07009`
- **Pain Point**: Camera-conditioned few-step causal models drift off commanded paths during turns, while memory derived from generated frames suffers pose errors that fracture revisited views.
- **Core Method & Insight**: Onto ('Being Before Seeing') establishes an explicit 3D geometric scaffold prior to rendering: scaffold depth locks camera paths, rendered appearance binds directly to static/dynamic surfaces for revisits and motion, and the scaffold unifies physics (fluids/fire/smoke), games, and robotics—authored from text/images via the LLM Scene Harness.
- **Key Results & Positioning**: Outperforms causal video world models and memory baselines on camera tracking, revisit consistency, and visual quality; Scene Harness builds 500 m outdoor blocks in <5 minutes.

<a id="CV-379"></a>
### 40. LynnReal-Omni 2.0: Scaling Agentic Multimodal Video Models with a Director LLM for 1080p Film Production and World Interaction (LynnReal-Omni 2.0)
- **Metadata**: `2026-12-07` | `arXiv` | [Paper](https://arxiv.org/abs/2612.11071) | [Code/Page](https://github.com/LynnReal-AI/LynnReal) | `Hybrid Code->Proxy->Video` · `White-Box 3D Authoring Proxies -> 1080p Multimodal Video DiT` | `ID: arxiv:2612.11071`
- **Pain Point**: Long audiovisual film production requires coherent narrative planning, white-box 3D control, low proxy-appearance leakage, and native 1080p speed—beyond any single LLM or diffusion model.
- **Core Method & Insight**: LynnReal-Omni 2.0 pairs Omni-Director (Qwen3.8-27B trained with SFT+RLOO for storyboarding, white-box 3D authoring, and diffusion tool calls, shared as the DiT text encoder) with 32B Omni-Base / 27B Omni-Flash renderers (Reference-DINO + inverse CFG anti-leakage) and a 1-step 756p->1080p Omni-Refiner distilled via TDM/DMD on ~190 TB of data.
- **Key Results & Positioning**: Ranks #1 on 432-case WorldDraft (66.81 total / 82.64 realization / 78.44 persistence / 18.77 leakage), runs Omni-Flash in 0.479 s on one H100, and directs 12-shot 120s films plus 2B stereo XR.

<a id="CV-384"></a>
### 41. WorldBind: Explicit Correspondence Makes 4D Composition Easy (WorldBind)
- **Metadata**: `2026-12-07` | `arXiv` | [Paper](https://arxiv.org/abs/2612.11686) | [Code/Page](https://worldbind.github.io/) | `Hybrid Code->Proxy->Video` · `Blender 4D Authoring Agent + XYZ-Guided Video Gen` | `ID: arxiv:2612.11686`
- **Pain Point**: 4D video composition must place multiple image/video subjects into a shared dynamic scene, yet pretrained models frequently mismatch reference subjects to wrong guidance regions.
- **Core Method & Insight**: WorldBind introduces paired RGB+XYZ conditioning where color-encoded shared world coordinates explicitly bind every guidance pixel to its reference subject, trained self-supervised from monocular videos via cross-time reprojection (preventing copy-paste shortcuts without paired edit labels) and assisted by a Blender LLM agent.
- **Key Results & Positioning**: Unifies 6 4D composition tasks in one model, surpassing specialist models on camera redirection and motion editing in fewer fine-tuning steps.

<a id="CV-385"></a>
### 42. WorldRender: A Multi-Modal and Multi-Fidelity Dataset for Proxy-Conditioned World Modeling (WorldRender)
- **Metadata**: `2026-12-07` | `arXiv` | [Paper](https://arxiv.org/abs/2612.11702) | [Code/Page](https://github.com/TencentARC/WorldRender) | `Hybrid Code->Proxy->Video` · `Executable Code World Model + Video Renderer` | `ID: arxiv:2612.11702`
- **Pain Point**: Scaling proxy-conditioned renderers requires multi-fidelity proxies aligned with long loop-closure trajectories, which existing short, single-proxy datasets lack.
- **Core Method & Insight**: WorldRender curates a large-scale dataset aligning photorealistic RGB with 3 LODs of colored and white-box proxies, ground-truth depth, normals, flow, and materials across rich first/third-person loop closures, paired with a geometry-guided memory renderer and cross-interval revisit benchmark.
- **Key Results & Positioning**: Models trained on WorldRender outperform contemporary closed-source models on revisit consistency while generating high-fidelity video.

<a id="CV-386"></a>
### 43. EdenLive: Real-Time Generative Rendering from Any Visual Reference (EdenLive)
- **Metadata**: `2026-12-07` | `arXiv` | [Paper](https://arxiv.org/abs/2612.11880) | [Code/Page](https://vast-eden.ai/?p=edenlive) | `Hybrid Code->Proxy->Video` · `Coding-Agent / Game-Engine Proxy Videos -> Real-Time Video Renderer` | `ID: arxiv:2612.11880`
- **Pain Point**: General-purpose real-time renderers must ingest heterogeneous references (coarse agent proxies, engine blockouts, real video) without leaking low-fidelity artifacts while keeping live latency.
- **Core Method & Insight**: EdenLive maps multi-granularity reference streams into a shared feature space before conditioning video diffusion to suppress appearance leakage, then distills into a few-step chunk-autoregressive renderer served with a one-chunk lookahead pipeline overlapping simulation, encoding, and generation.
- **Key Results & Positioning**: Delivers strong control and fidelity on short and long horizons while sustaining >24 FPS at 720p on a single GPU.

<a id="CV-389"></a>
### 44. Object Anchor:Scaling Instance-Centric Generative Video Rendering (Object Anchor)
- **Metadata**: `2026-12-09` | `arXiv` | [Paper](https://arxiv.org/abs/2612.14777) | [Code/Page](https://genuxtech.com/research/object-anchor/) | `Hybrid Code->Proxy->Video` · `Executable Code World Model + Video Renderer` | `ID: arxiv:2612.14777`
- **Pain Point**: Conventional geometric conditions constrain where pixels lie without telling attention layers which pixels belong to the same 3D instance across motion and revisits.
- **Core Method & Insight**: Object Anchor places persistent spatial anchors per object in world space and introduces InstRoPE—extending rotary positional embeddings with instance ID and 6-DoF camera-to-anchor transforms so attention reasons in object-centric coordinates—backed by the HyperScene artist-modeled indoor mesh dataset (5-15s and 1-2min sequences).
- **Key Results & Positioning**: Validated on both MiniMax-H3 and Wan2.1-I2V-14B, setting open-model SOTA on PROWBench object consistency and camera adherence.

<a id="CV-408"></a>
### 45. CSVR: Code as a World Simulator, Video Models as Real-Time Renderers (CSVR)
- **Metadata**: `2026-12-15` | `arXiv` | [Paper](https://arxiv.org/abs/2612.25010) | [Code/Page](https://yisuanwang.github.io/CSVR) | `Hybrid Code->Proxy->Video` · `Code 3D World Simulator + Real-Time LTX Video Renderer` | `ID: arxiv:2612.25010`
- **Pain Point**: Real-time code-simulated video games need crisp timing and closed-loop post-cut control, yet the optimal proxy modality (shaded coarse RGB vs whitebox vs abstract) lacked rigorous comparison.
- **Core Method & Insight**: CSVR projects shaded coarse RGB streams from a persistent 3D code world into a causal LTX-2.5 renderer that injects new guidance early in denoising and overlaps generation with VAE decoding, systematically comparing shaded RGB, whitebox, and structural proxies across 6 worlds and WorldDraft.
- **Key Results & Positioning**: Shaded RGB achieves 0.70 px motion error (vs 0.87 whitebox / 1.03 abstract), ranks #1 across 15 candidates on 40/48 WorldDraft timings, enables 7/8 closed-loop post-cut responses, and streams at 24.01 FPS (1x H800, 1.62 s median frame age) / 25.45 FPS (2x H800).

<a id="CV-577"></a>
### 46. Inside Roblox Reality's First Player Preview (Roblox Reality)
- **Metadata**: `2026-12-16` | `Technical Report` | [Paper](https://about.roblox.com/newsroom/2026/12/inside-roblox-realitys-first-player-preview) | [Code/Page](https://about.roblox.com/newsroom/2026/12/inside-roblox-realitys-first-player-preview) | `Hybrid Code->Proxy->Video` · `Roblox Game Engine Simulation Stream -> Autoregressive Video World Model` | `ID: slug:roblox-reality-2026`
- **Pain Point**: Scaling real-time generative rendering to player-created multiplayer experiences requires keeping deterministic engine physics and game rules intact at production scale.
- **Core Method & Insight**: Roblox Reality pairs the authoritative Roblox Game Engine (governing game logic, physics, and multiplayer state) with a 17B autoregressive Video World Model that transforms low-fidelity engine streams and motion vectors into photorealistic live gameplay video.
- **Key Results & Positioning**: Demonstrates Roblox's first live player preview bridging deterministic multiplayer game-engine execution with 17B neural rendering.

<a id="CV-582"></a>
### 47. NeuRender: Photorealistic Generative Rendering from Engine Signals (NeuRender)
- **Metadata**: `2026-12-18` | `arXiv` | [Paper](https://arxiv.org/abs/2612.31579) | `Hybrid Code->Proxy->Video` · `Game-Engine G-Buffers & Renders -> Streaming Neural Renderer` | `ID: arxiv:2612.31579`
- **Pain Point**: Engine G-buffers and final engine renders rarely have aligned photorealistic real-world video counterparts, hindering joint real-time generative rendering.
- **Core Method & Insight**: NeuRender extracts aligned engine-style renders, estimated G-buffers, and optional shading residuals from real videos as training pairs, enabling a single few-step causal streaming renderer to process either G-buffers or engine renders while tolerating incomplete channels.
- **Key Results & Positioning**: Outperforms recent approaches on real-video, game, synthetic, and the newly introduced NeuRender-Unreal native engine benchmark, with joint dual-mode training beating single-mode models.

<a id="CV-591"></a>
### 48. RenderWeave: Toward Texture-Free Games through Object-Centric Neural Rendering (RenderWeave)
- **Metadata**: `2026-12-21` | `arXiv` | [Paper](https://arxiv.org/abs/2612.35623) | `Hybrid Code->Proxy->Video` · `Unreal Engine Depth & Object-ID Buffers -> Object-Centric Neural Renderer` | `ID: arxiv:2612.35623`
- **Pain Point**: Game objects traditionally require labor-intensive per-object textures and materials that neural renderers struggle to bind consistently across dense multi-object scenes.
- **Core Method & Insight**: RenderWeave combines per-object visual references with engine depth, object-ID masks, and scene prompts via object-routed attention, canvas guidance, and reference-consistency training, accompanied by the RenderWeave Worlds Unreal Engine benchmark.
- **Key Results & Positioning**: Achieves the highest average composite score and top object fidelity across all four multi-object evaluation settings while allowing selective reference and weather/lighting edits.

<a id="CV-593"></a>
### 49. Code as Memory: Succinct World Modeling for Long-Horizon Video Generation (Code as Memory)
- **Metadata**: `2026-12-22` | `arXiv` | [Paper](https://arxiv.org/abs/2612.36366) | `Hybrid Code->Proxy->Video` · `Compact Scene Code Memory -> Proxy Video -> Frozen Video Diffusion` | `ID: arxiv:2612.36366`
- **Pain Point**: Long-horizon video generators forget scene structure and appearance over extended trajectories, while explicit 3D or frame-bank memories consume tens to hundreds of megabytes.
- **Core Method & Insight**: Code as Memory operates training-free in two stages: Online exploration iterates store (compact scene code) -> read/execute (proxy video) -> synthesize (frozen video diffusion) -> write-back via coding agent; Offline rendering reuses the fixed code memory along arbitrary target trajectories at zero extra construction cost.
- **Key Results & Positioning**: Across 1,361-frame revisit evaluation, shrinks native scene representation 670x-16,000x to 22.46 KiB avg (vs 14.74-355.68 MiB) while reaching 19.52 dB PSNR, 0.536 SSIM, and 0.713 imaging quality training-free.

<a id="CV-600"></a>
### 50. StreamRender-H3: Interactive Coding Worlds with Real-time Streaming Diffusion Render (StreamRender-H3)
- **Metadata**: `2026-12-23` | `arXiv` | [Paper](https://arxiv.org/abs/2612.39090) | [Code/Page](https://github.com/NVlabs/Sana/tree/sol-engine/models/streamrender_h3) | `Hybrid Code->Proxy->Video` · `Code Game Engine Semantic Maps -> Real-Time Streaming Diffusion Renderer` | `ID: arxiv:2612.39090`
- **Pain Point**: Real-time interactive worlds are bottlenecked both by multi-step diffusion sampling and slow 3D causal VAE decoding.
- **Core Method & Insight**: StreamRender-H3 decouples a deterministic code game engine from a 2-step streaming MiniMax-H3 Ref2VA renderer across a flat semantic-map interface using Resampling Forcing, short-span bidirectional critics for DMD, and Fast Causal H3 VAE built via an automated coding-agent optimization loop (23.8ms 720p decode, 13.7x speedup, 33.04 dB PSNR).
- **Key Results & Positioning**: Served on Sol-Engine across 8x GB200 GPUs with static-context KV caching, AdaLN caching, and FlashAttention-4, reaches 218 ms per streaming step (3.67x speedup).

<a id="CV-609"></a>
### 51. WorldGPT: Geometry-Grounded Video Synthesis with Revisit Consistency and Input Fidelity (WorldGPT)
- **Metadata**: `2026-12-24` | `arXiv` | [Paper](https://arxiv.org/abs/2612.41293) | `Hybrid Code->Proxy->Video` · `Executable 3D Scene Programs -> Geometry-Grounded Video Synthesis` | `ID: arxiv:2612.41293`
- **Pain Point**: Translating executable 3D scene programs into video often corrupts fine text/hand regions and loses appearance consistency across static and dynamic revisits.
- **Core Method & Insight**: WorldGPT pairs a 24K+ example suite (text/hand preservation + static/dynamic revisit pairs) with region-aware flow-matching supervision emphasizing small critical structures and geometry-addressed appearance memory using persistent surface correspondences and validity filtering without geometry re-estimation.
- **Key Results & Positioning**: Boosts Wan control hand keypoint PCK by +21.27 pp and text exact-match by +10.35 pp while cutting cross-segment RGB MAE by 64.9% (static) and 62.0% (dynamic).

<a id="CV-610"></a>
### 52. PixRenderer: VAE-Free Streaming Generative Reference Rendering (PixRenderer)
- **Metadata**: `2026-12-24` | `arXiv` | [Paper](https://arxiv.org/abs/2612.41443) | [Code/Page](https://github.com/Enderfga/PixRenderer) | `Hybrid Code->Proxy->Video` · `Game-Engine / Simulator Render Proxies -> 25.65 FPS VAE-Free Renderer` | `ID: arxiv:2612.41443`
- **Pain Point**: 3D VAEs in generative reference renderers slow down proxy encoding, tint outputs with proxy colors, and take longer to decode than few-step denoising.
- **Core Method & Insight**: PixRenderer removes the 3D VAE entirely at inference via VAE-Free In-Context Structure Conditioning (color-randomized proxy structure cached across steps with user-tunable adherence strength post-4-step distillation) and a Feature-Coupled Streaming Decoder mapping frozen backbone features straight to pixels via 2D convolutions.
- **Key Results & Positioning**: At equal quality to an identical 3D-VAE baseline, runs 2x faster on 1 GPU with nearly half the peak VRAM and 2.3x faster response, reaching 25.65 FPS on two workstation GPUs.
