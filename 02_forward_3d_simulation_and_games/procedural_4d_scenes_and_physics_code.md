# Procedural 3D/4D Dynamic Scenes & Physics Simulation Code

[<- Back to Branch Overview](./README.md) | [Global Taxonomy](../00_taxonomy_and_evolution.md) | [Root Overview](../README_en.md)

This subtopic curates **41** verified papers (2016–2026) that synthesize executable 3D/4D dynamic scenes and multiphysics simulation programs across Blender, Unreal Engine 5, PyChrono, Genesis, MuJoCo, Isaac Sim, Warp, CARLA/Scenic, WebXR, and agent-native low-poly mesh stacks. Tracing back to formal multi-character **Motion Grammars** (2016), LLM task-program synthesis in robotics (**GenSim**, **RoboGen**), and Blender scene-graph coding (**SceneCraft**, **The Scene Language**), the field exploded in 2026 into full 4D dynamic simulation. Early 2026 closed the "valid code, invalid physics" oracle gap via perceptual self-reflection, video-reward RL (**SimuScene**), differentiable physical optimization (**ESG**), and simulator-state introspection (**ChronoAgentic**, **SimWorlds**, **Code2Worlds-2**, **WorldAgent**). Subsequent waves added articulated and embodied simulation engines (**EmbodiedGen V2**, **ArtiMo**, **4DSynth**, **Awomo-SimDataEngine**, **EnvDreamer**, **Gym-Anything**, **CodeHOI**, **EmbodiedStudio**), 3D storyboard decomposition (**DyCraft**), active intervention engineering (**EnRealWorld**), agent-native low-poly asset stacks (**MeshAxiom**), unified rigged creation (**WorldSmith**), explicit logic–physics runtime compilation (**SceneFabric**), runtime-editable co-authoring (**SetPiece**), self-evolving world harnesses (**VibeArena**, **ScenePress**, **Embodied Studio**), and multiscale Real2Sim2Real Warp engines (**Litchi**, **LitchiCore**).

## Quick Comparison Table

