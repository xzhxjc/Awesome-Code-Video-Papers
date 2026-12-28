# Surveys, Taxonomies & Position Papers

[<- Back to Branch Overview](./README.md)

This subfile curates **18 surveys, systematic reviews, and position papers** mapping the `Code<->Video` landscape and its foundational pillars (`2025-02` to `2026-12`, ordered ascending by publication date). Chronologically, these works trace the evolution from animated data-video design paradigms, Manim STEM education, and physics-grounded 3D/4D AIGC priors through multimodal code intelligence, vector visual program synthesis, agentic computer graphics, and 3D/4D coding—to comprehensive frameworks on interactive world models versus game-engine loops and traditional simulators, foundation models across game lifecycles, agent harnesses for video and recursive self-improvement (RSI), Code World Models (CWMs), generative renderers, world-model/harness co-evolution (`Code2Anything`), `Coding2Anything`, and unified `Visual Coding`. Together, they chart the theoretical backbone and open challenges behind shifting from opaque pixel generation toward executable program states, neural visual rendering, and verifiable agentic closed loops.

## Quick Comparison Overview

| # | Date | Short Name & Anchor | Venue | Scope & Scale | Core Taxonomy / Theoretical Lens |
|---:|---|---|---|---|---|
| 1 | 2025-02-07 | [Data Video Paradigms Survey](#CV-037) | `CHI 2025` | 46 animated data-video tools | 2D matrix: authoring components (visual/motion/story/audio) x human-AI division |
| 2 | 2025-02-10 | [Physics Priors in AIGC Survey](#CV-484) | `IJCAI 2025 Survey Track` | Physics-aware 3D & 4D generation | Representation-based (vision/NeRF/3DGS) + 4D physical simulation dynamics |
| 3 | 2026-04-24 | [Agentic World Modeling](#CV-124) | `arXiv` | 400+ papers, 100+ world-model systems | Capability levels (L1 predict/L2 simulate/L3 evolve) x 4 governing-law domains |
| 4 | 2026-06-14 | [Beyond NL2Code](#CV-147) | `TMLR 2026` | GUI / scientific vis / structured graphics | 4 code roles (artifact/structure/trace/tool) + 4 evidence-verification directions |
| 5 | 2026-07-01 | [Manim-STEM-Review](#CV-157) | `CAEE 2026` | 11 PRISMA-screened STEM Manim studies | 4-dim coding: education level, pedagogical role, benefits/limits, eval practice |
| 6 | 2026-07-15 | [From Pixels to States](#CV-527) | `arXiv` | Interactive world models + 90h Wukong data | Action-state-observation loop: control, state dynamics, persistence & real-time |
| 7 | 2026-08-24 | [From Generation to Simulation](#CV-534) | `arXiv` | 200 works (2018-2026) across 3 routes | 8 traditional simulator capabilities yardstick; only 6/163 expose state feedback |
| 8 | 2026-09-15 | [AI for Games in the Foundation Model Era](#CV-539) | `arXiv` | Foundation & world models in games | 6 AI output roles across game lifecycle + cross-role transfer & evaluation gaps |
| 9 | 2026-10-29 | [Video Agent Harness Survey](#CV-258) | `arXiv` | Agentic video gen, world modeling & RSI | Agent Harness hub linking video production, hybrid world models & RSI |
| 10 | 2026-11-01 | [Agentic Computer Graphics Survey](#CV-261) | `arXiv` | Multi-task agentic graphics literature | Unified graphics-agent taxonomy + automated agentic literature analyzer |
| 11 | 2026-11-01 | [Code-to-Video Survey (Tang et al.)](#CV-263) | `Preprint (Survey)` | ~300 Code-to-Video papers | L0-L5 Code-to-Pixel control spectrum spanning 2D/3D, CWM, inverse & RL |
| 12 | 2026-12-01 | [Code World Models Survey](#CV-349) | `arXiv` | CWM architectures, evidence & benchmarks | 6 explicit code responsibilities + 4-layer failure attribution framework |
| 13 | 2026-12-01 | [Generative Renderers Survey](#CV-354) | `arXiv` | 340+ papers, 72 Tier 1-3 systems | External specification ladder (Tier 0-3a/3b); scene-vs-render decoupling |
| 14 | 2026-12-06 | [Coding2Anything](#CV-375) | `arXiv` | 7 domains of media/world/physics synthesis | "Code as generation/control interface"; separates exec pass vs. task completion |
| 15 | 2026-12-10 | [3D Coding Survey](#CV-395) | `arXiv` | 50 datasets, 71 benchmarks (CAD/3D/CWM) | Unified 3D/4D coding formulation, 4 eval confounders & counterfactual edit tests |
| 16 | 2026-12-17 | [Vector Graphics Generation Survey](#CV-414) | `IEEE TVCG` | SVG generation, recovery, editing & anim | 4-axis structured visual program synthesis taxonomy + min reporting standards |
| 17 | 2026-12-20 | [Code2Anything (Co-Evolution)](#CV-584) | `arXiv` | Executable world models & agent harnesses | Co-evolution along what is revised and how changes are retained across tasks |
| 18 | 2026-12-23 | [Visual Coding](#CV-601) | `arXiv` | 105 curated works across 6 artifact families | 6-perspective synthesis (policy + representation + runtime) & 9 research axes |

---

## Detailed Paper Analyses

<a id="CV-037"></a>
### 1. Reflecting on Design Paradigms of Animated Data Video Tools (Data Video Paradigms Survey)
- **Metadata**: `2025-02-07` | `CHI 2025` | [Paper](https://arxiv.org/abs/2502.04801) | `Cross-Cutting (Survey / Benchmark)` · `Survey (Code-Video / Programmatic Graphics)` | `ID: arxiv:2502.04801`
- **Pain Point**: Authoring animated data videos requires coordinating data visualization, motion choreography, narrative structure, and audio narration simultaneously, yet despite proliferating tools the community lacked a systematic synthesis of their design paradigms.
- **Core Method & Insight**: The authors propose a two-dimensional analytical framework dissecting animated data video tools along what components are authored and coordinated (visual, motion, narrative, and audio) and how authoring and cross-component coordination are supported. Analyzing 46 existing tools under this lens categorizes recurring human-AI division-of-labor paradigms, reveals structural gaps in cross-component linkage and expressive freedom, and outlines future tool evolution paths.
- **Key Results & Positioning**: Published at CHI 2025, this taxonomy of 46 tools serves as a foundational design blueprint for declarative data-video grammars and agentic presentation-video systems.

<a id="CV-484"></a>
### 2. Grounding Creativity in Physics: A Brief Survey of Physical Priors in AIGC (Physics Priors in AIGC Survey)
- **Metadata**: `2025-02-10` | `IJCAI 2025 Survey Track` | [Paper](https://arxiv.org/abs/2502.07007) | `Cross-Cutting (Survey / Benchmark)` · `Survey: Physical Simulation Priors in 3D/4D Generation` | `ID: arxiv:2502.07007`
- **Pain Point**: Recent 3D and 4D generative models achieve strong appearance consistency while often ignoring underlying physical laws, resulting in unrealistic deformations, unstable dynamics, and implausible object interactions.
- **Core Method & Insight**: Appearing in the IJCAI 2025 Survey Track, this survey systematically examines how physical constraints and simulation priors are integrated into static and dynamic 3D generation—categorizing methods across vision-based, NeRF-based, and Gaussian Splatting-based representations—before analyzing emerging 4D generation pipelines that couple temporal dynamics with physical simulations.
- **Key Results & Positioning**: Provides a comparative analysis of major physics-aware generative approaches, clarifying their strengths, limitations, and suitability across different material classes and motion dynamics to bridge generative realism with physical consistency.

<a id="CV-124"></a>
### 3. Agentic World Modeling: Foundations, Capabilities, Laws, and Beyond (Agentic World Modeling)
- **Metadata**: `2026-04-24` | `arXiv` | [Paper](https://arxiv.org/abs/2604.22748) | [Code/Page](https://github.com/matrix-agent/awesome-agentic-world-modeling) | `Cross-Cutting (Survey / Benchmark)` · `Executable Code World Model + Video Renderer` | `ID: arxiv:2604.22748`
- **Pain Point**: As agents move from text generation to persistent interactive tasks, modeling environment dynamics becomes central, yet different research communities define and evaluate "world models" under fragmented assumptions.
- **Core Method & Insight**: The survey introduces a 2D taxonomy crossing Capability Levels—L1 Predictors (single-step local transitions), L2 Simulators (law-governed multi-step action-conditioned rollouts), and L3 Evolvers (self-revising models updated from prediction failures)—with four Governing Law domains (physical, digital, social, and scientific). It maps methods, failure modes, and evaluation practices across every quadrant while proposing decision-centric evaluation, minimal reproducible evaluation packs, and governance challenges.
- **Key Results & Positioning**: Synthesizing over 400 papers and distilling 100+ representative systems spanning model-based RL, video generation, GUI agents, and scientific discovery, it charts a unified roadmap from one-step prediction to self-evolving world models.

<a id="CV-147"></a>
### 4. Beyond NL2Code: A Structured Survey of Multimodal Code Intelligence (Beyond NL2Code)
- **Metadata**: `2026-06-14` | `TMLR 2026` | [Paper](https://arxiv.org/abs/2606.15932) | [Code/Page](https://github.com/xjywhu/Awesome-Multimodal-LLM-for-Code) | `Cross-Cutting (Survey / Benchmark)` · `Multi-Medium Survey (GUI / SVG / Charts / Video)` | `ID: arxiv:2606.15932`
- **Pain Point**: While natural-language-to-code has matured rapidly, real-world programming intents frequently arrive via screenshots, charts, and videos whose correctness depends on syntax, layout, data semantics, and post-execution constraints—an area lacking unified framing.
- **Core Method & Insight**: Published in TMLR 2026, the survey organizes visually grounded coding around four functional roles of code—rendered artifacts, editable structures, intermediate reasoning traces, and executable tool interfaces—before reviewing methods, benchmarks, and correctness evidence across GUIs, scientific visualization, structured graphics, and frontier frameworks. It stresses moving beyond static visual similarity toward multi-signal checks, multi-state trajectory verification, cross-task transfer tests, and verifiable agent trajectories.
- **Key Results & Positioning**: Unifies static artifact synthesis and dynamic agentic coding under an evidence-driven executable perspective backed by a continuously maintained resource repository.

<a id="CV-157"></a>
### 5. Manim‐Based Animations in STEM Education: A Literature Review (Manim-STEM-Review)
- **Metadata**: `2026-07-01` | `CAEE 2026` | [Paper](https://doi.org/10.1002/cae.70230) | `Cross-Cutting (Survey / Benchmark)` · `Survey (Manim STEM Animations)` | `ID: doi:10.1002/cae.70230`
- **Pain Point**: Programmatic animations authored in Manim have become a prominent medium for explaining abstract STEM concepts, yet empirical evidence regarding their deployment and pedagogical effectiveness in real educational settings lacked systematic synthesis.
- **Core Method & Insight**: Following PRISMA systematic review guidelines, the authors screen and synthesize 11 empirical STEM education studies centered on Manim animations. A structured coding scheme compares educational contexts and grade levels, pedagogical roles played by animations, reported learning gains and practical limitations, and qualitative/quantitative evaluation methodologies.
- **Key Results & Positioning**: Published in CAEE 2026, the review confirms Manim's adoption from K-12 through graduate mathematics and computing—showing clear visualization of intermediate steps and higher learner engagement—while calling for more standardized empirical evaluation protocols.

<a id="CV-527"></a>
### 6. From Pixels to States: Rethinking Interactive World Models as Game Engines (From Pixels to States)
- **Metadata**: `2026-07-15` | `arXiv` | [Paper](https://arxiv.org/abs/2607.14076) | `Cross-Cutting (Survey / Benchmark)` · `Position/Survey: Interactive World Models vs Game Engine Loops` | `ID: arxiv:2607.14076`
- **Pain Point**: Generative video models are increasingly viewed as next-generation game engines, yet genuine interactive worlds require rule-consistent outcomes, long-horizon state persistence, and real-time operation—properties achieved by traditional engines through an explicit recurrent action-state-observation loop.
- **Core Method & Insight**: Using the game engine's recurrent action-state-observation loop as an organizing lens, this survey/position paper analyzes interactive game world modeling along four dimensions: player action control, game state dynamics, state-observation persistence, and real-time interactive generation, grouping existing systems into representative families and comparing tradeoffs. Complementing the analysis, the authors introduce a scalable data engine for Black Myth: Wukong capturing over 90 hours of gameplay with frame-aligned actions, ground-truth game states, visual observations, and structured semantic annotations.
- **Key Results & Positioning**: Provides both a state-centric conceptual framework contrasting generative world models against explicit game engine loops and a 90+ hour state-aligned gameplay dataset for state-aware interactive world modeling.

<a id="CV-534"></a>
### 7. From Generation to Simulation: How Far Are World Models from Being True Simulators? (From Generation to Simulation)
- **Metadata**: `2026-08-24` | `arXiv` | [Paper](https://arxiv.org/abs/2608.23070) | [Code/Page](https://github.com/AtongWang/world-model-simulators) | `Cross-Cutting (Survey / Benchmark)` · `Survey: Video World Models vs Physics/Game Engines & Hybridization` | `ID: arxiv:2608.23070`
- **Pain Point**: Generative world models are frequently expected to replace physics engines, game engines, and RL simulators, yet the gap between pixel generation and formal simulation lacked systematic capability-based quantification.
- **Core Method & Insight**: Benchmarking world models against an eight-capability yardstick of traditional simulators—asset construction, physics engine, interaction, controllability, stability, state feedback, diversity, and evaluation metrics—the authors trace three technical routes (latent dynamics, video generation, and joint-embedding prediction) and map exactly 200 representative works from 2018 to June 2026 onto these capabilities.
- **Key Results & Positioning**: While world models achieve functional substitution in scenario-specific interaction and controllability, they fall short on formal physical guarantees, reproducible long-horizon rollouts, and especially state feedback—where only 6 of 163 implementation papers expose a runtime interface to query entity states or physical parameters—motivating six directions including formalized physics, first-class state feedback, and cross-route hybridization.

<a id="CV-539"></a>
### 8. AI for Games in the Foundation Model Era (AI for Games in the Foundation Model Era)
- **Metadata**: `2026-09-15` | `arXiv` | [Paper](https://arxiv.org/abs/2609.16679) | [Code/Page](https://eurekaleo.github.io/awesome-ai-for-games) | `Cross-Cutting (Survey / Benchmark)` · `Survey: Foundation Models & World Models Across Game Lifecycles` | `ID: arxiv:2609.16679`
- **Pain Point**: Research on foundation models and learned game-world models has evolved in isolated silos across game playing, design, development, runtime adaptation, and testing, obscuring which artifacts and capabilities transfer across roles.
- **Core Method & Insight**: This survey organizes the literature into six functional roles based on the immediate use of AI output: playing and acting; modeling players and games; designing games; building and maintaining games; generating and adapting at runtime; and testing and evaluating games. For each role, it analyzes engine/workflow structure, learned artifacts, cross-setting transfer, and supporting evidence, tracing cross-role loops where design specs drive executable implementations and play/testing feedback guides software revision.
- **Key Results & Positioning**: Identifies that evaluation is maturest for bounded game playing and select learned environments, whereas persistent world state, repeated code revision, validated player modeling, runtime adaptation, and automated game testing remain open challenges.

<a id="CV-258"></a>
### 9. Video Generation Meets Agent Harness: Agentic Video Generation, Agentic World Modeling and Recursive Self-Improvement (Video Agent Harness Survey)
- **Metadata**: `2026-10-29` | `arXiv` | [Paper](https://arxiv.org/abs/2610.40191) | [Code/Page](https://github.com/agentic-videogen/awesome-agentic-videogen) | `Cross-Cutting (Survey / Benchmark)` · `Executable Agent Harness for Video / World Models` | `ID: arxiv:2610.40191`
- **Pain Point**: Video generation is shifting toward agentic multi-shot production and interactive world modeling, yet the execution layer managing context assembly, tool interfaces, state persistence, and budget control lacked systematic architectural abstraction.
- **Core Method & Insight**: Centered on the Agent Harness as an organizing abstraction, this survey connects three converging threads: agentic video generation (coordinating scripting, storyboarding, assets, editing, and verification), agentic world modeling (hybrid architectures pairing explicit game-engine or code state with neural video rendering and mutual critique), and Recursive Self-Improvement (RSI) in video pipelines—distinguishing artifact revision, state/parameter/judge updates, and self-evolving improvement workflows alongside audio-video perception, code interaction, and skill reuse.
- **Key Results & Positioning**: Establishes the harness-centric architectural view of video generation and world modeling while framing lifelong memory, programmable hybrid control, provenance, and cost accounting as long-term open problems.

<a id="CV-261"></a>
### 10. Advances in Agentic Computer Graphics (Agentic Computer Graphics Survey)
- **Metadata**: `2026-11-01` | `arXiv` | [Paper](https://arxiv.org/abs/2611.01860) | [Code/Page](https://github.com/AgenticGraphics/Awesome-Agentic-Graphics) | `Cross-Cutting (Survey / Benchmark)` · `Survey (Code-Video / Programmatic Graphics)` | `ID: arxiv:2611.01860`
- **Pain Point**: Because computer graphics is grounded in executable code, LLM agents iteratively authoring and refining graphics programs have surged rapidly—outpacing manual surveys and fragmenting terminology across subtasks.
- **Core Method & Insight**: The report makes two core contributions: first, a unified taxonomy for agentic computer graphics that reconciles divergent terminology for shared closed-loop architectures across subfields; second, an agentic literature-analysis system enabling scalable semi-automated parsing of existing and emerging papers. Using this pipeline, it analyzes multi-agent tool collaboration, human-AI interfaces and representations, long-horizon refinement stability, and reliable interactive graphics evaluation.
- **Key Results & Positioning**: Establishes a unified conceptual map for rapidly expanding agentic computer graphics research while demonstrating agent-assisted literature synthesis for programmatic visual generation.

<a id="CV-263"></a>
### 11. Code-to-Video Generation: Paradigms, Agents, Systems, and Evaluation (Code-to-Video Survey (Tang et al.))
- **Metadata**: `2026-11-01` | `Preprint (Survey)` | [Paper](https://www.researchgate.net/publication/419017392_Code-to-Video_Generation_Paradigms_Agents_Systems_and_Evaluation) | [Code/Page](https://github.com/jqtangust/Awesome-Code2Video) | `Cross-Cutting (Survey / Benchmark)` · `Survey (Manim / Web-SVG / Blender / Code World Models)` | `ID: slug:code-to-video-generation-survey-tang-2026`
- **Pain Point**: Deterministic 2D/3D programmatic animation, hybrid proxy rendering, executable Code World Models, and inverse video-to-code evolved across disparate subcommunities without a dedicated end-to-end Code-to-Video survey.
- **Core Method & Insight**: Structured around a unified Code-to-Pixel control spectrum (L0-L5), this survey bridges deterministic program rendering and hybrid neural rendering across the full stack: Manim and STEM pedagogical animations, web/vector/motion graphics, procedural 3D CGI and physics simulation, academic presentation videos and programmatic editing, hybrid code-proxy pipelines and Code World Models, inverse video-to-code reconstruction, plus agent harnesses, render-verified RL, and evaluation benchmarks.
- **Key Results & Positioning**: Consolidates nearly 300 core papers alongside an open curated index, serving as a dedicated reference specifically spanning bidirectional code-video paradigms and system stacks.

<a id="CV-349"></a>
### 12. Code World Models: Architectures, Capabilities, and Evaluation (Code World Models Survey)
- **Metadata**: `2026-12-01` | `arXiv` | [Paper](https://arxiv.org/abs/2612.01249) | `Cross-Cutting (Survey / Benchmark)` · `Code World Models Survey (Executable Code + Video Diffusion)` | `ID: arxiv:2612.01249`
- **Pain Point**: Code World Models combine executable programs with generative video for controllable simulation, yet clear design principles on which responsibilities belong in code versus learned models were missing.
- **Core Method & Insight**: Organizing systems by the exact responsibility assigned to executable code, this survey identifies six roles—rules and discrete state, physics and kinematics, scene and layout proxies, verification and gating, persistent memory, and world authoring—distinct from interface design and operational horizons. Drawing on empirical studies such as Coda-DaVinci and PairedStateBench, it weighs inspectability and intervention gains against authoring costs and execution-render fidelity gaps, structuring benchmarks around a four-layer failure taxonomy (program correctness, interface sufficiency, observation fidelity, long-horizon interaction).
- **Key Results & Positioning**: Establishes task-conditioned architectural tradeoffs and a four-layer diagnostic framework for hybrid world models without relying on simplistic paradigm-wide rankings.

<a id="CV-354"></a>
### 13. Video Models as Generative Renderers: Foundations, Interfaces, Systems, and Beyond (Generative Renderers Survey)
- **Metadata**: `2026-12-01` | `arXiv` | [Paper](https://arxiv.org/abs/2612.02428) | [Code/Page](https://genrender-hub.github.io/) | `Cross-Cutting (Survey / Benchmark)` · `Survey (Code-Video / Programmatic Graphics)` | `ID: arxiv:2612.02428`
- **Pain Point**: Early text-to-video models conflated scene construction with pixel synthesis, whereas recent research has re-adopted graphics-style separation—calling for a rigorous definition of "generative renderers" and their boundaries.
- **Core Method & Insight**: The survey introduces an External Specification Ladder spanning text prompts (Tier 0), subject references (Tier 1), multimodal temporal compositions (Tier 2), and external structural proxies (Tier 3, split into fixed pre-generation clips 3a and stateful streaming inputs 3b). It analyzes how physics, memory, and iteration cost drive decoupling, highlights three architectural leaps from 2023 to 2026 (persistent program state, native greybox conditioning, real-time streaming rendering), and examines interfaces, training, adherence evaluation, and when end-to-end generation remains preferable.
- **Key Results & Positioning**: Synthesizing 340+ papers and comparing 72 representative Tier 1-3 systems, it documents the field's transition from unconstrained video synthesis toward faithful conditional rendering.

<a id="CV-375"></a>
### 14. Coding2Anything: Code as an Interface for Generation (Coding2Anything)
- **Metadata**: `2026-12-06` | `arXiv` | [Paper](https://arxiv.org/abs/2612.11844) | [Code/Page](https://github.com/OpenDCAI/Coding2Anything) | `Cross-Cutting (Survey / Benchmark)` · `Python / Physics Simulation Code` | `ID: arxiv:2612.11844`
- **Pain Point**: Coding agents have rapidly expanded beyond software repositories into media production, interactive world construction, and physical control, yet lacked a unified conceptual framing connecting these cross-domain programmatic generation efforts.
- **Core Method & Insight**: Proposing the "Coding2Anything" position, the paper argues that executable code serves as a universal generative and control interface—explicitly specifying what domain tools do, in what sequence, and under which conditions. Across seven domains, it examines controlled targets, execution mechanisms, and evaluation logic, distinguishing successful program execution from genuine task completion and analyzing requirement preservation across iterative revisions.
- **Key Results & Positioning**: Synthesizes fragmented cross-medium coding-agent research into a cohesive generative paradigm while looking ahead to interactive worlds that evolve with use and physical workflows adapting to fresh observations.

<a id="CV-395"></a>
### 15. 3D Coding: Foundations, Representations, Methods, Benchmarks, and Applications (3D Coding Survey)
- **Metadata**: `2026-12-10` | `arXiv` | [Paper](https://arxiv.org/abs/2612.17181) | [Code/Page](https://halley-lab.github.io/3d-coding) | `Cross-Cutting (Survey / Benchmark)` · `Multi-Medium Survey (CAD / Blender / Shaders / Animation / CWM)` | `ID: arxiv:2612.17181`
- **Pain Point**: Dominant mesh, NeRF, and Gaussian Splatting generators discard construction history and parametric dependencies, while 3D coding research remained scattered across communities without unified formulations or comparable evaluation norms.
- **Core Method & Insight**: The survey establishes a unified 3D coding taxonomy covering sketches, parametric CAD, procedural geometry, shaders, articulated physics, interactive scenes, animation scripts, and world transfer—connecting pretraining, fine-tuning, execution-guided RL, differentiable/symbolic search, multi-turn agents, and Code World Models. It identifies four confounders breaking cross-paper comparability (execution filtering, extra target hints, shared templates, geometric normalization) and proposes counterfactual evaluation protocols testing design-intent preservation under edits.
- **Key Results & Positioning**: Catalogs 50 datasets and 71 benchmarks spanning engineering, BIM, robotics/driving, and gaming/media, pinpointing data scaling and evaluation distortion as core bottlenecks.

<a id="CV-414"></a>
### 16. Vector Graphics Generation: Structured Visual Program Synthesis, Editing, and Evaluations (Vector Graphics Generation Survey)
- **Metadata**: `2026-12-17` | `IEEE TVCG` | [Paper](https://arxiv.org/abs/2612.27804) | `Cross-Cutting (Survey / Benchmark)` · `Survey (SVG / Vector Animation Program Synthesis)` | `ID: arxiv:2612.27804`
- **Pain Point**: Vector formats like SVG encode visual content as editable, resolution-independent programs, yet differentiable inverse rendering, diffusion optimization, code LLMs, and agentic loops evolved with inconsistent metrics and reporting practices.
- **Core Method & Insight**: Framing vector graphics generation as structured visual program synthesis, this IEEE TVCG survey requires valid outputs to satisfy syntactic parseability, rendering fidelity, compact source editability, and domain fit. Across four axes—tasks, generation mechanisms, feedback loops, and applications—it surveys generation, recovery, editing, and vector animation alongside datasets and benchmarks, exposes blind spots in standard metrics, and codifies recurring failure modes into minimum reporting standards plus four open frontiers (long-context modeling, scientific diagrams, editability metrics, and animation).
- **Key Results & Positioning**: Establishes an authoritative taxonomy and minimum evaluation reporting checklist for vector program synthesis and 2D programmatic animation.

<a id="CV-584"></a>
### 17. Code2Anything: Agent Harness and World Model Co-Evolution (Code2Anything (Co-Evolution))
- **Metadata**: `2026-12-20` | `arXiv` | [Paper](https://arxiv.org/abs/2612.32888) | [Code/Page](https://github.com/AIGeeksGroup/Code2Anything) | `Cross-Cutting (Survey / Benchmark)` · `Survey of Code-Driven World Models & Agent Harness Co-Evolution` | `ID: arxiv:2612.32888`
- **Pain Point**: When observations diverge from predictions, agents must decide whether to revise their executable world model or the harness procedures governing observation and action—a co-evolutionary dynamic rarely analyzed systematically.
- **Core Method & Insight**: Code2Anything examines how executable world models (predicting state transitions, building environments, and rendering observations) and agent harnesses (planning actions, executing them, and gathering feedback) co-evolve across successive interaction rounds. It compares systems along what is revised—world models, policies, harnesses, and improvement procedures—and how updates are retained in external memory, learned parameters, or executable code, distinguishing skill reuse from revising the procedure that creates skills.
- **Key Results & Positioning**: Frames key open questions on comparing joint model+harness revision against single-sided updates under matched budgets, and whether recursive self-improvement can sustain co-evolution across tasks.

<a id="CV-601"></a>
### 18. Visual Coding: From Human Intent to Executable Visual Artifacts (Visual Coding)
- **Metadata**: `2026-12-23` | `arXiv` | [Paper](https://arxiv.org/abs/2612.39129) | [Code/Page](https://github.com/micky-li-hd/visual-coding-survey) | `Cross-Cutting (Survey / Benchmark)` · `Survey of Executable Visual Programs (Animations, Games, 3D, Web, SVG)` | `ID: arxiv:2612.39129`
- **Pain Point**: Translating human intent into inspectable, programmable visual artifacts across web UIs, scientific plots, SVG, CAD/3D, animations, and games spans fragmented literature lacking an integrated account of learned policies, executable representations, and runtime harnesses.
- **Core Method & Insight**: Synthesizing 105 curated works across six artifact families, this technical survey structures Visual Coding across six connected perspectives: foundations (formalizing construction, controlled editing, and interactive/temporal behavior), technical evolution, runtime harnesses (workflows, state management, tool interfaces, validation gates, recovery, verification), learning and optimization (executable data synthesis, multimodal alignment, correction supervision, preference/RL, abstraction reuse), domain interfaces/benchmarks, and open frontiers.
- **Key Results & Positioning**: Identifies nine research directions across generalization, reliability, efficiency, and human control toward visual coding systems that faithfully realize human intent and support sustained authorship.
