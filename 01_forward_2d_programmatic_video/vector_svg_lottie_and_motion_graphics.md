# Vector (SVG/Lottie), Kinetic Typography & Motion Graphics Code (35 Papers)

[<- Back to Branch Overview](./README.md)

This subfile tracks **35** works from **2020–2026** spanning vector graphics (SVG/Lottie), animated sketches, kinetic typography, and layered motion graphics code—charting the shift from latent interpolation and diffusion-prior optimization toward native vector tokenization, sparse DOM-state RL, and unified multimodal code representations. Early work encompassed hierarchical neural SVG interpolation (DeepSVG), T2V Score Distillation Sampling and differentiable polynomial trajectories (LiveSketch, AniClipart, LINR Bridge, DMT Vector Sketch Animation), shot-based and kinetic-typography systems (Katika, Emordle, Wakey-Wakey), and creator-centric DSLs and mixed-initiative editors (Keyframer, AniFrame, LogoMotion, LLM Text Animation, Narrative Motion Blocks, SketchDynamics, Notational Animating, OmniScribble, Visual Lyrics, fog). From 2025 through late 2026, three major breakthroughs emerged: (1) semantic stratification, first-order logic verification, and geometric self-consistency clustering to stabilize VLM vector animation (Decomate, Vector Prism, MoVer, Trajectory Self-Consistency), alongside zero-shot video-fitted vector animation and 2D character rigging (LiveSVG, OmniScribble-Auto, Waifu2D); (2) large-scale vector/multimodal corpora and native models featuring parameterized Lottie tokenization, sparse DOM state updates, render-aware GRPO, and unified vision-language-audio code generation (InternSVG, JanusCoder, OmniLottie, LottieGPT, VAnim, PrismaCoder, Qwen-SVG); and (3) layered After Effects transform tracks via flow matching (TextAE) plus visual program DSLs compiling controllable proxies for downstream video diffusion (Program2Video).

## Quick Index

