# Playable Game World Synthesis & Executable World Modding

[<- Back to Branch Overview](./README.md) | [Global Taxonomy](../00_taxonomy_and_evolution.md) | [Root Overview](../README_en.md)

This subtopic curates **17** verified papers (2024–2026) in which coding agents synthesize complete playable 2D/2.5D/3D game worlds from natural language or execute deep modifications on industrial game codebases, spanning browser JS/HTML5/Three.js games, interactive AI Town scaffolds, Unity/Unreal Engine 5 pipelines, driving world simulations, and Minecraft/Terraria modding. Across 2024–2026, the line evolved from semi-autonomous planning gardens (**DreamGarden**) and zero-code engine binding (**UniGen**, **AutoUE**) toward audio-visual playtest feedback (**AVR-Agent**), standardized world scaffolds (**World Craft**), multi-scene portal reachability (**MAGIC**), runtime state-injection verification (**GameGen-Verifier**, **PlayCoder**), and experience/RL-driven game development engines (**OpenGame**, **CreativeGame**, **RLHEV**, **GAMEGO**, **Play2Evolve**, **PlayForge**), alongside cross-engine reconstruction (**Code2Games**), autonomous driving conflict simulation (**DriveVerse**), and intervention-depth world modding (**IGMWorld**).

## Quick Comparison Table

