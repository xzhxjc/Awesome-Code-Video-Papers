# Virtual Filmmaking, Previs, Choreography & Cinematography DSLs

[<- Back to Branch Overview](./README.md) | [Global Taxonomy](../00_taxonomy_and_evolution.md) | [Root Overview](../README_en.md)

This subtopic curates **21** verified papers (2022–2026) on forward executable code for virtual filmmaking, 3D storyboarding and previsualization (previs), automated cutscenes, multi-character narrative choreography, XR and crowd animation, and cinematography DSLs. Early efforts started with procedural director-style cutscenes in Unity (**Cine-AI**, 2022) and natural-language rigged animation control (**2023**). Between 2024 and 2025, multi-agent virtual film crews exemplified by **Kubrick** and **FilmAgent** established the director–screenwriter–programmer–reviewer paradigm for translating scripts into 3D engine code, while **LAMP** and **Auteur** introduced dedicated cinematography DSLs for object motion and human-centric framing. Through 2026, the subtopic expanded toward **explicit persistent world states and verifiable execution pipelines**, spanning valid-by-construction spatiotemporal event graphs (**GEST** / **GEST-Engine**), bidirectional MCP game-engine integration (**Cutscene Agent**), persistent state evolution across long shots (**StoryBlender**, **StateFlow**, **Better Call CineCrew**, **StoryEngine**, **SpriteStage**, **CineU**), semantic XR and crowd orchestration (**MotionAnimator**, **XARA**, **CrowdDirector**), and state-first branching interactive films (**CineAct**).

## Quick Comparison Table

