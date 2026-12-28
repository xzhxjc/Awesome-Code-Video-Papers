# 3D/4D Executable Worlds, Physics Solvers & Game Development Benchmarks

[<- Back to Branch Overview](./README.md)

This subfile curates **23 benchmarks** evaluating **executable 3D/4D world construction, graphics physics solvers, interactive XR applications, 3D anomaly auditing, and 2D/3D game development or black-box replication** (`2026-02` to `2026-12`, ordered ascending by publication date). Compared with 2D animation suites, 3D and game benchmarks confront subtler "black-box canvas" and "runtime state violation" failures—programs may render cleanly while silently violating conservation laws, collision channels, asynchronous sensor lifecycles, or tick-level gameplay rules. Consequently, 2026 saw rapid convergence on highly engineered runtime verification families: **engine conservation-law residuals and hidden interaction assertions** (PhysCodeBench, WorldSolver, 3DSceneBench, VoxelCodeBench), **mutation-hardened browser/engine runtime probes and cross-system integration checks** (WorldCoder-Bench, GameLogicBench, WorldBench, GRACE-Bench), **full-lifecycle game engineering, active world auditing, and multi-turn evolving requirement suites** (GameDevBench, SWE-Game, GameCraft-Bench, WorldAuditBench, 3D GameDev Arena, GameAtlas, Frontier3DBench, VibePrevisBench, GenXR-Bench, GameEvoBench, 3DGameAgentBench), and **interactive-play black-box replication and standalone game-playing program synthesis** (GameReplica, Coding4Games, GameRecreationBench).

## Quick Comparison Overview

