# Physics-Simulator & 3D-Previs Proxy-Guided Video Generation

[<- Back to Branch Overview](./README.md) | [<- Back to Repository Overview](../README_en.md)

Using executable physics solvers, 3D previsualization (previs) scripts, or structured scene programs as explicit spatiotemporal proxies for video diffusion is the longest-running and most diverse line of Hybrid Code->Proxy->Video research (2023.09-2026.12, **49** papers). Early pioneers (`VideoDirectorGPT`, `LVD`, `GPT4Motion`, `Generative Rendering`, `MotionCraft`) used LLM layout plans or Blender/mesh simulation scripts to steer diffusion. Single-image and multi-material physics inversion then matured through `PhysGen`, `Phys4DGen`, `Scene Co-pilot`, `PhysMotion`, `PhysAnimator`, `CineMaster`, `PhysGen3D`, `Uni3C`, `WonderPlay`, `ReSR-I2V`, `ControlHair`, `PhysChoreo`, `MoReGen`, and `VerseCrafter`, advancing in 2026 toward real-time interaction and simulation-diffusion coupling (`RealWonder`, `PSIVG`, `LiVER`, `3DPhysVideo`, `ProxyUp`). From mid-2026 onward, Agentic Code2Video crystallized around Blender white-model Code-as-CoT (`VideoCoCo`, `Code Video Model`, `Proxy2World`, `World Before Pixels`), post-trained RL/OPSD coding agents (`Video-Coder`, `PhysOPSD`, `VideoRSI`, `CineCoder`, `DominoPlanner`), and deep engineering fixes for proxy granularity, physical telemetry verification, human-solver labor division, and persistent articulated motion editing (`Coda-DaVinci`, `PhysMend`, `PhysVideo`, `InterPlay`, `CodeV`, `Articulated Motion Programming`).

---

## Quick Index (Chronological Order, 49 Papers)