| # | Date | Paper | Venue | Code / Engine Medium | Core Breakthrough |
|---:|:---:|:---|:---:|:---|:---|
| 1 | 2022-08-11 | [Cine-AI](#CV-010) | ACM CHI PLAY 2022 (PACMHCI) | Unity / Procedural Cinematography Script | Open-source Unity procedural cinematography toolkit imitating human directors with timeline/storyboard UI |
| 2 | 2023-10-27 | [LLM Rigged Animation Control](#CV-019) | NeurIPS 2023 Workshop | Unity / Structured Animation Scripts | Embedded Unity LLM generating structured animation scripts and smooth state transitions in real time |
| 3 | 2024-08-19 | [Kubrick](#CV-029) | CVPR 2025 AI4CC Workshop | Physics Simulator Proxy + Video Diffusion | Director, programmer, and reviewer VLM agents collaborating to write and refine Blender film scripts |
| 4 | 2025-01-22 | [FilmAgent](#CV-035) | SIGGRAPH Asia 2024 Technical Communications | 3D Virtual Engine / Scripts | Multi-agent virtual film crew automating ideation, scriptwriting, and cinematography in 3D space |
| 5 | 2025-12-03 | [LAMP](#CV-076) | CVPR 2026 | Cinematography Motion DSL | Cinematography-inspired motion DSL deterministically compiling language into object and camera 3D trajectories |
| 6 | 2026-03-16 | [Mind-of-Director](#CV-107) | arXiv | Game Engine / 3D Code + Video Renderer | Four-module game-engine previs system with real-time synchronized timeline visualization and editing |
| 7 | 2026-04-01 | [StoryBlender](#CV-112) | ECCV 2026 | Blender 3D Storyboard Code | Continuity Memory Graph and canonical coordinates for inter-shot consistent, editable 3D storyboards |
| 8 | 2026-04-11 | [Authoring for Living Worlds (GEST)](#CV-117) | ECCVW 2026 | GEST Event Graph / 3D Simulation Engine | Constraint-enforcing tool layer with live simulator state checks for valid-by-construction GEST graphs |
| 9 | 2026-04-28 | [Cutscene Agent](#CV-127) | arXiv | 3D Game Engine / MCP Cutscene API | Bidirectional MCP game-engine cutscene toolkit, specialized sub-agents, and CutsceneBench |
| 10 | 2026-06-01 | [Auteur](#CV-146) | NeurIPS 2026 | Human-Centric Camera Framing DSL | Actor-referenced framing DSL deterministically interpolated from sparse keyframes to 6-DoF cameras |
| 11 | 2026-07-14 | [The GEST-Engine](#CV-161) | arXiv | GEST Event-Graph Script / Game Engine | Four-stage GEST engine with Allen temporal closure producing zero-marginal-cost multimodal ground truth |
| 12 | 2026-08-12 | [StateFlow](#CV-177) | arXiv | Structured 3D World State / Previs | Persistent 3D world-state framework with three-stage construction, evolution, and render-feedback access |
| 13 | 2026-09-07 | [Better Call CineCrew](#CV-184) | ECCV 2026 | Game Engine / FilmDSL Scripts | FilmDSL structured orchestration layer between scripts and video generators for ultra-long consistency |
| 14 | 2026-09-27 | [StoryEngine](#CV-199) | arXiv | Programmatic Slides / Animation Scripts | Decouples authoritative semantic world state from visual observations into executable rendering plans |
| 15 | 2026-10-10 | [MotionAnimator](#CV-227) | arXiv | XR Part-Structured Executable Animation Behaviors | Explicit part semantics and motion planning compiling unlabeled 3D assets into Unity XR behaviors |
| 16 | 2026-10-15 | [XARA](#CV-237) | arXiv | Unity XR Structured Scene & Animation Commands | Dual-LLM speech-to-command pipeline generating live Unity XR traffic behavior experiments |
| 17 | 2026-10-17 | [SpriteStage](#CV-239) | arXiv | Game Engine / FilmDSL Scripts | Progressive scene programming and frozen checkpoint replay delivering 9.9–14.3 minute animations |
| 18 | 2026-10-22 | [FilmFlow](#CV-248) | arXiv | Executable 3D Camera Trajectory Plans | Concurrent atomic camera operations for 3D trajectory planning plus 750-task CinemaBench |
| 19 | 2026-10-28 | [CineU](#CV-257) | arXiv | Unreal Engine (Executable Choreography Code) | Unreal persistent project choreography with geometric placement constraints and dependency-aware repair |
| 20 | 2026-11-05 | [CrowdDirector](#CV-268) | arXiv | Unity / Structured Crowd Simulation Directives | On-demand LLM directive compilation and validation paired with runtime GNN crowd steering in Unity |
| 21 | 2026-11-23 | [CineAct](#CV-300) | arXiv | Executable Code / DSL | State-first multi-agent system for playable branching films with persistent cross-shot causality |

---

## Detailed Paper Entries (Chronological)

<a id="CV-010"></a>
### 1. Cine-AI: Generating Video Game Cutscenes in the Style of Human Directors (Cine-AI)
- **Metadata**: `2022-08-11` | `ACM CHI PLAY 2022 (PACMHCI)` | [Paper](https://arxiv.org/abs/2208.05701) | [Code/Page](https://github.com/inanevin/Cine-AI) | `Forward Code->Video (3D/Sim/Game)` · `Unity / Procedural Cinematography Script` | `ID: arxiv:2208.05701`
- **Pain Point**: Producing in-game cutscenes is costly and demands professional cinematography expertise, whereas early semi-automated tools lacked consistent shot grammar and the recognizable stylistic signatures of human directors.
- **Core Method & Insight**: Cine-AI is an open-source procedural cinematography toolkit built inside Unity that automatically generates cutscenes imitating well-known human film directors. It pairs a design-time timeline and storyboarding UI with a runtime procedural cinematography automation pipeline, allowing developers to tune narrative beats up front while delegating stylized camera placement, movement, and editing to engine execution, alongside an extensible director-imitation dataset.
- **Key Results & Positioning**: Two mixed-methods user studies show that participants reliably identify the target director style in Cine-AI cutscenes and rate the toolkit above average on usability, establishing an early benchmark for procedural game-engine cinematography.

<a id="CV-019"></a>
### 2. Real-time Animation Generation and Control on Rigged Models via Large Language Models (LLM Rigged Animation Control)
- **Metadata**: `2023-10-27` | `NeurIPS 2023 Workshop` | [Paper](https://arxiv.org/abs/2310.17838) | [Code/Page](https://github.com/Whalefishin/LLM_animation) | `Forward Code->Video (3D/Sim/Game)` · `Unity / Structured Animation Scripts` | `ID: arxiv:2310.17838`
- **Pain Point**: Authoring real-time character motion and natural transitions on rigged 3D models typically requires tedious manual keyframing or rigid predefined state machines, preventing direct natural-language control.
- **Core Method & Insight**: This work embeds an LLM directly into the Unity engine workflow to enable real-time animation synthesis and control over rigged characters. The LLM first translates natural-language commands into structured text scripts that Unity parses and executes immediately to generate diverse actions, and then leverages contextual reasoning to orchestrate smooth state transitions across existing animation clips.
- **Key Results & Positioning**: Qualitative evaluations across multiple rigged models and motion categories demonstrate reliable generation robustness and fluid transition quality, laying early groundwork for LLM-driven skeletal animation in 3D engines.

<a id="CV-029"></a>
### 3. Kubrick: Multimodal Agent Collaborations for Synthetic Video Generation (Kubrick)
- **Metadata**: `2024-08-19` | `CVPR 2025 AI4CC Workshop` | [Paper](https://arxiv.org/abs/2408.10453) | [Code/Page](https://kubrick9.github.io/) | `Forward Code->Video (3D/Sim/Game)` · `Physics Simulator Proxy + Video Diffusion` | `ID: arxiv:2408.10453`
- **Pain Point**: Diffusion and autoregressive pixel video generators suffer from physical hallucinations, inconsistent lighting, unstable camera motion, and temporal drift, whereas industrial 3D CGI pipelines avoid these issues only at the cost of intensive manual collaboration between directors and 3D artists.
- **Core Method & Insight**: Kubrick introduces a multi-VLM collaborative pipeline that automates 3D video production through Blender Python scripting. A Director agent equipped with Blender production knowledge decomposes text prompts into pipeline stages, a Programmer agent synthesizes scripts via function composition and API calls, and a Reviewer agent inspects rendered intermediate images, character trajectories, and cinematography criteria to guide iterative code refinement.
- **Key Results & Positioning**: Kubrick outperforms leading commercial video generators across five quality and instruction-following metrics and wins human preference on visual quality, consistency, and plausibility, establishing the canonical multi-VLM 3D filmmaking architecture.

<a id="CV-035"></a>
### 4. FilmAgent: A Multi-Agent Framework for End-to-End Film Automation in Virtual 3D Spaces (FilmAgent)
- **Metadata**: `2025-01-22` | `SIGGRAPH Asia 2024 Technical Communications` | [Paper](https://arxiv.org/abs/2501.12909) | [Code/Page](https://filmagent.github.io/) | `Forward Code->Video (3D/Sim/Game)` · `3D Virtual Engine / Scripts` | `ID: arxiv:2501.12909`
- **Pain Point**: Virtual filmmaking tightly couples screenwriting, actor blocking, performance actions, and camera framing; asking a single LLM to generate an entire production in one pass frequently causes spatial collisions, dialogue-action mismatches, and hallucinations.
- **Core Method & Insight**: FilmAgent simulates a complete virtual film crew (director, screenwriter, actors, and cinematographer) operating inside a custom 3D virtual environment across three stages: (1) ideation, turning story seeds into structured outlines; (2) scriptwriting, specifying per-scene dialogue and character actions; and (3) cinematography, selecting camera positions and shot framing. Multi-round review and revision loops between crew roles verify intermediate scripts to suppress hallucinations.
- **Key Results & Positioning**: Across 15 story ideas evaluated by humans on four metrics, FilmAgent outperforms all baselines with an average score of 3.98/5—even surpassing single-agent o1 when backed by GPT-4o—and characterizes the complementarity between 3D engine filming and pixel generators such as Sora.

<a id="CV-076"></a>
### 5. LAMP: Language-Assisted Motion Planning for Controllable Video Generation (LAMP)
- **Metadata**: `2025-12-03` | `CVPR 2026` | [Paper](https://arxiv.org/abs/2512.03619) | [Code/Page](https://cyberiada.github.io/LAMP/) | `Forward Code->Video (3D/Sim/Game)` · `Cinematography Motion DSL` | `ID: arxiv:2512.03619`
- **Pain Point**: Synthesizing cinematic dynamic shots requires coordinated control over both scene object trajectories and camera movement, yet existing video generators expose coarse interfaces that fail to jointly plan object and camera motion from natural language.
- **Core Method & Insight**: LAMP casts the LLM as a motion planner powered by a cinematography-inspired Motion DSL. The LLM compiles natural-language descriptions into structured DSL programs that deterministically parse into 3D object trajectories and object-relative 3D camera trajectories, supported by a large-scale procedural dataset aligning text descriptions, motion programs, and 3D trajectories for training and controllable rendering.
- **Key Results & Positioning**: Experiments demonstrate superior motion controllability and prompt alignment over prior state of the art, establishing LAMP as the first DSL-based framework to jointly synthesize explicit 3D object and camera trajectories directly from language.

<a id="CV-107"></a>
### 6. Mind-of-Director: Multi-modal Agent-Driven Film Previsualization via Collaborative Decision-Making (Mind-of-Director)
- **Metadata**: `2026-03-16` | `arXiv` | [Paper](https://arxiv.org/abs/2603.14790) | [Code/Page](https://pharlency.github.io/Mind-of-Director/) | `Forward Code->Video (3D/Sim/Game)` · `Game Engine / 3D Code + Video Renderer` | `ID: arxiv:2603.14790`
- **Pain Point**: Film previsualization (previs) demands tight coordination among scriptwriting, set dressing, actor blocking, and camera framing; end-to-end generators neither mirror professional crew decision-making nor give directors interactive real-time timeline control.
- **Core Method & Insight**: Mind-of-Director builds a collaborative multimodal agent previs framework inside a game engine with four specialized modules: script development (iterative drafting and refinement), virtual set design (text-to-semantic 3D scene assembly), character behavior control (blocking and action execution), and camera planning (framing, trajectory optimization, and visual style). A live visual editor inside the engine synchronizes timeline previews for interactive adjustments to scenes, character motions, and shots.
- **Key Results & Positioning**: Extensive experiments and user studies show the system generates semantically coherent 3D previs sequences in roughly 25 minutes per story idea, bridging automated prototyping and human-in-the-loop directorial refinement.

<a id="CV-112"></a>
### 7. StoryBlender: Inter-Shot Consistent and Editable 3D Storyboard with Spatial-temporal Dynamics (StoryBlender)
- **Metadata**: `2026-04-01` | `ECCV 2026` | [Paper](https://arxiv.org/abs/2604.03315) | [Code/Page](https://engineeringai-lab.github.io/StoryBlender/) | `Forward Code->Video (3D/Sim/Game)` · `Blender 3D Storyboard Code` | `ID: arxiv:2604.03315`
- **Pain Point**: Storyboarding requires both cross-shot identity consistency and explicit spatial editability, whereas 2D diffusion storyboards suffer from appearance drift without geometric control and manual 3D animation storyboards remain labor-intensive.
- **Core Method & Insight**: StoryBlender introduces a three-stage native 3D storyboarding pipeline governed by a Story-centric Reflection Scheme: (1) semantic–spatial grounding constructs a Continuity Memory Graph decoupling global assets from per-shot variables for long-horizon consistency; (2) canonical asset realization instantiates assets in a unified coordinate frame to lock visual identity; and (3) spatiotemporal dynamics orchestration optimizes layouts and camera paths using visual metrics while hierarchical agents fix spatial hallucinations via engine feedback.
- **Key Results & Positioning**: Outputs are native editable Blender 3D scenes supporting direct camera and asset adjustments with stable multi-shot continuity, significantly outperforming diffusion and prior 3D grounding baselines in consistency and editability.

<a id="CV-117"></a>
### 8. Authoring for Living Worlds: Tool-Constrained LLM Agents for Executable Multi-Actor Scenarios (Authoring for Living Worlds (GEST))
- **Metadata**: `2026-04-11` | `ECCVW 2026` | [Paper](https://arxiv.org/abs/2604.10383) | [Code/Page](https://github.com/ncudlenco/multiagent_story_system) | `Forward Code->Video (3D/Sim/Game)` · `GEST Event Graph / 3D Simulation Engine` | `ID: arxiv:2604.10383`
- **Pain Point**: Authoring multi-actor narrative scenarios in stateful 3D worlds requires every action to satisfy accumulated preconditions; conventional staged prompting pipelines repeatedly violate world rules and fail to track dynamic state even with frontier LLMs.
- **Core Method & Insight**: The authors formalize multi-actor narratives as Grounded Event-State-Time (GEST) spatiotemporal event graphs deterministically executed by a simulation engine to yield frame-exact semantic ground truth, and design a constraint-enforcing tool layer. Director and scene-builder agents browse paginated world capabilities and construct scenarios incrementally through tool calls validated against live simulator state, guaranteeing outputs that are valid by construction.
- **Key Results & Positioning**: Whereas a staged baseline produces 0 executable specifications across 50 runs, the tool-constrained architecture achieves 20/25 executable runs (80%) even with lightweight models, and reaches 0.83 event F1 (vs. 0.55 random) and 0.77 temporal ordering accuracy (vs. 0.43 random) on text-to-GEST reconstruction.

<a id="CV-127"></a>
### 9. Cutscene Agent: An LLM Agent Framework for Automated 3D Cutscene Generation (Cutscene Agent)
- **Metadata**: `2026-04-28` | `arXiv` | [Paper](https://arxiv.org/abs/2604.25318) | [Code/Page](https://kuaishou-gamemind.github.io/cutscene_agent/) | `Forward Code->Video (3D/Sim/Game)` · `3D Game Engine / MCP Cutscene API` | `ID: arxiv:2604.25318`
- **Pain Point**: 3D game cutscenes tightly interleave narrative scripts, cinematography, character animation, audio, and technical art across dozens of strictly ordered engine operations, exceeding the horizon of single-turn tool-use agents.
- **Core Method & Insight**: Cutscene Agent introduces three core components: (1) Cutscene Toolkit built on the Model Context Protocol (MCP) for bidirectional real-time integration between LLM agents and a 3D game engine, enabling both action invocation and live state observation to produce native editable cutscene assets; (2) a director-led multi-agent crew coordinating animation, cinematography, and audio specialists with visual-reasoning feedback loops; and (3) CutsceneBench, a hierarchical benchmark for long-horizon dependent cutscene orchestration.
- **Key Results & Positioning**: Systematic evaluations on CutsceneBench across frontier LLMs quantify the impact of dependency-aware orchestration and perceptual feedback loops on automated 3D cutscene generation.

<a id="CV-146"></a>
### 10. Auteur: Language-Driven Cinematographic Framing for Human-Centric Video Generation (Auteur)
- **Metadata**: `2026-06-01` | `NeurIPS 2026` | [Paper](https://arxiv.org/abs/2606.01900) | [Code/Page](https://cyberiada.github.io/Auteur/) | `Forward Code->Video (3D/Sim/Game)` · `Human-Centric Camera Framing DSL` | `ID: arxiv:2606.01900`
- **Pain Point**: Existing video generators treat camera motion as an emergent byproduct of pixel sampling, producing erratic, spatially inconsistent trajectories that neglect actor framing and cinematic composition.
- **Core Method & Insight**: Observing that cinematographers define shot scale, angle, and composition relative to actors rather than world coordinates, Auteur formalizes a human-centric camera parameterization and DSL that losslessly converts to standard 6-DoF camera parameters. A fine-tuned multimodal LLM acts as a virtual director, predicting sparse DSL keyframes from text and coarse human motion, which are deterministically interpolated into smooth trajectories for video rendering.
- **Key Results & Positioning**: Trained and evaluated on a 34k paired dataset combining procedural synthesis and real CondensedMovies clips alongside new framing metrics, Auteur consistently outperforms prior methods on human-centric cinematic framing.

<a id="CV-161"></a>
### 11. The GEST-Engine: From Event Graphs to Synthetic Video. A Full Technical Report (The GEST-Engine)
- **Metadata**: `2026-07-14` | `arXiv` | [Paper](https://arxiv.org/abs/2607.12231) | `Forward Code->Video (3D/Sim/Game)` · `GEST Event-Graph Script / Game Engine` | `ID: arxiv:2607.12231`
- **Pain Point**: End-to-end neural video models lack inspectable explicit world state, struggling to preserve object permanence and causal ordering across multi-actor interactions while providing zero pixel-aligned ground-truth annotations.
- **Core Method & Insight**: This technical report details the full GEST-Engine pipeline turning language into fully annotated multi-actor synthetic videos. Explicit world models are encoded as GEST spatiotemporal event graphs and deterministically executed inside a commercial open-world game engine via an open-source multiplayer scripting framework (authored either procedurally or by state-validated LLM director tools). Its four-stage pipeline covers graph parsing/validation, entity-action grounding, Allen temporal constraint solving via Floyd-Warshall transitive closure, and parallel VM batch rendering.
- **Key Results & Positioning**: Every simulation run yields frame-aligned RGB video alongside dense depth, instance segmentation, skeletal poses, per-frame spatial relation graphs, 2D bounding boxes, event-to-frame mappings, and captions at zero marginal annotation cost.

<a id="CV-177"></a>
### 12. StateFlow: Building, Evolving, and Accessing 3D World States for Previsualization (StateFlow)
- **Metadata**: `2026-08-12` | `arXiv` | [Paper](https://arxiv.org/abs/2608.12314) | [Code/Page](https://yuyangyin.github.io/StateFlow/) | `Forward Code->Video (3D/Sim/Game)` · `Structured 3D World State / Previs` | `ID: arxiv:2608.12314`
- **Pain Point**: Generative previsualization tools typically sample scenes, actions, and cameras jointly from short prompts, offering poor controllability and forcing global regeneration on local edits because they lack an explicit persistent world state.
- **Core Method & Insight**: StateFlow centers previs on a persistent, structured 3D world state (storing entity geometry/appearance attributes and camera configurations) with optional off-the-shelf video-model enhancement for photorealism. It operates in three stages: State Construction lifts 2D generations into coherent 3D worlds via prior-guided conflict-aware dual-view initialization; State Evolution maps edit requests to memory-preserving transitions without recomputing unaffected state; and State Access optimizes feasible camera paths using render-feedback reflection rather than VLM semantics alone.
- **Key Results & Positioning**: Experiments demonstrate stable construction and incremental evolution of editable 3D worlds, providing a persistent controllable representation layer for film previs and rapid game prototyping.

<a id="CV-184"></a>
### 13. Better Call CineCrew: Consistent Ultra-Long Narrative-to-Film Generation (Better Call CineCrew)
- **Metadata**: `2026-09-07` | `ECCV 2026` | [Paper](https://arxiv.org/abs/2609.07720) | [Code/Page](https://jiabenchen.github.io/cinecrew/) | `Forward Code->Video (3D/Sim/Game)` · `Game Engine / FilmDSL Scripts` | `ID: arxiv:2609.07720`
- **Pain Point**: Turning long screenplays into films demands shot-level controllability and multi-minute identity/behavioral continuity, yet prompt-only pipelines break down at underspecified cinematic decision points due to the absence of a structured layer between scripts and video generators.
- **Core Method & Insight**: Better Call CineCrew introduces a multi-agent orchestration layer built around FilmDSL, a film-production domain-specific language that formalizes shot specifications, camera moves, asset registries, continuity constraints, and character blocking. Planner, Generator, Critic, and Fixer agents collaborate against this shared FilmDSL specification: Generator builds asset packs and storyboard keyframes before per-shot synthesis, while Critic outputs structured failure signals enabling training-free localized repairs.
- **Key Results & Positioning**: Evaluated on multi-episode TV-style narrative generation, Better Call CineCrew significantly improves shot controllability and cross-segment visual/behavioral consistency over text-only and image-reference baselines.

<a id="CV-199"></a>
### 14. StoryEngine: A State-Grounded Agentic Framework for Video Storytelling (StoryEngine)
- **Metadata**: `2026-09-27` | `arXiv` | [Paper](https://arxiv.org/abs/2609.33627) | [Code/Page](https://github.com/wwwTaylor/StoryEngine) | `Forward Code->Video (3D/Sim/Game)` · `Programmatic Slides / Animation Scripts` | `ID: arxiv:2609.33627`
- **Pain Point**: Multi-shot storytelling agents that pass context through raw text storyboards or previously generated pixels lack explicit causal state tracking, allowing misplaced details and visual drift to compound across shots.
- **Core Method & Insight**: StoryEngine establishes a state-grounded agentic framework that strictly separates authoritative semantic planning state from noisy visual observations. It maintains structured entity positions and story-critical states, propagating causal transitions forward to anchor each shot's start and end conditions, constructs canonical visual references for recurring characters and environments, compiles state-grounded constraints into executable rendering plans, and runs bounded evaluation-guided repair loops.
- **Key Results & Positioning**: Evaluated on a newly constructed long-horizon narrative benchmark spanning diverse scenes and visual styles, StoryEngine consistently outperforms prior state-of-the-art methods in narrative quality, causal coherence, and visual consistency.

<a id="CV-227"></a>
### 15. MotionAnimator: Semantic-to-Motion Reasoning for Animating Part-Structured 3D Assets in XR (MotionAnimator)
- **Metadata**: `2026-10-10` | `arXiv` | [Paper](https://arxiv.org/abs/2610.15074) | `Forward Code->Video (3D/Sim/Game)` · `XR Part-Structured Executable Animation Behaviors` | `ID: arxiv:2610.15074`
- **Pain Point**: Existing part-structured 3D assets typically contain geometry and component hierarchies without semantic labels, motion constraints, or executable behaviors, leaving natural-language animation in XR reliant on manual rigging, fixed templates, or expert coding.
- **Core Method & Insight**: MotionAnimator proposes an intent-driven, part-aware XR authoring pipeline that externalizes object understanding and motion reasoning into structured intermediate representations rather than prompting direct low-level code synthesis. It first grounds unlabeled 3D assets with object identity, functional part semantics, and motion axes, then synthesizes coordinated global displacement and hierarchical part-motion plans, and compiles them into executable Unity XR animation behavior scripts.
- **Key Results & Positioning**: Across a 30-object, 90-prompt benchmark and an exploratory user study, MotionAnimator achieves reliable semantic grounding and coordinated multi-part animation synthesis beyond rigid whole-object transforms.

<a id="CV-237"></a>
### 16. XARA: A Multimodal Agentic System for eXtended Reality Experiment Generation (XARA)
- **Metadata**: `2026-10-15` | `arXiv` | [Paper](https://arxiv.org/abs/2610.21067) | `Forward Code->Video (3D/Sim/Game)` · `Unity XR Structured Scene & Animation Commands` | `ID: arxiv:2610.21067`
- **Pain Point**: Transportation behavior and human-factors research requires tightly controlled immersive XR experiments, yet building dynamic interactive scenes demands proficiency in Unity or Unreal, slowing experimental iteration for domain researchers.
- **Core Method & Insight**: XARA integrates a Dual-LLM architecture into an immersive Unity XR environment for real-time speech- and gesture-driven traffic experiment authoring. Spoken instructions from researchers are transcribed and parsed by paired LLMs into modular structured commands that manipulate Unity XR scenes live—supporting object instantiation, spatial placement, dynamic animation control, and persistent saving so non-programmers can assemble driving, pedestrian, and urban scenarios interactively.
- **Key Results & Positioning**: The paper details the end-to-end speech-to-XR-command architecture and demonstrates rapid low-barrier prototyping across travel behavior studies, traffic safety evaluation, human-factors testing, and transport policy design.

<a id="CV-239"></a>
### 17. SpriteStage: Long Horizon Animation Generation via Progressive Scene Programming and Replay (SpriteStage)
- **Metadata**: `2026-10-17` | `arXiv` | [Paper](https://arxiv.org/abs/2610.24869) | `Forward Code->Video (3D/Sim/Game)` · `Game Engine / FilmDSL Scripts` | `ID: arxiv:2610.24869`
- **Pain Point**: Scaling animation synthesis to ten-minute narratives requires coordinating actions, dialogue, camera framing, and plot progression across many scenes; committing the entire script up front causes later scenes to condition on unverified states that failed during execution.
- **Core Method & Insight**: SpriteStage introduces progressive scene programming and frozen checkpoint replay through two mechanisms: iterative enactment and engine re-orchestration. During iterative enactment, each act executes on a shared spatial stage starting from a validated world checkpoint and narrative snapshot, revising actions or pacing from runtime state and visual feedback before committing the updated state as the next act's starting point; engine re-orchestration then maps the draft losslessly to production assets and replays a verified final cut.
- **Key Results & Positioning**: SpriteStage successfully delivers three complete narrative animations spanning 9.9 to 14.3 minutes, demonstrating checkpoint-progressive scene programming for long-horizon consistency.

<a id="CV-248"></a>
### 18. FilmFlow: Agentic System for 3D Virtual Film Cinematography (FilmFlow)
- **Metadata**: `2026-10-22` | `arXiv` | [Paper](https://arxiv.org/abs/2610.30753) | [Code/Page](https://github.com/Visionary-Laboratory/Filmflow) | `Forward Code->Video (3D/Sim/Game)` · `Executable 3D Camera Trajectory Plans` | `ID: arxiv:2610.30753`
- **Pain Point**: Cinematic camera work drives visual storytelling, yet translating abstract directorial intent or reference video styles into collision-free, aesthetically composed executable 3D camera trajectories in dynamic environments remains difficult.
- **Core Method & Insight**: FilmFlow coordinates four specialized agents for 3D virtual cinematography from text prompts or reference videos. A Director agent composes executable camera plans from concurrent atomic camera operations jointly governing translation, rotation, and framing; an Interpreter grounds prompt intent to the scene, a Scout selects candidate initial viewpoints, and a Critic inspects rendered videos to iteratively refine trajectories.
- **Key Results & Positioning**: Alongside the 150-scene CinemaBench suite (750 text tasks and 60 reference-video tasks), FilmFlow achieves top benchmark scores and human preference across all baselines, showing strong spatiotemporal camera coordination.

<a id="CV-257"></a>
### 19. Cinematize from Unreal: Agentic Choreography for Controllable World Simulation (CineU)
- **Metadata**: `2026-10-28` | `arXiv` | [Paper](https://arxiv.org/abs/2610.38468) | `Forward Code->Video (3D/Sim/Game)` · `Unreal Engine (Executable Choreography Code)` | `ID: arxiv:2610.38468`
- **Pain Point**: Purely generative world models hide internal entities and state transitions needed for targeted edits, whereas commercial graphics engines expose explicit executable state at the cost of complex, strongly dependent APIs that LLMs struggle to operate reliably.
- **Core Method & Insight**: Framing Unreal Engine projects as persistent, inspectable code world models, CineU equips agents to synthesize executable and verifiable choreography code. It combines hierarchical task orchestration, cascaded asset retrieval with geometric placement constraints, capability-aligned code synthesis, and multi-stage verification with localized repair, using shared scene and timeline contexts to coordinate entities, actions, cameras, and cuts with dependency-aware selective editing.
- **Key Results & Positioning**: Experiments across scene construction, selective local editing, multi-shot cinematography, and module ablations confirm that engine-specific execution knowledge and feedback are decisive for completion rate and targeted recovery.

<a id="CV-268"></a>
### 20. CrowdDirector: Runtime Orchestration of Crowd Simulation through Natural-Language Directives (CrowdDirector)
- **Metadata**: `2026-11-05` | `arXiv` | [Paper](https://arxiv.org/abs/2611.08763) | `Forward Code->Video (3D/Sim/Game)` · `Unity / Structured Crowd Simulation Directives` | `ID: arxiv:2611.08763`
- **Pain Point**: In real-time virtual crowd simulation, hand-crafted rules lack flexibility for dynamic natural-language directives, while querying an LLM at every simulation step introduces prohibitive latency, cost, and hallucinated invalid actions.
- **Core Method & Insight**: CrowdDirector pairs on-demand LLM directive compilation with real-time graph neural network (GNN) execution. An LLM is invoked only when directives are added or modified, compiling them into structured specifications verified by a Scene Validator against entities and actions actually present in the Unity scene; validated directives remain active while an LLM-guided offline-trained GNN selects per-agent actions and targets at each simulation step for Unity animation and movement rendering.
- **Key Results & Positioning**: Evaluations show the Scene Validator aligns more closely with human feasibility judgments than raw LLM self-checks, and the hybrid controller follows natural-language directives more faithfully than hand-written rules without per-step LLM overhead.

<a id="CV-300"></a>
### 21. CineAct: Interaction-State Agents for Playable, Branching Film Generation (CineAct)
- **Metadata**: `2026-11-23` | `arXiv` | [Paper](https://arxiv.org/abs/2611.30613) | `Hybrid Code->Proxy->Video` · `Executable Code / DSL` | `ID: arxiv:2611.30613`
- **Pain Point**: Open video models generate only short clips, and naive autoregressive continuation from final frames loses off-screen world state and accumulates drift, failing to support goal-grounded interactive films where user choices persist across shots.
- **Core Method & Insight**: CineAct introduces a state-first agentic architecture for playable branching films in which LLM agents handle causal state reasoning while frozen image and video generators act purely as renderers. Before interaction, an Architect agent initializes spatial layouts, cameras, asset banks, and a scene graph; at each turn, the agent infers planned state transitions, synthesizes and strictly verifies the target terminal frame, and invokes a first-to-last-frame video model (FL2V) to render transitions with cross-shot causal persistence.
- **Key Results & Positioning**: On a new multi-space benchmark covering long-horizon step execution and open-intent branch reachability, explicit state modeling improves multi-step consistency by +11.4 automated points and +23.1 human points over pixel baselines, and boosts paired branching success under shared goals by +30.8 points.