| # | Date | Short Name & Anchor | Code Stack / Medium | Benchmark Scale | Core Evaluation Protocol | Key Bottleneck Finding |
|---:|---|---|---|---|---|---|
| 1 | 2026-02-11 | [GameDevBench](#CV-094) | Game engine codebases + video | 333 tutorial-derived tasks | Functional tests + image/video feedback ablation | Best 53.8%; 2D graphics tasks drop to 33.0% |
| 2 | 2026-04-02 | [VoxelCodeBench](#CV-510) | Unreal Engine API voxel code | 3 spatial reasoning dimensions | UE execution + automated & human metrics | Executable code far easier than spatial accuracy |
| 3 | 2026-04-26 | [PhysCodeBench](#CV-125) | Python physics simulation code | 1,200 expert samples (4 domains) | PhysCodeEval conservation residuals + assertions | Best baseline 23.8% assertions; SMRF hits 70.6% |
| 4 | 2026-06-01 | [WorldCoder-Bench](#CV-145) | Three.js browser 3D worlds | 2,026 tasks (with .glb assets) | StateProbe mutation-hardened contracts + ROI/TEM | Top core coverage 27.8%; state schema drift |
| 5 | 2026-06-16 | [GameCraft-Bench](#CV-522) | Godot end-to-end games | 140 tasks across 15 game families | Replay demonstrations + rubric multimodal judge | Strongest agent 41.46%; weak completeness/UI |
| 6 | 2026-09-15 | [GameReplica](#CV-189) | Web games HTML/CSS/JS | 125 instances (25 games x 5 tiers) | Action-screenshot exploration + rule/impl/visual | Visual high, rules low; L1->L5 drops 33%-63% |
| 7 | 2026-09-18 | [GameLogicBench](#CV-190) | Godot gameplay logic code | 72 tasks / 403 scenes / 1,451 tests | Per-tick rule assertions + mutant rejection | Best 52.78%; repo-level tasks degrade sharply |
| 8 | 2026-09-27 | [SWE-Game](#CV-200) | Godot / Unity 2D/3D games | 247 tasks (41 reference games) | Shared engine instrumentation + visual rubric | Build tasks <60/100; exec checks 92.59% acc |
| 9 | 2026-09-30 | [WorldAuditBench](#CV-546) | UE5 / Three.js 3D worlds | 213 anomaly tasks / 13 scenes | Active navigation + visual anomaly validation | Agents score 6.6%-42.3% vs. 83.4% human |
| 10 | 2026-10-06 | [WorldSolver](#CV-222) | Graphics physics solver code | 168 tasks (61 classic papers) | Fixed scene harness + exec/visual/physics tiers | Top composite 48.7% (GPT-5.6-Sol) |
| 11 | 2026-10-07 | [WorldBench](#CV-223) | Three.js 3D voxel worlds | 10 biomes + physics + day/season | Free-roam navigation + clock + code-pixel cross | Code vs. vision judges diverge 32%; -1/3 bias |
| 12 | 2026-10-10 | [ExeWorldBench](#CV-228) | Executable 3D code worlds | 3-stage mechanism/comp/intent | Joint world understanding + physics execution | Exposes gaps in causal mechanism composition |
| 13 | 2026-10-21 | [GenXR-Bench](#CV-246) | Interactive 3D/XR app code | 112 expert tasks (gen/feat/fix) | Scripted + adaptive interaction + dual asserts | 96.5% hardware agreement; max Pass@1 50.9% |
| 14 | 2026-11-06 | [Frontier3DBench](#CV-269) | Object / scene / open world | 145 tasks (9 classes x 3 tiers) | Joint appearance, structure & behavior checks | Top 66.02; clearance 20.82 vs. local mech 83.08 |
| 15 | 2026-11-11 | [VibePrevisBench](#CV-278) | Blender 4D greybox previs | 242 tasks (4 input modalities) | 9-dim hidden ground-truth check + VLM screen | Agents inspect renders yet fail to fix errors |
| 16 | 2026-11-18 | [3D GameDev Arena](#CV-291) | Three.js / WebGL long-horizon | 108 scratch tasks (14 genres) | Spec checks + QA playtest + blind Elo arena | ~1,000 calls avg; spec pass != fun gameplay |
| 17 | 2026-11-24 | [Coding4Games](#CV-302) | Visual play -> standalone bot | 15 modern multi-genre games | Train-test split (frozen LLM-free runtime bot) | Beats GUI baseline on 13/15; humans win 10/15 |
| 18 | 2026-11-26 | [GameAtlas](#CV-318) | Game pipeline visual/spatial | 91 isolated tasks (8 stages) | Expert executable spatial assertions (no LLM) | Top rises 55.95->69.10 across retries |
| 19 | 2026-11-30 | [GameRecreationBench](#CV-345) | Interactive play -> Godot | 100 OSS games (48 3D) | Sourceless play + dual-video rubric judge | Max 55.12/100; explores <=25% of game content |
| 20 | 2026-12-16 | [3DSceneBench](#CV-411) | Whole-room 3D physics sim | 49 rooms / 14,219 objs / 36,871 tests | Single world tested across multi-activity tasks | Visual 79.3 vs. functional 42.1; ~1/4 pass all |
| 21 | 2026-12-17 | [GameEvoBench](#CV-578) | Godot multi-turn evolving specs | 360 multi-turn tasks (3-9 stages) | Stagewise validators + VLM gameplay checks | Frontier models drift across requirement edits |
| 22 | 2026-12-21 | [GRACE-Bench](#CV-589) | Godot 2D multi-system projects | 60 tasks / 1,268 checks (3 layers) | Gate, behavior & cross-system integration layers | Best 70.0%; 31.7% fail integration after gates |
| 23 | 2026-12-24 | [3DGameAgentBench](#CV-608) | Three.js/WebGL evolving specs | 65 browser 3D games / 529 requests | History-conditioned regression & rule-change tests | 25/53 final-turn passers fail earlier rules |

---

## Detailed Paper Analyses

<a id="CV-094"></a>
### 1. GameDevBench: Evaluating Agentic Capabilities Through Game Development (GameDevBench)
- **Metadata**: `2026-02-11` | `ICML 2026` | [Paper](https://arxiv.org/abs/2602.11103) | [Code/Page](https://github.com/waynchi/gamedevbench) | `Cross-Cutting (Survey / Benchmark)` · `Game Engine Codebases + Video Feedback` | `ID: arxiv:2602.11103`
- **Pain Point**: Pure software engineering benchmarks such as SWE-bench test text-only code edits, lacking an agentic testbed that requires navigating large game codebases while manipulating shaders, sprites, animations, and visual scene nodes.
- **Core Method & Insight**: GameDevBench is the first agentic benchmark for full-stack game development, curating 333 tasks from web and video tutorials spanning gameplay mechanics, 2D/3D graphics, and animation assets. Reference solutions average over three times as many code lines and modified files as prior software benchmarks, forcing agents to coordinate scripts and scene trees jointly. The authors also introduce simple image-screenshot and video-recording visual feedback loops to quantify how runtime visual inspection improves debugging and task completion.
- **Key Results & Positioning**: The strongest agent configuration solves only 53.8% of tasks, with success falling from 51.4% on gameplay tasks to 33.0% on 2D graphics as multimodal complexity rises; adding visual feedback lifts GPT-5.4 from 41.1% to 52.0%.

<a id="CV-510"></a>
### 2. VoxelCodeBench: Benchmarking 3D World Modeling Through Code Generation (VoxelCodeBench)
- **Metadata**: `2026-04-02` | `arXiv` | [Paper](https://arxiv.org/abs/2604.02580) | `Cross-Cutting (Survey / Benchmark)` · `Unreal Engine API-Driven 3D World Code Generation Benchmark` | `ID: arxiv:2604.02580`
- **Pain Point**: Evaluating code generation models for 3D spatial reasoning requires executing generated programs inside realistic 3D environments and judging structural outcomes rather than surface-level syntax correctness.
- **Core Method & Insight**: The paper introduces the VoxelCode platform, coupling natural-language task specifications, API-driven code execution inside Unreal Engine, and a unified pipeline supporting both automated metrics and human assessment. Built on top of this infrastructure, VoxelCodeBench evaluates voxel manipulation tasks across three reasoning dimensions: symbolic interpretation, geometric construction, and artistic composition.
- **Key Results & Positioning**: Benchmarking leading code generation models shows that emitting executable code is substantially easier than producing spatially accurate 3D outputs, with geometric construction and multi-object composition remaining especially difficult.

<a id="CV-125"></a>
### 3. PhysCodeBench: Benchmarking Physics-Aware Symbolic Simulation of 3D Scenes via Self-Corrective Multi-Agent Refinement (PhysCodeBench)
- **Metadata**: `2026-04-26` | `arXiv` | [Paper](https://arxiv.org/abs/2604.23580) | `Cross-Cutting (Survey / Benchmark)` · `Python / Physics Simulation Code` | `ID: arxiv:2604.23580`
- **Pain Point**: When LLMs translate natural-language physics scenarios into executable 3D simulation code, they frequently emit syntactically valid programs that render plausibly yet violate underlying physical laws, escaping execution-rate and visual-similarity checks.
- **Core Method & Insight**: PhysCodeBench curates 1,200 expert-validated simulation tasks across four physics domains alongside the PhysCodeEval suite. Moving beyond compile checks and visual appearance, PhysCodeEval inspects internal engine states using energy/momentum conservation-law residuals and expert-written physical assertions, while supporting cross-engine evaluation to decouple physical reasoning from engine-specific API fluency. The authors also propose the SMRF reference framework, decoupling targeted physics correction from initial code generation via specialized agents.
- **Key Results & Positioning**: Targeted physics refinement—rather than generic iterative retries—drives physical accuracy: SMRF raises physics assertion pass rates to 70.6%, nearly triple the best closed-source baseline (23.8%), and preserves gains across engines.

<a id="CV-145"></a>
### 4. WorldCoder-Bench: Benchmarking Physically Grounded 3D World Synthesis (WorldCoder-Bench)
- **Metadata**: `2026-06-01` | `NeurIPS 2026` | [Paper](https://arxiv.org/abs/2606.01869) | [Code/Page](https://github.com/shuolucs/WorldCoder-Bench) | `Cross-Cutting (Survey / Benchmark)` · `Three.js / Browser-Native Executable 3D Worlds` | `ID: arxiv:2606.01869`
- **Pain Point**: Browser-native Three.js 3D worlds encapsulate assets, physics constraints, and interaction logic inside opaque `<canvas>` runtimes, so screenshot- or DOM-based web benchmarks cannot tell whether hidden dynamics stay synchronized with UI controls.
- **Core Method & Insight**: WorldCoder-Bench collects 2,026 expert-curated tasks across simulation, rendering, and application scenarios, supporting optional `.glb` assets and hidden behavioral contracts. Its browser-grounded protocol StateProbe actively injects interactions in live runs to check mutation-hardened runtime state and transition contracts, complemented by two economic utility metrics—Return on Automation and Time Efficiency Multiplier—capturing quality-adjusted cost and latency tradeoffs.
- **Key Results & Positioning**: Across nine models on the core set, maximum verified coverage reaches only 27.8% (19.9% max across five models on the robustness split), driven primarily by state-schema drift and broken interaction chains rather than missing objects.

<a id="CV-522"></a>
### 5. GameCraft-Bench: Can Agents Build Playable Games End-to-End in a Real Game Engine? (GameCraft-Bench)
- **Metadata**: `2026-06-16` | `arXiv` | [Paper](https://arxiv.org/abs/2606.17861) | [Code/Page](https://tongxuluo.github.io/gamecraft-bench-website) | `Cross-Cutting (Survey / Benchmark)` · `End-to-End Game Engine Coding Benchmark` | `ID: arxiv:2606.17861`
- **Pain Point**: End-to-end game generation inside real engines requires scripts, scenes, assets, rendering, and runtime interactions to cohere under player input, yet prior evaluations lacked joint verification of engine grounding, artifact completeness, and interactive gameplay.
- **Core Method & Insight**: The paper formalizes end-to-end game generation around three desiderata—Engine Grounding, Artifact Completeness, and Interactive Verification—and introduces an interaction-grounded evaluation framework combining replayed gameplay demonstrations with rubric-guided multimodal judging. Instantiated as GameCraft-Bench, the benchmark spans 140 Godot tasks across 15 game families.
- **Key Results & Positioning**: Frontier coding agents remain far from reliable end-to-end game authoring: the strongest agent achieves only 41.46% and most score below 40%, typically implementing recognizable mechanics while failing on content completeness, functional visual feedback, and coherent presentation.

<a id="CV-189"></a>
### 6. GameReplica: A Benchmark for Black-Box Visual Game Replication by Vision-Language Agents (GameReplica)
- **Metadata**: `2026-09-15` | `arXiv` | [Paper](https://arxiv.org/abs/2609.22308) | [Code/Page](https://qqqqqqby.github.io/GameReplica/) | `Cross-Cutting (Survey / Benchmark)` · `HTML / CSS / JS / Motion Graphics Code` | `ID: arxiv:2609.22308`
- **Pain Point**: Most coding-agent benchmarks supply detailed written specifications, leaving untested whether agents can infer mechanics solely through black-box interactive play when rules are undocumented and replicate the game in executable code.
- **Core Method & Insight**: GameReplica spans 25 web games across five core mechanic families, each with five difficulty tiers totaling 125 instances. Inside isolated containers, vision-language agents interact with the target game solely through an action-screenshot interface, alternating between active exploration, code synthesis, and self-testing to deliver both a standalone playable web replica and an explicit rule sheet. Ground-truth evaluation decomposes scores into rule consistency, implementation consistency, and visual fidelity.
- **Key Results & Positioning**: Across six models and five runtimes, Claude Opus 4.8 leads at 71.6% while others score 4.0%-43.0%; all models score highest on visuals and lowest on rules, weaker models drop 33%-63% from L1 to L5, and most failures originate during pre-coding exploration.

<a id="CV-190"></a>
### 7. GameLogicBench: Evaluating Coding Agents on Runtime Game Logic with Tick-Level State Assertions (GameLogicBench)
- **Metadata**: `2026-09-18` | `arXiv` | [Paper](https://arxiv.org/abs/2609.21562) | [Code/Page](https://github.com/NJU-LINK/GameLogicBench) | `Cross-Cutting (Survey / Benchmark)` · `Godot Executable Gameplay Logic Code` | `ID: arxiv:2609.21562`
- **Pain Point**: Games can violate collision, scoring, or cooldown rules mid-run while still ending in valid terminal states, causing video-only judges or fixed-trajectory replay benchmarks to miss pervasive runtime logic bugs.
- **Core Method & Insight**: Built on real Godot projects, GameLogicBench defines 72 gameplay-logic tasks spanning isolated mechanics, multi-system interactions, and repository-level features, instantiated across 403 authored scenarios and seeded variants into 1,451 reproducible test cases. Automated evaluators enforce gameplay assertions on every simulation tick and validate tests via mutant rejection—ensuring test suites accept diverse valid implementations while rejecting faulty variants missing any required behavior.
- **Key Results & Positioning**: Across 20 model-harness combinations, the best solves only 52.78%, all 12 models under Claude Code degrade on larger repo-level tasks, and most failing submissions run cleanly yet contain rule bugs; experiments also show disabling mutant validation or enabling internet leakage severely compromises evaluation integrity.

<a id="CV-200"></a>
### 8. SWE-Game: Can Coding Agents Build the Games We Want? (SWE-Game)
- **Metadata**: `2026-09-27` | `arXiv` | [Paper](https://arxiv.org/abs/2609.33678) | [Code/Page](https://github.com/Charly-chan/SWE-Game) | `Cross-Cutting (Survey / Benchmark)` · `Godot / Unity Executable 2D/3D Games` | `ID: arxiv:2609.33678`
- **Pain Point**: Real game engineering spans brief-to-game creation, spec implementation, skeleton completion, bug fixing, and cross-engine porting, yet prior benchmarks lacked full-lifecycle coverage and unified dynamic instrumentation across independent agent builds.
- **Core Method & Insight**: Derived from 41 executable Godot reference games across 13 genres, SWE-Game comprises 247 tasks across five workflows: brief-to-game, design-doc implementation, skeleton completion, 83 injected-bug repairs, and Godot-to-Unity porting. A shared instrumentation interface allows test drivers and probes to drive arbitrary independent builds and inspect internal engine states, combining state assertions, certified input replays, and agent-authored functional demos with a dedicated visual rubric.
- **Key Results & Positioning**: Among six models, Opus5 leads every task family yet scores below 60/100 on all three creation tasks (50.38 on Brief-to-Game); on human-annotated validation, executable checks achieve 92.59% balanced accuracy (vs. 78.41% for video VLM judges) and the visual rubric correlates at 0.829 with humans.

<a id="CV-546"></a>
### 9. WorldAuditBench: Interactive 3D World Auditing with Multimodal Agents (WorldAuditBench)
- **Metadata**: `2026-09-30` | `arXiv` | [Paper](https://arxiv.org/abs/2609.40325) | `Cross-Cutting (Survey / Benchmark)` · `Interactive 3D World Physics/Geometry Anomaly Auditing` | `ID: arxiv:2609.40325`
- **Pain Point**: Auditing interactive 3D worlds for defects such as floating objects, traversable walls, or context-inconsistent assets requires tightly coupling active navigation with multimodal visual reasoning—a coupling rarely tested in prior 3D benchmarks.
- **Core Method & Insight**: WorldAuditBench introduces 213 anomaly tasks across 13 environments built in Unreal Engine 5 and Three.js, spanning five anomaly families. Five frontier models are evaluated under fixed exploration budgets across two paradigms: VLA-based exploration followed by VLM anomaly identification, and end-to-end VLM agents directly coupling visual reasoning with action selection.
- **Key Results & Positioning**: Across evaluated models and paradigms, success rates range from only 6.6% to 42.3%—far below the 83.4% human baseline—highlighting severe bottlenecks in systematic evidence gathering and spatial-physical validation during 3D exploration.

<a id="CV-222"></a>
### 10. WorldSolver: Can LLM Agents Simulate the Physical Dynamics via Solver Generation? (WorldSolver)
- **Metadata**: `2026-10-06` | `arXiv` | [Paper](https://arxiv.org/abs/2610.08720) | [Code/Page](https://github.com/sirujiang/WorldSolver) | `Cross-Cutting (Survey / Benchmark)` · `Python / Physics Simulation Code` | `ID: arxiv:2610.08720`
- **Pain Point**: High-fidelity simulation for embodied AI, games, and film relies on numerical physics solvers combining physical modeling, differential-equation derivation, and numerical engineering—an area largely untouched by general coding benchmarks.
- **Core Method & Insight**: WorldSolver extracts 168 simulation tasks across seven physics domains from 61 classic computer graphics papers. Each task provides fixed scene and rendering scaffolding so agents focus strictly on completing the core physics solver governing temporal evolution, evaluated across three progressive tiers: execution checks (crash-free stability), visual fidelity (reproducing target phenomena), and physical plausibility (law-grounded trajectory accuracy).
- **Key Results & Positioning**: Even generating crash-free numerical solvers proves difficult for frontier agents, and jointly achieving visual fidelity and physical validity is harder still—leading agents GPT-5.6-Sol and Claude-Opus-5 reach only 48.7% and 46.7% composite scores.

<a id="CV-223"></a>
### 11. WorldBench: Evaluating LLMs on Three.js Voxel World Generation (WorldBench)
- **Metadata**: `2026-10-07` | `arXiv` | [Paper](https://arxiv.org/abs/2610.10622) | [Code/Page](https://github.com/KrishBakshi/worldbench) | `Cross-Cutting (Survey / Benchmark)` · `Three.js Executable 3D Voxel Worlds` | `ID: arxiv:2610.10622`
- **Pain Point**: When evaluating open-ended Three.js 3D worlds, static-screenshot VLM judges miss close-up local details while code-only LLM judges are easily fooled by dead code written to files without rendering—creating a 32% disagreement gap.
- **Core Method & Insight**: Built around a Three.js floating voxel island prompt featuring 10 biomes, physics, and day/night/season cycles, WorldBench introduces a dual-channel vision-code cross-verification judge. The judge manipulates the world clock, captures orbital views, dispatches a navigating agent for close-up biome inspection, and cross-checks observed pixels against source code; neither channel stands alone—code citations must exist in source and visual claims must pass pixel-level metrics, calibrated via feature-deletion mutation tests.
- **Key Results & Positioning**: Mutation ablations show a code-only judge still awards full credit on 4 of 5 deleted features, whereas dual-channel cross-verification cuts phantom scores by one-third (from 5.44 to 3.55 out of 7.11) while benchmarking Claude Fable 5.1, GPT-6 Astra, Kimi K3, Grok 4.7, and Gemini 3.1 Pro.

<a id="CV-228"></a>
### 12. ExeWorldBench: Benchmarking Code-Based Executable 3D World Modeling (ExeWorldBench)
- **Metadata**: `2026-10-10` | `arXiv` | [Paper](https://arxiv.org/abs/2610.15166) | [Code/Page](https://helen1p.github.io/ExeWorldBench/) | `Cross-Cutting (Survey / Benchmark)` · `Executable Code World Model + Video Renderer` | `ID: arxiv:2610.15166`
- **Pain Point**: Coding agents are advancing from replicating static appearance to building rule-governed executable worlds, yet prior benchmarks split physical reasoning, visual quality, and behavioral correctness rather than testing unified mechanism-to-code grounding.
- **Core Method & Insight**: ExeWorldBench decomposes executable 3D world modeling into World Understanding (structural, mechanical, and causal reasoning) and Executable Realization (physics-driven interactive code systems) across three progressive stages: Mechanism Executability (recovering single mechanisms from visual observation), Compositional Executability (multi-stage coupled systems with spatial and causal dependencies), and Intent-Driven Executable World Synthesis from high-level goals and physical constraints.
- **Key Results & Positioning**: Broad evaluations expose major limitations in causal mechanism realization and compositional multi-component modeling, establishing a clear capability ladder for physically grounded world construction.

<a id="CV-246"></a>
### 13. GenXR-Bench: Benchmarking Coding Agents for Interactive XR Development (GenXR-Bench)
- **Metadata**: `2026-10-21` | `arXiv` | [Paper](https://arxiv.org/abs/2610.29014) | [Code/Page](https://github.com/whuang37/genxr-bench) | `Cross-Cutting (Survey / Benchmark)` · `Interactive 3D/XR Application Code` | `ID: arxiv:2610.29014`
- **Pain Point**: Extended Reality (XR) applications execute inside continuous 3D space and depend tightly on user pose trajectories, spatial gestures, and sensor feedback—runtime properties absent from desktop or web coding benchmarks.
- **Core Method & Insight**: GenXR-Bench is the first end-to-end benchmark for interactive XR development, comprising 112 expert-authored tasks across 24 feature implementations, 21 bug fixes, and 67 full app builds. A held-out automated test suite combines scripted actions and adaptive interaction simulation with programmatic state assertions and rendered visual assertions, verifying spatial runtime behavior without requiring manual headset testing per sample.
- **Key Results & Positioning**: Across 124 candidate apps tested on consumer XR hardware, the automated suite reaches 96.5% agreement with blind human raters; across 10 models, peak overall Pass@1 is only 50.9%, with failures concentrated in asynchronous sensor lifecycles, physical grounding, and embodied interaction semantics.

<a id="CV-269"></a>
### 14. Frontier3DBench: Benchmarking Coding Agents for 3D Creation across Objects, Scenes, and Interactive Open Worlds (Frontier3DBench)
- **Metadata**: `2026-11-06` | `arXiv` | [Paper](https://arxiv.org/abs/2611.09017) | [Code/Page](https://lab.einsia.ai/frontier3dbench) | `Cross-Cutting (Survey / Benchmark)` · `Executable 3D Object / Scene / Interactive World Code` | `ID: arxiv:2611.09017`
- **Pain Point**: Existing 3D coding benchmarks vary widely in scale and protocol, preventing unified diagnosis of how agents scale from standalone objects to indoor scenes and interactive open worlds.
- **Core Method & Insight**: Frontier3DBench spans three complexity tiers—objects, scenes, and interactive open worlds—across 9 categories and 145 tasks unifying image-reference reconstruction, text generation, and programmatic editing while jointly scoring appearance, geometry, and dynamic behavior. For interactive open worlds, evaluation further separates local mechanism execution, motion clearance, and stateful multi-step workflows.
- **Key Results & Positioning**: Testing 11 model-scaffold pairs reveals clear tier specialization: GPT-6.1-sol leads overall (66.02/100) via object/scene strength while GPT-6-astra leads interactive worlds; all setups perform worse on image-reference reconstruction than text generation, and open-world local mechanisms average 83.08 while motion clearance plunges to 20.82 and stateful workflows to 30.26.

<a id="CV-278"></a>
### 15. VibePrevisBench: Evaluating Agentic Coding for 4D Scene Generation in Blender (VibePrevisBench)
- **Metadata**: `2026-11-11` | `arXiv` | [Paper](https://arxiv.org/abs/2611.15789) | [Code/Page](https://vibeprevisbench.github.io/) | `Cross-Cutting (Survey / Benchmark)` · `Blender 3D/4D Proxy + Video Renderer` | `ID: arxiv:2611.15789`
- **Pain Point**: Controllable video pipelines increasingly rely on Blender-rendered 4D greybox previsualization proxies to lock layout, motion, and framing, yet prior evaluations lacked joint verification of both underlying 4D scene code and rendered proxy legibility.
- **Core Method & Insight**: Covering scripts, reference photos, shot continuations, and reference videos across 242 tasks, VibePrevisBench challenges coding agents to author executable Blender 4D scenes and render greybox proxy videos. Evaluation combines a deterministic Scene Check—re-running submitted code to verify exported 4D geometry against hidden ground-truth facts across nine dimensions—with a VLM Screen Check confirming whether passing facts remain visually legible in rendered videos.
- **Key Results & Positioning**: Analysis across 11 frontier coding agents shows multimodal spatial and camera reasoning drives separation; agents handle basic camera moves yet fail under complex constraints, and often inspect their own flawed renders without fixing the underlying code.

<a id="CV-291"></a>
### 16. 3D GameDev Arena: Benchmarking Coding Agents That Plan, Build, and Playtest extreme Long-Horizon Browser Games (3D GameDev Arena)
- **Metadata**: `2026-11-18` | `arXiv` | [Paper](https://arxiv.org/abs/2611.24073) | `Cross-Cutting (Survey / Benchmark)` · `Browser 3D Game Code (Three.js / WebGL)` | `ID: arxiv:2611.24073`
- **Pain Point**: Building toy mini-games is no longer challenging, whereas engineering full-scale 3D games from scratch involves extreme horizons and tightly coupled systems whose true quality rests on player enjoyment—a dimension missed by functional unit tests.
- **Core Method & Insight**: 3D GameDev Arena introduces 108 from-scratch tasks across 14 genres where agents receive only a design specification and UI/UX reference images and run an automated plan-implement-test-fix pipeline to deliver standalone browser 3D games (averaging ~1,000 LLM calls per run, scaling up to 14,407 calls, 2.13B tokens, and 608 assets). Evaluation combines spec-based functional grading, QA agent playtesting for 3D presentation and playability, and an open blind pairwise Bradley-Terry human arena.
- **Key Results & Positioning**: Initial benchmarking demonstrates that extreme long-horizon 3D game creation remains unsolved and that code-level spec pass rates diverge from human player preference, underscoring playability as an irreplaceable evaluation axis.

<a id="CV-302"></a>
### 17. Coding4Games: Can Modern Coding Agents Play Modern Video Games? (Coding4Games)
- **Metadata**: `2026-11-24` | `arXiv` | [Paper](https://arxiv.org/abs/2611.31974) | [Code/Page](https://coding4game.github.io/) | `Cross-Cutting (Survey / Benchmark)` · `Standalone Game-Playing Programs from Visual Play` | `ID: arxiv:2611.31974`
- **Pain Point**: Most game-playing benchmarks invoke VLMs online at every action step as GUI controllers, incurring prohibitive latency and cost that fail in fast real-time modern video games.
- **Core Method & Insight**: Coding4Games tests whether coding agents can understand modern games through visual play and compile that understanding into standalone, LLM-free game-playing programs. Across 15 diverse modern games, it enforces a strict train-test split: agents debug scripts using raw visual frames and keyboard/mouse controls in a sandbox, after which frozen scripts execute autonomously at test time without LLM calls, scored on outcome, consistency, and development feedback efficiency.
- **Key Results & Positioning**: Agent-authored standalone programs outperform the strongest online GUI baseline on 13 of 15 games and tie on 1, proving the real-time advantage of compiling behavior into code, though humans still win on 10 of 15 games.

<a id="CV-318"></a>
### 18. GameAtlas: Bringing LLM Agents Back to Basics in Visual Coding and Spatial Reasoning for Game Development (GameAtlas)
- **Metadata**: `2026-11-26` | `arXiv` | [Paper](https://arxiv.org/abs/2611.36351) | [Code/Page](https://allspark-research.github.io/GameAtlas/) | `Cross-Cutting (Survey / Benchmark)` · `Game Engine / Visual Coding Scripts` | `ID: arxiv:2611.36351`
- **Pain Point**: End-to-end whole-game benchmarks entangle dozens of coupled decisions, obscuring which production stages fail, while one-shot generation ignores iterative visual refinement in real game studios.
- **Core Method & Insight**: GameAtlas decomposes eight core stages of professional game development into 91 isolated, verifiable tasks requiring agents to satisfy precise visual or spatial geometric constraints via code. Game experts translate every constraint into deterministic executable verification scripts (zero LLM-Judge), while permitting agents to inspect renders, revise code, and resubmit within per-task attempt budgets—measuring both first-shot precision and iterative debugging capability.
- **Key Results & Positioning**: Across 17 models, top-ranked GPT-6-Astra improves from 55.95 on initial submission to 69.10/100 by final submission, showing that even with multi-attempt visual feedback, fine-grained visual-spatial precision remains hard.

<a id="CV-345"></a>
### 19. GameRecreationBench: Can Multimodal Coding Agents Recreate Games through Interactive Play? (GameRecreationBench)
- **Metadata**: `2026-11-30` | `arXiv` | [Paper](https://arxiv.org/abs/2611.41733) | [Code/Page](https://GameRecreationBench.github.io) | `Cross-Cutting (Survey / Benchmark)` · `Interactive Gameplay -> Standalone Godot Recreation` | `ID: arxiv:2611.41733`
- **Pain Point**: Prior game benchmarks evaluated either playing or spec-driven building in isolation, while interactive-play replication had been confined to tiny 2D toys rather than complex 3D, multi-level, and multiplayer games.
- **Core Method & Insight**: GameRecreationBench assembles 100 open-source games (48 in 3D) covering diverse controls, multiplayer modes, and multi-level progression. Without source code or rubrics, agents explore the original game via raw screen frames and keyboard/mouse actions and deliver a standalone Godot recreation; evaluation runs matched test scenarios in both original and recreated builds and uses a rubric-guided video judge across mechanics, visual fidelity, game flow, interactivity, and runtime stability.
- **Key Results & Positioning**: Seven multimodal coding systems top out at 55.12/100, dropping from 69.9% on opening scenarios to 45.7% on deeper exploration scenarios; decoupled analysis shows top agents faithfully recreate ~90% of discovered mechanics while exploring at most ~25% of total game content.

<a id="CV-411"></a>
### 20. 3DSceneBench: Can Coding Agents Build Functional and Versatile 3D Worlds? (3DSceneBench)
- **Metadata**: `2026-12-16` | `arXiv` | [Paper](https://arxiv.org/abs/2612.25847) | [Code/Page](https://pranalabs.github.io/3DSceneBench/) | `Cross-Cutting (Survey / Benchmark)` · `Python / Physics Simulation Code` | `ID: arxiv:2612.25847`
- **Pain Point**: Existing 3D scene benchmarks emphasize static aesthetics or single scripted events, failing to test whether an agent can build one persistent, physically functional 3D world that supports diverse everyday activities without task-specific rebuilding.
- **Core Method & Insight**: 3DSceneBench spans 49 whole-room scenes across seven categories, containing 14,219 objects, 471 public tasks, and 36,871 fine-grained object-level checks. Its core protocol executes hidden tests—from single physical interactions to multi-stage composite activities—against the single submitted simulation world and compares outcomes directly against human-verified reference worlds across appearance, geometry, and cross-task functional reliability.
- **Key Results & Positioning**: Across 10 frontier models, top systems reach 79.3 on visual quality and 62.1 on geometry yet plummet to 42.1 on functionality, passing only roughly one-quarter of full tasks; nearly half of failures stem from missing required objects, and built objects often work for one action while failing under another.

<a id="CV-578"></a>
### 21. GameEvoBench: Evaluating Multimodal Coding Agents under Evolving Game Requirements (GameEvoBench)
- **Metadata**: `2026-12-17` | `arXiv` | [Paper](https://arxiv.org/abs/2612.28293) | [Code/Page](https://zhouthic13.github.io/GameEvoBench-website/) | `Cross-Cutting (Survey / Benchmark)` · `Godot Engine Game Code / Multi-Turn Evolving Specs` | `ID: arxiv:2612.28293`
- **Pain Point**: Real game development continually adds, revises, and withdraws mechanics while preserving logic and visual feedback, whereas prior benchmarks evaluate static single-turn specs whose verification never changes.
- **Core Method & Insight**: GameEvoBench introduces 360 multi-turn tasks derived from open-source Godot projects, each evolving across three to nine sequential requirement stages. At every stage, executable behavioral validators paired with a VLM screenshot judge verify that new changes work, prior non-overridden mechanics remain intact, and withdrawn mechanics no longer take effect; the authors also propose Active Specification Memory and trajectory fine-tuning to stabilize multi-stage updates.
- **Key Results & Positioning**: Experiments show frontier models struggle to stay consistent across every stage, while Active Specification Memory improves multi-turn compliance and fine-tuning open models on collected development trajectories yields strong gains on external game benchmarks.

<a id="CV-589"></a>
### 22. GRACE-Bench: Can Coding Agents Make Game Systems Work Together? (GRACE-Bench)
- **Metadata**: `2026-12-21` | `arXiv` | [Paper](https://arxiv.org/abs/2612.34164) | [Code/Page](https://huggingface.co/datasets/skylenage-ai/GraceBench) | `Cross-Cutting (Survey / Benchmark)` · `Godot 2D Game Projects (Physics, Gameplay Rules & Visual Feedback)` | `ID: arxiv:2612.34164`
- **Pain Point**: A single feature or bug fix in a game project often spans player input, physics, gameplay rules, object lifecycles, and visual feedback simultaneously, so isolated unit checks miss cross-system integration failures.
- **Core Method & Insight**: GRACE-Bench comprises 60 extension and repair tasks in existing Godot 2D projects, backed by 1,268 scored executable checks partitioned into gate, behavior, and integration layers. The three-layer structure isolates execution prerequisites, individual mechanisms, and required cross-system interactions over shared runtime state and event sequences, linking recorded runtime evidence and targeted replay directly to gameplay failures.
- **Key Results & Positioning**: Among 12 models, the best resolves 42 of 60 tasks (70.0%), yet across 325 submissions that pass every gate and behavior check, 103 (31.7%) suffer a measured integration failure spanning 39 tasks and all 12 models (with 80 still failing even after excluding the ten hardest integration checks).

<a id="CV-608"></a>
### 23. 3DGameAgentBench: Evaluating Coding Agents under Changing Game Requirements (3DGameAgentBench)
- **Metadata**: `2026-12-24` | `arXiv` | [Paper](https://arxiv.org/abs/2612.41291) | [Code/Page](https://3dgameagentbench.github.io/) | `Cross-Cutting (Survey / Benchmark)` · `Browser 3D Game Code (Three.js/WebGL) Under Evolving Specs` | `ID: arxiv:2612.41291`
- **Pain Point**: Over multi-turn game creation dialogues, users add, modify, and withdraw requirements; testing only the final prompt misses broken earlier features, whereas replaying every old test penalizes intentional rule revisions.
- **Core Method & Insight**: 3DGameAgentBench tracks 65 browser-based Three.js/WebGL 3D games across 529 multi-turn user requests, dynamically deriving active behavioral tests and expected outcomes for each saved build from the exact request history up to that turn. Replaying tests across build histories pinpoints when regressions first occur and whether requested rule edits persist through final delivery.
- **Key Results & Positioning**: Across 25 agent configurations, adding still-active earlier-turn tests flips the top-two leaderboard ranking; among 1,525 evaluated builds, 25 of the 53 builds passing all final-turn tests fail at least one earlier still-active requirement, whereas in 19 rule-change studies 72 of 76 runs satisfy the new rule initially and retain it through delivery.