| # | Date | Short Name | Venue | Code Medium | Core Contribution |
|---:|:---:|---|---|---|---|
| 1 | 2020-07-22 | [DeepSVG](#CV-003) | NeurIPS 2020 | SVG / Vector Animation Code | Hierarchical non-autoregressive SVG generator enabling latent-space vector icon animation |
| 2 | 2022-04-29 | [Katika](#CV-458) | CHI 2022 | Shot-Structured Motion Graphics Authoring System | End-to-end shot-structured explainer motion-graphics system for non-expert creators |
| 3 | 2023-06-13 | [Emordle](#CV-464) | IEEE TVCG | Parametric Kinetic Word-Cloud Animation Schemes | Animates word clouds via emotion schemes parameterized by randomness (entropy) and speed |
| 4 | 2023-08-01 | [Wakey-Wakey](#CV-465) | ACM UIST 2023 | Vector SVG Control-Point Trajectory Optimization | Transfers rigid-body keypoint motion from meme GIFs to vector SVG text control points |
| 5 | 2023-11-21 | [LiveSketch](#CV-021) | CVPR 2024 | SVG / Vector Animation Code | Training-free T2V SDS prior decomposing local deformation and global affine motion for SVG sketches |
| 6 | 2024-02-08 | [Keyframer](#CV-023) | IEEE VL/HCC 2025 | SVG / CSS Animation Code | LLM-driven SVG/CSS animation authoring tool characterizing decomposed prompting workflows |
| 7 | 2024-04-16 | [AniFrame](#CV-025) | PCSC 2024 | AniFrame Animation DSL | Python-like beginner 2D drawing and frame-based animation DSL with explicit start/end frames |
| 8 | 2024-04-18 | [AniClipart](#CV-026) | IJCV 2025 | SVG / Vector Animation Code | Cubic Bezier keypoint trajectories + differentiable ARAP rigidity + video SDS for clipart animation |
| 9 | 2024-05-11 | [LogoMotion](#CV-027) | CHI 2025 | HTML / CSS / JS Animation Code | Visually grounded HTML/CSS/JS code synthesis, program repair, and linked AI widgets for logo motion |
| 10 | 2025-02-19 | [MoVer](#CV-038) | SIGGRAPH 2025 (ACM TOG) | First-Order Logic Motion Verification DSL / SVG | First-order logic spatiotemporal verification DSL for SVG motion graphics (58.8% -> 93.6% pass) |
| 11 | 2025-04-03 | [MG-Gen](#CV-041) | ICCVW 2025 | HTML / CSS / JS / Motion Graphics Code | Decomposes a raster image into layered HTML + per-layer animation scripts preserving crisp text |
| 12 | 2025-06-12 | [LLM Text Animation](#CV-048) | arXiv | Executable Code / DSL | Dual-stream inline + chat LLM kinetic typography editor with semantic-motion parameter mapping |
| 13 | 2025-07-04 | [Narrative Motion Blocks](#CV-050) | ACM DIS 2025 | Motion Blocks DSL / Animation Code | Timeline Narrative Motion Blocks intermediate representation uniting prompts and direct manipulation |
| 14 | 2025-09-09 | [LINR Bridge](#CV-433) | ICIPW 2025 | SVG / Layered Implicit Neural Vector Animation | Layered implicit neural representation bridging SVG geometry and T2V diffusion SDS motion priors |
| 15 | 2025-09-30 | [DMT Vector Sketch Animation](#CV-436) | Eurographics 2026 (CGF) | Parametric Polynomial Stroke Trajectories (SVG Vector Sketch) | Bernstein-basis differentiable polynomial trajectories + sparse tracking eliminating sketch flicker |
| 16 | 2025-10-13 | [InternSVG](#CV-069) | ICLR 2026 | SVG / Vector Animation Code | SAgoge dataset, SArena benchmark, and two-stage unified MLLM for SVG understanding, editing, and animation |
| 17 | 2025-10-27 | [JanusCoder](#CV-070) | ICLR 2026 | Multi-Medium (Manim / HTML-JS / Python / SVG) | Bidirectional multimodal synthesis yielding JanusCode-800K and unified 7B–14B visual-programmatic models |
| 18 | 2025-11-09 | [Decomate](#CV-073) | NeurIPS 2025 Workshop | SVG / CSS / JS Animation Code | MLLM restructures flat SVGs into semantic animatable components before conversational HTML/CSS/JS synthesis |
| 19 | 2025-12-16 | [Vector Prism](#CV-079) | CVPR 2026 | SVG / SMIL / CSS Animation Code | Aggregates noisy weak part predictions to stratify SVG semantics, boosting VLM animation coherence |
| 20 | 2026-01-28 | [SketchDynamics](#CV-088) | CHI 2026 | HTML / CSS / JS / Motion Graphics Code | Free-form sketch storyboards with human-in-the-loop disambiguation for VLM motion graphics |
| 21 | 2026-03-02 | [OmniLottie](#CV-101) | CVPR 2026 | Lottie JSON Parametric Vector Animation | Parameterized Lottie command tokenizer + MMLottie-2M corpus enabling native VLM vector animation |
| 22 | 2026-03-22 | [Visual Lyrics](#CV-108) | ACM IUI 2026 | Kinetic Typography / Animated Text Code | Multimodal music analysis + 300+ creative text-animation library powering lyric video authoring |
| 23 | 2026-03-31 | [Trajectory Self-Consistency](#CV-110) | CVPR 2026 | Python / Physics Simulation Code | Prototype + transformation-group clustering bringing self-consistency to motion trajectory synthesis (+11% verify) |
| 24 | 2026-04-13 | [LottieGPT](#CV-118) | CVPR 2026 | Lottie JSON Parametric Vector Animation | Compact Lottie tokenizer + LottieAnimation-660K tuning Qwen-VL for autoregressive vector animation |
| 25 | 2026-04-13 | [Notational Animating](#CV-119) | CHI 2026 | Notational Keyframe Animation DSL | Formalizes 135 animator sketches as source-path-target notation driving keyframe generation and UI controls |
| 26 | 2026-05-02 | [VAnim](#CV-128) | ICML 2026 | SVG / Vector Animation Code | Sparse state updates on persistent SVG DOM (>9.8x shorter) + render-aware GRPO and SVGAnim-134k |
| 27 | 2026-05-28 | [LiveSVG](#CV-140) | SIGGRAPH Asia 2026 | SVG Parametric Bezier Animation | Frozen I2V reference video + skeleton-free homography/Bezier fitting + ball-packing recoloring |
| 28 | 2026-07-08 | [fog](#CV-159) | arXiv | Layered Functional Motion Code | Composes verb-trajectory, adverb-manner, and emotion functions for expressive Heider-Simmel animations |
| 29 | 2026-10-14 | [PrismaCoder](#CV-235) | arXiv | HTML / SVG / Python Multimodal Animation Code | Decomposed verifiable rubrics unify PrismaCoder-2M data filtering and RL for open 9B/35B models |
| 30 | 2026-11-03 | [OmniScribble](#CV-265) | arXiv | Programmatic Slides / Animation Scripts | Exposes object decomposition and motion planning as inspectable, repairable checkpoints (-71.4% time) |
| 31 | 2026-11-09 | [TextAE](#CV-276) | ACM MM 2026 | After Effects Layered Animation | 9,585 AE projects yielding 75,520 expert layer transform tracks + Track-FM flow-matching baseline |
| 32 | 2026-12-03 | [OmniScribble-Auto](#CV-361) | WACV 2027 | SVG / Vector Animation Code | VLM grid grounding + occlusion completion + hybrid Bernstein-Fourier trajectory regularization |
| 33 | 2026-12-08 | [Program2Video](#CV-387) | arXiv | Executable Visual Programs -> Video Generator | Compiles compact visual-program DSL to rasterized control videos boosting Wan 2.2 on Physics-IQ (+12 pts) |
| 34 | 2026-12-09 | [Qwen-SVG](#CV-574) | arXiv | Pure Code (SVG / JS CodeVideo / CodeAudio) | Unifies text, SVG images/animations, and MDCT-based JS CodeAudio in a single code-generation model |
| 35 | 2026-12-12 | [Waifu2D](#CV-398) | arXiv | Executable Interactive 2D Character Rig via Video Ref | Video-referenced agentic rigging converting static 2D character art into interactive live-capture rigs |

---

<a id="CV-003"></a>
### 1. DeepSVG: A Hierarchical Generative Network for Vector Graphics Animation (DeepSVG)
- **Metadata**: `2020-07-22` | `NeurIPS 2020` | [Paper](https://arxiv.org/abs/2007.11301) | [Code/Page](https://github.com/alexandre01/deepsvg) | `Forward Code->Video (2D)` · `SVG / Vector Animation Code` | `ID: arxiv:2007.11301`
- **Pain Point**: Despite rapid progress in raster image synthesis, deep representation learning and generation for resolution-independent, discrete-command vector graphics (SVG) lacked effective structural models.
- **Core Method & Insight**: DeepSVG introduces a hierarchical generative network that decouples high-level shapes from low-level drawing commands using a non-autoregressive decoder predicting vector shapes in parallel. Alongside a large-scale complex SVG icon dataset and open-source manipulation library, its continuous latent space supports smooth interpolation and vector arithmetic directly for SVG animation.
- **Key Results & Positioning**: Experiments demonstrate faithful reconstruction of complex SVG icons and smooth latent-space vector animations, serving as a foundational early milestone in neural SVG animation.

<a id="CV-458"></a>
### 2. Katika: An End-to-End System for Authoring Amateur Explainer Motion Graphics Videos (Katika)
- **Metadata**: `2022-04-29` | `CHI 2022` | [Paper](https://doi.org/10.1145/3491102.3517741) | `Forward Code->Video (2D)` · `Shot-Structured Motion Graphics Authoring System` | `ID: doi:10.1145/3491102.3517741`
- **Pain Point**: Amateur creators lack accessible end-to-end tools to turn explainer scripts into cohesive motion graphics videos without manually rigging keyframes, graphics, and transitions in complex NLE suites.
- **Core Method & Insight**: Katika structures explainer video authoring into a guided shot-based pipeline: creators decompose narrative scripts into structured shots, bind customizable parameterized vector graphics and animation presets per shot, and assemble synchronized transitions automatically.
- **Key Results & Positioning**: Evaluated at CHI 2022, Katika establishes an early end-to-end shot-structured authoring abstraction enabling non-experts to produce complete programmatic explainer motion graphics.

<a id="CV-464"></a>
### 3. Creating Emordle: Animating Word Cloud for Emotion Expression (Emordle)
- **Metadata**: `2023-06-13` | `IEEE TVCG` | [Paper](https://arxiv.org/abs/2306.07560) | `Forward Code->Video (2D)` · `Parametric Kinetic Word-Cloud Animation Schemes` | `ID: arxiv:2306.07560`
- **Pain Point**: Static word clouds omit affective tone, while manually animating dozens of words to convey specific emotional context in kinetic typography is tedious and lacks principled parameterization.
- **Core Method & Insight**: Emordle distills motion patterns from animated typography into composite schemes extending single-word kinetic behavior to multi-word clouds controlled by two global parameters—animation randomness (entropy) and speed—across four basic emotions (happiness, sadness, anger, fear).
- **Key Results & Positioning**: Two controlled crowdsourcing studies confirm viewers reliably recognize intended emotions and fine-grained intensity modulation, alongside a user authoring study demonstrating practical utility.

<a id="CV-465"></a>
### 4. Wakey-Wakey: Animate Text by Mimicking Characters in a GIF (Wakey-Wakey)
- **Metadata**: `2023-08-01` | `ACM UIST 2023` | [Paper](https://arxiv.org/abs/2308.00224) | `Forward Code->Video (2D)` · `Vector SVG Control-Point Trajectory Optimization` | `ID: arxiv:2308.00224`
- **Pain Point**: Authoring expressive kinetic typography in vector formats is time-consuming, yet creators often want text to mimic the expressive timing and physical personality of characters in meme GIFs.
- **Core Method & Insight**: Wakey-Wakey extracts keypoint trajectories from a rigid character anchor in a source meme GIF, maps them onto SVG text control points via local affine transformations, and optimizes temporal control-point positions to preserve character topology while exposing intuitive human authoring controls.
- **Key Results & Positioning**: Questionnaire evaluations and a design workshop confirm the resulting SVG kinetic typography preserves both the motion style and emotional semantics of the reference GIF without manual keyframing.

<a id="CV-021"></a>
### 5. Breathing Life Into Sketches Using Text-to-Video Priors (LiveSketch)
- **Metadata**: `2023-11-21` | `CVPR 2024` | [Paper](https://arxiv.org/abs/2311.13608) | [Code/Page](https://livesketch.github.io/) | `Forward Code->Video (2D)` · `SVG / Vector Animation Code` | `ID: arxiv:2311.13608`
- **Pain Point**: Animating freehand vector sketches manually demands deep expertise, whereas users want editable vector animations synthesized solely from a single-subject sketch and text motion prompt.
- **Core Method & Insight**: Without domain-specific retraining, LiveSketch optimizes vector stroke control points via Score Distillation Sampling (SDS) from a pretrained text-to-video diffusion model. Factorizing learned motion into local stroke deformations and global affine transformations prevents structural collapse of abstract strokes while keeping the output fully editable as SVG.
- **Key Results & Positioning**: Reveals that T2V diffusion priors unable to render clean sketches directly can still supervise abstract vector motion effectively, founding SDS-based vector sketch animation.

<a id="CV-023"></a>
### 6. Keyframer: Empowering Animation Design using Large Language Models (Keyframer)
- **Metadata**: `2024-02-08` | `IEEE VL/HCC 2025` | [Paper](https://arxiv.org/abs/2402.06071) | [Code/Page](https://github.com/apple/ml-keyframer) | `Forward Code->Video (2D)` · `SVG / CSS Animation Code` | `ID: arxiv:2402.06071`
- **Pain Point**: 2D vector animation requires iterative coordination across object motion, pacing, and timing, creating steep implementation hurdles across both design-focused and programming-focused users.
- **Core Method & Insight**: Keyframer lets users enter natural language prompts to synthesize executable SVG/CSS animation code with immediate inline rendering previews and paired direct code/property editors supporting continuous iterative refinement.
- **Key Results & Positioning**: A study with 13 novices and experts (designers and engineers) taxonomizes semantic motion prompts and uncovers "decomposed prompting" workflows, establishing foundational HCI design principles for LLM animation tools.

<a id="CV-025"></a>
### 7. AniFrame: A Programming Language for 2D Drawing and Frame-Based Animation (AniFrame)
- **Metadata**: `2024-04-16` | `PCSC 2024` | [Paper](https://arxiv.org/abs/2404.10250) | [Code/Page](https://github.com/memgonzales/aniframe-language) | `Forward Code->Video (2D)` · `AniFrame Animation DSL` | `ID: arxiv:2404.10250`
- **Pain Point**: Mainstream graphics libraries feel unintuitive for creative-coding beginners trying to translate high-level visual animation ideas into frame-accurate programs.
- **Core Method & Insight**: AniFrame introduces a beginner-friendly DSL for 2D drawing and frame-based animation featuring composite animation types, explicit object-plus-start/end-frame timing syntax, Python-like readability with type inference, and full support for math primitives, trigonometry, and user-defined recursion.
- **Key Results & Positioning**: Usability evaluations show significant improvements in code readability and writability across creative tasks, offering a clean open-source reference for pedagogical 2D frame-animation DSLs.

<a id="CV-026"></a>
### 8. AniClipart: Clipart Animation with Text-to-Video Priors (AniClipart)
- **Metadata**: `2024-04-18` | `IJCV 2025` | [Paper](https://arxiv.org/abs/2404.12347) | [Code/Page](https://aniclipart.github.io/) | `Forward Code->Video (2D)` · `SVG / Vector Animation Code` | `ID: arxiv:2404.12347`
- **Pain Point**: Clipart animation traditionally requires tedious rigging and inbetweening, while direct T2V diffusion fails to preserve crisp vector appearance or produce authentic cartoon motion.
- **Core Method & Insight**: AniClipart places control keypoints on vector clipart and parameterizes their trajectories as cubic Bezier curves optimized end-to-end via video SDS loss, skeleton preservation, differentiable As-Rigid-As-Possible (ARAP) mesh deformation, and differentiable vector rendering, extending further to layered animations with topology changes.
- **Key Results & Positioning**: Outperforms baselines substantially on text-video alignment, identity preservation, and temporal consistency, serving as a core benchmark for text-driven vector clipart animation.

<a id="CV-027"></a>
### 9. LogoMotion: Visually-Grounded Code Synthesis for Creating and Editing Animation (LogoMotion)
- **Metadata**: `2024-05-11` | `CHI 2025` | [Paper](https://arxiv.org/abs/2405.07065) | [Code/Page](https://vivian-liu.com/#/logomotion) | `Forward Code->Video (2D)` · `HTML / CSS / JS Animation Code` | `ID: arxiv:2405.07065`
- **Pain Point**: Crafting expressive brand logo motion requires graphic design fluency, whereas text-only AI prompts struggle to respect logo semantics and lack granular post-editability.
- **Core Method & Insight**: LogoMotion introduces visually grounded code synthesis and program repair: it analyzes static logo layout and element semantics, instantiates content-aware motion concepts in HTML/CSS/JS, runs automated visual inspection to fix bugs, and exposes code-linked AI widgets for tuning motion styles, groupings, and timing.
- **Key Results & Positioning**: Evaluated over 276 animations and an $n=16$ user study, LogoMotion produces more content-aware motion than industry tools while boosting edit controllability and iteration speed over prompt-only baselines.

<a id="CV-038"></a>
### 10. MoVer: Motion Verification for Motion Graphics Animations (MoVer)
- **Metadata**: `2025-02-19` | `SIGGRAPH 2025 (ACM TOG)` | [Paper](https://arxiv.org/abs/2502.13372) | [Code/Page](https://mover-dsl.github.io) | `Forward Code->Video (2D)` · `First-Order Logic Motion Verification DSL / SVG` | `ID: arxiv:2502.13372`
- **Pain Point**: MLLMs generating motion graphics frequently violate explicit prompt constraints regarding motion directions, temporal ordering, and relative spatial placement.
- **Core Method & Insight**: MoVer defines a first-order logic DSL whose formal predicates encode spatiotemporal properties over SVG animations, paired with an execution engine that verifies any SVG animation automatically. In an LLM synthesize-verify-repair loop, models generate both SVG animation code and MoVer predicates, iterating on failed predicate diagnostics.
- **Key Results & Positioning**: Across a newly curated corpus of 5,600 prompt-and-ground-truth verification pairs, MoVer's verification loop boosts animation correctness from 58.8% (zero iterations) to 93.6% within 50 repair steps.

<a id="CV-041"></a>
### 11. MG-Gen: Single Image to Motion Graphics Generation (MG-Gen)
- **Metadata**: `2025-04-03` | `ICCVW 2025` | [Paper](https://arxiv.org/abs/2504.02361) | [Code/Page](https://github.com/CyberAgentAILab/MG-GEN) | `Forward Code->Video (2D)` · `HTML / CSS / JS / Motion Graphics Code` | `ID: arxiv:2504.02361`
- **Pain Point**: Pixel-level image-to-video (I2V) diffusion models frequently warp embedded typography, corrupt layouts, and drift from the input graphic when animating posters or infographics.
- **Core Method & Insight**: MG-Gen replaces pixel diffusion with a three-stage programmatic pipeline: it decomposes a single raster graphic into a hierarchically layered HTML representation, generates per-layer HTML/CSS/JS animation scripts, and renders the composite deterministically in a browser engine.
- **Key Results & Positioning**: Achieves crisp typography retention and exact input fidelity alongside rich motion, outperforming pixel I2V baselines on graphic design and poster animation.

<a id="CV-048"></a>
### 12. Integrating Large Language Models into Text Animation: An Intelligent Editing System with Inline and Chat Interaction (LLM Text Animation)
- **Metadata**: `2025-06-12` | `arXiv` | [Paper](https://arxiv.org/abs/2506.10762) | `Forward Code->Video (2D)` · `Executable Code / DSL` | `ID: arxiv:2506.10762`
- **Pain Point**: Kinetic typography is ubiquitous across ads and short-form video, yet conventional animation editors impose deep menus and steep learning curves on non-expert creators.
- **Core Method & Insight**: This work pairs context-aware inline suggestions with conversational LLM guidance in a dual-stream agentic text-animation editor backed by semantic-to-motion mapping, synchronized text/animation preview, and unified parametric controls.
- **Key Results & Positioning**: User studies validate that the dual-stream workflow helps non-experts complete expressive kinetic typography editing smoothly, illustrating human-centered LLM integration in video authoring tools.

<a id="CV-050"></a>
### 13. Narrative Motion Blocks: Combining Direct Manipulation and Natural Language Interactions for Animation Creation (Narrative Motion Blocks)
- **Metadata**: `2025-07-04` | `ACM DIS 2025` | [Paper](https://doi.org/10.1145/3715336.3735766) | `Forward Code->Video (2D)` · `Motion Blocks DSL / Animation Code` | `ID: doi:10.1145/3715336.3735766`
- **Pain Point**: Traditional tools offer fine direct manipulation of transforms and frames but struggle with high-level narrative intent, while prompt-based AI tools lack precision for professional refinement.
- **Core Method & Insight**: Implemented in AniMate, Narrative Motion Blocks act as timeline-placed intermediate representations: animators specify high-level actions via natural language prompts without tedious per-frame keying, while retaining direct manipulation over position, orientation, scale, and frame timing on the exact same blocks.
- **Key Results & Positioning**: Expert evaluations and authored short animations show that mid-level Narrative Motion Blocks bridge natural language intent and low-level parameter control cleanly.

<a id="CV-433"></a>
### 14. LINR Bridge: Vector Graphic Animation via Neural Implicits and Video Diffusion Priors (LINR Bridge)
- **Metadata**: `2025-09-09` | `ICIPW 2025` | [Paper](https://arxiv.org/abs/2509.07484) | [Code/Page](https://gaowenshuo.github.io/LINR-bridge/) | `Forward Code->Video (2D)` · `SVG / Layered Implicit Neural Vector Animation` | `ID: arxiv:2509.07484`
- **Pain Point**: Coupling discrete vector primitives directly with pixel-space T2V diffusion creates a sharp domain gap that distorts original colors, shape boundaries, and motion flexibility.
- **Core Method & Insight**: LINR Bridge reconstructs input SVGs as Layered Implicit Neural Representations (LINR) preserving infinite resolution, exact colors, and crisp shape contours, optimizes the implicit fields via T2V diffusion SDS motion priors, and warps the original vector geometry smoothly along the learned deformation fields.
- **Key Results & Positioning**: Outperforms prior vector animation approaches in motion fluidity and visual quality while eliminating shape and color drift.

<a id="CV-436"></a>
### 15. Vector sketch animation generation with differentiable motion trajectories (DMT Vector Sketch Animation)
- **Metadata**: `2025-09-30` | `Eurographics 2026 (CGF)` | [Paper](https://arxiv.org/abs/2509.25857) | `Forward Code->Video (2D)` · `Parametric Polynomial Stroke Trajectories (SVG Vector Sketch)` | `ID: arxiv:2509.25857`
- **Pain Point**: Video-to-vector-sketch animation often suffers from severe inter-frame flickering and temporal incoherence, while implicit neural fields become prohibitively expensive on longer videos.
- **Core Method & Insight**: Differentiable Motion Trajectories (DMT) model per-frame stroke control-point motion as continuous differentiable polynomial curves parameterized on a Bernstein basis to balance gradient sensitivity across polynomial orders, replacing heavy implicit fields with sparse explicit tracking points that scale smoothly to long videos.
- **Key Results & Positioning**: Surpasses prior SOTA on DAVIS and LVOS benchmarks and generalizes robustly across 3D meshes and T2V-generated videos.

<a id="CV-069"></a>
### 16. InternSVG: Towards Unified SVG Tasks with Multimodal Large Language Models (InternSVG)
- **Metadata**: `2025-10-13` | `ICLR 2026` | [Paper](https://arxiv.org/abs/2510.11341) | [Code/Page](https://github.com/hmwang2002/InternSVG) | `Forward Code->Video (2D)` · `SVG / Vector Animation Code` | `ID: arxiv:2510.11341`
- **Pain Point**: General SVG modeling was fragmented across narrow datasets, weak cross-task transfer, and long hierarchical sequences when scaling from icons to multi-layer illustrations and animations.
- **Core Method & Insight**: The authors introduce SAgoge—a large-scale multimodal dataset spanning icons, illustrations, scientific diagrams, and SVG animations—and the SArena benchmark, alongside InternSVG, an MLLM equipped with SVG-specific tokens, subword-initialized embeddings, and a two-stage curriculum progressing from short static SVGs to long illustrations and animations across understanding, editing, and generation.
- **Key Results & Positioning**: Multi-task unification unlocks strong positive transfer, enabling InternSVG to achieve substantial gains over open and proprietary baselines across SArena and existing SVG benchmarks.

<a id="CV-070"></a>
### 17. JanusCoder: Towards a Foundational Visual-Programmatic Interface for Code Intelligence (JanusCoder)
- **Metadata**: `2025-10-27` | `ICLR 2026` | [Paper](https://arxiv.org/abs/2510.23538) | [Code/Page](https://github.com/InternLM/JanusCoder) | `Forward Code->Video (2D)` · `Multi-Medium (Manim / HTML-JS / Python / SVG)` | `ID: arxiv:2510.23538`
- **Pain Point**: Visual-programmatic code intelligence (charts, interactive web UIs, animations) suffered from scarce verified multimodal corpora and siloed task-specific models.
- **Core Method & Insight**: JanusCoder builds a cross-modal reciprocal data synthesis and verification toolkit to curate JanusCode-800K—then the largest multimodal code corpus spanning charts, interactive web pages, and programmatic animations—and trains unified JanusCoder and JanusCoderV models accepting text, visual, or interleaved inputs.
- **Key Results & Positioning**: At 7B–14B scale, JanusCoder approaches or surpasses proprietary commercial models across text-centric and visual-centric coding benchmarks, illuminating synergies between program logic and visual expression.

<a id="CV-073"></a>
### 18. Decomate: Leveraging Generative Models for Co-Creative SVG Animation (Decomate)
- **Metadata**: `2025-11-09` | `NeurIPS 2025 Workshop` | [Paper](https://arxiv.org/abs/2511.06297) | [Code/Page](https://huggingface.co/spaces/PrompTartLAB/Decomate) | `Forward Code->Video (2D)` · `SVG / CSS / JS Animation Code` | `ID: arxiv:2511.06297`
- **Pain Point**: Raw static SVG files rarely organize paths into motion-ready semantic groups, forcing designers into tedious manual layer cleanup or coding before animating.
- **Core Method & Insight**: Decomate splits co-creative SVG animation into two stages: an MLLM first restructures messy raw SVGs into semantically meaningful animatable components, after which designers specify desired component motions in natural language to synthesize and conversationally refine HTML/CSS/JS animation code.
- **Key Results & Positioning**: Demonstrates an accessible human-AI workflow combining MLLM semantic SVG restructuring with component-level web animation synthesis without manual layer grouping or hand-coding.

<a id="CV-079"></a>
### 19. Vector Prism: Animating Vector Graphics by Stratifying Semantic Structure (Vector Prism)
- **Metadata**: `2025-12-16` | `CVPR 2026` | [Paper](https://arxiv.org/abs/2512.14336) | [Code/Page](https://yeolj00.github.io/personal-projects/vector-prism) | `Forward Code->Video (2D)` · `SVG / SMIL / CSS Animation Code` | `ID: arxiv:2512.14336`
- **Pain Point**: VLMs struggle to animate real-world SVGs coherently because visually unified objects are fractured into ungrouped low-level primitives in raw SVG DOMs, obscuring which paths belong together.
- **Core Method & Insight**: Vector Prism recovers missing semantic hierarchy prior to motion synthesis by statistically aggregating multiple noisy weak part predictions into clean hierarchical semantic layers, enabling downstream VLMs to generate coherent, interpretable SVG/SMIL/CSS animations.
- **Key Results & Positioning**: Stratified semantic structure yields large improvements in SVG animation coherence over existing VLM pipelines, establishing structural recovery as a key prerequisite for vector animation.

<a id="CV-088"></a>
### 20. SketchDynamics: Exploring Free-Form Sketches for Dynamic Intent Expression in Animation Generation (SketchDynamics)
- **Metadata**: `2026-01-28` | `CHI 2026` | [Paper](https://arxiv.org/abs/2601.20622) | `Forward Code->Video (2D)` · `HTML / CSS / JS / Motion Graphics Code` | `ID: arxiv:2601.20622`
- **Pain Point**: Sketch-based animation interfaces traditionally restrict strokes to rigid command glyphs or fixed templates, failing to leverage expressive freehand sketches for conveying temporal intent to VLMs.
- **Core Method & Insight**: SketchDynamics introduces a sketch-storyboard -> motion-graphics workflow where users sketch spatiotemporal trajectories freely without fixed vocabularies, coupled with structured human-in-the-loop disambiguation and follow-up visual sketch annotations for iterative refinement.
- **Key Results & Positioning**: Refined through a three-phase user study ($N=24$), the system characterizes sketch-disambiguation mechanics and demonstrates extensibility toward 3D animation and video generation.

<a id="CV-101"></a>
### 21. OmniLottie: Generating Vector Animations via Parameterized Lottie Tokens (OmniLottie)
- **Metadata**: `2026-03-02` | `CVPR 2026` | [Paper](https://arxiv.org/abs/2603.02138) | [Code/Page](https://openvglab.github.io/OmniLottie/) | `Forward Code->Video (2D)` · `Lottie JSON Parametric Vector Animation` | `ID: arxiv:2603.02138`
- **Pain Point**: Raw Lottie JSON files mix expressive vector motion with verbose boilerplate metadata and formatting punctuation, preventing language models from learning native vector animation efficiently.
- **Core Method & Insight**: OmniLottie designs a parameterized Lottie tokenizer that compresses raw JSON into compact command, animation-function, and parameter sequences aligned with pretrained VLMs, trained on the newly curated MMLottie-2M multimodal vector-animation corpus for text- and image-conditioned synthesis.
- **Key Results & Positioning**: Experiments demonstrate vivid, semantically faithful, editable Lottie generation from multimodal prompts, establishing a CVPR 2026 benchmark for tokenized Lottie modeling.

<a id="CV-108"></a>
### 22. Visual Lyrics: Generating Animated Text for Music Lyric Videos with an Augmented Text Editor (Visual Lyrics)
- **Metadata**: `2026-03-22` | `ACM IUI 2026` | [Paper](https://doi.org/10.1145/3742413.3789072) | `Forward Code->Video (2D)` · `Kinetic Typography / Animated Text Code` | `ID: doi:10.1145/3742413.3789072`
- **Pain Point**: Producing expressive kinetic-typography lyric videos demands simultaneous expertise in audio beat analysis, typography, graphic layout, and motion coding—creating high barriers for amateur creators.
- **Core Method & Insight**: Grounded in a taxonomy derived from existing lyric videos, Visual Lyrics integrates multimodal music analysis with an LLM-augmented text editor that synthesizes semantic animated text code, supported by an open-source inspiration dataset of 300+ code-driven creative typography animations.
- **Key Results & Positioning**: User studies confirm novices can author polished lyric videos effortlessly while rating the system highly on enjoyment, inspiration, and creative exploration.

<a id="CV-110"></a>
### 23. Self-Consistency for LLM-Based Motion Trajectory Generation and Verification (Trajectory Self-Consistency)
- **Metadata**: `2026-03-31` | `CVPR 2026` | [Paper](https://arxiv.org/abs/2603.29301) | [Code/Page](https://majiaju.io/trajectory-self-consistency) | `Forward Code->Video (2D)` · `Python / Physics Simulation Code` | `ID: arxiv:2603.29301`
- **Pain Point**: Naive majority voting for self-consistency fails on LLM-generated motion trajectories because semantically equivalent trajectories differ under translation, scaling, or rotation.
- **Core Method & Insight**: This work models valid trajectory families as a prototype trajectory modulo an admissible geometric transformation group (rigid, similarity, or affine), clustering sampled trajectories invariant to that group via a hierarchy-aware recovery algorithm and extending the consensus mechanism to motion verification.
- **Key Results & Positioning**: Unsupervised trajectory self-consistency boosts LLM motion trajectory generation accuracy by 4%–6% and improves verification precision by +11% over VLM baselines.

<a id="CV-118"></a>
### 24. LottieGPT: Tokenizing Vector Animation for Autoregressive Generation (LottieGPT)
- **Metadata**: `2026-04-13` | `CVPR 2026` | [Paper](https://arxiv.org/abs/2604.11792) | [Code/Page](https://lottiegpt.github.io/) | `Forward Code->Video (2D)` · `Lottie JSON Parametric Vector Animation` | `ID: arxiv:2604.11792`
- **Pain Point**: Pixel-space video generators cannot output resolution-independent, compact, parameter-editable vector animations required across web and mobile UI ecosystems.
- **Core Method & Insight**: LottieGPT builds an autoregressive vector animation framework centered on a compact Lottie tokenizer encoding layered geometry, transforms, and keyframe motion, trained over LottieAnimation-660K (660K real Lottie animations + 15M static Lottie frames) by fine-tuning Qwen-VL for text- or image-conditioned generation.
- **Key Results & Positioning**: Generalizes strongly across animation styles and even surpasses prior SOTA on static SVG generation as a single-frame special case, marking a flagship CVPR 2026 native vector foundation model.

<a id="CV-119"></a>
### 25. Notational Animating: An Interactive Approach to Creating and Editing Animation Keyframes (Notational Animating)
- **Metadata**: `2026-04-13` | `CHI 2026` | [Paper](https://doi.org/10.1145/3772318.3790707) | `Forward Code->Video (2D)` · `Notational Keyframe Animation DSL` | `ID: doi:10.1145/3772318.3790707`
- **Pain Point**: Animators sketch force, pose, and motion path notations directly onto static drawings, yet freehand marks are context-dependent, ambiguous, and compositional—resisting direct keyframe translation.
- **Core Method & Insight**: Analyzing 135 real-world animator sketches, the authors formalize hand-drawn motion marks into a structured source-path-target notation compiled by generative models into formal keyframes, paired with dynamically generated parameter widgets and human-in-the-loop disambiguation.
- **Key Results & Positioning**: Preliminary evaluations with professional animators validate the usability and interactive affordances of notational keyframing in sketch-to-animation workflows.

<a id="CV-128"></a>
### 26. VAnim: Rendering-Aware Sparse State Modeling for Structure-Preserving Vector Animation (VAnim)
- **Metadata**: `2026-05-02` | `ICML 2026` | [Paper](https://arxiv.org/abs/2605.01517) | [Code/Page](https://yukinonooo.github.io/VAnimProject) | `Forward Code->Video (2D)` · `SVG / Vector Animation Code` | `ID: arxiv:2605.01517`
- **Pain Point**: Optimization-based SVG animation breaks topology while LLMs relying on rigid CSS/SMIL transforms fail to express non-rigid geometry deformation and struggle with long raw SVG sequences.
- **Core Method & Insight**: VAnim formulates open-domain text-to-SVG animation as Sparse State Updates (SSU) over a persistent SVG DOM tree—preserving static elements and compressing token length by >9.8x—paired with identify-then-plan grounding and rendering-aware GRPO using hybrid video-encoder rewards over the SVGAnim-134k dataset.
- **Key Results & Positioning**: Accepted at ICML 2026, VAnim establishes SVGAnim-134k and markedly outperforms SOTA baselines across semantic alignment, structural validity, motion quality, and identity preservation.

<a id="CV-140"></a>
### 27. LiveSVG: Zero-Shot SVG Animation via Video Generation (LiveSVG)
- **Metadata**: `2026-05-28` | `SIGGRAPH Asia 2026` | [Paper](https://arxiv.org/abs/2605.30174) | [Code/Page](https://levymsn.github.io/LiveSVG) | `Forward Code->Video (2D)` · `SVG Parametric Bezier Animation` | `ID: arxiv:2605.30174`
- **Pain Point**: In complex multi-object SVG scenes, LLM code synthesis struggles with non-rigid Bezier deformations, while SDS optimization suffers noisy gradients and category-specific skeleton priors.
- **Core Method & Insight**: LiveSVG introduces zero-shot, skeleton-free explicit reference-video fitting: a frozen I2V model generates a preview video from the SVG and prompt, then differentiable rendering fits the vector geometry via bi-level motion parameterization (per-group homographies for coarse articulation + per-path Bezier offsets for fine non-rigid motion) stabilized by ball-packing color disambiguation, alongside the ChallengeSVG benchmark.
- **Key Results & Positioning**: Significantly outperforms prior methods on both AniClipart and ChallengeSVG, establishing explicit generative-video fitting as a robust route for editable multi-object SVG animation.

<a id="CV-159"></a>
### 28. fog: Generating Expressive Motion through Layered Function Composition of Code for Heider-Simmel Animation (fog)
- **Metadata**: `2026-07-08` | `arXiv` | [Paper](https://arxiv.org/abs/2607.07952) | `Forward Code->Video (2D)` · `Layered Functional Motion Code` | `ID: arxiv:2607.07952`
- **Pain Point**: Monolithic scripts struggle to provide modular, composable control over nuanced motion manner and emotional tone in abstract Heider-Simmel geometric storytelling.
- **Core Method & Insight**: `fog` decomposes expressive motion into three composable function layers—verb functions (trajectory), adverb functions (execution manner), and emotion functions (affective quality)—coupled with an interactive canvas where creators draw markers, arrows, and paths to inject explicit spatial context.
- **Key Results & Positioning**: Technical ablations and a mixed-methods user study ($n=12$) confirm `fog` translates user-drawn spatial cues faithfully while expanding expressive motion and affective control.

<a id="CV-235"></a>
### 29. PrismaCoder: Pushing the Boundaries of Open Multimodal Code Intelligence through Decomposed Rubric Synthesis (PrismaCoder)
- **Metadata**: `2026-10-14` | `arXiv` | [Paper](https://arxiv.org/abs/2610.20538) | [Code/Page](https://qiushisun.github.io/PrismaCoder-Home/) | `Forward Code->Video (2D)` · `HTML / SVG / Python Multimodal Animation Code` | `ID: arxiv:2610.20538`
- **Pain Point**: Open multimodal visual coding lags closed models because pass/fail execution misses aesthetics, code similarity mismatches rendered output, and bespoke task verifiers fail to scale across charts, web UIs, animations, and documents.
- **Core Method & Insight**: PrismaForge synthesizes decomposed, verifiable rubrics separating programmatic correctness, structure, and rendered visual fidelity; the same rubrics filter the large-scale PrismaCoder-2M corpus and subsequently serve directly as RL reward signals to train open visual-coding models.
- **Key Results & Positioning**: Openly released PrismaCoder-9B and PrismaCoder-35B set new open-source multimodal coding SOTA and rival top proprietary systems, validating rubric-driven data curation and RL across model families.

<a id="CV-265"></a>
### 30. OmniScribble: Mixed-Initiative Authoring of Animated Sketches through Inspectable and Repairable AI Decisions (OmniScribble)
- **Metadata**: `2026-11-03` | `arXiv` | [Paper](https://arxiv.org/abs/2611.04284) | `Forward Code->Video (2D)` · `Programmatic Slides / Animation Scripts` | `ID: arxiv:2611.04284`
- **Pain Point**: End-to-end black-box AI sketch animators hide intermediate reasoning, preventing creators from inspecting, correcting, or locally overriding flawed object groupings or motion plans.
- **Core Method & Insight**: OmniScribble exposes object decomposition and motion planning as inspectable, repairable checkpoints where users accept, edit, or regenerate AI proposals while sharing the exact same intermediate representation and renderer across manual and AI-assisted edits.
- **Key Results & Positioning**: In an 8-participant within-subjects study, mixed-initiative AI assistance slashes median authoring time by 71.4% while preserving user agency and motion-intent alignment.

<a id="CV-276"></a>
### 31. TextAE: A Benchmark and Flow-Matching Baseline for Text-Controlled Layered Animation (TextAE)
- **Metadata**: `2026-11-09` | `ACM MM 2026` | [Paper](https://doi.org/10.1145/3767308.3835784) | `Forward Code->Video (2D)` · `After Effects Layered Animation` | `ID: doi:10.1145/3767308.3835784`
- **Pain Point**: Professional motion designers animate pre-existing static layers via lightweight editable transform tracks, whereas pixel generators and scratch-script models fail to integrate into layered AE workflows.
- **Core Method & Insight**: Defining text-controlled layered animation from static layers, initial transforms, and text instructions, the authors release TextAE—75,520 expert layer transform tracks (17,774 text-annotated) mined from 9,585 real After Effects projects—and propose Track-FM, a multimodal flow-matching baseline encouraging smooth, loopable transform trajectories.
- **Key Results & Positioning**: Establishes a production-grounded empirical benchmark for layered motion graphics and demonstrates Track-FM's ability to produce faithful, natively editable layer transform tracks.

<a id="CV-361"></a>
### 32. Multi-Object Vector Sketch Animation via Occlusion Resolution and Motion Planning Choreography (OmniScribble-Auto)
- **Metadata**: `2026-12-03` | `WACV 2027` | [Paper](https://arxiv.org/abs/2612.05301) | [Code/Page](https://actrinh.github.io/OmniScribble) | `Forward Code->Video (2D)` · `SVG / Vector Animation Code` | `ID: arxiv:2612.05301`
- **Pain Point**: Fully automated multi-object vector sketch animation suffers from incomplete occluded stroke geometry once objects move apart and temporal jitter across continuous vector strokes.
- **Core Method & Insight**: Complementing mixed-initiative OmniScribble, OmniScribble-Auto uses a VLM with grid-based spatial reasoning to identify objects and generate per-object motion plans, applies occlusion-aware geometry completion before motion synthesis, and optimizes diffusion-guided trajectories using hybrid Bernstein-Fourier regularization.
- **Key Results & Positioning**: Evaluated on 60 newly curated multi-object vector sketches combined with 60 existing benchmark sketches, OmniScribble-Auto outperforms prior baselines on both quantitative metrics and human preference.

<a id="CV-387"></a>
### 33. Program2Video: Visual Programs as a Unified Vocabulary for Controllable Video Generation (Program2Video)
- **Metadata**: `2026-12-08` | `arXiv` | [Paper](https://arxiv.org/abs/2612.13678) | [Code/Page](https://program2video.github.io/) | `Hybrid Code->Proxy->Video` · `Executable Visual Programs -> Video Generator` | `ID: arxiv:2612.13678`
- **Pain Point**: Text and image prompts leave multi-object trajectories, timing, and layout underconstrained, while dense point tracks or 3D proxies are hard for humans and LLM agents to write and edit predictably.
- **Core Method & Insight**: Program2Video introduces a compact visual-programming DSL unifying object identity, layout, motion, timing, z-order, and camera motion; deterministic compilation yields previewable, bidirectionally editable control videos used to LoRA-fine-tune a pretrained video diffusion transformer via augmented motion-graphics templates.
- **Key Results & Positioning**: Despite training solely on motion-graphics templates, Program2Video generalizes strongly to real-world video generation and editing, outperforming baselines on spatiotemporal precision and boosting Wan 2.2 by +12 pts on Physics-IQ Verified.

<a id="CV-574"></a>
### 34. Qwen-SVG: Unified Vision-Language-Audio Generation via Pure Code Representation (Qwen-SVG)
- **Metadata**: `2026-12-09` | `arXiv` | [Paper](https://arxiv.org/abs/2612.15631) | [Code/Page](https://github.com/QwenLM/Qwen-SVG) | `Forward Code->Video (2D)` · `Pure Code (SVG / JS CodeVideo / CodeAudio)` | `ID: arxiv:2612.15631`
- **Pain Point**: Multimodal models typically bridge text, pixels, and audio waveforms through opaque latent spaces that sacrifice explicit object semantics and parametric controllability across modalities.
- **Core Method & Insight**: Qwen-SVG unifies vision, language, and audio generation into a single executable code-generation formulation: CodeLanguage encodes typeset text or calligraphic outlines, CodeImage/CodeVideo specify SVG paths, gradients, and JavaScript motion, and CodeAudio encodes speech, SFX, and music via quantized MDCT coefficients, gains, and band energies synthesized by a JS renderer.
- **Key Results & Positioning**: Across nine multimodal generation tasks, Qwen-SVG demonstrates that pure executable code documents can act as a shared, interpretable, and parameter-controllable substrate uniting language, SVG animation, and audio.

<a id="CV-398"></a>
### 35. Waifu2D: We Animate Illustrations For You (Waifu2D)
- **Metadata**: `2026-12-12` | `arXiv` | [Paper](https://arxiv.org/abs/2612.20310) | [Code/Page](https://waifu2d.com) | `Forward Code->Video (2D)` · `Executable Interactive 2D Character Rig via Video Ref` | `ID: arxiv:2612.20310`
- **Pain Point**: VTubing and 2D game character rigging rely on manual layer separation and skeletal binding, whereas I2V models output fixed non-interactive pixel clips.
- **Core Method & Insight**: Waifu2D uses a generated video as a motion reference to convert a single 2D illustration into an executable, real-time interactive character rig: a verification-gated multi-agent harness iteratively refines layered textures, skeletal rigging, and physics parameters until validation passes, after which a runtime simulator supports both reference playback and live face-tracking control.
- **Key Results & Positioning**: Outperforms layer-decomposition baselines and unguided agents by preserving crisp linework, inpainting occluded parts cleanly, and delivering real-time interactive 2D character animation.
