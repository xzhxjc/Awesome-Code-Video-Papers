# Procedural VFX, Particle Systems, 3DGS Physics Effects & Shaders

> [<- Back to Branch Overview](./README.md) | [<- Back to Root Overview](../README_en.md) | Sibling Subfile: [Agentic NLE, Executable Timelines & Motion Code](./agentic_nle_and_timeline_editing.md)

This subfile catalogs **17** verified papers (`2019–2026`) targeting programmable visual effects (VFX), live-coded video synthesizers and shaders, real-time augmented reality (AR) perception transforms, and physics-grounded 3D/4D scene augmentation. Unlike pure pixel-diffusion VFX generators that emit flat, uneditable frames, this lineage preserves **programmability, physical fidelity, and downstream software editability**: starting from **browser-based live-coding video synthesizers, SDF raymarching shaders, and audiovisual live notations** ([Hydra](#CV-452), [marching.js Procedural Textures](#CV-454), [Shader Park](#CV-462), [TransMit](#CV-493), [Punctual 0.5](#CV-494)), advancing through **Blender physical VFX compositing** ([AutoVFX](#CV-032)) and **mesh-free real-time 3D Gaussian Splatting (3DGS) flow/physics scripts** ([PromptVFX](#CV-046), [PhysTalk](#CV-080)), expanding into **interactive LLM particle, AR shader, and pose-bound graphics authoring** ([SonoCraftAR](#CV-432), [KinemaFX](#CV-064), [AI Co-Artist](#CV-075), [ShadAR](#CV-438), [PromptPoseFX](#CV-283)), and culminating in **industrial VFX project/tree synthesis and perception-guided graphics code search** ([ParticleGen](#CV-171), [3AGameFactory-VFX](#CV-358), [VFXGen](#CV-403), [PercepTune](#CV-603)).

## Quick Index (Chronological Order, 17 Papers)

| # | Date | Short Name | Venue | Code / Medium | Core Positioning |
|---:|:---:|:---|:---:|:---|:---|
| 1 | 2019-01-16 | [Hydra](#CV-452) | ICLC 2019 | JavaScript Live-Coding Video Synthesizer DSL (WebGL / WebRTC) | Browser-based modular video synthesizer chaining color, coordinate, and WebRTC stream transforms |
| 2 | 2020-02-05 | [marching.js Procedural Textures](#CV-454) | ICLC 2020 | marching.js JavaScript SDF Raymarching / GLSL & Hydra Textures | Live-coding procedural textures on implicit SDF surfaces via presets, Hydra, or HTML5 2D Canvas |
| 3 | 2022-12-06 | [Shader Park](#CV-462) | SIGGRAPH Asia 2022 Real-Time Live! | JavaScript Procedural SDF / GLSL Shader DSL | p5.js-inspired JavaScript API compiling SDFs, CSG, PBR materials, and animations to GLSL raymarchers |
| 4 | 2024-11-04 | [AutoVFX](#CV-032) | 3DV 2025 | Blender / Python Physics VFX Code | Integrates neural 3D scene modeling, LLM Blender/Python scripting, and physics simulation on single videos |
| 5 | 2025-05-27 | [TransMit](#CV-493) | ICLC 2025 | TransMit Live Video Performance DSL | Live video performance DSL blending television-inspired syntax with dynamic 3D object manipulation |
| 6 | 2025-05-27 | [Punctual 0.5](#CV-494) | ICLC 2025 | Punctual Unified Audiovisual Live-Coding Notation (WebGL GLSL + WebAudio) | Unified audiovisual live notation with matrix semantics for combinatorial variations and WebAudio worklets |
| 7 | 2025-06-01 | [PromptVFX](#CV-046) | 3DV 2026 | LLM-Generated 4D Flow Field Functions (3DGS) | Mesh-free, browser-capable real-time 3DGS VFX driven by LLM/VLM-synthesized 4D flow fields |
| 8 | 2025-08-25 | [SonoCraftAR](#CV-432) | IEEE ISMAR-Adjunct 2025 | Procedural Audio-Reactive Vector Graphics Animation Code | Real-time frequency extraction + multi-agent LLM vector code enabling DHH users to author AR sound visuals |
| 9 | 2025-09-27 | [KinemaFX](#CV-064) | UIST 2025 | Procedural Particle VFX Parameters | Joint semantic-kinematic particle modeling powering LLM exploration and customization |
| 10 | 2025-11-27 | [AI Co-Artist](#CV-075) | EvoMUSART 2026 | GLSL Shaders / Procedural Graphics | Picbreeder-inspired interactive LLM evolution of real-time GLSL shader animations without writing code |
| 11 | 2025-12-31 | [PhysTalk](#CV-080) | arXiv | Executable Physics Proxy Code (3DGS) | Train-free coupling of 3DGS with lightweight physics proxies for collision-aware 4D multi-material VFX |
| 12 | 2026-02-19 | [ShadAR](#CV-438) | IEEE ISMAR-Adjunct 2025 | Real-Time LLM-Generated Shader Code (AR Viewport) | Compiles natural language visual-perception intents into live AR headset viewport shaders |
| 13 | 2026-08-01 | [ParticleGen](#CV-171) | arXiv | Unreal Engine 5 Niagara (Procedural VFX) | Multi-agent UE5 Niagara particle synthesis with causal visual-artifact diagnostics |
| 14 | 2026-11-16 | [PromptPoseFX](#CV-283) | arXiv | Parameterized Procedural Graphics Scripts | Binds human pose tracking to independent-layer procedural scripts with spatial/temporal/parameter controls |
| 15 | 2026-12-02 | [3AGameFactory-VFX](#CV-358) | arXiv | Closed-Vocabulary VFX Effect Trees (Unreal / Unity / Godot) | Recovers grammar-constrained effect trees compiling deterministically to UE, Unity, and Godot + VFX-Bench |
| 16 | 2026-12-14 | [VFXGen](#CV-403) | arXiv | Executable Adobe After Effects Projects / JSON | Structured JSON interface generating editable 2D/3D After Effects projects at ~90% lower token cost |
| 17 | 2026-12-24 | [PercepTune](#CV-603) | arXiv | LLM Code Search for Real-Time Graphics & Game Rendering Code | Human-in-the-loop decoupled structure-parameter code search along the latency-quality Pareto frontier |

---

## Detailed Paper Summaries

<a id="CV-452"></a>
### 1. Hydra: live coding networked visuals (Hydra)
- **Metadata**: `2019-01-16` | `ICLC 2019` | [Paper](https://doi.org/10.5281/zenodo.3946269) | [Code/Page](https://github.com/hydra-synth/hydra) | `Programmatic Video Editing & VFX` · `JavaScript Live-Coding Video Synthesizer DSL (WebGL / WebRTC)` | `ID: doi:10.5281/zenodo.3946269`
- **Pain Point**: Most computational graphics libraries focus on 2D vector/canvas primitives or 3D scene simulation rather than real-time routing, feedback, and live recombination of heterogeneous video streams across networked performers.
- **Core Method & Insight**: Inspired by 1970s modular analog video synthesizers, Hydra implements a browser-based WebGL live-coding environment where each browser window acts as a node in a distributed video synthesizer. Color, coordinate, and blending transforms are abstracted as chainable JavaScript functions that process cameras, videos, and application windows in real time while sharing peer-to-peer streams via WebRTC.
- **Key Results & Positioning**: Presented at ICLC 2019 with an active open-source ecosystem, Hydra became a cornerstone DSL for live-coded real-time video synthesis, shader feedback, and networked visual performances.

<a id="CV-454"></a>
### 2. Live Coding Procedural Textures of Implicit Surfaces (marching.js Procedural Textures)
- **Metadata**: `2020-02-05` | `ICLC 2020` | [Paper](https://doi.org/10.5281/zenodo.3939244) | [Code/Page](https://github.com/charlieroberts/marching) | `Programmatic Video Editing & VFX` · `marching.js JavaScript SDF Raymarching / GLSL & Hydra Textures` | `ID: doi:10.5281/zenodo.3939244`
- **Pain Point**: Live-coding signed distance field (SDF) raymarching scenes in the browser lacked accessible procedural texturing workflows, forcing performers either to stick with flat shading or write low-level GPU GLSL code informed by demoscene conventions.
- **Core Method & Insight**: Extending the `marching.js` live-coding environment, this work adds procedural texturing on implicit surfaces with multiple entry points: predefined texture presets, live-coded procedural textures, fragment shaders imported from external systems like Hydra, and browser 2D Canvas API textures for web-native performers. Supporting these workflows drove foundational redesigns to both the underlying raymarching engine and the end-user JavaScript API.
- **Key Results & Positioning**: Published at ICLC 2020; bridges web-native 2D canvas/video synthesizers with real-time 3D implicit-surface raymarching for accessible live visual coding.

<a id="CV-462"></a>
### 3. Shader Park: Live-Coding Interactive & Procedural Shaders with JavaScript (Shader Park)
- **Metadata**: `2022-12-06` | `SIGGRAPH Asia 2022 Real-Time Live!` | [Paper](https://doi.org/10.1145/3550453.3570120) | [Code/Page](https://github.com/shader-park/shader-park-core) | `Programmatic Video Editing & VFX` · `JavaScript Procedural SDF / GLSL Shader DSL` | `ID: doi:10.1145/3550453.3570120`
- **Pain Point**: Authoring real-time interactive 2D/3D GLSL raymarching shaders with signed distance fields, constructive solid geometry (CSG), and PBR shading typically requires writing dense, boilerplate-heavy fragment shader code.
- **Core Method & Insight**: Shader Park introduces an open-source JavaScript library and live-coding environment built around an imperative, p5.js-inspired DSL. Performers and artists compose SDFs, CSG operations, PBR materials, and time-varying animations in concise JavaScript that compiles directly into real-time GLSL raymarching shaders.
- **Key Results & Positioning**: Demonstrated at SIGGRAPH Asia 2022 Real-Time Live!, establishing a widely adopted JavaScript-to-GLSL compilation bridge for interactive procedural VFX and shader art.

<a id="CV-032"></a>
### 4. AutoVFX: Physically Realistic Video Editing from Natural Language Instructions (AutoVFX)
- **Metadata**: `2024-11-04` | `3DV 2025` | [Paper](https://arxiv.org/abs/2411.02394) | [Code/Page](https://haoyuhsu.github.io/autovfx-website/) | `Programmatic Video Editing & VFX` · `Blender / Python Physics VFX Code` | `ID: arxiv:2411.02394`
- **Pain Point**: Professional VFX software demands laborious expert scripting, whereas end-to-end neural video editors lack 3D geometric occlusion handling and physically plausible dynamics.
- **Core Method & Insight**: Given a single input video and a natural-language VFX instruction, AutoVFX integrates neural 3D scene modeling, LLM code generation, and physical simulation. It reconstructs 3D scene geometry and appearance from the source video, prompts an LLM to author executable Blender/Python VFX and physics simulation code (e.g., rigid-body impacts, fractures, fluids, or fire particles), simulates and renders the effect with consistent lighting, and composites it back into the original video.
- **Key Results & Positioning**: Accepted at 3DV 2025; quantitative and qualitative benchmarks across diverse videos show AutoVFX leads competing editors in generative quality, instruction alignment, versatility, and physical plausibility.

<a id="CV-493"></a>
### 5. TransMit, A Programming Language for Live Video Performance (TransMit)
- **Metadata**: `2025-05-27` | `ICLC 2025` | [Paper](https://doi.org/10.5281/zenodo.15527116) | [Code/Page](https://github.com/jac307/TransMit) | `Programmatic Video Editing & VFX` · `TransMit Live Video Performance DSL` | `ID: doi:10.5281/zenodo.15527116`
- **Pain Point**: Traditional video editing and live-visual tools rarely combine live-coding linguistic expressiveness with television-style broadcast metaphors and real-time 3D object manipulation inside one dedicated performance language.
- **Core Method & Insight**: Created as part of a doctoral artistic-research project, TransMit designs a dedicated lexicon, syntax, and semantics for live video performance influenced by live coding and electronic literature. Its syntax incorporates television-related terminology alongside a library for dynamic 3D object manipulation, enabling performers to improvise video transformations and spatial visuals live.
- **Key Results & Positioning**: Presented at ICLC 2025 with open-source implementation, articulating a domain-specific live-coding language design connecting broadcast semantics, dynamic 3D graphics, and feminist electronic-literature aesthetics.

<a id="CV-494"></a>
### 6. Punctual 0.5: Combinatorial Variation in a Live Notation for Unified Audiovisual Improvisations (Punctual 0.5)
- **Metadata**: `2025-05-27` | `ICLC 2025` | [Paper](https://doi.org/10.5281/zenodo.15527253) | [Code/Page](https://github.com/dktr0/Punctual) | `Programmatic Video Editing & VFX` · `Punctual Unified Audiovisual Live-Coding Notation (WebGL GLSL + WebAudio)` | `ID: doi:10.5281/zenodo.15527253`
- **Pain Point**: Most live-coding environments separate audio synthesis from visual shader programming or lack concise algebraic notation for combinatorial live variation during collaborative performances.
- **Core Method & Insight**: Punctual 0.5 provides a ground-up rewrite of the unified audiovisual live notation (originally emerged in 2018 alongside the Estuary collaborative platform), compiling unified expressions to WebGL GLSL visuals and a new Web Audio API audio-worklet engine. Version 0.5 introduces matrix semantics for combinatorial variation across multi-channel audiovisual signals and supports linked code libraries to balance pre-built complexity against live improvisation.
- **Key Results & Positioning**: Published at ICLC 2025 as the first scholarly account of Punctual, documenting its unified audiovisual semantics and browser-native live-coding architecture.

<a id="CV-046"></a>
### 7. PromptVFX: Text-Driven Fields for Open-World 3D Gaussian Animation (PromptVFX)
- **Metadata**: `2025-06-01` | `3DV 2026` | [Paper](https://arxiv.org/abs/2506.01091) | [Code/Page](https://obsphera.github.io/promptvfx/) | `Programmatic Video Editing & VFX` · `LLM-Generated 4D Flow Field Functions (3DGS)` | `ID: arxiv:2506.01091`
- **Pain Point**: Authoring 3D VFX in traditional animation suites requires rigging and specialized skills, 4D diffusion generators incur heavy inference latency, and classical physics engines often require expensive mesh extraction.
- **Core Method & Insight**: PromptVFX reformulates open-vocabulary 3D animation as a time-varying 4D flow-field prediction task: LLMs and VLMs parse arbitrary text prompts (e.g., "make the vase glow orange, then explode") into mathematical flow-field and attribute-evolution functions that directly update 3D Gaussian Splatting (3DGS) positions, colors, and opacities in real time—running even in a web browser on consumer hardware without mesh extraction or rigging.
- **Key Results & Positioning**: Accepted at 3DV 2026; demonstrates that concise natural language suffices to drive expressive, real-time 4D volumetric VFX over 3DGS scenes.

<a id="CV-432"></a>
### 8. SonoCraftAR: Towards Supporting Personalized Authoring of Sound-Reactive AR Interfaces by Deaf and Hard of Hearing Users (SonoCraftAR)
- **Metadata**: `2025-08-25` | `IEEE ISMAR-Adjunct 2025` | [Paper](https://arxiv.org/abs/2508.17597) | `Programmatic Video Editing & VFX` · `Procedural Audio-Reactive Vector Graphics Animation Code` | `ID: arxiv:2508.17597`
- **Pain Point**: Existing AR sound-visualization tools for Deaf and hard-of-hearing (DHH) users rely on rigid, developer-hardcoded visual templates that cannot be personalized to individual aesthetics or contexts.
- **Core Method & Insight**: SonoCraftAR pairs real-time audio signal processing with a multi-agent LLM synthesis pipeline so DHH users can author custom sound-reactive AR overlays via typed natural language. The backend compiles intent into procedural 2D vector-graphics animation code while the frontend extracts dominant incoming audio frequencies and maps them continuously to visual attributes such as size and color.
- **Key Results & Positioning**: Published at IEEE ISMAR-Adjunct 2025; validates open-ended programmatic audio-reactive VFX authoring for accessible, personalized AR interfaces.

<a id="CV-064"></a>
### 9. KinemaFX: A Kinematic-Driven Interactive System for Particle Effect Exploration and Customization (KinemaFX)
- **Metadata**: `2025-09-27` | `UIST 2025` | [Paper](https://doi.org/10.1145/3746059.3747734) | `Programmatic Video Editing & VFX` · `Procedural Particle VFX Parameters` | `ID: doi:10.1145/3746059.3747734`
- **Pain Point**: Non-expert users struggle to navigate high-dimensional procedural particle emitter parameters or retrieve effects matching their intended motion dynamics using text alone.
- **Core Method & Insight**: The authors formalize a conceptual model of particle effects jointly encoding semantic features and kinematic behaviors. Built on this structured representation, KinemaFX provides an LLM-powered workflow accepting combined semantic and kinematic inputs, supporting kinematic-driven search, implicit preference-guided exploration, and iterative parameter customization.
- **Key Results & Positioning**: Published at UIST 2025; usage scenarios and an ablation-based user study show KinemaFX significantly improves non-expert efficiency and satisfaction when exploring and customizing procedural particle VFX.

<a id="CV-075"></a>
### 10. AI Co-Artist: A LLM-Powered Framework for Interactive GLSL Shader Animation Evolution (AI Co-Artist)
- **Metadata**: `2025-11-27` | `EvoMUSART 2026` | [Paper](https://arxiv.org/abs/2512.08951) | `Programmatic Video Editing & VFX` · `GLSL Shaders / Procedural Graphics` | `ID: arxiv:2512.08951`
- **Pain Point**: Real-time GLSL shader programming yields striking audio- and interaction-reactive visuals, yet its steep math and syntax barrier excludes artists without graphics programming backgrounds.
- **Core Method & Insight**: Inspired by Picbreeder's user-guided evolutionary art paradigm, AI Co-Artist embeds GPT-4 inside a visual interactive interface where users select preferred live-rendered shaders and supply aesthetic direction without writing or reading GLSL. The LLM acts as creative collaborator and compiler, mutating, recombining, and refining underlying GLSL shader programs across real-time design iterations.
- **Key Results & Positioning**: Accepted at EvoMUSART 2026; structured user studies and qualitative feedback confirm that LLM-guided visual evolution lowers the shader-creation threshold while broadening creative exploration.

<a id="CV-080"></a>
### 11. PhysTalk: Language-driven Real-time Physics in 3D Gaussian Scenes (PhysTalk)
- **Metadata**: `2025-12-31` | `arXiv` | [Paper](https://arxiv.org/abs/2512.24986) | `Programmatic Video Editing & VFX` · `Executable Physics Proxy Code (3DGS)` | `ID: arxiv:2512.24986`
- **Pain Point**: Open-vocabulary 4D VFX pipelines often rely on slow offline optimization, omit collision-aware multi-material mechanics, or require time-consuming mesh extraction before connecting 3DGS scenes to physics solvers.
- **Core Method & Insight**: PhysTalk takes a 3DGS scene and natural-language prompt, prompting an LLM to synthesize executable code that drives 3DGS parameters in real time via lightweight physical proxies and particle dynamics. It is the first training-free framework to couple 3DGS directly with a physics simulator without mesh extraction, supporting collision-aware manipulation of arbitrary multi-material objects.
- **Key Results & Positioning**: Shifts language-driven 4D volumetric physics VFX from "render and wait" offline optimization to interactive, real-time dialogue.

<a id="CV-438"></a>
### 12. ShadAR: LLM-driven shader generation to transform visual perception in Augmented Reality (ShadAR)
- **Metadata**: `2026-02-19` | `IEEE ISMAR-Adjunct 2025` | [Paper](https://arxiv.org/abs/2602.17481) | `Programmatic Video Editing & VFX` · `Real-Time LLM-Generated Shader Code (AR Viewport)` | `ID: arxiv:2602.17481`
- **Pain Point**: Using AR headsets to simulate visual conditions such as colorblindness or apply custom perceptual filters traditionally requires developers to pre-author fixed shader effects for each scenario.
- **Core Method & Insight**: ShadAR presents a runtime LLM shader-synthesis pipeline for AR viewports: users describe desired perceptual or creative transformations in natural language, an LLM translates the intent into executable shader code, and the application compiles and injects the shader live into the AR headset viewport.
- **Key Results & Positioning**: Published at IEEE ISMAR-Adjunct 2025; demonstrates low-latency, open-vocabulary shader synthesis for inclusive perceptual simulation and creative AR filtering.

<a id="CV-171"></a>
### 13. ParticleGen: A Multi-Agent System for Particle Effects Generation (ParticleGen)
- **Metadata**: `2026-08-01` | `arXiv` | [Paper](https://arxiv.org/abs/2608.00629) | `Programmatic Video Editing & VFX` · `Unreal Engine 5 Niagara (Procedural VFX)` | `ID: arxiv:2608.00629`
- **Pain Point**: Production particle systems demand coordinated procedural emitter/force logic and high-dimensional continuous parameters, causing single-pass LLM generation to suffer from logic errors and visual artifacts.
- **Core Method & Insight**: ParticleGen builds a multi-agent framework for from-scratch synthesis of structured, editable Unreal Engine 5 Niagara particle systems. It first separates high-level planning from parameterization to produce an initial simulation setup, then refines outputs against rendered frames using a causal diagnostic mechanism that attributes observed visual artifacts back to specific procedural logic or parameter causes.
- **Key Results & Positioning**: Validated across elemental spells, dynamic natural phenomena, and fireworks in UE5 Niagara, achieving strong semantic fidelity, visual quality, and iterative artist editability.

<a id="CV-283"></a>
### 14. PromptPoseFX: Authoring Pose-Driven Visual Effects through Augmented Prompting and Interactive Refinement (PromptPoseFX)
- **Metadata**: `2026-11-16` | `arXiv` | [Paper](https://arxiv.org/abs/2611.20485) | `Programmatic Video Editing & VFX` · `Parameterized Procedural Graphics Scripts` | `ID: arxiv:2611.20485`
- **Pain Point**: Generative video/image models struggle to align pose-reactive effects precisely with human skeletons, frequently corrupt underlying video pixels, and offer limited fine-grained control.
- **Core Method & Insight**: PromptPoseFX uses LLMs to compile user intent into parameterized procedural graphics scripts rendered on independent layers, automatically binding human pose-tracking streams to target effect parameters so original video footage stays intact. To resolve natural-language ambiguity, the UI exposes interactive controls across spatial, temporal, and parameter domains for rapid refinement.
- **Key Results & Positioning**: In a comparative study against a text-only LLM interface plus an open-ended exploratory study, participants rated PromptPoseFX significantly higher on perceived control and spatial-temporal precision.

<a id="CV-358"></a>
### 15. 3AGameFactory-VFX: Recovering Executable Effect Trees from Text and Video (3AGameFactory-VFX)
- **Metadata**: `2026-12-02` | `arXiv` | [Paper](https://arxiv.org/abs/2612.03822) | [Code/Page](https://github.com/OpenDCAI/GameFactory-3A) | `Programmatic Video Editing & VFX` · `Closed-Vocabulary VFX Effect Trees (Unreal / Unity / Godot)` | `ID: arxiv:2612.03822`
- **Pain Point**: Pixel video models produce uneditable VFX frames, while prompting LLMs to write raw game-engine API code exposes vast interfaces prone to silent failures and scarce supervision data.
- **Core Method & Insight**: The authors formulate real-time VFX synthesis as inverse recovery of a closed-vocabulary, grammar-constrained "effect tree" from text and optional reference video frames, compiled deterministically into native Unreal Engine, Unity, or Godot effects. A render-in-the-loop data engine recombines tutorial effects into paired tree-video-description triples to fine-tune open LLMs, paired with VFX-Bench—a checklist-based benchmark evaluating only rendered videos so agents, tree models, and retrieval are compared fairly.
- **Key Results & Positioning**: Every output of the fine-tuned tree model compiles and renders in UE with multi-fold gains in held-out element recall; meanwhile, frontier coding agents writing effect trees match or beat their native-engine agents in roughly one-quarter the model time with 100% prompt delivery.

<a id="CV-403"></a>
### 16. Procedural VFX Generation with AI Agents (VFXGen)
- **Metadata**: `2026-12-14` | `arXiv` | [Paper](https://arxiv.org/abs/2612.22765) | [Code/Page](https://ykdai.github.io/projects/VFXGen) | `Programmatic Video Editing & VFX` · `Executable Adobe After Effects Projects / JSON` | `ID: arxiv:2612.22765`
- **Pain Point**: Studio VFX pipelines require layered, parameterized, timeline-editable project files rather than flattened videos, while GUI- or MCP-based automation of compositing tools incurs extreme token overhead and interaction redundancy.
- **Core Method & Insight**: VFXGen represents 2D/3D Adobe After Effects (AE) projects as compact structured JSON and splits generation into a Planner (producing a compositional plan from text + reference image) and an Executor (emitting valid AE project operations and parameters). To address scarce artist-authored AE corpora, a hybrid training pipeline learns spatiotemporal structure from Unreal Engine assets, compositing flow from tutorials, and executable parameters from AE files, evaluated on a 200-case benchmark (120 film-compositing, 80 game-style).
- **Key Results & Positioning**: On the same base model, the structured-file interface cuts token consumption by ~90% and project complexity by 70%–84% over GUI/MCP baselines; fine-tuned VFXGen earns the top video-quality score and 47.8% top-1 user preference while retaining full AE editability.

<a id="CV-603"></a>
### 17. PercepTune: Human-Perception-Guided Code Search for Graphics Programming (PercepTune)
- **Metadata**: `2026-12-24` | `arXiv` | [Paper](https://arxiv.org/abs/2612.40376) | `Programmatic Video Editing & VFX` · `LLM Code Search for Real-Time Graphics & Game Rendering Code` | `ID: arxiv:2612.40376`
- **Pain Point**: Optimizing real-time graphics and shader rendering code on resource-constrained devices requires navigating a vast joint space of algorithms, program structures, and tunable parameters to trade minimal perceptual loss for large latency gains.
- **Core Method & Insight**: PercepTune is a human-in-the-loop code search system that discovers graphics programs along the latency-quality Pareto frontier via three mechanisms: (1) decoupling LLM-driven search for novel program structures from continuous parameter search; (2) using cross-program observations to prioritize regions with maximum expected Pareto improvement under tight compute budgets; and (3) learning application-specific perceptual quality metrics from limited human feedback.
- **Key Results & Positioning**: In subjective user studies, rendering programs synthesized by PercepTune are preferred by participants at statistically significant margins over both black-box coding agents and LLM-based evolutionary search.