| # | ID | Date | Short Name | Venue | Core Code / Proxy Medium | Key Highlight | Links |
|---:|:---:|:---:|---|---|---|---|---|
| 1 | [CV-016](#CV-016) | `2023-09-26` | **VideoDirectorGPT** | `COLM 2024` | Structured Scene-Layout Video Plan | LLM structured multi-scene video plan driving Layout2Vid with cross-scene entity consistency | [Paper](https://arxiv.org/abs/2309.15091) · [Code/Page](https://videodirectorgpt.github.io) |
| 2 | [CV-017](#CV-017) | `2023-09-29` | **LVD** | `ICLR 2024` | Executable Code / DSL | Training-free LLM dynamic scene layout planning via cross-attention guidance | [Paper](https://arxiv.org/abs/2309.17444) · [Code/Page](https://llm-grounded-video-diffusion.github.io/) |
| 3 | [CV-020](#CV-020) | `2023-11-21` | **GPT4Motion** | `CVPRW 2024` | Physics Simulator Proxy + Video Diffusion | GPT-4 -> Blender physics Python scripts + Stable Diffusion for rigid, cloth, and fluid motion | [Paper](https://arxiv.org/abs/2311.12631) · [Code/Page](https://github.com/jiaxilv/GPT4Motion) |
| 4 | [CV-469](#CV-469) | `2023-12-03` | **Generative Rendering** | `arXiv` | 4D Animated Rigged Meshes/UVs -> Consistent 2D Video Diffusion | Animated low-fidelity 4D rigged meshes injecting ground-truth correspondence into 2D diffusion | [Paper](https://arxiv.org/abs/2312.01409) · [Code/Page](https://primecai.github.io/generative_rendering/) |
| 5 | [CV-471](#CV-471) | `2024-05-22` | **MotionCraft** | `arXiv` | Physics Simulation Optical Flow -> Warped Diffusion Noise Latents | Physics-simulation optical flow warping diffusion noise latents for zero-shot physical video | [Paper](https://arxiv.org/abs/2405.13557) · [Code/Page](https://mezzelfo.github.io/MotionCraft/) |
| 6 | [CV-030](#CV-030) | `2024-09-27` | **PhysGen** | `ECCV 2024` | Physics Simulator Proxy + Video Diffusion | Single-image geometry/material inversion + rigid-body force/torque simulation -> video diffusion | [Paper](https://arxiv.org/abs/2409.18964) · [Code/Page](https://stevenlsw.github.io/physgen/) |
| 7 | [CV-478](#CV-478) | `2024-11-25` | **Phys4DGen** | `ACM MM 2025` | VLM Material Assignment + Physics Simulation -> 4D Generation | Semantic material grouping + VLM-distilled interior/surface physics properties -> 4D simulation | [Paper](https://arxiv.org/abs/2411.16800) · [Code/Page](https://jiajinglin.github.io/Phys4DGen) |
| 8 | [CV-033](#CV-033) | `2024-11-26` | **Scene Co-pilot** | `arXiv` | Physics Simulator Proxy + Video Diffusion | Scene Codex + BlenderGPT human-in-the-loop procedural 3D video authoring + code-formatted object dataset | [Paper](https://arxiv.org/abs/2411.18644) · [Code/Page](https://abolfazl-sh.github.io/Scene_co-pilot_site/) |
| 9 | [CV-479](#CV-479) | `2024-11-26` | **PhysMotion** | `arXiv` | Continuum Mechanics MPM Simulation -> Video Diffusion | Single-image 3D Gaussian reconstruction + differentiable MPM continuum mechanics -> cross-frame diffusion | [Paper](https://arxiv.org/abs/2411.17189) · [Code/Page](https://supertan0204.github.io/physmotion_website/) |
| 10 | [CV-481](#CV-481) | `2025-01-27` | **PhysAnimator** | `CVPR 2025` | 2D Continuum Physics Simulation -> Generative Anime Video | 2D image-space deformable body simulation + energy strokes -> sketch-guided anime diffusion | [Paper](https://arxiv.org/abs/2501.16550) · [Code/Page](https://xpandora.github.io/PhysAnimator/) |
| 11 | [CV-485](#CV-485) | `2025-02-12` | **CineMaster** | `arXiv` | 3D Bounding Boxes & Camera Paths -> Depth Proxy -> T2V Diffusion | Interactive 3D bounding-box & camera trajectory blockout -> depth proxy T2V + automated 3D data pipeline | [Paper](https://arxiv.org/abs/2502.08639) · [Code/Page](https://cinemaster-dev.github.io/) |
| 12 | [CV-040](#CV-040) | `2025-03-26` | **PhysGen3D** | `CVPR 2025` | Physics Simulator Proxy + Video Diffusion | Amodal single-image 3D physics world reconstruction with user-set velocities, materials & lighting | [Paper](https://arxiv.org/abs/2503.20746) · [Code/Page](https://by-luckk.github.io/PhysGen3D) |
| 13 | [CV-491](#CV-491) | `2025-04-21` | **Uni3C** | `SIGGRAPH Asia 2025` | 3D Point Clouds + SMPL-X Characters -> Video Diffusion | Plug-and-play PCDController point clouds + SMPL-X characters unifying 3D camera and human motion | [Paper](https://arxiv.org/abs/2504.14899) · [Code/Page](https://github.com/ewrfcas/Uni3C) |
| 14 | [CV-492](#CV-492) | `2025-05-23` | **WonderPlay** | `ICCV 2025 (Highlight)` | Hybrid Physics Simulator (MPM/Rigid/Liquid/Smoke) -> Video Gen | Hybrid MPM/rigid/liquid/smoke solver closed-looped with video diffusion from a single image | [Paper](https://arxiv.org/abs/2505.18151) · [Code/Page](https://kyleleey.github.io/WonderPlay/) |
| 15 | [CV-431](#CV-431) | `2025-07-09` | **ReSR-I2V (Equation Discovery I2V)** | `arXiv` | Symbolic Equations of Motion -> Trajectory-Guided I2V Proxy | Retrieval-augmented symbolic regression discovering analytical equations of motion for training-free I2V | [Paper](https://arxiv.org/abs/2507.06830) |
| 16 | [CV-497](#CV-497) | `2025-08-10` | **AI3D Render** | `ACM SIGGRAPH 2025 Appy Hour` | 3D Layout & Optical-Flow Warped Noise -> CogVideoX Video | Shared editable 3D scene representation & optical-flow warped noise for CogVideoX co-creation | [Paper](https://doi.org/10.1145/3721260.3733979) · [Code/Page](https://ai3d.foundation/) |
| 17 | [CV-063](#CV-063) | `2025-09-25` | **ControlHair** | `ECCV 2026` | Physics Simulator Proxy + Video Diffusion | Three-stage cascade decoupling 3D hair strand physics simulation from conditional video diffusion | [Paper](https://arxiv.org/abs/2509.21541) · [Code/Page](https://linwk20.github.io/controlhair-web) |
| 18 | [CV-074](#CV-074) | `2025-11-25` | **PhysChoreo** | `ECCV 2026` | Physics Simulator Proxy + Video Diffusion | Part-aware initial physics reconstruction + temporally editable simulation for multi-stage control | [Paper](https://arxiv.org/abs/2511.20562) · [Code/Page](https://kakaka0521.github.io/physchoreo_web) |
| 19 | [CV-077](#CV-077) | `2025-12-03` | **MoReGen** | `CVPR 2026` | Physics Simulator Proxy + Video Diffusion | Multi-agent Newtonian code simulation engine + trajectory correspondence metric (+MoReSet 1,275 clips) | [Paper](https://arxiv.org/abs/2512.04221) · [Code/Page](https://github.com/ostadabbas/MoReGen-Multi-Agent-Motion-Reasoning-Engine) |
| 20 | [CV-505](#CV-505) | `2026-01-08` | **VerseCrafter** | `CVPR 2026` | 4D Point Cloud & Gaussian Trajectories -> Control Maps -> Video | 4D Geometric Control (background point cloud + per-object 3D Gaussian paths) + VerseControl4D 35K | [Paper](https://arxiv.org/abs/2601.05138) · [Code/Page](https://sixiaozheng.github.io/VerseCrafter_page/) |
| 21 | [CV-102](#CV-102) | `2026-03-05` | **RealWonder** | `arXiv` | Physics Simulator Proxy + Video Diffusion | First real-time physical action-conditioned video system (480x832 at 13.2 FPS via 4-step distillation) | [Paper](https://arxiv.org/abs/2603.05449) · [Code/Page](https://liuwei283.github.io/RealWonder/) |
| 22 | [CV-104](#CV-104) | `2026-03-06` | **PSIVG** | `CVPR 2026` | Physics Simulator Proxy + Video Diffusion | 4D reconstruction from template video -> physics simulator trajectory correction -> Test-Time Textural Optimization | [Paper](https://arxiv.org/abs/2603.06408) · [Code/Page](https://vcai.mpi-inf.mpg.de/projects/PSIVG/) |
| 23 | [CV-116](#CV-116) | `2026-04-09` | **LiVER** | `CVPR 2026` | 3D Scene Renderer / Control Signals | Unified 3D rendering controls decoupling layout, lighting, and camera + scene reasoning agent | [Paper](https://arxiv.org/abs/2604.07966) · [Code/Page](https://caiziqi.com/research/liver/) |
| 24 | [CV-515](#CV-515) | `2026-05-01` | **Scene2Scene** | `ACM I3D 2026 Companion` | LLM-Synthesized 3D Spatial Blockout Schema -> Guided Video | LLM-synthesized 3D spatial blockout schema for character and camera pre-synthesis editing | [Paper](https://doi.org/10.1145/3807895.3807932) |
| 25 | [CV-136](#CV-136) | `2026-05-16` | **3DPhysVideo** | `arXiv` | Physics Simulator Proxy + Video Diffusion | Training-free Consistency-Guided Flow SDE reusing one I2V model for 360 reconstruction and point-cloud sim video | [Paper](https://arxiv.org/abs/2605.16795) · [Code/Page](https://hwidong-kim.github.io/projects/3DPhysVideo) |
| 26 | [CV-524](#CV-524) | `2026-07-04` | **ProxyUp** | `arXiv` | Physics-Simulation Coarse Proxy Video -> Training-Free Video Gen | Training-free proxy latent inversion + region-wise noising + Stochastic Flow Relaxation (SFR) | [Paper](https://arxiv.org/abs/2607.03732) · [Code/Page](https://zanue.github.io/proxyup) |
| 27 | [CV-163](#CV-163) | `2026-07-17` | **PhysAgent** | `arXiv` | Physics Simulator Proxy + Video Diffusion | Reflective physical program hypothesis testing + stage-wise verification & targeted script repair | [Paper](https://arxiv.org/abs/2607.16355) · [Code/Page](https://github.com/IApple233/PhysAgent) |
| 28 | [CV-167](#CV-167) | `2026-07-29` | **VideoCoCo** | `arXiv` | Executable Dual-Engine Physics Proxy Code | Blender Code-as-CoT dense white-model drafts + appearance LoRA editor (+VideoCoCo-3K, VBench-2.0 77.88%) | [Paper](https://arxiv.org/abs/2607.27380) · [Code/Page](https://github.com/micky-li-hd/VideoCoCo) |
| 29 | [CV-531](#CV-531) | `2026-08-03` | **UniMoCa** | `arXiv` | Rendered 3D Human Geometry & Camera Proxy -> Video Diffusion | Identity-neutral Motion-Camera Visual Proxy (MCVP) unifying 3D human geometry and camera markers (+MCVP-Video) | [Paper](https://arxiv.org/abs/2608.01944) · [Code/Page](https://tanliming-daniel.github.io/UniMoCa/) |
| 30 | [CV-542](#CV-542) | `2026-09-28` | **Proxy2World** | `arXiv` | Lightweight 3D Scene/Motion Proxies -> World Video Generation | Cross-modal RGBD flow matching trained without authored proxy-video pairs (+ProxyBench) | [Paper](https://arxiv.org/abs/2609.35023) · [Code/Page](https://dumdumgura.github.io/proxy2world/) |
| 31 | [CV-215](#CV-215) | `2026-10-01` | **Code Video Model** | `Technical Report` | Python / Executable Previs Proxy Code | Previs Python proxy conditioning applied strictly to early denoising steps to prevent synthetic leakage | [Paper](https://code-video-model.github.io/) · [Code/Page](https://code-video-model.github.io/) |
| 32 | [CV-547](#CV-547) | `2026-10-01` | **Generative Cinematographer** | `arXiv` | Explicit 3D Camera & Object Motion Composition -> Video | Piecewise-rigid 3D motion handles projecting world-space guidance maps for simultaneous camera/object control | [Paper](https://arxiv.org/abs/2610.02180) |
| 33 | [CV-224](#CV-224) | `2026-10-07` | **Fluid-Gen-Zero** | `ICML 2026 Workshop (AI4Physics)` | Physics Simulator Proxy + Video Diffusion | Training-free fluid-solid physics simulation + region-aware latent wrapping (-67.9% to -84.0% fluid fEPE) | [Paper](https://arxiv.org/abs/2610.10984) · [Code/Page](https://hongh0.github.io/Fluid-Gen-Zero/) |
| 34 | [CV-271](#CV-271) | `2026-11-06` | **Video-Coder** | `arXiv` | Executable 3D Draft-Video Scene Code + Diffusion | First post-trained (SFT + dual-reward annealed GRPO) video coding agent (+Video-Coder-SFT-6k/RL-2k) | [Paper](https://arxiv.org/abs/2611.09894) · [Code/Page](https://github.com/CYWang735/Video-Coder) |
| 35 | [CV-275](#CV-275) | `2026-11-09` | **PhysOPSD** | `arXiv` | Executable Physics Simulation Programs as Privilege | Executable physics simulation programs as privileged teacher context for Online Policy Self-Distillation | [Paper](https://arxiv.org/abs/2611.12411) · [Code/Page](https://haroldchen19.github.io/PhysOPSD-site/) |
| 36 | [CV-281](#CV-281) | `2026-11-13` | **TelePhysica** | `arXiv` | Declarative Multiphysics Code -> Video Diffusion | Declarative multiphysics reconstruction (rigid/articulated/cloth/FEM) with zero-force equilibrium pre-checks | [Paper](https://arxiv.org/abs/2611.18078) · [Code/Page](https://interactive4d.vercel.app/) |
| 37 | [CV-295](#CV-295) | `2026-11-19` | **Coda-DaVinci** | `arXiv` | Agent-Authored 3D Proxies + Video Generation | Empirical proxy-granularity study + adaptive entity-level G0/G1 routing (VTR WER 59.21% -> 11.08%) | [Paper](https://arxiv.org/abs/2611.26595) · [Code/Page](https://github.com/FrankYang-17/Coda) |
| 38 | [CV-306](#CV-306) | `2026-11-24` | **PhysMend** | `arXiv` | Physics Simulator Proxy + Video Diffusion | Pre-diffusion hybrid verification & bounded program repair at the depth-proxy layer (Physics-IQ +12.07) | [Paper](https://arxiv.org/abs/2611.32821) |
| 39 | [CV-324](#CV-324) | `2026-11-27` | **Mundo** | `arXiv` | Editable Executable 3D Scene Program -> Video Diffusion | Customizable editable 3D scene programs fitted from reference views for counterfactual physics & free views | [Paper](https://arxiv.org/abs/2611.37932) · [Code/Page](https://mundo-world-model.github.io/) |
| 40 | [CV-325](#CV-325) | `2026-11-27` | **VideoRSI (Code2Video)** | `arXiv` | Executable 3D Scene Programs -> Video Diffusion | Non-compensatory 4D program-state verifier driving model RSFT + harness RSI (27B nears GPT-6.1) | [Paper](https://arxiv.org/abs/2611.38151) · [Code/Page](https://steller-chen.github.io/VideoRSI/) |
| 41 | [CV-331](#CV-331) | `2026-11-29` | **CineCoder** | `arXiv` | Three.js (CineCoder-Env -> Multi-Shot Video Diffusion) | High-speed Three.js CineCoder-Env + CoT GRPO for multi-shot narrative coding (+DramaBench) | [Paper](https://arxiv.org/abs/2611.39699) |
| 42 | [CV-332](#CV-332) | `2026-11-29` | **SCENARIO** | `arXiv` | Physics Simulator Proxy + Video Diffusion | Trajectory-anchored local scene relations + 100K single-factor physics sweep corpus (+SCENARIO-Bench) | [Paper](https://arxiv.org/abs/2611.39719) · [Code/Page](https://github.com/Hammour-steak/SCENARIO) |
| 43 | [CV-353](#CV-353) | `2026-12-01` | **DominoPlanner** | `arXiv` | Executable Physics Code Tools (PhyHarness) -> Video Diffusion | Executable physics code-tool policy (PhyHarness) + 100K RL trajectories for multi-stage cascades (+DominoChainBench) | [Paper](https://arxiv.org/abs/2612.02403) · [Code/Page](https://infaaa.github.io/DominoPlanner) |
| 44 | [CV-357](#CV-357) | `2026-12-02` | **PhysVideo** | `arXiv` | Physics Simulation Code -> Video Diffusion (Verify & Repair) | Simulate-Render-Measure closed loop extracting physical telemetry & transparent physics bills (86.3% on PhysSpec) | [Paper](https://arxiv.org/abs/2612.03471) · [Code/Page](https://lixin.ai/PhysVideo) |
| 45 | [CV-362](#CV-362) | `2026-12-03` | **InterPlay** | `arXiv` | Physics Simulator + Frozen Video Diffusion | Training-free dynamic division of labor between physics simulators and frozen diffusion (+InterBench) | [Paper](https://arxiv.org/abs/2612.05419) · [Code/Page](https://genintel.github.io/InterPlay/) |
| 46 | [CV-369](#CV-369) | `2026-12-04` | **Code-As-Policy (CAP)** | `arXiv` | Executable Visual Draft Code & Programmatic Video Trajectories | Training-free CAP framework + systematic bottleneck audit & caption-free programmatic robot video training | [Paper](https://arxiv.org/abs/2612.06940) |
| 47 | [CV-373](#CV-373) | `2026-12-04` | **CodeV** | `arXiv` | Code-Driven 3D Spatiotemporal Proxies -> Video Diffusion | Hierarchical Agent Orchestration + Generalized Proxy Renderer across proxy complexities (+CodeVid-Bench) | [Paper](https://arxiv.org/abs/2612.07890) · [Code/Page](https://github.com/robingg1/CodeV) |
| 48 | [CV-409](#CV-409) | `2026-12-15` | **Articulated Motion Programming** | `arXiv` | Executable 3D Scene & Articulated Motion Program -> Video Diffusion | Persistent Blender 3D articulated motion programs + 114-gait retrieval cuts multi-turn edit cost ($1.60->$0.63) | [Paper](https://arxiv.org/abs/2612.25288) · [Code/Page](https://maxwelljon.es/agentic-motion/) |
| 49 | [CV-595](#CV-595) | `2026-12-22` | **World Before Pixels** | `arXiv` | Agentic Executable Physics Simulation -> Geometric Priors -> Video Diffusion | Training-free closed-loop VLM physics world construction, validation & depth/contour/material rendering | [Paper](https://arxiv.org/abs/2612.37228) · [Code/Page](https://generative-physics.github.io/world-before-pixels/) |

---

## Detailed Paper Entries (49 Papers)

<a id="CV-016"></a>
### 1. VideoDirectorGPT: Consistent Multi-scene Video Generation via LLM-Guided Planning (VideoDirectorGPT)
- **Metadata**: `2023-09-26` | `COLM 2024` | [Paper](https://arxiv.org/abs/2309.15091) | [Code/Page](https://videodirectorgpt.github.io) | `Hybrid Code->Proxy->Video` · `Structured Scene-Layout Video Plan` | `ID: arxiv:2309.15091`
- **Pain Point**: Early text-to-video models generated only single-event clips, struggling to maintain consistent entity appearance and explicit spatial motion planning across multi-scene long videos.
- **Core Method & Insight**: VideoDirectorGPT introduces a two-stage LLM-as-director framework: given a single text prompt, GPT-4 expands it into a structured 'video plan' specifying shot descriptions, time-varying spatial layouts, backgrounds, and cross-scene entity groupings, which then guides a Layout2Vid generator trained using only image-level layout annotations.
- **Key Results & Positioning**: Significantly improves layout and motion control accuracy in single- and multi-scene generation while matching contemporary SOTA on open-domain T2V, founding the LLM-planned video generation paradigm.

<a id="CV-017"></a>
### 2. LLM-grounded Video Diffusion Models (LVD)
- **Metadata**: `2023-09-29` | `ICLR 2024` | [Paper](https://arxiv.org/abs/2309.17444) | [Code/Page](https://llm-grounded-video-diffusion.github.io/) | `Hybrid Code->Proxy->Video` · `Executable Code / DSL` | `ID: arxiv:2309.17444`
- **Pain Point**: Text-conditioned video diffusion models produce constrained or physically implausible motions when prompts involve multi-object interactions, relative displacements, or complex temporal ordering.
- **Core Method & Insight**: LLM-grounded Video Diffusion (LVD) decomposes direct text-to-pixel mapping into dynamic layout planning plus attention-guided denoising. An LLM predicts frame-aligned bounding-box trajectories from text, which are injected training-free into video diffusion cross-attention maps via classifier-style guidance to anchor object positions, attributes, and paths.
- **Key Results & Positioning**: Substantially outperforms base video diffusion models and strong baselines on attribute binding and complex spatiotemporal motion patterns.

<a id="CV-020"></a>
### 3. GPT4Motion: Scripting Physical Motions in Text-to-Video Generation via Blender-Oriented GPT Planning (GPT4Motion)
- **Metadata**: `2023-11-21` | `CVPRW 2024` | [Paper](https://arxiv.org/abs/2311.12631) | [Code/Page](https://github.com/jiaxilv/GPT4Motion) | `Hybrid Code->Proxy->Video` · `Physics Simulator Proxy + Video Diffusion` | `ID: arxiv:2311.12631`
- **Pain Point**: End-to-end T2V diffusion incurs heavy compute and lacks explicit mechanics modeling, failing to keep coherent physical motion during collisions, cloth draping, and fluid flow.
- **Core Method & Insight**: GPT4Motion introduces a training-free three-stage framework linking LLM coding, Blender physics simulation, and Stable Diffusion. GPT-4 writes Blender Python scripts to simulate and render dynamic structural cues (edges and depth), which condition Stable Diffusion to synthesize photorealistic physics-grounded videos.
- **Key Results & Positioning**: Efficiently demonstrates motion coherence and entity consistency across rigid-body collisions, cloth motion, and fluid dynamics, pioneering LLM-scripted Blender proxies.

<a id="CV-469"></a>
### 4. Generative Rendering: Controllable 4D-Guided Video Generation with 2D Diffusion Models (Generative Rendering)
- **Metadata**: `2023-12-03` | `arXiv` | [Paper](https://arxiv.org/abs/2312.01409) | [Code/Page](https://primecai.github.io/generative_rendering/) | `Hybrid Code->Proxy->Video` · `4D Animated Rigged Meshes/UVs -> Consistent 2D Video Diffusion` | `ID: arxiv:2312.01409`
- **Pain Point**: Traditional 3D tools give creators precise control over geometry, motion, and camera paths at high manual rendering cost, whereas text-to-video diffusion lacks direct 4D controllability.
- **Core Method & Insight**: Generative Rendering pairs dynamic rigged 3D meshes with pretrained 2D diffusion models by rendering low-fidelity animated meshes and injecting ground-truth UV/surface correspondence across denoising stages to produce temporally consistent, photorealistic frames.
- **Key Results & Positioning**: Demonstrates high-quality, temporally coherent video synthesis driven by rigged asset animation and custom 3D camera trajectories.

<a id="CV-471"></a>
### 5. MotionCraft: Physics-based Zero-Shot Video Generation (MotionCraft)
- **Metadata**: `2024-05-22` | `arXiv` | [Paper](https://arxiv.org/abs/2405.13557) | [Code/Page](https://mezzelfo.github.io/MotionCraft/) | `Hybrid Code->Proxy->Video` · `Physics Simulation Optical Flow -> Warped Diffusion Noise Latents` | `ID: arxiv:2405.13557`
- **Pain Point**: Data-driven video diffusion models inherit dataset biases and require heavy training, while pixel-space optical-flow warping causes tearing and missing-content artifacts.
- **Core Method & Insight**: MotionCraft extracts optical flow fields from explicit physics simulations and warps the noise latent space of an image diffusion model (Stable Diffusion), applying prescribed physical motion coherently while letting diffusion synthesize newly exposed scene regions.
- **Key Results & Positioning**: Outperforms Text2Video-Zero qualitatively and quantitatively on finely prescribed complex physical motion dynamics.

<a id="CV-030"></a>
### 6. PhysGen: Rigid-Body Physics-Grounded Image-to-Video Generation (PhysGen)
- **Metadata**: `2024-09-27` | `ECCV 2024` | [Paper](https://arxiv.org/abs/2409.18964) | [Code/Page](https://stevenlsw.github.io/physgen/) | `Hybrid Code->Proxy->Video` · `Physics Simulator Proxy + Video Diffusion` | `ID: arxiv:2409.18964`
- **Pain Point**: Data-driven I2V models cannot accurately respond to explicit physical forces and torques applied to static images, yielding motions that violate rigid-body mechanics.
- **Core Method & Insight**: PhysGen combines model-based physical simulation with video diffusion across three modules: estimating object geometry, material class, and physical parameters from a single image; simulating rigid-body trajectories under user forces and torques; and refining the simulation into realistic, relit, temporally coherent video.
- **Key Results & Positioning**: Surpasses prior data-driven I2V methods in quantitative metrics and large-scale user studies, launching single-image interactive physical I2V.

<a id="CV-478"></a>
### 7. Phys4DGen: Physics-Compliant 4D Generation with Multi-Material Composition Perception (Phys4DGen)
- **Metadata**: `2024-11-25` | `ACM MM 2025` | [Paper](https://arxiv.org/abs/2411.16800) | [Code/Page](https://jiajinglin.github.io/Phys4DGen) | `Hybrid Code->Proxy->Video` · `VLM Material Assignment + Physics Simulation -> 4D Generation` | `ID: arxiv:2411.16800`
- **Pain Point**: Animating 3D assets with physics typically forces non-expert users to specify material parameters manually and fails on multi-material composite objects.
- **Core Method & Insight**: Phys4DGen automates physically compliant 4D generation via three modules: 3D Material Grouping via semantic segmentation, Internal Physical Structure Discovery for mechanical interiors, and MLLM physical prior distillation to assign surface and interior material properties automatically before physics simulation.
- **Key Results & Positioning**: Outperforms state-of-the-art 4D generation baselines on both synthetic and real-world composite-material benchmarks.

<a id="CV-033"></a>
### 8. Scene Co-pilot: Procedural Text to Video Generation with Human in the Loop (Scene Co-pilot)
- **Metadata**: `2024-11-26` | `arXiv` | [Paper](https://arxiv.org/abs/2411.18644) | [Code/Page](https://abolfazl-sh.github.io/Scene_co-pilot_site/) | `Hybrid Code->Proxy->Video` · `Physics Simulator Proxy + Video Diffusion` | `ID: arxiv:2411.18644`
- **Pain Point**: End-to-end T2V suffers temporal flickering and physical artifacts, whereas manual 3D authoring presents steep tool barriers.
- **Core Method & Insight**: Scene Co-pilot combines Scene Codex (translating prompts to procedural 3D generator commands), BlenderGPT (exposing precise 3D scene and video controls), and interactive Blender UI human-in-the-loop refinement, backed by a code-formatted procedural object dataset.
- **Key Results & Positioning**: Validates practical human-AI co-creation for customized 3D scenes and controllable video synthesis.

<a id="CV-479"></a>
### 9. PhysMotion: Physics-Grounded Dynamics From a Single Image (PhysMotion)
- **Metadata**: `2024-11-26` | `arXiv` | [Paper](https://arxiv.org/abs/2411.17189) | [Code/Page](https://supertan0204.github.io/physmotion_website/) | `Hybrid Code->Proxy->Video` · `Continuum Mechanics MPM Simulation -> Video Diffusion` | `ID: arxiv:2411.17189`
- **Pain Point**: Pure generative models struggle to produce consistent continuum-mechanics deformations under explicit forces and torques from a single image.
- **Core Method & Insight**: PhysMotion reconstructs a feed-forward 3D Gaussian field from a single image, steps it forward using a differentiable Material Point Method (MPM) with continuum elastoplasticity models under applied forces/torques, and refines coarse simulations via cross-frame attention in a T2I diffusion model.
- **Key Results & Positioning**: Produces physically plausible, detail-preserving dynamic videos across diverse continuum deformation scenarios.

<a id="CV-481"></a>
### 10. PhysAnimator: Physics-Guided Generative Cartoon Animation (PhysAnimator)
- **Metadata**: `2025-01-27` | `CVPR 2025` | [Paper](https://arxiv.org/abs/2501.16550) | [Code/Page](https://xpandora.github.io/PhysAnimator/) | `Hybrid Code->Proxy->Video` · `2D Continuum Physics Simulation -> Generative Anime Video` | `ID: arxiv:2501.16550`
- **Pain Point**: Hand-drawn dynamic anime sequences are labor-intensive, while pure generative video models lack physical fluidity and artistic motion control over static illustrations.
- **Core Method & Insight**: PhysAnimator applies image-space deformable body simulations over extracted anime meshes augmented with customizable energy strokes and rigging points (e.g., wind effects), warps texture-agnostic sketches from the simulated sequence, and synthesizes stylized animation via sketch-guided video diffusion.
- **Key Results & Positioning**: Generates temporally consistent, physically plausible anime animations while preserving hand-drawn stylization and artist control.

<a id="CV-485"></a>
### 11. CineMaster: A 3D-Aware and Controllable Framework for Cinematic Text-to-Video Generation (CineMaster)
- **Metadata**: `2025-02-12` | `arXiv` | [Paper](https://arxiv.org/abs/2502.08639) | [Code/Page](https://cinemaster-dev.github.io/) | `Hybrid Code->Proxy->Video` · `3D Bounding Boxes & Camera Paths -> Depth Proxy -> T2V Diffusion` | `ID: arxiv:2502.08639`
- **Pain Point**: Video diffusion models lack director-level 3D spatial placement and simultaneous object-camera manipulation controls.
- **Core Method & Insight**: CineMaster lets users interactively place 3D object bounding boxes and camera paths in 3D space, then renders depth maps, camera trajectories, and class labels to guide a T2V diffusion model, supported by an automated annotation pipeline extracting 3D boxes and camera poses from large-scale real videos.
- **Key Results & Positioning**: Significantly outperforms existing 3D-controllable T2V baselines in placement accuracy, camera fidelity, and visual quality.

<a id="CV-040"></a>
### 12. PhysGen3D: Crafting a Miniature Interactive World from a Single Image (PhysGen3D)
- **Metadata**: `2025-03-26` | `CVPR 2025` | [Paper](https://arxiv.org/abs/2503.20746) | [Code/Page](https://by-luckk.github.io/PhysGen3D) | `Hybrid Code->Proxy->Video` · `Physics Simulator Proxy + Video Diffusion` | `ID: arxiv:2503.20746`
- **Pain Point**: 2D image-space rigid-body approximations miss 3D occlusion, perspective, and lighting interactions, while closed commercial I2V models forbid specifying exact initial velocities or material elasticity.
- **Core Method & Insight**: PhysGen3D lifts a single static image into an amodal, camera-centric miniature 3D physical world by estimating complete 3D shapes, poses, physical properties, and scene illumination, enabling interactive 3D simulation of collisions and deformations under user-specified initial velocities, forces, and materials before rendering.
- **Key Results & Positioning**: Outperforms closed frontier I2V models (Pika, Kling, Gen-3) in physical realism, fine-grained control, and interactive counterfactual exploration.

<a id="CV-491"></a>
### 13. Uni3C: Unifying Precisely 3D-Enhanced Camera and Human Motion Controls for Video Generation (Uni3C)
- **Metadata**: `2025-04-21` | `SIGGRAPH Asia 2025` | [Paper](https://arxiv.org/abs/2504.14899) | [Code/Page](https://github.com/ewrfcas/Uni3C) | `Hybrid Code->Proxy->Video` · `3D Point Clouds + SMPL-X Characters -> Video Diffusion` | `ID: arxiv:2504.14899`
- **Pain Point**: Camera control and human motion control in video generation are typically trained separately due to scarce jointly annotated 3D datasets.
- **Core Method & Insight**: Uni3C introduces PCDController (a plug-and-play point-cloud camera module trained with a frozen video backbone) and jointly aligned 3D world guidance at inference fusing scenic point clouds with SMPL-X human meshes into unified conditioning signals.
- **Key Results & Positioning**: Substantially outperforms competitors in both camera controllability and human motion quality across challenging camera and action benchmarks.

<a id="CV-492"></a>
### 14. WonderPlay: Dynamic 3D Scene Generation from a Single Image and Actions (WonderPlay)
- **Metadata**: `2025-05-23` | `ICCV 2025 (Highlight)` | [Paper](https://arxiv.org/abs/2505.18151) | [Code/Page](https://kyleleey.github.io/WonderPlay/) | `Hybrid Code->Proxy->Video` · `Hybrid Physics Simulator (MPM/Rigid/Liquid/Smoke) -> Video Gen` | `ID: arxiv:2505.18151`
- **Pain Point**: Prior single-image physics-video methods handle only rigid or simple elastic dynamics, failing on multi-material phenomena like sand, snow, cloth, smoke, and liquids.
- **Core Method & Insight**: WonderPlay pairs a hybrid physics solver (covering rigid, elastic, cloth, sand, snow, liquid, and smoke) with a video generator in a closed loop: coarse 3D solver rollouts condition video synthesis, and generated video feedback updates the dynamic 3D scene.
- **Key Results & Positioning**: ICCV 2025 Highlight demonstrating interactive action-conditioned 3D scene generation across seven physical material regimes from one image.

<a id="CV-431"></a>
### 15. Physics-Grounded Motion Forecasting via Equation Discovery for Trajectory-Guided Image-to-Video Generation (ReSR-I2V (Equation Discovery I2V))
- **Metadata**: `2025-07-09` | `arXiv` | [Paper](https://arxiv.org/abs/2507.06830) | `Hybrid Code->Proxy->Video` · `Symbolic Equations of Motion -> Trajectory-Guided I2V Proxy` | `ID: arxiv:2507.06830`
- **Pain Point**: Diffusion and autoregressive video models rely on statistical pixel correlations rather than underlying physical laws, drifting in long-horizon object forecasting.
- **Core Method & Insight**: ReSR-I2V extracts object trajectories from input clips and uses retrieval-augmented pretrained symbolic regression to discover analytical equations of motion, extrapolating physically valid future trajectories as explicit proxies for off-the-shelf trajectory-conditioned I2V models without fine-tuning.
- **Key Results & Positioning**: Recovers true analytical dynamics on harmonic oscillators, pendulums, and projectiles, boosting physical alignment in generated videos training-free.

<a id="CV-497"></a>
### 16. AI3D Co-Create with AI3D Render (AI3D Render)
- **Metadata**: `2025-08-10` | `ACM SIGGRAPH 2025 Appy Hour` | [Paper](https://doi.org/10.1145/3721260.3733979) | [Code/Page](https://ai3d.foundation/) | `Hybrid Code->Proxy->Video` · `3D Layout & Optical-Flow Warped Noise -> CogVideoX Video` | `ID: doi:10.1145/3721260.3733979`
- **Pain Point**: Generative image and video workflows lack a shared editable 3D spatial medium connecting human directors with multimodal AI.
- **Core Method & Insight**: AI3D Co-Create / AI3D Render treats 3D scenes as a shared human-AI representation, adding 3D scene, camera, composition, and optical-flow animation controls over generative image and CogVideoX video pipelines.
- **Key Results & Positioning**: Demonstrated at ACM SIGGRAPH 2025 Appy Hour as an interactive 3D-guided generative video authoring workflow.

<a id="CV-063"></a>
### 17. ControlHair: Synergizing Physics Simulator and Video Diffusion for Controllable Dynamic Hair Rendering (ControlHair)
- **Metadata**: `2025-09-25` | `ECCV 2026` | [Paper](https://arxiv.org/abs/2509.21541) | [Code/Page](https://linwk20.github.io/controlhair-web) | `Hybrid Code->Proxy->Video` · `Physics Simulator Proxy + Video Diffusion` | `ID: arxiv:2509.21541`
- **Pain Point**: Dynamic hair rendering involves intricate strand mechanics, material properties, and light scattering that video diffusion models cannot precisely steer under wind or head inertia.
- **Core Method & Insight**: ControlHair proposes a three-stage cascade: a physics simulator encodes wind and head motion into frame-by-frame 3D hair geometry, compact structural control maps are extracted from simulated strands, and conditional video diffusion synthesizes realistic dynamic hair.
- **Key Results & Positioning**: Trained on a 10K dynamic hair dataset, outperforms text- and pose-conditioned baselines and enables virtual hair try-on, bullet-time, and cinemagraph effects.

<a id="CV-074"></a>
### 18. PhysChoreo: Physics-Controllable Video Generation with Part-Aware Semantic Grounding (PhysChoreo)
- **Metadata**: `2025-11-25` | `ECCV 2026` | [Paper](https://arxiv.org/abs/2511.20562) | [Code/Page](https://kakaka0521.github.io/physchoreo_web) | `Hybrid Code->Proxy->Video` · `Physics Simulator Proxy + Video Diffusion` | `ID: arxiv:2511.20562`
- **Pain Point**: Prior single-image physics-video pipelines treat composite objects as homogeneous blocks, misestimating part properties and failing to choreograph multi-stage temporal instructions.
- **Core Method & Insight**: PhysChoreo operates in two stages: part-aware semantic physical property reconstruction estimates distinct material attributes for object components, followed by a temporally editable physics simulator executing time-varying user directives to drive realistic video synthesis.
- **Key Results & Positioning**: ECCV 2026 paper outperforming prior SOTA on physical plausibility and fine-grained temporal controllability.

<a id="CV-077"></a>
### 19. MoReGen: Multi-Agent Motion-Reasoning Engine for Code-based Text-to-Video Synthesis (MoReGen)
- **Metadata**: `2025-12-03` | `CVPR 2026` | [Paper](https://arxiv.org/abs/2512.04221) | [Code/Page](https://github.com/ostadabbas/MoReGen-Multi-Agent-Motion-Reasoning-Engine) | `Hybrid Code->Proxy->Video` · `Physics Simulator Proxy + Video Diffusion` | `ID: arxiv:2512.04221`
- **Pain Point**: T2V models fail Newtonian reasoning in free fall and momentum-conserving collisions while lacking direct trajectory-level physical validity benchmarks.
- **Core Method & Insight**: MoReGen integrates multi-agent LLM reasoning, physics simulation scripts, and video rendering in the code domain to parse Newtonian relations into reproducible simulations, accompanied by an object-trajectory correspondence metric and the 1,275-video MoReSet benchmark across 9 Newtonian phenomena.
- **Key Results & Positioning**: CVPR 2026 paper exposing severe Newtonian gaps in mainstream T2V models and proving the accuracy of code-domain multi-agent simulation.

<a id="CV-505"></a>
### 20. VerseCrafter: Dynamic Realistic Video World Model with 4D Geometric Control (VerseCrafter)
- **Metadata**: `2026-01-08` | `CVPR 2026` | [Paper](https://arxiv.org/abs/2601.05138) | [Code/Page](https://sixiaozheng.github.io/VerseCrafter_page/) | `Hybrid Code->Proxy->Video` · `4D Point Cloud & Gaussian Trajectories -> Control Maps -> Video` | `ID: arxiv:2601.05138`
- **Pain Point**: Videos project dynamics onto 2D pixels, leaving existing world models unable to provide unified, category-agnostic control over 3D camera motion and multi-object trajectories.
- **Core Method & Insight**: VerseCrafter encodes 4D world state as static background point clouds plus per-object 3D Gaussian trajectories (capturing probabilistic 3D occupancy over time without rigid box or parametric limits), rendering them into 4D control maps for video diffusion trained on the 35K VerseControl4D dataset.
- **Key Results & Positioning**: CVPR 2026 paper delivering superior visual quality and camera/multi-object motion precision over prior controllable world models.

<a id="CV-102"></a>
### 21. RealWonder: Real-Time Physical Action-Conditioned Video Generation (RealWonder)
- **Metadata**: `2026-03-05` | `arXiv` | [Paper](https://arxiv.org/abs/2603.05449) | [Code/Page](https://liuwei283.github.io/RealWonder/) | `Hybrid Code->Proxy->Video` · `Physics Simulator Proxy + Video Diffusion` | `ID: arxiv:2603.05449`
- **Pain Point**: Video diffusion models do not understand how continuous 3D forces or robot manipulations alter scene geometry, while offline physics proxies are too slow for interactive VR/robotics.
- **Core Method & Insight**: RealWonder bridges continuous 3D actions and pixels through single-image 3D reconstruction plus a multi-material physics simulator emitting real-time optical flow and RGB proxies for a 4-step distilled video diffusion renderer.
- **Key Results & Positioning**: Reaches 13.2 FPS at 480x832 for real-time force interaction, robot manipulation, and camera exploration across rigid, soft, fluid, and granular media with open-sourced code and weights.

<a id="CV-104"></a>
### 22. Physical Simulator In-the-Loop Video Generation (PSIVG)
- **Metadata**: `2026-03-06` | `CVPR 2026` | [Paper](https://arxiv.org/abs/2603.06408) | [Code/Page](https://vcai.mpi-inf.mpg.de/projects/PSIVG/) | `Hybrid Code->Proxy->Video` · `Physics Simulator Proxy + Video Diffusion` | `ID: arxiv:2603.06408`
- **Pain Point**: Open-domain diffusion violates gravity and collisions, whereas pre-simulation cannot easily author arbitrary open-text 3D foreground assets.
- **Core Method & Insight**: PSIVG embeds a physics simulator inside the diffusion loop: a template video locks layout and subjects, 4D reconstruction imports foreground meshes into a physics solver to re-simulate physically valid trajectories, and Test-Time Textural Consistency Optimization (TTCO) prevents texture drift during re-generation.
- **Key Results & Positioning**: CVPR 2026 paper significantly improving adherence to gravity, inertia, and collisions without sacrificing visual fidelity or diversity.

<a id="CV-116"></a>
### 23. Lighting-grounded Video Generation with Renderer-based Agent Reasoning (LiVER)
- **Metadata**: `2026-04-09` | `CVPR 2026` | [Paper](https://arxiv.org/abs/2604.07966) | [Code/Page](https://caiziqi.com/research/liver/) | `Hybrid Code->Proxy->Video` · `3D Scene Renderer / Control Signals` | `ID: arxiv:2604.07966`
- **Pain Point**: Film and virtual production require independent editing of object layout, lighting, and camera paths, which video diffusion models deeply entangle.
- **Core Method & Insight**: LiVER models layout, lighting, and camera parameters in a unified 3D representation rendered as disentangled control signals, progressively injected into a video diffusion backbone alongside a scene-reasoning agent that translates natural language into 3D control buffers.
- **Key Results & Positioning**: CVPR 2026 paper setting SOTA in visual quality, temporal coherence, and disentangled layout/lighting/camera I2V and V2V editing.

<a id="CV-515"></a>
### 24. Scene2Scene: LLM-driven 3D Spatial Blockout for Guided AI Video Synthesis (Scene2Scene)
- **Metadata**: `2026-05-01` | `ACM I3D 2026 Companion` | [Paper](https://doi.org/10.1145/3807895.3807932) | `Hybrid Code->Proxy->Video` · `LLM-Synthesized 3D Spatial Blockout Schema -> Guided Video` | `ID: doi:10.1145/3807895.3807932`
- **Pain Point**: Direct text-to-video synthesis lacks an editable 3D staging layer where creators can adjust character positions and cameras prior to pixel generation.
- **Core Method & Insight**: Scene2Scene uses an LLM to parse narrative prompts into a structured 3D spatial blockout schema, enabling interactive refinement of character layouts and camera framing before guiding AI video synthesis.
- **Key Results & Positioning**: Published in ACM I3D 2026 Companion, bridging natural language storytelling with editable 3D spatial blockouts.

<a id="CV-136"></a>
### 25. 3DPhysVideo: Consistency-Guided Flow SDE for Video Generation via 3D Scene Reconstruction and Physical Simulation (3DPhysVideo)
- **Metadata**: `2026-05-16` | `arXiv` | [Paper](https://arxiv.org/abs/2605.16795) | [Code/Page](https://hwidong-kim.github.io/projects/3DPhysVideo) | `Hybrid Code->Proxy->Video` · `Physics Simulator Proxy + Video Diffusion` | `ID: arxiv:2605.16795`
- **Pain Point**: Mesh- and PBR-based single-image physics pipelines struggle with fluid dynamics, multi-body contact, and photorealistic appearance.
- **Core Method & Insight**: 3DPhysVideo introduces Consistency-Guided Flow SDE, decomposing velocity fields into denoising and consistency-bias terms so a single frozen Flow-matching I2V model performs both 360-degree 3D scene completion and dynamic point-cloud-guided physics video generation.
- **Key Results & Positioning**: Runs training-free on a single consumer GPU for fluids and multi-body interactions, outperforming SOTA on GPT physics scores, VideoPhy, and human evaluation.

<a id="CV-524"></a>
### 26. ProxyUp: Training-Free Proxy-Conditioned Video Generation for Controllable Dynamics (ProxyUp)
- **Metadata**: `2026-07-04` | `arXiv` | [Paper](https://arxiv.org/abs/2607.03732) | [Code/Page](https://zanue.github.io/proxyup) | `Hybrid Code->Proxy->Video` · `Physics-Simulation Coarse Proxy Video -> Training-Free Video Gen` | `ID: arxiv:2607.03732`
- **Pain Point**: Paired proxy-target videos are expensive to curate, preventing scalable training of physics-proxy-conditioned video editors.
- **Core Method & Insight**: ProxyUp proposes training-free proxy-conditioned generation by inverting a coarse simulation or real proxy video into latents, applying region-wise latent noising to preserve foreground dynamics while regenerating prompted content, and introducing Stochastic Flow Relaxation (SFR) to eliminate distribution mismatch before ODE sampling.
- **Key Results & Positioning**: Outperforms strong video editing and motion transfer baselines on both simulated and real-world proxies in dynamic fidelity and text alignment.

<a id="CV-163"></a>
### 27. PhysAgent: Reflective Agentic Physics Control for Physically Plausible Video Generation (PhysAgent)
- **Metadata**: `2026-07-17` | `arXiv` | [Paper](https://arxiv.org/abs/2607.16355) | [Code/Page](https://github.com/IApple233/PhysAgent) | `Hybrid Code->Proxy->Video` · `Physics Simulator Proxy + Video Diffusion` | `ID: arxiv:2607.16355`
- **Pain Point**: One-shot VLM physics scripts frequently fail or diverge from user intent when simulating coupled parameters or multi-stage temporal interactions.
- **Core Method & Insight**: PhysAgent treats each physics program as a testable hypothesis in a closed loop: generating simulation code, executing rollouts, performing stage-wise visual/physical verification to localize parameter errors, and applying targeted script fixes via a stable physics control API.
- **Key Results & Positioning**: Substantially improves physical plausibility, prompt alignment, and cross-scene generalization over one-shot and non-reflective baselines.

<a id="CV-167"></a>
### 28. VideoCoCo: Code-as-CoT for Physically-Consistent Video Generation via an Agentic Dual-Engine System (VideoCoCo)
- **Metadata**: `2026-07-29` | `arXiv` | [Paper](https://arxiv.org/abs/2607.27380) | [Code/Page](https://github.com/micky-li-hd/VideoCoCo) | `Hybrid Code->Proxy->Video` · `Executable Dual-Engine Physics Proxy Code` | `ID: arxiv:2607.27380`
- **Pain Point**: Short prompts suffer causal opacity relative to full spatiotemporal physics, while text plans or sparse keyframes are unexecutable and temporally coarse.
- **Core Method & Insight**: VideoCoCo establishes a dual-engine Code-as-CoT system: an executable coding agent writes self-contained Blender Python scripts rendering temporally dense white-model drafts, while a generative editor instructed solely on materials and lighting renders photorealistic video via LoRA trained on the 3,000-triplet VideoCoCo-3K dataset.
- **Key Results & Positioning**: Raises OmniWeaving on PhyGenBench from 0.475 to 0.558 (1st in force/light/material) and jumps VBench-2.0 physics from 52.18% to 77.88% (92.31% mechanics).

<a id="CV-531"></a>
### 29. UniMoCa: Unifying Motion and Camera Controls as Visual Proxies for Faithful Human Video Generation (UniMoCa)
- **Metadata**: `2026-08-03` | `arXiv` | [Paper](https://arxiv.org/abs/2608.01944) | [Code/Page](https://tanliming-daniel.github.io/UniMoCa/) | `Hybrid Code->Proxy->Video` · `Rendered 3D Human Geometry & Camera Proxy -> Video Diffusion` | `ID: arxiv:2608.01944`
- **Pain Point**: Combining visual pose maps with non-visual parametric camera embeddings forces video models to reconcile heterogeneous signals, causing motion-camera attribution errors.
- **Core Method & Insight**: UniMoCa unifies human motion and camera trajectories in visual space via the Motion-Camera Visual Proxy (MCVP), rendering identity-neutral 3D human geometry under the recovered camera trajectory with explicit visual camera markers, trained on the curated MCVP-Video dataset over Wan2.2 I2V.
- **Key Results & Positioning**: Delivers major gains in human motion fidelity, camera controllability, temporal consistency, and camera-error robustness with minimal overhead.

<a id="CV-542"></a>
### 30. Proxy2World: Learning to Generate Worlds From Lightweight Proxies without Seeing Them (Proxy2World)
- **Metadata**: `2026-09-28` | `arXiv` | [Paper](https://arxiv.org/abs/2609.35023) | [Code/Page](https://dumdumgura.github.io/proxy2world/) | `Hybrid Code->Proxy->Video` · `Lightweight 3D Scene/Motion Proxies -> World Video Generation` | `ID: arxiv:2609.35023`
- **Pain Point**: Lightweight 3D proxies are not uniquely defined, making large-scale paired authored-proxy and real-video datasets difficult to construct.
- **Core Method & Insight**: Proxy2World learns proxy-conditioned world generation solely from posed RGBD videos using cross-modal flow matching across depth-conditioned RGB generation and joint RGBD generation, enabling proxy-camera hybrid denoising at inference without paired proxy training.
- **Key Results & Positioning**: Introduces ProxyBench and achieves superior structural adherence vs visual quality trade-offs across quantitative, VLM, and human evaluations.

<a id="CV-215"></a>
### 31. Code Video Model: Conditioning Video Generation on Code (Code Video Model)
- **Metadata**: `2026-10-01` | `Technical Report` | [Paper](https://code-video-model.github.io/) | [Code/Page](https://code-video-model.github.io/) | `Hybrid Code->Proxy->Video` · `Python / Executable Previs Proxy Code` | `ID: slug:code-video-model-2026`
- **Pain Point**: Black-box diffusion guesses physics implicitly, yet locking video models onto low-poly proxies across all denoising steps leaks synthetic CG appearance into output frames.
- **Core Method & Insight**: Inspired by film previsualization, Code Video Model authors executable Python scripts for layout, animation, camera placement, and equation-based dynamics to render proxy videos and reference images, using training-free early-step conditioning to enforce macro structure early while letting late steps restore photographic realism.
- **Key Results & Positioning**: Validates balanced structural adherence and photorealism on CodeVideoBench, serving as a foundational technical report for the autumn-2026 Previs Code2Video wave.

<a id="CV-547"></a>
### 32. Generative Cinematographer: Composing Camera and Object Motion in 3D (Generative Cinematographer)
- **Metadata**: `2026-10-01` | `arXiv` | [Paper](https://arxiv.org/abs/2610.02180) | `Hybrid Code->Proxy->Video` · `Explicit 3D Camera & Object Motion Composition -> Video` | `ID: arxiv:2610.02180`
- **Pain Point**: 2D drag trajectories are fundamentally ambiguous in 3D when cameras and foreground objects move simultaneously.
- **Core Method & Insight**: Generative Cinematographer (GenCine) lifts a single image into an editable 3D scene scaffold where artists specify camera paths and local piecewise-rigid 3D object motion handles, projected into color-coded world-coordinate guidance maps driving a lightweight Wan LoRA branch.
- **Key Results & Positioning**: Demonstrates consistent camera-relative object motion, improved geometric consistency across viewpoint changes, and strong real-world controllability.

<a id="CV-224"></a>
### 33. Fluid-Gen-Zero: Grounding Pretrained Video Generators in Physics without Training (Fluid-Gen-Zero)
- **Metadata**: `2026-10-07` | `ICML 2026 Workshop (AI4Physics)` | [Paper](https://arxiv.org/abs/2610.10984) | [Code/Page](https://hongh0.github.io/Fluid-Gen-Zero/) | `Hybrid Code->Proxy->Video` · `Physics Simulator Proxy + Video Diffusion` | `ID: arxiv:2610.10984`
- **Pain Point**: Coupled fluid-rigid interactions involve complex vortices and deformations that video diffusion hallucinates, while retraining adapters per backbone is prohibitive.
- **Core Method & Insight**: Fluid-Gen-Zero delegates fluid-solid dynamics to a physics simulator while keeping pretrained video backbones intact via a VLM rollout planner and region-aware latent wrapping that injects fluid and rigid simulation signals into corresponding latent regions training-free.
- **Key Results & Positioning**: ICML 2026 AI4Physics Workshop paper introducing a fluid-solid benchmark; across Tora, VACE, and WanMove, cuts object trajectory error by 26.7%-81.5% and fluid fEPE by 67.9%-84.0% (55.1%-74.4% human win rate).

<a id="CV-271"></a>
### 34. Video-Coder: Reinforcing Agentic Coding for Video Generation (Video-Coder)
- **Metadata**: `2026-11-06` | `arXiv` | [Paper](https://arxiv.org/abs/2611.09894) | [Code/Page](https://github.com/CYWang735/Video-Coder) | `Hybrid Code->Proxy->Video` · `Executable 3D Draft-Video Scene Code + Diffusion` | `ID: arxiv:2611.09894`
- **Pain Point**: Prior code-to-video pipelines prompted frozen closed LLMs zero-shot without post-training coding agents on multi-turn tool feedback or final video quality.
- **Core Method & Insight**: Video-Coder post-trains a Qwen3.5-9B coding agent inside the Video-Coder Harness (integrating static script checks, sandboxed Blender rendering, multi-frame visual feedback, and clean acceptance) via SFT (6k) and GRPO (2k) with exponentially annealed dual rewards balancing executability and Qwen3.8-omni-flash video quality.
- **Key Results & Positioning**: Boosts MiniMax-H3 by ~7 points on PhyGenBench (0.61->0.67, 1st across all four categories) and ~24 points on VBench-2.0 (54.58%->78.19%), transferring zero-shot to OmniWeaving.

<a id="CV-275"></a>
### 35. PhysOPSD: Code as Privilege for Physically Plausible Video Generation (PhysOPSD)
- **Metadata**: `2026-11-09` | `arXiv` | [Paper](https://arxiv.org/abs/2611.12411) | [Code/Page](https://haroldchen19.github.io/PhysOPSD-site/) | `Hybrid Code->Proxy->Video` · `Executable Physics Simulation Programs as Privilege` | `ID: arxiv:2611.12411`
- **Pain Point**: Physics post-training via SFT suffers off-policy mismatch, RL lacks dense physical rewards, and OPSD struggles because text is declarative while real video entangles physics with appearance.
- **Core Method & Insight**: PhysOPSD uses executable, parameter-editable physics simulation programs generated by PhysOPSD-Engine as privileged context for Online Policy Self-Distillation (OPSD), pairing a dual-level privilege bottleneck with controlled physics-parameter perturbations under shared rollout noise to expose pure causal dynamics.
- **Key Results & Positioning**: Trained on just 3K samples, substantially outperforms SFT and RL across multiple backbones while preserving general visual quality, pioneering code-privileged, proxy-free inference.

<a id="CV-281"></a>
### 36. TelePhysica: Agentic Reconstruction of Physically Interactive Scenes (TelePhysica)
- **Metadata**: `2026-11-13` | `arXiv` | [Paper](https://arxiv.org/abs/2611.18078) | [Code/Page](https://interactive4d.vercel.app/) | `Hybrid Code->Proxy->Video` · `Declarative Multiphysics Code -> Video Diffusion` | `ID: arxiv:2611.18078`
- **Pain Point**: Direct I2V violates 3D mechanical equilibrium, while one-shot monocular 3D reconstruction collapses or interpenetrates under gravity due to depth ambiguity.
- **Core Method & Insight**: TelePhysica closed-loop reconstructs interactive multiphysics worlds from one image: a VLM coding agent refines separable visual meshes and declarative physics models against silhouette checks and zero-force gravitational equilibrium tests before compiling rigid, articulated, cloth-shell, and 3D tetrahedral FEM dynamics into structural diffusion controls.
- **Key Results & Positioning**: Raises equilibrium pass rate on a 100-scene single-image benchmark from 0% to 81%, improves FEM cloth accuracy by >10x over rigid proxies, and increases dynamic mask IoU 2-5x.

<a id="CV-295"></a>
### 37. Coda-DaVinci: Reimagining Video Generation with Code2Video (Coda-DaVinci)
- **Metadata**: `2026-11-19` | `arXiv` | [Paper](https://arxiv.org/abs/2611.26595) | [Code/Page](https://github.com/FrankYang-17/Coda) | `Hybrid Code->Proxy->Video` · `Agent-Authored 3D Proxies + Video Generation` | `ID: arxiv:2611.26595`
- **Pain Point**: Overly detailed 3D proxies stiffen human motion, yet the field lacked systematic evidence on when to use proxies, at what granularity, and how to pair prompts.
- **Core Method & Insight**: Informed by blind tests across 94 cases contrasting granularity (G0/G1/G2), simulation (P0/P1), and prompt enrichment (PE0-PE2), Coda-DaVinci routes dynamically between 3D proxy modeling and direct generation, assigns G1 to rigid environments and G0 to humans to preserve natural gesture priors, and iterates inside a persistent Blender workspace with independent verifier checks.
- **Key Results & Positioning**: Cuts VTR word error rate from 59.21% to 11.08% (91.42% checklist), leads R2M revisit consistency (Scene ID 1.011), raises physics exam score to 60.77 (vs 47.16), and tops T2AV-Compass realism.

<a id="CV-306"></a>
### 38. PhysMend: Verification-Guided Program Refinement for Physics-Aware Video Generation (PhysMend)
- **Metadata**: `2026-11-24` | `arXiv` | [Paper](https://arxiv.org/abs/2611.32821) | `Hybrid Code->Proxy->Video` · `Physics Simulator Proxy + Video Diffusion` | `ID: arxiv:2611.32821`
- **Pain Point**: Post-hoc VLM scoring of rendered videos cannot localize parameter errors and wastes expensive diffusion sampling, while open-loop simulation passes flaws straight to pixels.
- **Core Method & Insight**: PhysMend represents target events as editable physics programs and shifts verification upstream to simulation rollouts and depth control: a hybrid verifier checks semantics, physical plausibility, solver stability, and depth visibility—forbidding VLMs from overriding physics failures—and performs bounded field repairs prior to a single diffusion pass.
- **Key Results & Positioning**: Delivers large cross-backbone gains on Physics-IQ, PhyGenBench, and VBench-2.0, boosting Wan-VACE on Physics-IQ from 27.33 to 39.40 with one diffusion call per input.

<a id="CV-324"></a>
### 39. Mundo: Towards Customizable World Models (Mundo)
- **Metadata**: `2026-11-27` | `arXiv` | [Paper](https://arxiv.org/abs/2611.37932) | [Code/Page](https://mundo-world-model.github.io/) | `Hybrid Code->Proxy->Video` · `Editable Executable 3D Scene Program -> Video Diffusion` | `ID: arxiv:2611.37932`
- **Pain Point**: Video world models bury scene state inside latents, preventing users from directly customizing or editing object geometry, initial poses, and physical parameters.
- **Core Method & Insight**: Mundo represents world state as an editable, executable 3D scene program fitted and numerically refined by a VLM from context views. Decoupling coarse geometry/physics from original context appearance views, program execution computes contact and dynamics under arbitrary user forces/parameters to guide video diffusion.
- **Key Results & Positioning**: Supports both free-viewpoint exploration and fine-grained counterfactual physics simulation, outperforming prior methods on 3D proxy accuracy and camera-controlled generation.

<a id="CV-325"></a>
### 40. VideoRSI: Verifiable Self-Improvement for Code-to-Video Generation (VideoRSI (Code2Video))
- **Metadata**: `2026-11-27` | `arXiv` | [Paper](https://arxiv.org/abs/2611.38151) | [Code/Page](https://steller-chen.github.io/VideoRSI/) | `Hybrid Code->Proxy->Video` · `Executable 3D Scene Programs -> Video Diffusion` | `ID: arxiv:2611.38151`
- **Pain Point**: Because renderers treat 3D proxies as hard 4D constraints, 4D code bugs corrupt output videos irreversibly yet evade 2D frame-level VLM judges, stalling self-improvement.
- **Core Method & Insight**: VideoRSI moves verification from 2D pixels up to unified 4D executable program states, checking all geometric, physical, motion, and camera constraints via a strict non-compensatory filter. This verifier gates dual-level Recursive Self-Improvement: rejection-sampled fine-tuning (RSFT) on accepted trajectories plus automated agent-harness evolution.
- **Key Results & Positioning**: Elevates open-weight Qwen3.8-27B director quality close to frontier closed model GPT-6.1 while preserving scene richness.

<a id="CV-331"></a>
### 41. CineCoder: Training Visual Coding Agents via Agentic RL for Consistent Multi-Shot Video Generation (CineCoder)
- **Metadata**: `2026-11-29` | `arXiv` | [Paper](https://arxiv.org/abs/2611.39699) | `Hybrid Code->Proxy->Video` · `Three.js (CineCoder-Env -> Multi-Shot Video Diffusion)` | `ID: arxiv:2611.39699`
- **Pain Point**: End-to-end diffusion drops object state across cuts, while heavyweight 3D engines are too slow for scalable agentic RL over multi-shot coding.
- **Core Method & Insight**: CineCoder builds the high-speed Three.js environment CineCoder-Env integrating scenes, character actions, stateful assets, camera controls, and fast visibility feedback. A 27B multimodal coding agent undergoes trajectory SFT followed by CoT-enabled GRPO to strengthen 3D multi-shot spatial planning before rendering via frozen DiT.
- **Key Results & Positioning**: Introduces the multi-domain, multi-difficulty DramaBench benchmark and achieves strong narrative faithfulness, visual quality, and localized edit consistency.

<a id="CV-332"></a>
### 42. SCENARIO: Physically Controllable Video Generation with Physical Scene Guidance (SCENARIO)
- **Metadata**: `2026-11-29` | `arXiv` | [Paper](https://arxiv.org/abs/2611.39719) | [Code/Page](https://github.com/Hammour-steak/SCENARIO) | `Hybrid Code->Proxy->Video` · `Physics Simulator Proxy + Video Diffusion` | `ID: arxiv:2611.39719`
- **Pain Point**: Adding mass or friction scalars alongside coarse trajectories still fails to capture collisions and rebounds governed by local object-to-environment geometry.
- **Core Method & Insight**: SCENARIO anchors local scene geometry along object trajectories and jointly encodes those local spatial relations with physical parameters into video diffusion. To teach sensitivity to individual variables, the authors render 100K+ rigid-body interaction clips via single-factor physical parameter sweeps.
- **Key Results & Positioning**: Releases SCENARIO-Bench and the One-Factor Physics Sweep protocol, surpassing baselines in visual quality, object fidelity, and sensitivity to single-parameter shifts.

<a id="CV-353"></a>
### 43. DominoPlanner: Making Physical Dynamics Programmable in Video Generation (DominoPlanner)
- **Metadata**: `2026-12-01` | `arXiv` | [Paper](https://arxiv.org/abs/2612.02403) | [Code/Page](https://infaaa.github.io/DominoPlanner) | `Hybrid Code->Proxy->Video` · `Executable Physics Code Tools (PhyHarness) -> Video Diffusion` | `ID: arxiv:2612.02403`
- **Pain Point**: Physics-aware video generators handle isolated events or coarse paths but fail to maintain causal timing and force transfer across multi-stage domino-like cascades.
- **Core Method & Insight**: DominoPlanner frames physical reasoning as an executable code-tool composition policy backed by the PhyHarness runtime, which runs physics tools, verifies event specs, and routes numerical/structural/appearance signals to frozen video models, trained via SFT + RL on DominoPlanner-100K verified trajectories.
- **Key Results & Positioning**: Consistently boosts multiple backbones across PhyGenBench, VideoPhy-2, and VBench-2.0 while sharply improving causal consistency on DominoChainBench.

<a id="CV-357"></a>
### 44. Simulate, Render, Measure: A Video Generation Agent That Measures Its Own Physics (PhysVideo)
- **Metadata**: `2026-12-02` | `arXiv` | [Paper](https://arxiv.org/abs/2612.03471) | [Code/Page](https://lixin.ai/PhysVideo) | `Hybrid Code->Proxy->Video` · `Physics Simulation Code -> Video Diffusion (Verify & Repair)` | `ID: arxiv:2612.03471`
- **Pain Point**: Simulate-then-render agents skip post-render physical measurement, allowing diffusion denoising drift to silently violate requested physical laws.
- **Core Method & Insight**: PhysVideo closes the loop with a Measure stage that extracts acceleration, period, and restitution directly from generated pixels to reconcile against simulation: script errors trigger zero-diffusion re-simulation while render drift triggers targeted re-rendering, outputting a transparent physics bill alongside each clip.
- **Key Results & Positioning**: Achieves 86.3% pass rate on PhysSpec (55.7% double-checked) vs 1.6% for VLM BoN-8 T2V, outperforming simulation-only checkers by 11.6-17.9 points across 5 planners in just 1.3-2.7 calls.

<a id="CV-362"></a>
### 45. InterPlay: Bridging Physical Simulation and Flexible Video Generation (InterPlay)
- **Metadata**: `2026-12-03` | `arXiv` | [Paper](https://arxiv.org/abs/2612.05419) | [Code/Page](https://genintel.github.io/InterPlay/) | `Hybrid Code->Proxy->Video` · `Physics Simulator + Frozen Video Diffusion` | `ID: arxiv:2612.05419`
- **Pain Point**: Rigid simulation-grounded pipelines force manual privilege inputs and demote video models to texture shaders, suppressing natural human motion and optics beyond solver scope.
- **Core Method & Insight**: InterPlay dynamically partitions scene dynamics training-free: a VLM agent assigns rigid/physical elements to a simulator with iterative 3D reconstruction supervision while leaving human gestures, smoke, and complex optics to frozen diffusion priors via two-stage local trajectory conditioning.
- **Key Results & Positioning**: Sets SOTA on Morpheus (raising MiniMax-H3 from 0.750 to 0.811) and the newly introduced InterBench (3.41 to 3.81 on a 1-5 scale).

<a id="CV-369"></a>
### 46. Code-As-Policy Towards Agentic Generative Intelligence (Code-As-Policy (CAP))
- **Metadata**: `2026-12-04` | `arXiv` | [Paper](https://arxiv.org/abs/2612.06940) | `Hybrid Code->Proxy->Video` · `Executable Visual Draft Code & Programmatic Video Trajectories` | `ID: arxiv:2612.06940`
- **Pain Point**: Visual generators lack quantitative spatial reasoning while code lacks photorealism, yet the exact gains and bottlenecks of Code-As-Policy for visual synthesis remained unquantified.
- **Core Method & Insight**: CAP compiles states and transitions into executable draft code to guide generators, systematically diagnosing three bottlenecks (weak MLLM visual-to-code spatial grounding, visual judge miscalibration on drafts, and blind repair loops) before extending CAP to caption-free video training via distilled robot trajectory programs.
- **Key Results & Positioning**: Improves single-call macro strict accuracy by +7.1% over text planning across four editing benchmarks, matching multi-turn pixel reflection with fewer calls.

<a id="CV-373"></a>
### 47. CodeV: Taming Video Generation via Agentic Coding (CodeV)
- **Metadata**: `2026-12-04` | `arXiv` | [Paper](https://arxiv.org/abs/2612.07890) | [Code/Page](https://github.com/robingg1/CodeV) | `Hybrid Code->Proxy->Video` · `Code-Driven 3D Spatiotemporal Proxies -> Video Diffusion` | `ID: arxiv:2612.07890`
- **Pain Point**: Director-level video generation requires simultaneously satisfying intertwined action, camera, and persistent scene-state constraints across cuts.
- **Core Method & Insight**: CodeV couples Hierarchical Agent Orchestration (constraint parsing, spatiotemporal planning, adaptive motion coding, and constraint-aware iterative script repair) with a Generalized Proxy Renderer trained across diverse proxy granularities and proxy-prompt alignment.
- **Key Results & Positioning**: Introduces CodeVid-Bench for intertwined action/camera/state constraints, surpassing open SOTA and rivaling top proprietary models.

<a id="CV-409"></a>
### 48. Agentic Programming of Articulated Motion for Video Authoring and Editing (Articulated Motion Programming)
- **Metadata**: `2026-12-15` | `arXiv` | [Paper](https://arxiv.org/abs/2612.25288) | [Code/Page](https://maxwelljon.es/agentic-motion/) | `Hybrid Code->Proxy->Video` · `Executable 3D Scene & Articulated Motion Program -> Video Diffusion` | `ID: arxiv:2612.25288`
- **Pain Point**: 3D bounding boxes cannot capture articulated part motion and contact, while pixel-based video editors corrupt background and unedited actions during sequential edits.
- **Core Method & Insight**: This framework encodes scenes, cameras, and parent-child hinged articulated characters into persistent Blender programs using depth/detection/segmentation tools and contextual retrieval from 114 gait codes (14 postures) with semantic parameter sliders; sequential edits perform minimal localized code patches before re-rendering.
- **Key Results & Positioning**: On ComplexMotionIndoors (42 tasks, 126 edit chains), raises instruction following from 81.9% to 91.5%, edit success from 21.0% to 78.1%, visible mask IoU from 0.337 to 0.543, and cuts edit cost from $1.60 to $0.63.

<a id="CV-595"></a>
### 49. World Before Pixels: Agentic Physical Simulation for Text-to-Video Synthesis (World Before Pixels)
- **Metadata**: `2026-12-22` | `arXiv` | [Paper](https://arxiv.org/abs/2612.37228) | [Code/Page](https://generative-physics.github.io/world-before-pixels/) | `Hybrid Code->Proxy->Video` · `Agentic Executable Physics Simulation -> Geometric Priors -> Video Diffusion` | `ID: arxiv:2612.37228`
- **Pain Point**: Text-to-video models struggle to guarantee that scene geometry supports requested physical interactions and that resulting motions obey rigid, deformable, and fluid laws.
- **Core Method & Insight**: World Before Pixels constructs an explicit executable physical scene from text exposing geometry, materials, physical roles, and simulation parameters; a VLM controller inspects simulated rigid, deformable, and fluid rollouts and revises the scene iteratively before rendering aligned depth, contour, and material priors to guide a pretrained video model training-free.
- **Key Results & Positioning**: Demonstrates consistent physical fidelity gains over direct T2V and ablated variants across diverse rigid, deformable, and fluid scenarios.