| # | Date | Paper | Venue | Code / Engine Medium | Core Breakthrough |
|---:|:---:|:---|:---:|:---|:---|
| 1 | 2024-10-02 | [DreamGarden](#CV-475) | CHI 2025 | Game Engine Code / Iterative Semi-Autonomous Simulation Authoring | Hierarchical LLM action-plan garden supporting user seed prompts, pruning, and UE authoring |
| 2 | 2025-08-01 | [AVR-Agent / AVR-Eval](#CV-056) | arXiv | JavaScript Game & Animation Code + Audio-Visual Feedback | Omni-modal audio-visual recording judge AVR-Eval + multi-agent JS game asset iteration |
| 3 | 2025-09-30 | [UniGen](#CV-499) | arXiv | MLLM-Driven 3D Game Engine Scene & Logic Synthesis | Four-agent zero-code pipeline generating C# scripts, engine bindings, and 3D games (-91.4% dev time) |
| 4 | 2026-01-14 | [World Craft](#CV-083) | arXiv | Interactive 2D/Game World Scaffold | Standardized World Scaffold + World Guild multi-agent builder and reverse-engineered error correction |
| 5 | 2026-03-07 | [AutoUE](#CV-105) | ACL 2026 Findings | Unreal Engine / Blueprints & Code | UE tool-doc RAG suppressing API hallucinations + design-pattern constraints and automated playtesting |
| 6 | 2026-04-20 | [OpenGame](#CV-512) | arXiv | Multi-File Game Engine Codebases + Real-Time Loops | Evolving Template/Debug Game Skills + GameCoder-27B RL and OpenGame-Bench headless evaluation |
| 7 | 2026-04-21 | [PlayCoder](#CV-513) | FSE 2026 | Executable GUI / Interactive Game Code + Runtime Verification | Closed-loop repository-aware GUI/game agent with Play@k metric, PlayEval, and PlayTester |
| 8 | 2026-04-21 | [CreativeGame](#CV-514) | arXiv | Iterative Game Mechanic Code Synthesis | Mechanic-guided planning, lineage-scoped memory, and programmatic proxy rewards for HTML5 evolution |
| 9 | 2026-05-08 | [GameGen-Verifier](#CV-516) | arXiv | Executable Game Code Verification via Runtime State Injection | Parallel keypoint verification via runtime state injection (92.2% accuracy, 16.6x speedup on VeriGame) |
| 10 | 2026-07-13 | [MAGIC](#CV-160) | arXiv | 3D Game Engine / Scene & Transition Scripts | Transition-aware IR + flood-fill reachability checks for multi-scene portals (0.96 F1) |
| 11 | 2026-08-26 | [RLHEV (Agentic Game Dev)](#CV-179) | arXiv | Executable Game-Engine World Specifications | RLHEV post-training combining dense game-engine physical/playability checks with human acceptance |
| 12 | 2026-10-01 | [World Editing (IGMWorld)](#CV-213) | arXiv | Game Engine Modding Code / Executable Worlds | Formalizes "intervention depth" axis via Minecraft/Terraria mods and 110-task IGMBench |
| 13 | 2026-10-02 | [GAMEGO](#CV-218) | arXiv | 3D/4D Scene Programs | Asset-anchored industrial PRD expansion + dynamic compression yielding 55,060 game-dev trajectories |
| 14 | 2026-10-04 | [Code2Games](#CV-220) | arXiv | Blender / Executable Gameplay Code | Shared scene–gameplay mapping building Blender worlds first, then execution-guided UE5 refactoring |
| 15 | 2026-11-24 | [Play2Evolve](#CV-307) | arXiv | Programmatic Slides / Animation Scripts | Three-stage Initialize–Refine–Evolve loop using playfulness feedback to evolve assets and gameplay |
| 16 | 2026-12-10 | [DriveVerse](#CV-576) | arXiv | Agentic Driving World Simulation & Actor Control | VLM subagents + traffic execution layer + multi-view synthesis for closed-loop driving scenarios |
| 17 | 2026-12-22 | [PlayForge](#CV-598) | arXiv | 2D/3D Playable Game Code via Online Test-Time Agent Training | Online test-time PlayRoute (MoE frame selector) and ReWire review-graph topology optimization |

---

## Detailed Paper Entries (Chronological)

<a id="CV-475"></a>
### 1. DreamGarden: A Designer Assistant for Growing Games from a Single Prompt (DreamGarden)
- **Metadata**: `2024-10-02` | `CHI 2025` | [Paper](https://arxiv.org/abs/2410.01791) | `Forward Code->Video (3D/Sim/Game)` · `Game Engine Code / Iterative Semi-Autonomous Simulation Authoring` | `ID: arxiv:2410.01791`
- **Pain Point**: Coding assistants generate isolated code and high-level outlines, yet aligning semi-autonomous planning and code synthesis with human game-design workflows in complex engines like Unreal Engine remains poorly understood.
- **Core Method & Insight**: DreamGarden assists Unreal Engine game development through an LLM-driven planner that decomposes a single high-level user prompt (a dream, memory, or imagined scenario) into a hierarchical action plan distributed across specialized implementation submodules. The interface presents this hierarchy as an interactive "garden" of plans and actions that grows autonomously while allowing creators to steer development via seed prompts, pruning, and iterative feedback.
- **Key Results & Positioning**: Through a user study on Unreal Engine game authoring, DreamGarden surfaces concrete interaction principles for semi-autonomous assistants and open-ended simulation design.

<a id="CV-056"></a>
### 2. Multi-Agent Game Generation and Evaluation via Audio-Visual Recordings (AVR-Agent / AVR-Eval)
- **Metadata**: `2025-08-01` | `arXiv` | [Paper](https://arxiv.org/abs/2508.00632) | [Code/Page](https://github.com/SamsungSAILMontreal/AVR-Eval-Agent) | `Forward Code->Video (3D/Sim/Game)` · `JavaScript Game & Animation Code + Audio-Visual Feedback` | `ID: arxiv:2508.00632`
- **Pain Point**: LLMs can write simple JavaScript games and animations, yet the field lacked automated metrics for interactive multimedia outputs and single-pass codegen struggled to integrate audio, image, and 3D assets cleanly.
- **Core Method & Insight**: The paper introduces both AVR-Eval and AVR-Agent. AVR-Eval feeds paired audio-visual recordings (AVRs) of competing artifacts into an omni-modal model capable of processing text, video, and audio simultaneously, followed by text-model adjudication to detect broken visuals or audio-visual mismatches. AVR-Agent draws from a multimedia asset library (audio, images, 3D models) to synthesize multiple initial JS candidates, selects the top draft via AVR-Eval, and iteratively refines code from omni-modal recording feedback.
- **Key Results & Positioning**: AVR-Agent outperforms single-pass generation in pairwise game and animation win rates, while exposing a key bottleneck: current coding models still struggle to leverage custom art assets and fine-grained AVR feedback effectively compared to human creators.

<a id="CV-499"></a>
### 3. 90% Faster, 100% Code-Free: MLLM-Driven Zero-Code 3D Game Development (UniGen)
- **Metadata**: `2025-09-30` | `arXiv` | [Paper](https://arxiv.org/abs/2509.26161) | [Code/Page](https://github.com/yxwan123/UniGen) | `Forward Code->Video (3D/Sim/Game)` · `MLLM-Driven 3D Game Engine Scene & Logic Synthesis` | `ID: arxiv:2509.26161`
- **Pain Point**: Prior automated game-creation attempts were often limited to 2D games or isolated snippets, required manual integration into engines like Unity or Unreal, and handled interactive game logic and state management poorly.
- **Core Method & Insight**: UniGen introduces a four-agent zero-code framework that compiles natural-language requirements into runnable 3D games: a Planning Agent translates requirements into blueprints and engineered logic specs, a Generation Agent writes executable C# scripts, an Automation Agent performs engine-specific component binding and scene construction, and a Debugging Agent provides conversational real-time error correction.
- **Key Results & Positioning**: Evaluated across three distinct 3D game prototypes, UniGen enables code-free end-to-end creation while reducing overall development time by 91.4%.

<a id="CV-083"></a>
### 4. World Craft: Agentic Framework to Create Visualizable Worlds via Text (World Craft)
- **Metadata**: `2026-01-14` | `arXiv` | [Paper](https://arxiv.org/abs/2601.09150) | [Code/Page](https://github.com/HerzogFL/World-Craft) | `Forward Code->Video (3D/Sim/Game)` · `Interactive 2D/Game World Scaffold` | `ID: arxiv:2601.09150`
- **Pain Point**: Although LLMs enabled generative agent worlds such as AI Town, non-programmer creators still struggled to customize structurally stable, immediately runnable, interactive visual worlds from natural language alone.
- **Core Method & Insight**: World Craft pairs World Scaffold with World Guild. World Scaffold provides a standardized, streamlined interactive game-environment template that lowers engineering overhead for LLM customization, while World Guild orchestrates multiple agents to extract narrative and spatial intent from coarse user prompts and synthesize compliant layouts and assets, reinforced by a reverse-engineered error-correction dataset and multidimensional evaluation suite.
- **Key Results & Positioning**: Extensive experiments show World Craft substantially outperforms commercial coding agents (such as Cursor and Antigravity) and frontier models (such as Qwen3 and Gemini-3-Pro) in scene assembly and narrative alignment.

<a id="CV-105"></a>
### 5. AutoUE: Automated Generation of 3D Games in Unreal Engine via Multi-Agent Systems (AutoUE)
- **Metadata**: `2026-03-07` | `ACL 2026 Findings` | [Paper](https://arxiv.org/abs/2603.07106) | [Code/Page](https://github.com/Pluto156/AutoUE) | `Forward Code->Video (3D/Sim/Game)` · `Unreal Engine / Blueprints & Code` | `ID: arxiv:2603.07106`
- **Pain Point**: End-to-end 3D game creation inside commercial engines requires coordinating model retrieval, scene building, Blueprint and gameplay script synthesis, and runtime playtesting, where LLMs frequently hallucinate engine APIs and tool calls.
- **Core Method & Insight**: AutoUE builds a multi-agent collaborative system for end-to-end Unreal Engine 3D game generation covering asset retrieval, level assembly, gameplay interaction coding, and automated testing. To suppress hallucinations, it integrates Retrieval-Augmented Generation (RAG) over UE tool documentation alongside classic game-design patterns and engine constraints during synthesis, followed by an automated playtesting pipeline executing runtime test commands.
- **Key Results & Positioning**: Evaluated on a dedicated game-generation benchmark, AutoUE validates end-to-end playable 3D game synthesis in Unreal Engine and isolates the gains from documentation RAG, design constraints, and automated playtesting.

<a id="CV-512"></a>
### 6. OpenGame: Open Agentic Coding for Games (OpenGame)
- **Metadata**: `2026-04-20` | `arXiv` | [Paper](https://arxiv.org/abs/2604.18394) | `Forward Code->Video (3D/Sim/Game)` · `Multi-File Game Engine Codebases + Real-Time Loops` | `ID: arxiv:2604.18394`
- **Pain Point**: While coding agents solve isolated programming problems, building a full playable game requires coordinating multi-file architectures, real-time loops, and tightly coupled engine state, causing standard agents to fail via cross-file inconsistencies and broken scene wiring.
- **Core Method & Insight**: OpenGame introduces an open-source agentic framework for end-to-end web game generation centered on Game Skill—combining a Template Skill that grows reusable project skeletons from experience with a Debug Skill maintaining a living protocol of verified integration fixes—powered by GameCoder-27B, trained via continual pre-training, supervised fine-tuning, and execution-grounded RL. It also introduces OpenGame-Bench using headless browser execution and VLM judging across Build Health, Visual Usability, and Intent Alignment.
- **Key Results & Positioning**: Evaluated across 150 diverse game prompts, OpenGame establishes a state-of-the-art open baseline for multi-file interactive web game synthesis.

<a id="CV-513"></a>
### 7. PlayCoder: Making LLM-Generated GUI Code Playable (PlayCoder)
- **Metadata**: `2026-04-21` | `FSE 2026` | [Paper](https://arxiv.org/abs/2604.19742) | `Forward Code->Video (3D/Sim/Game)` · `Executable GUI / Interactive Game Code + Runtime Verification` | `ID: arxiv:2604.19742`
- **Pain Point**: Conventional unit-test benchmarks miss interactive, event-driven failures in LLM-generated GUI and game code, where 10 leading code LLMs achieve high compilation rates yet near-zero end-to-end playability (`Play@3`).
- **Core Method & Insight**: The authors introduce PlayEval (a repository-aware benchmark of 43 multilingual GUI applications in Python, TypeScript, and JavaScript), the `Play@k` metric, and PlayTester, an LLM agent that executes task-oriented GUI playthroughs to catch logic violations. Building on this loop, PlayCoder deploys a multi-agent, repository-aware generate–evaluate–repair architecture that uncovers silent logic bugs missed by static checks and applies targeted edits.
- **Key Results & Positioning**: PlayCoder raises performance across both open- and closed-source backbones, reaching up to 38.1% `Exec@3` and 20.3% `Play@3` on PlayEval.

<a id="CV-514"></a>
### 8. CreativeGame:Toward Mechanic-Aware Creative Game Generation (CreativeGame)
- **Metadata**: `2026-04-21` | `arXiv` | [Paper](https://arxiv.org/abs/2604.19926) | `Forward Code->Video (3D/Sim/Game)` · `Iterative Game Mechanic Code Synthesis` | `ID: arxiv:2604.19926`
- **Pain Point**: Single-shot HTML5 game generation produces brittle runtime behavior and treats gameplay mechanics merely as post-hoc text descriptions, while subjective LLM creativity scores fail to provide reliable multi-generation optimization signals.
- **Core Method & Insight**: CreativeGame implements a 6,181-line multi-agent Python system for iterative HTML5 game evolution around four coupled mechanisms: programmatic proxy rewards rather than pure LLM judging, lineage-scoped memory for cross-version experience accumulation, runtime validation integrated into both repair and reward, and a mechanic-guided planning loop converting retrieved knowledge from a 774-entry mechanic archive into explicit mechanic plans prior to coding.
- **Key Results & Positioning**: Across 71 stored lineages and 88 saved nodes—including an analyzed 4-generation lineage—CreativeGame demonstrates interpretable version-to-version mechanic innovation grounded in explicit lineage inspection tools.

<a id="CV-516"></a>
### 9. GameGen-Verifier: Parallel Keypoint-Based Verification for LLM-Generated Games via Runtime State Injection (GameGen-Verifier)
- **Metadata**: `2026-05-08` | `arXiv` | [Paper](https://arxiv.org/abs/2605.07442) | `Forward Code->Video (3D/Sim/Game)` · `Executable Game Code Verification via Runtime State Injection` | `ID: arxiv:2605.07442`
- **Pain Point**: Verifying LLM-generated games through open-ended Agent-as-a-Verifier gameplay is reachability-bound, slow, low-coverage, and confounded by the verifier agent's own gaming skill, letting subtle state or phase-transition bugs go undetected.
- **Core Method & Insight**: GameGen-Verifier decomposes a game specification into independent verifiable keypoints and executes them in parallel via GGV-Harness (providing concurrency, runtime isolation, and fault recovery). Each unit directly patches the game runtime into a target state via state injection, runs a bounded interaction sequence, and checks keypoint assertions against the resulting state.
- **Key Results & Positioning**: On VeriGame (100 games across seven genres), GameGen-Verifier achieves up to 92.2% agreement with human judgments—compared to 58.8% for a coverage-enforced Agent-as-a-Verifier baseline—while speeding up wall-clock verification by up to 16.6x.

<a id="CV-160"></a>
### 10. MAGIC: Transition-Aware Generation of Navigable Multi-Scene Game Worlds with Large Language Models (MAGIC)
- **Metadata**: `2026-07-13` | `arXiv` | [Paper](https://arxiv.org/abs/2607.11594) | [Code/Page](https://github.com/sereneee1201/MAGIC) | `Forward Code->Video (3D/Sim/Game)` · `3D Game Engine / Scene & Transition Scripts` | `ID: arxiv:2607.11594`
- **Pain Point**: Multi-scene progression via portals is central to 3D games, yet existing LLM scene generators synthesize isolated single rooms whose naive composition breaks cross-scene portal alignment, indoor navigability after furniture placement, and transition script execution.
- **Core Method & Insight**: MAGIC implements a four-stage prompt-to-project pipeline: it first plans a shared transition-aware intermediate representation (IR) locking portal endpoints across scenes, refines individual scenes under a flood-fill reachability validator, generates synchronized scene and transition scripts, and compiles a unified executable project alongside a transition-evaluating agent that triggers portals during live playtesting.
- **Key Results & Positioning**: Across a new 100-case multi-scene benchmark, MAGIC achieves 100% executable project generation and 0.99 precision, 0.95 recall, and 0.96 F1 on end-to-end transition verification, substantially surpassing LLM baselines and Holodeck.

<a id="CV-179"></a>
### 11. Agentic Game Development as a Verifiable Trajectory Data Engine for Scaling World Models (RLHEV (Agentic Game Dev))
- **Metadata**: `2026-08-26` | `arXiv` | [Paper](https://arxiv.org/abs/2608.25518) | `Forward Code->Video (3D/Sim/Game)` · `Executable Game-Engine World Specifications` | `ID: arxiv:2608.25518`
- **Pain Point**: Scaling world models solely via internet video and compute is sample-inefficient, while spatial generation has relied on noisy CLIP-style proxies rather than compiler-grade verifiable RL environments.
- **Core Method & Insight**: This paper frames agentic game development as a verifiable reward and long-horizon trajectory engine for world models: scenes authored as executable game-engine specifications yield millisecond-fast deterministic checks for collision, physics, navigability, and bounded playability, while developer acceptance provides a global quality signal. The authors propose Reinforcement Learning with Human-Engine Verification (RLHEV) to fuse dense deterministic engine checks with implicit human acceptance feedback during post-training.
- **Key Results & Positioning**: RLHEV establishes a methodological bridge between executable 3D game engineering and scalable, verifiable RL post-training for next-generation world models.

<a id="CV-213"></a>
### 12. World Editing: Intervening on Executable Worlds at Increasing Depth (World Editing (IGMWorld))
- **Metadata**: `2026-10-01` | `arXiv` | [Paper](https://arxiv.org/abs/2610.02331) | [Code/Page](https://vinesmsuic.github.io/IGMWorld/) | `Forward Code->Video (3D/Sim/Game)` · `Game Engine Modding Code / Executable Worlds` | `ID: arxiv:2610.02331`
- **Pain Point**: Interactive world models increasingly generate worlds from scratch, yet controlled, targeted intervention on existing executable worlds—preserving invariant properties while altering specific mechanics—remained unformalized and unmeasured.
- **Core Method & Insight**: The authors formalize world editing along an axis of increasing "intervention depth" across four coupled tiers (attribute, entity, dynamics, and system) via industrial game modding in Minecraft and Terraria. They introduce IGMWorld and IGMBench (110 tasks with over 1,100 executable state and behavior criteria), grading mods across deterministic compilation/runtime checks, target behavior, non-target preservation, and visual consistency.
- **Key Results & Positioning**: The strongest coding agent reaches 78.2% strict task-level pass rate (94.8% criterion-level), yet reliability drops monotonically with intervention depth; most failures compile cleanly but violate runtime behavior, and joint visual pass rates stay below 50% across all configurations.

<a id="CV-218"></a>
### 13. GAMEGO: Training Game-Dev Agents with Synthetic Trajectories Anchored in Real-World Assets (GAMEGO)
- **Metadata**: `2026-10-02` | `arXiv` | [Paper](https://arxiv.org/abs/2610.06910) | [Code/Page](https://github.com/Haoyue-Yang/GameGo) | `Forward Code->Video (3D/Sim/Game)` · `3D/4D Scene Programs` | `ID: arxiv:2610.06910`
- **Pain Point**: Driving coding agents directly from sparse game ideas forces underdetermined assumptions, yielding broken core loops, fragmented level progression, and rough visuals.
- **Core Method & Insight**: GAMEGO introduces a scalable synthetic trajectory pipeline anchored in real art assets that systematically expands brief game seeds into industrial Product Requirements Documents (PRDs) while applying task-adaptive dynamic compression to preserve hard gameplay constraints without stifling creativity. Using this pipeline, the authors construct GameGoData (55,060 development trajectories across 2D, 2.5D, and 3D games) and GameGoBench (124 diverse test tasks), and train GameGoCoder.
- **Key Results & Positioning**: Across multiple game-dev benchmarks, GameGoCoder outperforms similarly sized baselines and matches proprietary frontier models, validating PRD-anchored trajectory synthesis at scale.

<a id="CV-220"></a>
### 14. Code2Games: Enabling Coding Agents for Gaming World Generation (Code2Games)
- **Metadata**: `2026-10-04` | `arXiv` | [Paper](https://arxiv.org/abs/2610.05033) | [Code/Page](https://github.com/AIGeeksGroup/Code2Games) | `Forward Code->Video (3D/Sim/Game)` · `Blender / Executable Gameplay Code` | `ID: arxiv:2610.05033`
- **Pain Point**: Generating playable worlds from language requires jointly reasoning over scene structure, spatial layout, gameplay goals, interactive entities, and executable logic, causing cross-component and cross-engine mismatches when transferring generated assets.
- **Core Method & Insight**: Code2Games first synthesizes a base Blender world through a shared scene–gameplay representation with persistent element correspondence covering scene parsing, gameplay planning, constrained world construction, and engine customization. It then adapts the world into Unreal Engine 5 via an execution-guided reconstruction pipeline using compiler diagnostics, runtime signals, and playtest feedback to repair cross-engine discrepancies.
- **Key Results & Positioning**: Evaluated on the newly introduced GameCode4D benchmark (10 tiered-complexity prompts graded across visual quality, interaction fidelity, multimodal outputs, and playable quality), Code2Games consistently outperforms direct coding and prior baselines both before and after UE5 adaptation.

<a id="CV-307"></a>
### 15. Playfulness as Feedback for Agentic Game Development (Play2Evolve)
- **Metadata**: `2026-11-24` | `arXiv` | [Paper](https://arxiv.org/abs/2611.33457) | [Code/Page](https://github.com/showlab/Play2Evolve) | `Forward Code->Video (3D/Sim/Game)` · `Programmatic Slides / Animation Scripts` | `ID: arxiv:2611.33457`
- **Pain Point**: Coding agents can produce games that compile and run without actually being fun—frequently suffering from fragile core mechanics, bland visual assets, and shallow progression.
- **Core Method & Insight**: Play2Evolve establishes a three-stage recursive framework (Initialization, Refinement, and Evolution) that explicitly models "playfulness" as an agentic feedback signal. Through autonomous playtesting, the agent diagnoses functional bugs, visual presentation issues, and gameplay monotony to drive targeted repairs and propose new mechanics and aesthetic upgrades, combining video generation models with code to craft cohesive static and animated game assets.
- **Key Results & Positioning**: Play2Evolve achieves SOTA 60.05 on GameCraft-Bench—surpassing Initialization (50.81) and Play2Code (52.46)—while raising human overall quality scores to 3.67 (vs. 2.38 and 2.43).

<a id="CV-576"></a>
### 16. DriveVerse: Agentic Driving World Modeling for Generation, Simulation and Evaluation (DriveVerse)
- **Metadata**: `2026-12-10` | `arXiv` | [Paper](https://arxiv.org/abs/2612.17071) | `Forward Code->Video (3D/Sim/Game)` · `Agentic Driving World Simulation & Actor Control` | `ID: arxiv:2612.17071`
- **Pain Point**: Controllable driving video generators synthesize high-fidelity views, yet traffic events and agent behaviors remain statically encoded in externally supplied layouts and trajectories rather than emerging autonomously during closed-loop simulation.
- **Core Method & Insight**: DriveVerse builds an agentic driving world model around a shared harness integrating VLM subagents, a traffic execution layer, and a controllable multi-view video generator. An inner interaction loop couples event composition, online actor control, state updates, and multi-view rendering, while an outer refinement loop uses reference-grounded solvability evaluation and experience memory to iteratively harden scenario construction.
- **Key Results & Positioning**: Using this pipeline, the authors construct the DriveVerse Benchmark of 90 Waymo-grounded compound traffic conflict scenarios (each with a verified reference rollout); across 720 closed-loop rollouts, eight driving-policy configurations achieve only 20–50% success, exposing major robustness gaps.

<a id="CV-598"></a>
### 17. PlayForge: Test-Time Training of Multimodal Agents for End-to-End Game Creation (PlayForge)
- **Metadata**: `2026-12-22` | `arXiv` | [Paper](https://arxiv.org/abs/2612.40781) | `Forward Code->Video (3D/Sim/Game)` · `2D/3D Playable Game Code via Online Test-Time Agent Training` | `ID: arxiv:2612.40781`
- **Pain Point**: On unseen 2D/3D games, frozen prompt-driven coding loops burn excessive tokens scanning long playtest videos for transient visual bugs and frequently break working features during blind multi-round repair.
- **Core Method & Insight**: PlayForge introduces online test-time training for end-to-end game creation atop a play-guided initial build. PlayRoute performs online MoE router training on a 3B-active local selector (updating just 0.06% of gating weights from agent inspection traces) to isolate diagnostic frames, while ReWire runs replay-rewarded topology optimization over a learnable attributed review graph, adapting modality connections, preservation directives, and local Python tools without feature regression.
- **Key Results & Positioning**: Across GameCraft-Bench, retrieval logs, multiple LLM backbones, and 3D tasks with GPT-6.2-Astra, PlayForge outperforms multi-round unguided coding baselines in a single verification pass while cutting acceptance verification tokens by 27.5% and multimodal verification traffic by 20.3%.