| # | Date | Paper | Venue | Code / Engine Medium | Core Breakthrough |
|---:|:---:|:---|:---:|:---|:---|
| 1 | 2016-05-27 | [Motion Grammars](#CV-450) | Computer Graphics Forum 2016 | Two-Level Formal Motion Grammar & Rewriting Rules | Two-level formal rewriting grammar + multi-level MCMC compiling tactic drawings to 3D animations |
| 2 | 2023-10-02 | [GenSim](#CV-467) | arXiv | LLM-Generated Python Robotic Simulation Task Code | Goal-directed and exploratory LLM task-program synthesis scaling robotics simulation over 100 tasks |
| 3 | 2023-11-02 | [RoboGen](#CV-468) | ICML 2024 | LLM Generative Simulation Scenes, Tasks & Training Code | Self-guided propose–generate–learn loop synthesizing scenes, tasks, and RL/motion-planning supervision |
| 4 | 2024-03-02 | [SceneCraft](#CV-024) | ICML 2024 | Blender / Python Scene Code | Scene-graph blueprint + GPT-V visual feedback + reusable Blender script library learning |
| 5 | 2024-10-22 | [The Scene Language](#CV-477) | CVPR 2025 | Hierarchical Visual Scene Programs + Neural/Hybrid Renderers | Training-free inference of structured scene programs, words, and embeddings for 3D/4D rendering |
| 6 | 2025-08-10 | [Spatial p5](#CV-496) | SIGGRAPH 2025 | p5.js / WebXR Live-Coding JavaScript | Browser-based collaborative JavaScript live-coding toolkit for interactive 3D and WebXR animations |
| 7 | 2025-10-16 | [BesiegeField](#CV-501) | EMNLP 2026 (Oral) | Compositional Machine Programs + 3D Physics Engine Feedback | Compositional machine program synthesis evaluated in Besiege physics + RL from simulation rewards |
| 8 | 2025-12-26 | [Blender Agentic AI](#CV-504) | FusionX Global 2025 (SCITEPRESS) | Blender MCP + LLM Conversational 3D Animation Scripting | Conversational MCP layer linking LLMs and Blender to iteratively generate, inspect, and run 3D scripts |
| 9 | 2026-02-11 | [SimuScene](#CV-093) | arXiv | Python / Physics Simulation Code | 7,659-scene physics animation dataset + Code-Video-Judge multi-VLM GRPO reward framework |
| 10 | 2026-02-12 | [Code2Worlds](#CV-095) | ICML 2026 | Executable 4D World Simulation Code | Dual-stream object/environment synthesis + post-process dynamics and VLM-Motion Critic loop |
| 11 | 2026-02-12 | [Perceptual Physics Codegen](#CV-097) | arXiv | Python Physics Simulation Code | Four-agent pipeline with rendered-frame perceptual self-reflection closing the physics oracle gap |
| 12 | 2026-05-10 | [SimWorld Studio](#CV-130) | NeurIPS 2026 | Unreal Engine 5 / Python | UE5 embodied simulation factory + SimCoder self-evolving skill library and policy co-evolution |
| 13 | 2026-05-14 | [ChronoAgentic](#CV-133) | arXiv | Executable Code World Model + Video Renderer | PyChrono source retrieval + deterministic trajectory anomaly checks reaching 82.5% on PhyWorldBench |
| 14 | 2026-07-02 | [SimWorlds](#CV-158) | arXiv | Blender / Dynamic 4D Scene Simulation Code | Layered scene protocol with deterministic validators and runtime-state introspection tools |
| 15 | 2026-07-08 | [EmbodiedGen V2](#CV-525) | arXiv | Sim-Ready Articulated 3D World Engine Code | Unified sim-ready pipeline connecting cross-simulator assets, affordances, and stateful Vibe Coding |
| 16 | 2026-07-23 | [GS-Agent](#CV-165) | arXiv | Python / Physics Simulation Code | Decoupled entity management and rendering config with engine-in-the-loop multiphase 4D physics |
| 17 | 2026-08-21 | [ArtiMo](#CV-533) | arXiv | URDF Kinematic Constraint Code + VLM Keyframe Feedback | Zero-shot agentic articulated mesh animation combining URDF constraints with VLM keyframe diagnosis |
| 18 | 2026-08-27 | [4DSynth](#CV-535) | arXiv | Procedural 4D Simulator World Synthesis | Controllable procedural 4D generator from text/masks/images + tunable 4DSynth-Nav benchmark |
| 19 | 2026-09-03 | [GenRA](#CV-538) | OpenSUN3D @ ECCV 2026 | LLM-Generated Blender Python Animation Scripts for Rigged 3D Assets | Training-free Blender scripting animating rigged 3D assets via visual refinement without altering rigs |
| 20 | 2026-09-14 | [ESG](#CV-186) | arXiv | Python / Physics Simulation Code | Evolutive Scene Graph + energy-minimized layout and differentiable physics optimization to UE5 |
| 21 | 2026-09-27 | [WorldAgent](#CV-197) | arXiv | 3D Physics Simulation / World Specification | Dual construction-verification loop inspecting geometry, solver state, and multi-view renders per step |
| 22 | 2026-09-29 | [Text2Sim](#CV-205) | arXiv | Genesis / Python Physics Simulation Code | Genesis multi-agent architecture guided by Debug Cards distilled from graphics case studies |
| 23 | 2026-10-01 | [Awomo-SimDataEngine](#CV-548) | arXiv | Agentic Sim-Ready Articulated Scene & Trajectory Synthesis | Graph-native harness linking ISArt/Unravel/SimForge and PolicyForge for cross-simulator demonstrations |
| 24 | 2026-10-03 | [EnvDreamer](#CV-550) | arXiv | LLM/VLM -> Unreal Engine 5 Task Programs & Scene Graphs | Validator-passed UE5 environment generator releasing EnvDreamer-20k task programs and scene graphs |
| 25 | 2026-10-13 | [Code2Worlds-2](#CV-233) | arXiv | Physics-Engine Executable 4D World Code | SimReady compiler exporting MuJoCo MJCF + simulator-in-the-loop physics critic and refiner |
| 26 | 2026-10-29 | [DyCraft](#CV-260) | arXiv | Executable Long-Horizon 4D Scene Code | 3D key-pose storyboard decomposing long-horizon 4D animation into verifiable pairwise transitions |
| 27 | 2026-10-29 | [Gym-Anything](#CV-559) | arXiv | Agentic Physical Simulation Code & RL Environment Synthesis | Adversarial creation-audit loop generating RoboWorld's 25 GDP-grounded physical RL simulations |
| 28 | 2026-11-24 | [CodeHOI](#CV-565) | arXiv | Executable Physics Programs (Multi-Material Solver) for 4D HOI | Object, HOI, and Evaluator agents writing physics programs for multi-material hand-object interaction |
| 29 | 2026-11-24 | [EmbodiedStudio](#CV-566) | arXiv | Task-Driven Executable 3D Physics Simulation Platform | Jointly authors scene, task, robot-behavior, and stateful rubric code under closed-loop simulation |
| 30 | 2026-11-26 | [EnRealWorld](#CV-317) | arXiv | Executable 4D World Engineering | Manager/Engineer/Researcher triad with active intervention probes and cross-task knowledge transfer |
| 31 | 2026-11-26 | [MeshAxiom](#CV-319) | arXiv | Agent-Native Low-Poly 3D Assembly & Animation Code | Explicit low-poly foundation stack trained on 600k UE assets + skill-level RSI cutting token/time cost |
| 32 | 2026-11-27 | [WorldEdge](#CV-571) | arXiv | Persistent Executable 3D World Expansion Scripts | Persistent task-driven world expansion adding connected articulated rooms (0.53% collision rate) |
| 33 | 2026-11-28 | [WorldSmith](#CV-326) | arXiv | Blender (3D/4D Rigged Animation & Scenes) | Training-free unified Blender agent for source-preserving mesh edits, emission, rigging, and 4D scenes |
| 34 | 2026-12-01 | [Loop2Scenic](#CV-356) | arXiv | Scenic DSL / CARLA | Multimodal retrieval-seeded Scenic synthesis + CARLA visual trajectory loop (100% CSR, 80.2% FA) |
| 35 | 2026-12-07 | [SceneFabric](#CV-380) | AAAI 2027 | Python / Physics Simulation Code | Compiles language into Scene Evolution Programs with event-lifting/action-lowering hybrid runtime |
| 36 | 2026-12-18 | [SetPiece](#CV-580) | arXiv | Runtime-Loaded 3D Scene Layout Plans & Behavior Scripts | Desktop/VR co-authoring with editable 3D layout boxes, behavior nodes, and runtime-loaded rollback |
| 37 | 2026-12-19 | [VibeArena](#CV-583) | arXiv | Self-Evolving Executable 3D Scene & Articulation World Programs | Self-evolving world harness consolidating builds/repairs into templates, rules, and scheduling policies |
| 38 | 2026-12-20 | [ScenePress](#CV-585) | arXiv | Declarative Scene Language + PartKit Articulated Asset Programs | Lightweight-LLM harness + CPU layout compiler + PartKit producing indoor sim worlds in 7.5m / $0.16 |
| 39 | 2026-12-20 | [Embodied Studio](#CV-587) | arXiv | Agent-Authored 3D Scene, Physics & Scoring Simulation Code | Agent-authored task/physics/scoring platform building the evolving RoboCha-40 benchmark |
| 40 | 2026-12-23 | [Litchi](#CV-599) | arXiv | Warp-Based Multiscale Agentic Physics Simulator | Multiscale Pangea/Agora/Forge agentic simulator on Warp cutting new-solver need from 68% to 24% |
| 41 | 2026-12-24 | [LitchiCore](#CV-604) | arXiv | Task-Oriented Physics Engine & Coding-Agent Harness (Warp) | Task-oriented Warp physics engine and traced Real2Sim2Real harness succeeding in 99/120 hardware trials |

---

## Detailed Paper Entries (Chronological)

<a id="CV-450"></a>
### 1. Motion Grammars for Character Animation (Motion Grammars)
- **Metadata**: `2016-05-27` | `Computer Graphics Forum 2016` | [Paper](https://doi.org/10.1111/cgf.12815) | `Forward Code->Video (3D/Sim/Game)` · `Two-Level Formal Motion Grammar & Rewriting Rules` | `ID: doi:10.1111/cgf.12815`
- **Pain Point**: Multi-character human movement obeys domain rules, choreography, and tactical constraints that unconstrained keyframe or kinematic blending methods fail to enforce structurally.
- **Core Method & Insight**: This foundational work adapts formal language rewriting rules and grammar parsing into a two-level Motion Grammar for multi-character 3D animation. An upper symbolic layer encodes individual motion semantics and inter-character interactions, a lower layer supplies spatiotemporal context, and a multi-level Markov Chain Monte Carlo (MCMC) sampler resolves syntax, semantics, and physical context jointly.
- **Key Results & Positioning**: Demonstrated by automatically animating 3D full-body basketball plays directly from user-drawn tactical board diagrams, Motion Grammars marks an early milestone in formal symbolic program compilation for 3D character animation.

<a id="CV-467"></a>
### 2. GenSim: Generating Robotic Simulation Tasks via Large Language Models (GenSim)
- **Metadata**: `2023-10-02` | `arXiv` | [Paper](https://arxiv.org/abs/2310.01361) | [Code/Page](https://github.com/liruiw/GenSim) | `Forward Code->Video (3D/Sim/Game)` · `LLM-Generated Python Robotic Simulation Task Code` | `ID: arxiv:2310.01361`
- **Pain Point**: Scaling robotic simulation data historically varied scene layouts rather than task diversity, because authoring and verifying novel executable simulation tasks required heavy manual engineering.
- **Core Method & Insight**: GenSim uses LLM coding and grounding capabilities to automatically synthesize executable Python robotic simulation environments and expert demonstrations in two modes: goal-directed generation (proposing a curriculum toward a target task) and exploratory generation (bootstrapping iteratively from prior tasks). Using GPT-4, it expands an existing benchmark 10x to over 100 tasks and fine-tunes GPT and Code Llama models on simulation task code synthesis.
- **Key Results & Positioning**: Multitask policies pretrained on GPT-4-generated simulation programs exhibit substantially stronger task-level generalization and outperform baselines by 25% when transferred to unseen long-horizon real-world tasks.

<a id="CV-468"></a>
### 3. RoboGen: Towards Unleashing Infinite Data for Automated Robot Learning via Generative Simulation (RoboGen)
- **Metadata**: `2023-11-02` | `ICML 2024` | [Paper](https://arxiv.org/abs/2311.01455) | `Forward Code->Video (3D/Sim/Game)` · `LLM Generative Simulation Scenes, Tasks & Training Code` | `ID: arxiv:2311.01455`
- **Pain Point**: Directly mapping foundation models to low-level robot actions lacks physical grounding, while manual simulation authoring bottlenecks the scale and diversity of robot skill training data.
- **Core Method & Insight**: RoboGen introduces a self-guided propose–generate–learn cycle powered by foundation and generative models. The agent proposes novel tasks and skills, populates spatially configured 3D simulation scenes with appropriate objects and articulated assets, decomposes high-level tasks into sub-tasks, selects the suitable solver (reinforcement learning, motion planning, or trajectory optimization), generates training supervision, and trains policies automatically.
- **Key Results & Positioning**: By turning generative simulation into an on-demand endless stream of task environments and skill demonstrations, RoboGen established the generative-simulation paradigm for automated robot learning.

<a id="CV-024"></a>
### 4. SceneCraft: An LLM Agent for Synthesizing 3D Scene as Blender Code (SceneCraft)
- **Metadata**: `2024-03-02` | `ICML 2024` | [Paper](https://arxiv.org/abs/2403.01248) | `Forward Code->Video (3D/Sim/Game)` · `Blender / Python Scene Code` | `ID: arxiv:2403.01248`
- **Pain Point**: Converting text descriptions into complex 3D scenes containing up to a hundred assets requires intricate spatial planning and constraint satisfaction; single-shot Blender Python generation frequently produces misaligned, intersecting, or incoherent layouts.
- **Core Method & Insight**: SceneCraft combines high-level abstraction, strategic planning, and library learning in a closed-loop 3D coding agent. It first builds an explicit scene-graph blueprint encoding inter-asset spatial relations, translates those relations into numerical layout constraints for executable Blender Python scripts, uses GPT-V visual feedback to iteratively refine rendered scenes, and distills recurring utilities into a reusable script library without weight updates.
- **Key Results & Positioning**: SceneCraft substantially outperforms existing LLM agents on constraint satisfaction and human evaluation, demonstrating reconstruction of complex scenes from the film *Sintel* and intermediate 3D conditioning for video generation.

<a id="CV-477"></a>
### 5. The Scene Language: Representing Scenes with Programs, Words, and Embeddings (The Scene Language)
- **Metadata**: `2024-10-22` | `CVPR 2025` | [Paper](https://arxiv.org/abs/2410.16770) | [Code/Page](https://ai.stanford.edu/~yzzhang/projects/scene-language/) | `Forward Code->Video (3D/Sim/Game)` · `Hierarchical Visual Scene Programs + Neural/Hybrid Renderers` | `ID: arxiv:2410.16770`
- **Pain Point**: Standard scene graphs lack procedural hierarchy, parametric reuse, and fine visual identity, limiting precise structural control and editability in complex 3D and 4D scenes.
- **Core Method & Insight**: The Scene Language represents a visual scene via three coupled elements: a program specifying hierarchical and relational entity structure, natural-language words summarizing semantic classes, and embeddings capturing visual identity. Using a training-free inference technique from pretrained language models, it infers this representation from text or image inputs and renders outputs through traditional graphics, neural, or hybrid renderers.
- **Key Results & Positioning**: Compared with flat scene graphs, The Scene Language generates higher-fidelity 3D and 4D scenes while preserving explicit program structures for fine-grained control and editing.

<a id="CV-496"></a>
### 6. Spatial p5 - Live-coding for Mixed Reality with p5.js (Spatial p5)
- **Metadata**: `2025-08-10` | `SIGGRAPH 2025` | [Paper](https://doi.org/10.1145/3721244.3742451) | [Code/Page](https://github.com/TiborUdvari/spatialp5.com) | `Forward Code->Video (3D/Sim/Game)` · `p5.js / WebXR Live-Coding JavaScript` | `ID: doi:10.1145/3721244.3742451`
- **Pain Point**: Authoring interactive 3D and mixed-reality animations typically demands heavy native game-engine toolchains that break the rapid, improvisational feedback loop of creative live-coding.
- **Core Method & Insight**: Spatial p5 delivers a browser-based creative coding toolkit combining p5.js, p5.xr, and P5LIVE for collaborative live-coding of interactive 3D and WebXR scenes. Creators edit JavaScript animation sketches in real time and observe immediate spatial updates across desktop emulators and standalone mixed-reality headsets.
- **Key Results & Positioning**: Presented at SIGGRAPH 2025, Spatial p5 bridges accessible 2D creative coding idioms with live WebXR 3D/4D spatial programming.

<a id="CV-501"></a>
### 7. Compositional Machine Design as Program Synthesis with LLMs (BesiegeField)
- **Metadata**: `2025-10-16` | `EMNLP 2026 (Oral)` | [Paper](https://arxiv.org/abs/2510.14980) | [Code/Page](https://besiegefield.github.io) | `Forward Code->Video (3D/Sim/Game)` · `Compositional Machine Programs + 3D Physics Engine Feedback` | `ID: arxiv:2510.14980`
- **Pain Point**: Most program-synthesis benchmarks test code inside symbolic or digital sandboxes, overlooking physically grounded synthesis where structural validity and success are dictated by 3D rigid/joint dynamics.
- **Core Method & Insight**: The authors formalize compositional machine design as physically grounded program synthesis in BesiegeField, a testbed built atop the physics machine-building game Besiege. LLM agents write machine programs composing standardized mechanical parts from functional text specs, simulate them to observe physical rewards and state feedback, and revise designs across single-agent, iterative, and hierarchical workflows; Qwen2.5-14B is further post-trained with RL using simulation rewards.
- **Key Results & Positioning**: Benchmarking reveals that strong LLMs capture task-relevant structures yet struggle with precise 3D spatial assembly and structural edits, while simulation-reward RL markedly improves the best discovered machines under fixed budgets.

<a id="CV-504"></a>
### 8. 3D Animation Generation Using Blender and Agentic AI (Blender Agentic AI)
- **Metadata**: `2025-12-26` | `FusionX Global 2025 (SCITEPRESS)` | [Paper](https://doi.org/10.5220/0014628000004852) | `Forward Code->Video (3D/Sim/Game)` · `Blender MCP + LLM Conversational 3D Animation Scripting` | `ID: doi:10.5220/0014628000004852`
- **Pain Point**: Non-expert animators face steep scripting barriers when writing and debugging Blender Python animation code interactively.
- **Core Method & Insight**: This paper proposes a conversational agentic pipeline integrating a Model Context Protocol (MCP) layer between LLMs and Blender. Through standardized tool calls, the agent iteratively generates, inspects, and executes 3D animation scripts in response to user dialogue.
- **Key Results & Positioning**: Demonstrates an early MCP-mediated conversational workflow connecting LLMs directly to Blender's live scene and animation execution context.

<a id="CV-093"></a>
### 9. Training and Benchmarking Code Generation for Physics-Inspired Animations (SimuScene)
- **Metadata**: `2026-02-11` | `arXiv` | [Paper](https://arxiv.org/abs/2602.10840) | `Forward Code->Video (3D/Sim/Game)` · `Python / Physics Simulation Code` | `ID: arxiv:2602.10840`
- **Pain Point**: Although LLMs excel at static code and math reasoning, generating executable simulation code that faithfully visualizes physical phenomena and qualitative dynamics lacked both systematic benchmarks and video-grounded RL loops.
- **Core Method & Insight**: SimuScene builds an automated pipeline across 52 concepts in mechanics, electromagnetism, optics, fluids, and thermodynamics, generating and double-verifying visual QA checks to produce 7,659 training scenes and a 334-item human-verified test set. It further introduces Code-Video-Judge, a video-reward RL framework for text-only LLMs that renders MP4 videos, queries a multi-VLM jury for binary verification rewards, and applies GRPO with train/test VLM separation to prevent reward hacking.
- **Key Results & Positioning**: Among 10 evaluated LLMs, the strongest baseline (DeepSeek-R1-0528) reaches only 21.5% Avg@8; after SFT+GRPO, a 7B model jumps from 0% to 11.1% Avg@8 (34.4% Pass@8) and a 32B model reaches 36.9% Avg@8 (72.2% Pass@8).

<a id="CV-095"></a>
### 10. Code2Worlds: Empowering Coding LLMs for 4D World Generation (Code2Worlds)
- **Metadata**: `2026-02-12` | `ICML 2026` | [Paper](https://arxiv.org/abs/2602.11757) | [Code/Page](https://github.com/AIGeeksGroup/Code2Worlds) | `Forward Code->Video (3D/Sim/Game)` · `Executable 4D World Simulation Code` | `ID: arxiv:2602.11757`
- **Pain Point**: Extending coding LLMs to 4D dynamic worlds faces multiscale context entanglement (coupling local object geometry with global layout) and physical hallucinations under open-loop generation.
- **Core Method & Insight**: Code2Worlds recasts 4D generation as language-to-simulation-code synthesis using a dual-stream architecture that decouples retrieval-augmented object generation from hierarchical environment orchestration. For dynamics, a PostProcess Agent authors object and environment motion scripts while a VLM-Motion Critic inspects rendered sequences and triggers self-reflection repairs to close the semantic-to-physics execution gap.
- **Key Results & Positioning**: On the proposed Code4D benchmark, Code2Worlds achieves a 41% SGS improvement and 49% higher scene richness over prior baselines, synthesizing physically grounded dynamics unattainable by static 3D codegen.

<a id="CV-097"></a>
### 11. Perceptual Self-Reflection in Agentic Physics Simulation Code Generation (Perceptual Physics Codegen)
- **Metadata**: `2026-02-12` | `arXiv` | [Paper](https://arxiv.org/abs/2602.12311) | `Forward Code->Video (3D/Sim/Game)` · `Python Physics Simulation Code` | `ID: arxiv:2602.12311`
- **Pain Point**: Physics simulation codegen suffers from an "oracle gap": programs pass syntax and runtime execution cleanly while producing physically impossible animations invisible to unit tests and static code inspection.
- **Core Method & Insight**: This work introduces a four-agent collaboration pipeline—Natural Language Interpreter, Technical Specification Generator, Physics Code Generator (handling runtime debugging), and Physics Verifier. Crucially, the verifier performs perceptual self-reflection by inspecting rendered animation frames with a VLM rather than source code alone, feeding physical error diagnoses back to the coder for iterative repair.
- **Key Results & Positioning**: Evaluated across classical mechanics, fluids, thermodynamics, electromagnetism, waves, reaction–diffusion, and non-physical data visualizations, perceptual self-reflection substantially outperforms single-pass generation at roughly $0.20 per animation.

<a id="CV-130"></a>
### 12. SimWorld Studio: Automatic Environment Generation with Evolving Coding Agent for Embodied Agent Learning (SimWorld Studio)
- **Metadata**: `2026-05-10` | `NeurIPS 2026` | [Paper](https://arxiv.org/abs/2605.09423) | `Forward Code->Video (3D/Sim/Game)` · `Unreal Engine 5 / Python` | `ID: arxiv:2605.09423`
- **Pain Point**: Embodied simulators rely heavily on hand-crafted assets and fixed templates, while LLM 3D generators mostly yield static visuals lacking verifiable tasks, physics grounding, and standard RL interfaces.
- **Core Method & Insight**: Built on Unreal Engine 5, SimWorld Studio centers on SimCoder, a coding agent with a self-evolving tool and skill library. SimCoder compiles text or image specs into physically grounded UE5 environments, refines code via compiler errors, physical checks, and VLM critiques while consolidating new tools into its skill library, exports standard Gym interfaces, and co-evolves adaptive curricula matched to the embodied learner's frontier.
- **Key Results & Positioning**: Across three embodied navigation case studies, self-evolution improves build reliability, generated scenes generalize to unseen benchmarks, and environment–policy co-evolution boosts success rates by 18 percentage points over fixed-environment training (+40 points over untrained agents).

<a id="CV-133"></a>
### 13. ChronoAgentic: A Code-based Multi-Agent World Simulator for Physically Grounded Simulation Construction (ChronoAgentic)
- **Metadata**: `2026-05-14` | `arXiv` | [Paper](https://arxiv.org/abs/2605.14398) | [Code/Page](https://uwsbel.github.io/chrono-agentic-website/) | `Forward Code->Video (3D/Sim/Game)` · `Executable Code World Model + Video Renderer` | `ID: arxiv:2605.14398`
- **Pain Point**: Pure video world models roll out dynamics in latent space without enforcing explicit physical laws, causing contact drift, shape distortion, and implausible motion unsuitable for engineering simulation.
- **Core Method & Insight**: ChronoAgentic represents worlds as executable PyChrono simulation programs. A planner produces a structured, human-reviewable scene plan; a coder writes executable scripts backed by curated skills, generative 3D assets, and PyChrono source retrieval; and after execution, a vision analyst describes rendered video while deterministic physics checkers scan trajectories for anomalies, driving iterative fixes until both semantic and physical constraints hold.
- **Key Results & Positioning**: Across 80 PhyWorldBench demonstrations, ChronoAgentic reaches 82.5% joint semantic–physical correctness—surpassing the best of ten official text-to-video models (52.5%)—and scales directly to real-time ROS autonomous driving environments.

<a id="CV-158"></a>
### 14. SimWorlds: A Multi-Agent System for Dynamic 3D Scene Creation (SimWorlds)
- **Metadata**: `2026-07-02` | `arXiv` | [Paper](https://arxiv.org/abs/2607.01766) | [Code/Page](https://dynsimworlds.github.io) | `Forward Code->Video (3D/Sim/Game)` · `Blender / Dynamic 4D Scene Simulation Code` | `ID: arxiv:2607.01766`
- **Pain Point**: Generating dynamic 4D Blender scenes with fluids, particle emitters, rigid-body cascades, and articulated mechanisms requires coordinating layout, solvers, timing, cameras, and lighting, while internal mechanical failures remain hidden in static frames.
- **Core Method & Insight**: SimWorlds embeds procedural Blender expertise into a multi-agent plan–code–review pipeline executing in strict sequential stages. Its engineering backbone combines a layered scene protocol enforced by deterministic validators with a runtime-state inspection tool suite that probes broken constraints, solver configs, and mechanism faults invisible to rendered pixels alone.
- **Key Results & Positioning**: Paired with the newly introduced 4DBuildBench benchmark for visual fidelity and physical consistency, SimWorlds consistently outperforms prior dynamic Blender generation baselines.

<a id="CV-525"></a>
### 15. EmbodiedGen V2: An Agentic, Simulation-Ready 3D World Engine for Embodied AI (EmbodiedGen V2)
- **Metadata**: `2026-07-08` | `arXiv` | [Paper](https://arxiv.org/abs/2607.07459) | `Forward Code->Video (3D/Sim/Game)` · `Sim-Ready Articulated 3D World Engine Code` | `ID: arxiv:2607.07459`
- **Pain Point**: Even with improved sim-ready 3D asset generators, assembling individual assets into policy-ready interactive task environments remains largely manual, bottlenecking scalable closed-loop embodied learning.
- **Core Method & Insight**: EmbodiedGen V2 introduces a unified sim-ready world engine linking cross-simulator assets, interaction affordances, task-driven worlds, large multi-room layouts, and stateful Vibe Coding into an editable, reusable simulation pipeline supporting manipulation, navigation, mobile manipulation, and cross-simulator deployment.
- **Key Results & Positioning**: The asset pipeline achieves 96.5% human acceptance and 98.6% collision success, 83.3% of task-driven worlds run directly in downstream simulation without manual edits, and online RL in generated environments boosts simulation success from 9.7% to 79.8% (transferring to real robots from 21.7% to 75.0%).

<a id="CV-165"></a>
### 16. GS-Agent: Creating 4D Physical Worlds With Generative Simulation (GS-Agent)
- **Metadata**: `2026-07-23` | `arXiv` | [Paper](https://arxiv.org/abs/2607.21522) | [Code/Page](https://umass-embodied-agi.github.io/gs-agent/) | `Forward Code->Video (3D/Sim/Game)` · `Python / Physics Simulation Code` | `ID: arxiv:2607.21522`
- **Pain Point**: Traditional 4D production demands manual tuning of materials, dynamics, and lighting, whereas end-to-end generative models sacrifice physical plausibility and fine-grained controllability.
- **Core Method & Insight**: GS-Agent mirrors human 4D production by placing a physics engine inside a multi-agent loop for generative simulation. It decouples entity management (3D asset selection, material tuning, spatial layout, motion control) from rendering configuration (cinematic cameras and lighting), enabling specialized agents to manipulate the physics engine via code and iterate from multimodal rendering feedback until dynamics align with user intent.
- **Key Results & Positioning**: Experiments demonstrate end-to-end text-to-4D generation of physically plausible liquid, deformable, and rigid-body interactions paired with cinematic camera and lighting control.

<a id="CV-533"></a>
### 17. ArtiMo: Agent-Driven Articulated Mesh Animation (ArtiMo)
- **Metadata**: `2026-08-21` | `arXiv` | [Paper](https://arxiv.org/abs/2608.20699) | [Code/Page](https://zou-2004.github.io/ArtiMo/) | `Forward Code->Video (3D/Sim/Game)` · `URDF Kinematic Constraint Code + VLM Keyframe Feedback` | `ID: arxiv:2608.20699`
- **Pain Point**: Text-guided animation of articulated 3D meshes must obey strict kinematic constraints and causal part interactions, yet lacks large-scale supervised articulation-motion datasets for data-driven training.
- **Core Method & Insight**: ArtiMo operates zero-shot via an LLM/VLM agentic pipeline that combines explicit URDF kinematic constraints with agent planning to synthesize causally coherent part motions and interactions without fine-tuning. Generated animations are rendered into compact keyframes and motion cues, allowing a VLM critic to diagnose and iteratively repair kinematic or causal errors.
- **Key Results & Positioning**: Alongside a new benchmark spanning 21 articulated object categories with causal motion annotations, ArtiMo markedly outperforms baselines, especially on complex causally coupled part motions.

<a id="CV-535"></a>
### 18. 4DSynth: Controllable Procedural World Synthesis for Dynamic Embodied Simulation (4DSynth)
- **Metadata**: `2026-08-27` | `arXiv` | [Paper](https://arxiv.org/abs/2608.26947) | `Forward Code->Video (3D/Sim/Game)` · `Procedural 4D Simulator World Synthesis` | `ID: arxiv:2608.26947`
- **Pain Point**: Existing 4D generators lack editability and physical interactivity, while procedural simulators require heavy manual setup to unite diverse visual inputs with dynamic physics-ready state.
- **Core Method & Insight**: 4DSynth converts a natural-language description, blueprint mask, or single photograph into an editable 4D environment featuring explicit geometry, animated actors, collision-free trajectories, and physics-ready simulation state. Multiple scene routes share a single geometry-grounded representation covering animation, camera planning, rendering, and task generation, validated through the procedural 4DSynth-Nav interactive navigation benchmark.
- **Key Results & Positioning**: Evaluating two VLMs across three difficulty tiers on 4DSynth-Nav reveals failures on most tasks after early subtasks, while procedural controllability makes every failure reproducible and each difficulty axis independently tunable.

<a id="CV-538"></a>
### 19. GenRA: End-to-end Framework for LLM-Driven Animation of Rigged 3D Models (GenRA)
- **Metadata**: `2026-09-03` | `OpenSUN3D @ ECCV 2026` | [Paper](https://research.macpaw.com/publications/genra) | [Code/Page](https://research.macpaw.com/publications/genra) | `Forward Code->Video (3D/Sim/Game)` · `LLM-Generated Blender Python Animation Scripts for Rigged 3D Assets` | `ID: slug:genra-macpaw-2026`
- **Pain Point**: Animating pre-rigged 3D production assets from natural language without corrupting existing mesh geometry, skinning weights, or skeletal rigs requires specialized training-free Blender scripting.
- **Core Method & Insight**: GenRA presents a training-free end-to-end framework that generates Blender Python animation scripts directly from text prompts for rigged 3D models, using iterative visual refinement to improve motion fidelity while strictly preserving original geometry, skinning, and rig hierarchies.
- **Key Results & Positioning**: Demonstrated at OpenSUN3D @ ECCV 2026, GenRA enables non-destructive, language-driven animation of rigged 3D assets.

<a id="CV-186"></a>
### 20. ESG: Generating Physically Consistent Dynamic 3D Scenes from Text Descriptions (ESG)
- **Metadata**: `2026-09-14` | `arXiv` | [Paper](https://arxiv.org/abs/2609.15392) | `Forward Code->Video (3D/Sim/Game)` · `Python / Physics Simulation Code` | `ID: arxiv:2609.15392`
- **Pain Point**: Existing text-to-3D pipelines either stop at static scenes or omit joint optimization over physical parameters, event timelines, and differentiable physical feasibility needed to trigger desired events reliably in modern engines.
- **Core Method & Insight**: ESG compiles text into executable Unreal Engine dynamic scenes via an Evolutive Scene Graph (ESG) explicitly encoding physical properties, spatial relations, and event-driven timelines. An LLM generates and validates the ESG, energy-minimization gradient optimization grounds spatial layouts, differentiable physics simulation backpropagates through timeline-constrained physical parameters to satisfy target events, and the validated graph compiles directly to UE executable classes.
- **Key Results & Positioning**: Across 10 dynamic scenes spanning three complexity tiers, ESG achieves 16.4/18 average event completion, clearly outperforming Scene Language, SimWorld, and non-optimized ablations.

<a id="CV-197"></a>
### 21. WorldAgent: Verification-Guided Agentic Physical World Construction (WorldAgent)
- **Metadata**: `2026-09-27` | `arXiv` | [Paper](https://arxiv.org/abs/2609.33208) | `Forward Code->Video (3D/Sim/Game)` · `3D Physics Simulation / World Specification` | `ID: arxiv:2609.33208`
- **Pain Point**: Automatically constructing complex physical worlds with multiscale geometry and coupled numerical dynamics from a single prompt often collapses under implicit physics violations, historically demanding manual human debugging.
- **Core Method & Insight**: WorldAgent introduces a verification-guided Construction + Verification architecture requiring no manual debugging. The Construction Layer expands prompts into structured world specs, assembles 3D scenes with physical priors, and executes numerical simulations; after every step, the Verification Layer jointly inspects geometry, solver numerical state, and multi-view renders, rolling back and selectively re-running only affected steps upon failure.
- **Key Results & Positioning**: On the accompanying AgenticSimBench suite, WorldAgent ranks first among agentic methods on 5 of 7 metrics and wins highest mean ratings across all 4 dimensions in a 26-participant user study.

<a id="CV-205"></a>
### 22. Text2Sim: Agentic Physics-Based Simulation Generation with Distilled Expertise (Text2Sim)
- **Metadata**: `2026-09-29` | `arXiv` | [Paper](https://arxiv.org/abs/2609.36593) | `Forward Code->Video (3D/Sim/Game)` · `Genesis / Python Physics Simulation Code` | `ID: arxiv:2609.36593`
- **Pain Point**: Physics simulation demands coordinated tuning of assets, layout, physical constants, controllers, and rendering, yet general LLMs lack domain troubleshooting heuristics for specific physics solvers.
- **Core Method & Insight**: Built on the Genesis physics engine, Text2Sim orchestrates a Planner, specialized Writers, asset generators, and an independent Critic. Its core mechanism distills graphics exemplar cases into compact domain Debug Cards that equip each role with targeted diagnostic and execution-based repair guidance, outputting runnable programs, parameters, control scripts, and state logs.
- **Key Results & Positioning**: Evaluated on 42 held-out prompts (paper-level split) spanning rigid, articulated, soft-body, and cloth physics, Text2Sim outperforms all four frontier baselines on automated physics/visual scores and blind human preference, while scaling to dataset generation and multimodal inputs.

<a id="CV-548"></a>
### 23. Awomo-SimDataEngine: Agentic Simulation-ReadyWorld Generation (Awomo-SimDataEngine)
- **Metadata**: `2026-10-01` | `arXiv` | [Paper](https://arxiv.org/abs/2610.02274) | `Forward Code->Video (3D/Sim/Game)` · `Agentic Sim-Ready Articulated Scene & Trajectory Synthesis` | `ID: arxiv:2610.02274`
- **Pain Point**: Useful robot training data demands interactive articulated objects, physically valid placements, and repeatable task execution rather than merely visually plausible static meshes.
- **Core Method & Insight**: Awomo-SimDataEngine links shared rigid/articulated asset services (including ISArt part/joint generation) with dual scene routes—Unravel (image-to-editable scene) and SimForge (text-to-single/multi-room layouts)—governed by a graph-native harness for construction, validation, and targeted repair that preserves unaffected state, while PolicyForge binds validated worlds to robot embodiments for replayable demonstrations.
- **Key Results & Positioning**: On MuJoCo-based LIBERO-Plus, co-training a World-Action Model (WAM) with generated Isaac Sim demonstrations raises overall success from 77.17% to 89.43%, boosting goal and spatial success by +31.66 and +6.25 percentage points.

<a id="CV-550"></a>
### 24. EnvDreamer: Large-Scale Multimodal-to-Environment Generation for Embodied AI (EnvDreamer)
- **Metadata**: `2026-10-03` | `arXiv` | [Paper](https://arxiv.org/abs/2610.04301) | `Forward Code->Video (3D/Sim/Game)` · `LLM/VLM -> Unreal Engine 5 Task Programs & Scene Graphs` | `ID: arxiv:2610.04301`
- **Pain Point**: Embodied AI and world-model training lacked large-scale, validator-verified, customizable 3D interactive environment datasets comparable to vision and language corpora.
- **Core Method & Insight**: EnvDreamer leverages LLMs and VLMs to synthesize diverse, interactive, validator-passed Unreal Engine 5 environments from multimodal prompts (including image-conditioned Real2Sim reconstruction) across navigation, interaction, and manipulation, releasing EnvDreamer-20k with 20,000 verified environments, task programs, scene graphs, trajectories, and metadata.
- **Key Results & Positioning**: Policies trained purely on EnvDreamer-generated worlds without explicit mapping or human task supervision achieve competitive performance across navigation, rearrangement, and manipulation benchmarks.

<a id="CV-233"></a>
### 25. Code2Worlds-2: Physically Plausible Agent Harness for Embodied World Simulation (Code2Worlds-2)
- **Metadata**: `2026-10-13` | `arXiv` | [Paper](https://arxiv.org/abs/2610.17651) | [Code/Page](https://github.com/AIGeeksGroup/Code2Worlds-2) | `Forward Code->Video (3D/Sim/Game)` · `Physics-Engine Executable 4D World Code` | `ID: arxiv:2610.17651`
- **Pain Point**: First-generation 4D code frameworks such as Code2Worlds generated visual scripts lacking collision geometry, mass, friction, inertia, and joints, driving motion via hardcoded paths rather than contact-resolved physics suitable for robot interaction.
- **Core Method & Insight**: Code2Worlds-2 extends the dual-stream architecture with two major modules: a SimReady Scene Compiler performing convex decomposition, VLM-based physical property estimation, support-graph inference, contact/friction enforcement, gravity settling, and MuJoCo MJCF export; and a simulator-in-the-loop 4D refiner replacing visual-only critics with a physics critic checking penetration depth, collision pairs, stability, contact forces, joint limits, and robot reachability.
- **Key Results & Positioning**: Evaluated on the newly introduced state-level SimCode4D benchmark (five task templates), Code2Worlds-2 synthesizes physically plausible, robot-interactable 4D worlds across natural, indoor, industrial, urban, and service domains.

<a id="CV-260"></a>
### 26. DyCraft: An Agentic System for Long-Horizon 4D Scene Generation (DyCraft)
- **Metadata**: `2026-10-29` | `arXiv` | [Paper](https://arxiv.org/abs/2610.40754) | [Code/Page](https://dy-craft.github.io/) | `Forward Code->Video (3D/Sim/Game)` · `Executable Long-Horizon 4D Scene Code` | `ID: arxiv:2610.40754`
- **Pain Point**: Under general coding harnesses, frontier agents attempt to author long-horizon 4D animations in a single monolithic script, entangling spatiotemporal constraints and causing interpenetration, floating gravity violations, and unfixable motion errors.
- **Core Method & Insight**: Inspired by human animation workflows, DyCraft decomposes long-horizon 4D animation into verifiable segments. After expanding the prompt into a detailed plan and static base scene, it constructs a "3D storyboard" of key poses where each keyframe is an independently constructed and debugged static 3D scene, converting the global animation into verified start–end state pairs interpolated by dedicated motion tools.
- **Key Results & Positioning**: Across 24 long-horizon multi-shot tasks involving humanoids, people, animals, and mechanisms, DyCraft sharply reduces physical violations and wins strong human preference over GPT-6 inside native Codex and prior agent baselines.

<a id="CV-559"></a>
### 27. Gym-Anything for Robotics: Scaling physical simulations with digital agents (Gym-Anything)
- **Metadata**: `2026-10-29` | `arXiv` | [Paper](https://arxiv.org/abs/2610.40565) | [Code/Page](https://gym-anything.github.io/robotics) | `Forward Code->Video (3D/Sim/Game)` · `Agentic Physical Simulation Code & RL Environment Synthesis` | `ID: arxiv:2610.40565`
- **Pain Point**: Existing robotics simulators cover a narrow slice of real-world physical phenomena because building faithful simulation environments and reward/task logic requires intense manual engineering.
- **Core Method & Insight**: Gym-Anything treats simulation authoring as a coding-agent problem, selecting economically grounded physical tasks from U.S. GDP data and running an adversarial creation–audit loop to produce RoboWorld (25 simulations, 25 test and 175 training RL environments). To overcome near-zero initial agent scores, it introduces repeated-attempt in-context learning, privileged state-reading teachers, self-assisted learning, and code policies generating demonstrations for VLAs such as `pi_0.5`.
- **Key Results & Positioning**: Even top frontier models initially average only 0.06 reward across RoboWorld test tasks, while the proposed privileged-experience and code-policy learning strategies yield substantial gains.

<a id="CV-565"></a>
### 28. CodeHOI: Code with Agents for Physically Plausible 4D Hand-Object Interaction (CodeHOI)
- **Metadata**: `2026-11-24` | `arXiv` | [Paper](https://arxiv.org/abs/2611.31976) | [Code/Page](https://shpark97.github.io/CodeHOI/) | `Forward Code->Video (3D/Sim/Game)` · `Executable Physics Programs (Multi-Material Solver) for 4D HOI` | `ID: arxiv:2611.31976`
- **Pain Point**: Modeling 4D hand–object interaction (HOI) requires contact-driven physics across diverse materials (rigid, articulated, deformable, fluids), whereas prior HOI methods omit solver physics and coding agents omit the actuating hands.
- **Core Method & Insight**: CodeHOI introduces an agentic framework that writes physically plausible 4D HOI as executable programs: an Object Agent constructs each object with material-specific physics, an HOI Agent specifies contact-driven hand actuation and invokes established physics solvers per material class, and an Evaluator Agent checks outputs against physical laws.
- **Key Results & Positioning**: Evaluated on the new 100-task CodeHOI-Bench (reconstruction and generation across four matter types), off-the-shelf frontier models produce plausible multi-material interactions that remain valid when transferred to an independent physics engine.

<a id="CV-566"></a>
### 29. EmbodiedStudio: A Task-Driven Simulation Generation Platform for Embodied Learning and Evaluation (EmbodiedStudio)
- **Metadata**: `2026-11-24` | `arXiv` | [Paper](https://arxiv.org/abs/2611.32534) | `Forward Code->Video (3D/Sim/Game)` · `Task-Driven Executable 3D Physics Simulation Platform` | `ID: arxiv:2611.32534`
- **Pain Point**: Automated scene generators often produce visually plausible environments that break under intended task interactions or physical dynamics, while generated scoring scripts fail to implement task rubrics faithfully.
- **Core Method & Insight**: EmbodiedStudio jointly authors scene, task, robot-behavior, and stateful rubric programs under closed-loop simulation feedback and independent review. By iteratively debugging code against live simulator execution and binding outputs to frozen environment revisions, the loop simultaneously harvests forward construction experience (for layout authoring) and physical execution experience (for policy adaptation).
- **Key Results & Positioning**: Across scene generation, rubric fidelity, ablations, and robot learning experiments, EmbodiedStudio substantially raises task readiness, rubric faithfulness, and physical stability.

<a id="CV-317"></a>
### 30. EnRealWorld: 4D World Creation as Agentic Engineering (EnRealWorld)
- **Metadata**: `2026-11-26` | `arXiv` | [Paper](https://arxiv.org/abs/2611.36327) | [Code/Page](https://zihanguo1024.github.io/EnRealWorld/) | `Forward Code->Video (3D/Sim/Game)` · `Executable 4D World Engineering` | `ID: arxiv:2611.36327`
- **Pain Point**: Visually convincing 4D generations that merely replay nominal demonstrations frequently collapse under continuous interaction or external interventions, exposing the gap between visual replay and engineering-grade executable worlds.
- **Core Method & Insight**: EnRealWorld formalizes 4D world creation as a sequential "agentic engineering" process combining specification refinement, construction, active probing, and experience consolidation. Three roles collaborate: a Manager maintains implementation-agnostic testable specs, an Engineer builds and revises worlds, and a Researcher designs observation and active-intervention probes to expose hidden failures, reusing tools, probes, and decision rules across tasks.
- **Key Results & Positioning**: Across benchmark and open-ended tasks with multiple backbone models, EnRealWorld boosts task completion, input fidelity, and physical response under external perturbations, transferring learned experience across tasks and agents.

<a id="CV-319"></a>
### 31. MeshAxiom: An Agent-Native 3D Foundation Stack for Programmable Worlds (MeshAxiom)
- **Metadata**: `2026-11-26` | `arXiv` | [Paper](https://arxiv.org/abs/2611.36484) | [Code/Page](https://github.com/AlayaLab/MeshAxiom) | `Forward Code->Video (3D/Sim/Game)` · `Agent-Native Low-Poly 3D Assembly & Animation Code` | `ID: arxiv:2611.36484`
- **Pain Point**: Dense 3D generators such as TRELLIS.2 and Pixal3D emit hundreds of thousands to millions of triangles per object, making code inspection, rigging, assembly, and reuse intractable for coding agents building programmable 3D/4D worlds.
- **Core Method & Insight**: MeshAxiom introduces an agent-native explicit low-polygon 3D foundation stack. Trained on 600k real Unreal Engine assets under 20k faces, MeshAxiom-Base directly predicts vertices and triangles from single images at target budgets (2K/4K/8K), while its companion agent performs geometric checks, bounded mesh repairs, material refinement, library reuse into assemblies and animated scenes, and skill-level RSI over interaction traces with frozen weights.
- **Key Results & Positioning**: On 500 evaluation objects at 2K/4K/8K budgets, MeshAxiom outperforms decimated TRELLIS/TRELLIS.2/Pixal3D at 6.7s median 4K generation on one H200, cutting downstream export/rigging/assembly tokens by 2–32% and runtime by 7–76% across 123 assets, 19 assemblies, and 12 animated scenes.

<a id="CV-571"></a>
### 32. WorldEdge: Persistent Task-Driven World Expansion (WorldEdge)
- **Metadata**: `2026-11-27` | `arXiv` | [Paper](https://arxiv.org/abs/2611.38361) | `Forward Code->Video (3D/Sim/Game)` · `Persistent Executable 3D World Expansion Scripts` | `ID: arxiv:2611.38361`
- **Pain Point**: Most 3D generators build isolated single-shot scenes rather than persistent, continuously expandable worlds that respect prior geometry, object identities, and interaction consequences.
- **Core Method & Insight**: WorldEdge couples task generation, world construction, and optional execution feedback for persistent task-driven expansion. Conditioned on the current world and interaction history, it proposes feasible tasks and appends connected rooms containing task-relevant objects, validated layouts, and articulated structures while strictly preserving existing geometry and state, paired with a dataset of 480 scenes and 3,581 tasks.
- **Key Results & Positioning**: WorldEdge achieves a 98.9% yield in symbolic next-task generation with just 0.53% object collisions in generated layouts, supporting persistent evaluation of robot policies and video world models.

<a id="CV-326"></a>
### 33. WorldSmith: Unified Agentic 3D and 4D Content Creation (WorldSmith)
- **Metadata**: `2026-11-28` | `arXiv` | [Paper](https://arxiv.org/abs/2611.38609) | [Code/Page](https://gkgo14.github.io/worldsmith/) | `Forward Code->Video (3D/Sim/Game)` · `Blender (3D/4D Rigged Animation & Scenes)` | `ID: arxiv:2611.38609`
- **Pain Point**: Local 3D asset editing, surface emission authoring, native rigged animation, and 3D/4D scene construction have long been fragmented across incompatible specialized pipelines that struggle to preserve existing meshes and identity.
- **Core Method & Insight**: WorldSmith unifies five 3D/4D creation tasks inside a training-free Blender agentic execution environment where one VLM agent writes code, invokes specialized tools, inspects renders, and modifies explicit assets. Task scaffolds tailor the loop: asset editing operates locally on source meshes with issue ledgers, candidate-binding evidence, and source-preservation checks; animation drives native rigs directly; and scene authoring decouples spatial layout reasoning from fine asset synthesis.
- **Key Results & Positioning**: A single unified architecture covers 3D editing, surface emission, skeletal animation, and 3D/4D scene creation, matching or surpassing specialized state-of-the-art methods across key task metrics.

<a id="CV-356"></a>
### 34. Loop2Scenic: A Self-Refining Agentic Framework with Closed-Loop Visual Feedback for Multimodal Safety-Critical Driving Scenario Generation (Loop2Scenic)
- **Metadata**: `2026-12-01` | `arXiv` | [Paper](https://arxiv.org/abs/2612.02878) | [Code/Page](https://tum-avs.github.io/Loop2Scenic/) | `Forward Code->Video (3D/Sim/Game)` · `Scenic DSL / CARLA` | `ID: arxiv:2612.02878`
- **Pain Point**: Safety-critical autonomous driving corner cases are rare on real roads and costly to author manually in Scenic, while zero-shot LLM Scenic synthesis suffers low compilation rates and poor fidelity to multimodal scenario queries.
- **Core Method & Insight**: Loop2Scenic introduces a multimodal retrieval-augmented, closed-loop self-refining agentic framework. Given text, image, or video queries, it retrieves a top-matching Scenic seed, executes it in CARLA, and uses a VLM critic checking fine-grained query criteria against rendered views and actor trajectories to accept, surgically repair, or regenerate programs—supporting modular AD stacks, vision-language-action (VLA) drivers, and reactive traffic.
- **Key Results & Positioning**: On a 250-query five-modality benchmark with human criteria, five refinement rounds reach 100% compilation success rate (CSR) and 80.2% framing accuracy (FA) vs. 65.2% CSR / 54.5% FA for the strongest baseline, with 2.7–14.1% lower SafeBench scores indicating genuinely harder safety-critical tests.

<a id="CV-380"></a>
### 35. SceneFabric: Compiling Language into Executable Dynamic Scenes (SceneFabric)
- **Metadata**: `2026-12-07` | `AAAI 2027` | [Paper](https://arxiv.org/abs/2612.11115) | `Forward Code->Video (3D/Sim/Game)` · `Python / Physics Simulation Code` | `ID: arxiv:2612.11115`
- **Pain Point**: Dynamic scene generators typically output keyframe curves, ad-hoc scripts, or continuous fields without modeling event- and rule-driven evolution as an explicit program, producing visually plausible scenes that violate task and causal semantics.
- **Core Method & Insight**: SceneFabric presents a training-free compiler translating natural language into Scene Evolution Programs (SEPs) that explicitly encode entities, spatial/physical properties, semantic events, persistent states, transitions, controllers, and termination rules. Its hybrid logic–physics runtime bridges symbolic reasoning and continuous simulation via "event lifting" and "action lowering", producing both dynamic scenes and structured execution traces.
- **Key Results & Positioning**: Accompanied by SceneFabric-Bench with executable specs and trajectory-based object/rule alignment metrics, SceneFabric substantially improves execution reliability and demonstrates that visually plausible dynamic scenes frequently hide semantic execution failures.

<a id="CV-580"></a>
### 36. Co-Authoring Interactive 3D Scenes with LLM Agents: Editable Layout Plans and Behavior Nodes in a Running Scene (SetPiece)
- **Metadata**: `2026-12-18` | `arXiv` | [Paper](https://arxiv.org/abs/2612.30598) | [Code/Page](https://setpiece-project.github.io/) | `Forward Code->Video (3D/Sim/Game)` · `Runtime-Loaded 3D Scene Layout Plans & Behavior Scripts` | `ID: arxiv:2612.30598`
- **Pain Point**: Prompt-only 3D scene agents make specifying exact coordinates, sizes, and timings cumbersome, while non-coders cannot inspect or adjust opaque generated scripts except through repeated re-prompting.
- **Core Method & Insight**: SetPiece enables desktop and VR co-authoring by surfacing agent outputs in two directly editable runtime forms: before asset generation, agents propose a layout plan of labeled 3D boxes that users can move, rotate, scale, and select; once behaviors are generated, they appear as editable nodes (or VR panels) binding objects and parameters. New code loads at runtime without restarts, automatically rolling back if loading fails, alongside built-in automatic task checks.
- **Key Results & Positioning**: In a 22-student desktop study across 14 problems, SetPiece averaged 9.86/10 points compared to 6.98/10 for a port of GenAssist using the same LLM.

<a id="CV-583"></a>
### 37. VibeArena: Self-Evolving Executable Worlds for Embodied Agents (VibeArena)
- **Metadata**: `2026-12-19` | `arXiv` | [Paper](https://arxiv.org/abs/2612.32424) | `Forward Code->Video (3D/Sim/Game)` · `Self-Evolving Executable 3D Scene & Articulation World Programs` | `ID: arxiv:2612.32424`
- **Pain Point**: Reusing successful 3D world builds and repair experience across new scenes is difficult without breaking the tight coupling between articulated object mechanisms and spatial scene context.
- **Core Method & Insight**: VibeArena links scene layout, object geometry, articulation, physical properties, and tasks inside a shared multi-agent world program. Hierarchical intermediate representations propagate interaction constraints into code-based object generation, execution feedback guides targeted repairs to task-critical mechanisms, and a self-evolution loop consolidates validated builds into templates, accepted repairs into conditional rules, and histories into inspection/repair scheduling policies that are validated or retired across scenes.
- **Key Results & Positioning**: Experiments demonstrate state-of-the-art object/scene quality, physical stability, and downstream embodied performance driven by cross-scene experience accumulation.

<a id="CV-585"></a>
### 38. ScenePress: Fast, Low-Cost, Simulation-Ready Indoor Worlds from Lightweight LLMs (ScenePress)
- **Metadata**: `2026-12-20` | `arXiv` | [Paper](https://arxiv.org/abs/2612.33100) | `Forward Code->Video (3D/Sim/Game)` · `Declarative Scene Language + PartKit Articulated Asset Programs` | `ID: arxiv:2612.33100`
- **Pain Point**: Training and testing robot policies across varied articulated indoor layouts (e.g., openable cabinets and graspable shelves) is constrained by the high token cost and latency of frontier-LLM scene pipelines.
- **Core Method & Insight**: ScenePress pairs a lightweight LLM (via low-cost API or self-hosted open weights) with a high-level declarative scene language, a fast CPU spatial compiler, and PartKit articulated asset programs. Spatial relations narrow pose search for rapid CPU placement—reporting exact violating source lines and tested edits on failure—while PartKit selects parametric asset programs generating visible parts, joints, and interior supports from shared settings.
- **Key Results & Positioning**: Across homes, pharmacies, and robotics labs (seven household prompts), ScenePress achieves a median generation time of 7.5 minutes at a mean online cost of $0.16 per scene, validated via simulated robot task execution.

<a id="CV-587"></a>
### 39. Embodied Studio: Benchmarking Robot-Use Agents with Agent-Driven Task Generation (Embodied Studio)
- **Metadata**: `2026-12-20` | `arXiv` | [Paper](https://arxiv.org/abs/2612.33569) | [Code/Page](https://github.com/YS-IMTech/EmbodiedStudio) | `Forward Code->Video (3D/Sim/Game)` · `Agent-Authored 3D Scene, Physics & Scoring Simulation Code` | `ID: arxiv:2612.33569`
- **Pain Point**: Rapidly improving multimodal robot-use agents (RUAs) quickly saturate static benchmarks, while existing suites remain constrained to fixed pre-built asset and component libraries.
- **Core Method & Insight**: Embodied Studio turns multimodal task descriptions (text, images, and scoring rules) into executable simulated tasks by having an agent author the required 3D scene, physics, and scoring simulation code, refine it with independent critic feedback, and iteratively edit tasks into harder variants. Using this platform, the authors create RoboCha-40, a 40-task three-tier benchmark testing precision reasoning, dynamic manipulation, and heterogeneous multi-robot cooperation.
- **Key Results & Positioning**: Evaluating 10 configurations across five MLLM families on RoboCha-40 reveals only 55.0% overall episode success—and just 30.0% on multi-robot cooperation—providing a benchmark that co-evolves with robot policies.

<a id="CV-599"></a>
### 40. Litchi: A Multiscale Agentic Simulator for Physical AI (Litchi)
- **Metadata**: `2026-12-23` | `arXiv` | [Paper](https://arxiv.org/abs/2612.38163) | `Forward Code->Video (3D/Sim/Game)` · `Warp-Based Multiscale Agentic Physics Simulator` | `ID: arxiv:2612.38163`
- **Pain Point**: Prior generations of embodied simulators—hand-crafted engines, GPU photorealistic platforms, and data-grounded video simulators—lack an agentic engineering workflow capable of spanning kilometer-scale navigation down to sub-millimeter contact manipulation.
- **Core Method & Insight**: Litchi organizes a fourth-generation agentic simulator along spatial scale and decision frequency—Litchi-Pangea (open indoor–outdoor navigation/memory), Litchi-Agora (mobile manipulation in venues like shopping malls), and Litchi-Forge (dexterous tool-use workcells)—running on the Warp-based LitchiCore engine where human experts supply physical sensing cues and coding agents turn them into traced, reusable solver components.
- **Key Results & Positioning**: Across 75 tasks, the fraction requiring a new physics solver drops from 68% to 24%, and policies trained in Litchi succeed in 30/30, 19/20, and 8/10 held-out real-world hardware trials.

<a id="CV-604"></a>
### 41. LitchiCore: A Task-Oriented Physics Engine for Real-to-Sim-to-Real Robot Learning (LitchiCore)
- **Metadata**: `2026-12-24` | `arXiv` | [Paper](https://arxiv.org/abs/2612.40699) | `Forward Code->Video (3D/Sim/Game)` · `Task-Oriented Physics Engine & Coding-Agent Harness (Warp)` | `ID: arxiv:2612.40699`
- **Pain Point**: Policies trained in simulation frequently fail on physical hardware when the simulator omits task-critical contact dynamics or sensor behaviors, while monolithic engines make adding targeted physics solvers slow and untraceable.
- **Core Method & Insight**: LitchiCore is the Warp-based task-oriented physics engine and LitchiHarness development environment powering Litchi. Coding agents identify task-specific physical mechanisms, reuse existing solvers, and implement only missing components, calibrating scenes, contact models, and sensors against human demonstrations and sensor recordings inside a traced Real2Sim2Real loop verified on physical hardware.
- **Key Results & Positioning**: As the solver library grew across 75 tasks, new-solver creation dropped from 68% to 24%, and LitchiCore-trained policies succeeded in 99 of 120 held-out real hardware trials across six manipulation tasks.
