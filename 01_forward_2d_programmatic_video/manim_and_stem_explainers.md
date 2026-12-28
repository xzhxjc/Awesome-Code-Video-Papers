# Manim, STEM Explainers & Programmatic Video Harnesses (29 Papers)

[<- Back to Branch Overview](./README.md)

This subfile traces the **2023–2026** evolution (**29** papers) of compiling executable code directly into STEM tutorial and conceptual explainer videos: starting from deterministic vector pipelines (Asymptote) and early single- or multi-stage Manim agents (TheoremExplainAgent, Manimator, Code2Video), progressing to industrial-scale multi-agent course production (TeachMaster, LASEV) and rigorous pedagogy- and execution-trace-decoupled representations (LLM2Manim, ALGOGEN, PIVOT, ReVAgent), and culminating in late 2026 in two major breakthroughs—dedicated render-verified post-training and open-weight coding models (ManimTrainer, OmniManim, SenseNova 6.8 Code2Video, ManimCode) alongside systematic agent harnesses for symbolic geometric verification, episodic memory evolution, exact frame caching, isolated multi-clock perception loops, and prefix-preserving KV-cache compression (ManimAgent, SGA, MaLiang-Harness, Reels-RSI, CodeReel, VibeVideoAgent, EcoVid).

## Quick Index

| # | Date | Short Name | Venue | Code Medium | Core Contribution |
|---:|:---:|---|---|---|---|
| 1 | 2023-09-30 | [Asymptote Scientific Animation](#CV-018) | Discrete and Continuous Models and Applied Computational Science 2023 | Asymptote / FFmpeg | Stable Asymptote -> multi-page PDF -> PNG -> FFmpeg scientific vector animation pipeline |
| 2 | 2025-02-26 | [TheoremExplainAgent](#CV-039) | ACL 2025 | Manim / Python | Multi-stage agent generating 5+ minute Manim theorem videos plus TheoremExplainBench (240 theorems) |
| 3 | 2025-07-18 | [Manimator](#CV-053) | arXiv | Manim / Python | Open-source two-stage LLM pipeline converting research PDFs and prompts into Manim animations |
| 4 | 2025-08-20 | [Manim for STEM Education](#CV-057) | arXiv | Manim / Python | Case studies and cross-platform audience feedback on Manim animations in CS, math, and STEM teaching |
| 5 | 2025-10-01 | [Code2Video](#CV-066) | ICML 2026 | Manim / Python | Planner-Coder-Critic tri-agent paradigm (+40% over direct code), MMMC benchmark, and TeachQuiz metric |
| 6 | 2025-11-07 | [Manim-VisualSpatial](#CV-072) | IEEE IEIR 2025 | Manim / Python | Automated Manim geometric animation generator for K-12 visual-spatial math problem solving |
| 7 | 2025-12-07 | [TeachMaster](#CV-078) | ACL 2026 Industry | HTML / JS / Animation Code | Multi-agent generative teaching using HTML/JS animation code as intermediate representation (0.3% cost) |
| 8 | 2026-01-01 | [EduVideoHarness](#CV-081) | CMC 2026 | Educational Video Code Harness | Pedagogical-unit harness unifying generation, teacher-circled local editing, and two-tier skill reuse |
| 9 | 2026-01-02 | [LLM-Manim-Edu](#CV-082) | UKCI 2025 / Springer ACIS 2026 | Manim / Python | LoRA/QLoRA fine-tuning of <10B open LLMs on Manim plus 417-item human-curated ManimBench |
| 10 | 2026-01-19 | [PhysicsSolutionAgent](#CV-086) | arXiv | Manim / Python | Autonomous agent for up to 6-minute numerical physics Manim explainers with 15-metric VLM review |
| 11 | 2026-02-12 | [LASEV](#CV-096) | ACM SIGKDD 2026 | Executable Visualization Code / Video Script | Industrial hierarchical multi-agent pipeline (>1M videos/day, >95% cost reduction) |
| 12 | 2026-03-12 | [Repo-Mined Manim Skills](#CV-106) | arXiv | Manim | Automated mining and translation of standardized `SKILL.md` skills from open-source Manim repos |
| 13 | 2026-03-26 | [Speech-Sync Whiteboard](#CV-109) | CVPR 2026 Workshop (CV4Edu) | Excalidraw / Structured Drawing DSL | Millisecond-timestamped Excalidraw voice-synced whiteboard dataset and LoRA-tuned Qwen2-VL |
| 14 | 2026-04-07 | [LLM2Manim](#CV-115) | arXiv | Manim / Python | Pedagogy-aware Manim pipeline with symbol ledger and HITL review ($N=100$ classroom study) |
| 15 | 2026-04-15 | [ANVIL](#CV-120) | AIED 2026 | Manim / Python | Concept -> text analogy -> structured visual script -> Manim system with automated script fidelity audit |
| 16 | 2026-04-20 | [ManimTrainer](#CV-123) | arXiv | Manim / Python | First joint SFT+GRPO training and RITL-DOC inference study across 17 open models (94% render rate) |
| 17 | 2026-05-12 | [ALGOGEN](#CV-132) | ACL 2026 Findings | Manim / TikZ / Three.js (VTA + RSL) | Visual Trace Algebra (VTA) + Rendering Style Language (RSL) decoupling execution and rendering (99.8% pass) |
| 18 | 2026-05-15 | [OmniManim](#CV-134) | arXiv | Manim / Python | Sparse keyframe bbox denoising + SGCS spatial supervision + FLRPO localized failure repair |
| 19 | 2026-06-29 | [ManimAgent](#CV-153) | EMNLP 2026 | Manim / Python | Weight-free dual-channel episodic memory ($M^+/M^-$) enabling cross-task self-evolving reflection |
| 20 | 2026-07-20 | [SGA](#CV-164) | EMNLP 2026 Findings | Manim / Python | Plug-and-play partial-execution symbolic scene-graph verification + render-free MVQS metric |
| 21 | 2026-09-21 | [PIVOT](#CV-192) | EMNLP 2026 | Manim / Code-Centric Educational Video | Pedagogy-guided generative video tutor linking verification harness to assessment and misconception repair |
| 22 | 2026-09-28 | [MaLiang-Harness](#CV-202) | arXiv | Executable Visual Programs (Python / HTML / SVG) | Persistent versioned PEG/TGP/REV harness bridging the P2V gap across Python, HTML, and SVG |
| 23 | 2026-10-10 | [Reels-RSI](#CV-226) | arXiv | Programmatic Animation Code / Deterministic Renderer | Compiles post-mortem lessons into unit-tested static checks for program-level RSI and judge bias audits |
| 24 | 2026-10-27 | [SenseNova 6.8 Code2Video](#CV-557) | Technical Report | Open-Weight 27B Code-to-Video Generation (HTML/Manim/SVG/3D) | 27B open-weight code-driven video model synthesizing executable animations and orchestrating visual tools |
| 25 | 2026-11-05 | [ManimCode](#CV-267) | arXiv | Manim / Python | 24,034 render-verified revision trajectories (ManimData) and unified 4B self-correction model (97% render) |
| 26 | 2026-11-17 | [CodeReel](#CV-289) | arXiv | Manim / Frame-Cached Video Rendering Programs | Drawing-command-hashed exact frame reuse and blocking-aware scheduling cutting build wait by 36.3%–57.9% |
| 27 | 2026-11-23 | [ReVAgent](#CV-299) | arXiv | Solution Program Execution Traces / Animation Code | Multi-agent reasoning video generator sharing live program execution traces and keyframe verification |
| 28 | 2026-11-25 | [VibeVideoAgent](#CV-309) | arXiv | Multi-Medium (Manim / HTML-JS / Remotion / Blender / FFmpeg) | Isolated short-context multimodal perception, 7 multi-clock primitives, and minimal-preview-first protocol |
| 29 | 2026-11-30 | [EcoVid](#CV-335) | arXiv | Remotion / HyperFrames / Manim | Symbolic TTS anchoring, zero-vision-token geometry checks, and boundary KV-cache compression (-84% tokens) |

---

<a id="CV-018"></a>
### 1. Asymptote-based scientific animation (Asymptote Scientific Animation)
- **Metadata**: `2023-09-30` | `Discrete and Continuous Models and Applied Computational Science 2023` | [Paper](https://arxiv.org/abs/2310.06860) | `Forward Code->Video (2D)` · `Asymptote / FFmpeg` | `ID: arxiv:2310.06860`
- **Pain Point**: Although the vector graphics language Asymptote ships a built-in animation library, sparse documentation and unstable example scripts frequently cause runtime failures for researchers creating exact scientific animations.
- **Core Method & Insight**: Bypassing Asymptote's brittle built-in animation module, the paper details a decoupled deterministic pipeline: Asymptote vector code first generates a multi-page PDF with one vector frame per page, rasterization utilities convert pages into lossless PNG frame sequences, and FFmpeg encodes the final video, with every CLI invocation and parameter documented step by step.
- **Key Results & Positioning**: As an early pre-LLM engineering blueprint for vector-script -> static frame sequence -> video assembly, this work provides a reproducible deterministic rendering baseline for scientific explainers.

<a id="CV-039"></a>
### 2. TheoremExplainAgent: Towards Video-based Multimodal Explanations for LLM Theorem Understanding (TheoremExplainAgent)
- **Metadata**: `2025-02-26` | `ACL 2025` | [Paper](https://arxiv.org/abs/2502.19400) | [Code/Page](https://github.com/TIGER-AI-Lab/TheoremExplainAgent) | `Forward Code->Video (2D)` · `Manim / Python` | `ID: arxiv:2502.19400`
- **Pain Point**: While LLMs excel at text-only theorem proofs, translating abstract theorems into coherent, pedagogically clear long-form multimodal explainer videos remains difficult, and text proofs often mask subtle reasoning gaps.
- **Core Method & Insight**: TheoremExplainAgent uses explicit multi-stage agentic planning to decompose complex theorems into structured instructional storyboards and visual demonstrations, then synthesizes executable Manim Python code rendering 5+ minute theorem explanation videos. The authors also introduce TheoremExplainBench, covering 240 STEM theorems across five automated evaluation dimensions.
- **Key Results & Positioning**: An o3-mini agent achieves a 93.8% render success rate and 0.77 overall score while exposing layout flaws and reasoning errors hidden in text-only outputs, establishing the foundational benchmark and architecture for long-form Manim agents.

<a id="CV-053"></a>
### 3. Manimator: Transforming Research Papers into Visual Explanations (Manimator)
- **Metadata**: `2025-07-18` | `arXiv` | [Paper](https://arxiv.org/abs/2507.14306) | [Code/Page](https://github.com/HyperCluster-Tech/manimator) | `Forward Code->Video (2D)` · `Manim / Python` | `ID: arxiv:2507.14306`
- **Pain Point**: Dense mathematical notation and abstract concepts make research papers hard to communicate, yet authoring Manim explainers manually requires rare cross-disciplinary mastery of domain theory and graphics programming.
- **Core Method & Insight**: Manimator introduces an open-source two-stage LLM pipeline that cleanly separates paper comprehension from animation coding: stage one parses natural language prompts or research PDFs into structured scene specifications containing core concepts, equations, and visual elements, while stage two translates those specs into executable Manim Python code rendered automatically into video.
- **Key Results & Positioning**: By connecting PDF parsing -> structured scene specifications -> Manim rendering in a lightweight open pipeline, Manimator lowers the barrier to automated visual paper explainers.

<a id="CV-057"></a>
### 4. Manim for STEM Education: Visualizing Complex Problems Through Animation (Manim for STEM Education)
- **Metadata**: `2025-08-20` | `arXiv` | [Paper](https://arxiv.org/abs/2510.01187) | `Forward Code->Video (2D)` · `Manim / Python` | `ID: arxiv:2510.01187`
- **Pain Point**: Static diagrams and chalkboard sketches struggle to convey dynamic evolution in abstract STEM topics, while traditional animation software imposes steep authoring overhead that prevents adoption in everyday teaching.
- **Core Method & Insight**: The paper systematically examines how Manim's concise Python syntax and built-in geometric/animation primitives support classroom explainer creation, designing concrete visualization case studies across computer science, mathematics, and broader STEM domains while analyzing authentic audience feedback gathered across social platforms.
- **Key Results & Positioning**: Combining classroom instructional case studies with multi-platform audience feedback, the study provides empirical grounding for the pedagogical accessibility and expressive value of programmatic Manim explainers.

<a id="CV-066"></a>
### 5. Code2Video: A Code-centric Paradigm for Educational Video Generation (Code2Video)
- **Metadata**: `2025-10-01` | `ICML 2026` | [Paper](https://arxiv.org/abs/2510.01174) | [Code/Page](https://github.com/showlab/Code2Video) | `Forward Code->Video (2D)` · `Manim / Python` | `ID: arxiv:2510.01174`
- **Pain Point**: Pixel-space video diffusion models lack domain rigor, crisp typography, and deterministic transitions needed for professional instruction, whereas single-shot LLM coding frequently suffers from execution errors and crowded layouts.
- **Core Method & Insight**: Code2Video establishes a code-centric tri-agent paradigm: Planner sequences pedagogical storyboards and prepares visual assets; Coder translates instructions into Manim Python code using scope-guided auto-repair for compilation reliability; and Critic inspects rendered frames via VLM prompts anchored with visual markers to iteratively refine spatial layout. The authors also contribute the MMMC disciplinary benchmark and TeachQuiz knowledge-recovery metric.
- **Key Results & Positioning**: Achieving a +40% performance gain over direct code generation with quality rivaling human tutorials, Code2Video stands as one of the most influential reference architectures and benchmarks in educational Code-to-Video synthesis.

<a id="CV-072"></a>
### 6. A Manim-Based Automatic Video Generation System for Explaining Visual-Spatial Mathematics Problems (Manim-VisualSpatial)
- **Metadata**: `2025-11-07` | `IEEE IEIR 2025` | [Paper](https://doi.org/10.1109/ieir67391.2025.11491034) | `Forward Code->Video (2D)` · `Manim / Python` | `ID: doi:10.1109/ieir67391.2025.11491034`
- **Pain Point**: K-12 math problems often hinge on spatial visualization and geometric auxiliary reasoning that text solutions cannot convey, while pixel-generative video models break mathematical precision and symbolic consistency.
- **Core Method & Insight**: Built on Manim's programmable geometry engine, this system converts spatial relationships and step-by-step derivations into standardized symbolic primitives and parameterized animation sequences, deterministically rendering geometric constructions, auxiliary lines, and logical transitions without pixel distortion.
- **Key Results & Positioning**: Evaluations demonstrate high logical fidelity on K-12 visual-spatial math problems, advancing automated problem explanations toward rigorous dynamic cognitive demonstrations.

<a id="CV-078"></a>
### 7. TeachMaster: Generative Teaching via Code (TeachMaster)
- **Metadata**: `2025-12-07` | `ACL 2026 Industry` | [Paper](https://arxiv.org/abs/2601.04204) | [Code/Page](https://www.teachmaster.cn/) | `Forward Code->Video (2D)` · `HTML / JS / Animation Code` | `ID: arxiv:2601.04204`
- **Pain Point**: Scaling high-quality online course videos is bottlenecked by heavy human production costs and long lead times, while black-box pixel video models lack curriculum controllability and targeted post-editability.
- **Core Method & Insight**: TeachMaster introduces Generative Teaching, letting educators focus on high-level pedagogical intent while delegating execution to a multi-agent team. Using executable HTML/JS animation code as a transparent, locally editable intermediate representation, specialized planning, visual design, and rendering agents collaborate end to end to produce curriculum-aligned instructional videos.
- **Key Results & Positioning**: Experiments cut per-lesson production costs to 0.3% of traditional online course workflows while preserving structural coherence and visual fidelity, demonstrating industrial viability for web-code-driven courseware generation.

<a id="CV-081"></a>
### 8. EduVideoHarness: A Harness for Educational Video Generation and Controllable Editing (EduVideoHarness)
- **Metadata**: `2026-01-01` | `CMC 2026` | [Paper](https://doi.org/10.32604/cmc.2026.093370) | `Forward Code->Video (2D)` · `Educational Video Code Harness` | `ID: doi:10.32604/cmc.2026.093370`
- **Pain Point**: Initial educational video synthesis, localized teacher-guided revisions, and cross-task pedagogical reuse are typically disconnected, making targeted edits risky to surrounding scenes and preventing systematic rule accumulation.
- **Core Method & Insight**: Centered on the abstraction of a pedagogical unit, EduVideoHarness unifies generation, editing, and reuse: a Planner links concepts, visuals, and animation events while a Composer merges code components with generated assets under Judge feedback; a Locator maps teacher-circled visual regions to code operations with explicit edit scopes and preservation constraints for an Editor; and a two-tier skill library indexes parameterized components alongside applicability rules.
- **Key Results & Positioning**: Across 100 mathematics instructional objectives, EduVideoHarness improves overall video quality by 4.6–5.3 points and boosts controllable local editing quality by 11.5–13.3 points over same-backbone code baselines.

<a id="CV-082"></a>
### 9. Large Language Model Approaches to Educational Video Generation Using Manim (LLM-Manim-Edu)
- **Metadata**: `2026-01-02` | `UKCI 2025 / Springer ACIS 2026` | [Paper](https://doi.org/10.1007/978-3-032-07938-1_26) | `Forward Code->Video (2D)` · `Manim / Python` | `ID: doi:10.1007/978-3-032-07938-1_26`
- **Pain Point**: Frontier closed-source models are expensive for routine Manim script generation, whereas resource-friendly open models under 10B parameters suffer from severe Manim API hallucinations and execution failures without domain adaptation.
- **Core Method & Insight**: The authors evaluate LoRA and QLoRA parameter-efficient fine-tuning (PEFT) on compact (<10B) LLMs to compile natural-language instructional prompts directly into Manim Python code, and introduce ManimBench—a human-audited dataset of 417 prompt-code pairs spanning basic, intermediate, and advanced STEM tasks.
- **Key Results & Positioning**: PEFT fine-tuning lifts lightweight open code models up to a 62% Manim render success rate while systematically diagnosing domain API hallucination modes, providing ManimBench as a widely adopted post-training testbed.

<a id="CV-086"></a>
### 10. PhysicsSolutionAgent: Towards Multimodal Explanations for Numerical Physics Problem Solving (PhysicsSolutionAgent)
- **Metadata**: `2026-01-19` | `arXiv` | [Paper](https://arxiv.org/abs/2601.13453) | [Code/Page](https://github.com/f20220374/PhysicsSolutionAgent) | `Forward Code->Video (2D)` · `Manim / Python` | `ID: arxiv:2601.13453`
- **Pain Point**: Numerical physics problems combine quantitative derivations with evolving physical diagrams, yet LLMs lack reliable closed-loop verification when generating multi-minute multimodal Manim solutions.
- **Core Method & Insight**: PhysicsSolutionAgent (PSA) autonomously authors and renders Manim explainer videos up to 6 minutes long for numerical and theoretical physics problems. It couples a 15-parameter automated quality evaluation pipeline with iterative VLM visual feedback, thoroughly auditing outputs across 32 physics problems via both automated scores and manual frame-by-frame inspection.
- **Key Results & Positioning**: Powered by GPT-5-mini, PSA achieves 100% video completion and a 3.8/5 average automated score, while manual audits pinpoint layout inconsistencies and VLM feedback misjudgments that motivate stricter visual verification.

<a id="CV-096"></a>
### 11. Beyond End-to-End Video Models: An LLM-Based Multi-Agent System for Educational Video Generation (LASEV)
- **Metadata**: `2026-02-12` | `ACM SIGKDD 2026` | [Paper](https://arxiv.org/abs/2602.11790) | [Code/Page](https://github.com/RobitsG/LASEV) | `Forward Code->Video (2D)` · `Executable Visualization Code / Video Script` | `ID: arxiv:2602.11790`
- **Pain Point**: End-to-end pixel video models struggle with rigorous reasoning and exact symbol rendering, while prior automated educational pipelines suffer from low process fidelity, high cost, weak controllability, and audio-visual drift.
- **Core Method & Insight**: LASEV formalizes educational video generation as a multi-objective problem balancing rigorous derivation, pedagogy, faithful visualization, and tight synchronization. An Orchestrating Agent coordinates Solution, Illustration (executable visualization code), and Narration agents over shared state with explicit quality gates, semantic critics, rule checks, and compiler validators, followed by template-driven deterministic script assembly with zero manual editing.
- **Key Results & Positioning**: In large-scale industrial deployment, LASEV reaches >1M videos/day throughput while cutting production cost by >95% against standard workflows, marking a milestone for industrial programmatic educational video synthesis.

<a id="CV-106"></a>
### 12. Automating Skill Acquisition through Large-Scale Mining of Open-Source Agentic Repositories: A Framework for Multi-Agent Procedural Knowledge Extraction (Repo-Mined Manim Skills)
- **Metadata**: `2026-03-12` | `arXiv` | [Paper](https://arxiv.org/abs/2603.11808) | `Forward Code->Video (2D)` · `Manim` | `ID: arxiv:2603.11808`
- **Pain Point**: General-purpose LLMs possess broad declarative knowledge but lack procedural engineering know-how for specialized Manim workflows, while continual fine-tuning for every domain update is costly and non-modular.
- **Core Method & Insight**: The paper presents an automated pipeline for mining reusable procedural skills from open-source agentic GitHub repositories—specifically targeting TheoremExplainAgent and Code2Video for Manim—via repository structure parsing, dense-retrieval semantic localization, and translation into standardized `SKILL.md` modules governed by security checks and multi-dimensional metrics without updating model weights.
- **Key Results & Positioning**: Empirical evaluations show that automatically mined Manim skills improve knowledge-transfer efficiency by 40% while matching the instructional quality of hand-crafted tutorials.

<a id="CV-109"></a>
### 13. Speech-Synchronized Whiteboard Generation via VLM-Driven Structured Drawing Representations (Speech-Sync Whiteboard)
- **Metadata**: `2026-03-26` | `CVPR 2026 Workshop (CV4Edu)` | [Paper](https://arxiv.org/abs/2603.25870) | `Forward Code->Video (2D)` · `Excalidraw / Structured Drawing DSL` | `ID: arxiv:2603.25870`
- **Pain Point**: Whiteboard-style instructional videos require freehand-like drawing elements to appear in tight lockstep with spoken explanations, yet prior work lacked timestamped structured drawing-speech datasets and models capable of predicting synchronized vector strokes.
- **Core Method & Insight**: The authors build the first dataset of 24 paired Excalidraw whiteboard demonstrations and spoken narration across 8 STEM domains, logging millisecond creation timestamps for every vector element. They then fine-tune Qwen2-VL-7B with LoRA to predict complete, speech-aligned structured stroke sequences conditioned on timing signals.
- **Key Results & Positioning**: Stratified 5-fold cross-validation across topics shows timestamp conditioning significantly outperforms ablations and generalizes to unseen STEM subjects, opening structured whiteboard DSLs such as Excalidraw to speech-synchronized generation.

<a id="CV-115"></a>
### 14. LLM2Manim: Pedagogy-Aware AI Generation of STEM Animations (LLM2Manim)
- **Metadata**: `2026-04-07` | `arXiv` | [Paper](https://arxiv.org/abs/2604.05266) | `Forward Code->Video (2D)` · `Manim / Python` | `ID: arxiv:2604.05266`
- **Pain Point**: Unconstrained LLM Manim generation routinely ignores cognitive multimedia learning principles, introduces cross-scene symbol drift, and triggers costly full-script regeneration when localized errors occur.
- **Core Method & Insight**: LLM2Manim embeds multimedia learning principles (segmentation, signaling, dual coding) directly into narration-animation alignment. Technically, it enforces constrained prompt templates, maintains a "symbol ledger" to keep equations and variable notation consistent across scenes, performs localized regeneration on failing blocks only, and incorporates a human-in-the-loop expert review gate prior to rendering.
- **Key Results & Positioning**: In a within-subjects A-B crossover study with 100 undergraduates against PowerPoint slides, LLM2Manim lifts post-test scores to 83% vs. 78% ($p<.001$), delivering learning gains ($d=0.67$), engagement gains ($d=0.94$), and cognitive load reduction ($d=0.41$).

<a id="CV-120"></a>
### 15. ANVIL: Analogies and Videos for Lecturers (ANVIL)
- **Metadata**: `2026-04-15` | `AIED 2026` | [Paper](https://arxiv.org/abs/2605.16295) | [Code/Page](https://github.com/yurinoviello/AI_Metaphors) | `Forward Code->Video (2D)` · `Manim / Python` | `ID: arxiv:2605.16295`
- **Pain Point**: Crafting compelling visual analogies for abstract computer science concepts and turning them into animated lecture aids is time-consuming, while scaling pedagogical quality assessment remains difficult.
- **Core Method & Insight**: Designed for university lecturers, ANVIL transforms a concept definition into an intuitive textual analogy, compiles it into a structured visual script, and synthesizes Manim code with automated repair loops. Evaluation anchors quality via lecturer ratings, then scales assessment using LLM judges for textual analogies and "rendered-video fidelity to the intended script" as an automated proxy metric for video auditing.
- **Key Results & Positioning**: Lecturer evaluations confirm high acceptance and usability of ANVIL's analogy animations, validating the concept -> analogy -> structured script -> Manim lecture-prep workflow.

<a id="CV-123"></a>
### 16. Training and Agentic Inference Strategies for LLM-based Manim Animation Generation (ManimTrainer)
- **Metadata**: `2026-04-20` | `arXiv` | [Paper](https://arxiv.org/abs/2604.18364) | [Code/Page](https://github.com/SuienS/manim-trainer) | `Forward Code->Video (2D)` · `Manim / Python` | `ID: arxiv:2604.18364`
- **Pain Point**: Manim programming blends spatial layout, temporal scheduling, and long-tail API calls, yet the community lacked a systematic study pairing post-training algorithms (SFT/RL) with inference-time agentic self-correction.
- **Core Method & Insight**: Combining the ManimTrainer post-training pipeline and ManimAgent inference framework, this study evaluates SFT + GRPO reinforcement learning (with unified code and rendered-visual rewards) alongside Renderer-in-the-Loop (RITL) and API-doc-augmented RITL-DOC iterative repair across 17 open models (<30B) and 9 train-inference combinations on ManimBench.
- **Key Results & Positioning**: Qwen 3 Coder 30B with GRPO and RITL-DOC achieves a 94% render success rate and 85.7% visual similarity (+3 pp over GPT-4.1), establishing that SFT primarily boosts code correctness while GRPO improves visual quality and responsiveness to exogenous feedback.

<a id="CV-132"></a>
### 17. ALGOGEN: Tool-Generated Verifiable Traces for Reliable Algorithm Visualization (ALGOGEN)
- **Metadata**: `2026-05-12` | `ACL 2026 Findings` | [Paper](https://arxiv.org/abs/2605.12159) | `Forward Code->Video (2D)` · `Manim / TikZ / Three.js (VTA + RSL)` | `ID: arxiv:2605.12159`
- **Pain Point**: End-to-end systems such as Code2Video force LLMs to simultaneously simulate complex algorithm state transitions mentally and satisfy visual layout constraints, causing hallucinations, overlaps, and state jumps.
- **Core Method & Insight**: ALGOGEN cleanly decouples execution from rendering via two formal abstractions: Visual Trace Algebra (VTA), a monoid algebra over visual states and operations produced by running an LLM-written Python algorithm tracer to emit verifiable VTA-JSON traces, and Rendering Style Language (RSL), which parameterizes layout templates for deterministic compilation into Manim, LaTeX/TikZ, or Three.js animations.
- **Key Results & Positioning**: Across 200 LeetCode algorithm visualization tasks, ALGOGEN lifts average success rate from 82.5% (end-to-end baseline) to 99.8% (+17.3%), setting a formal trace-decoupling benchmark for algorithm explainers.

<a id="CV-134"></a>
### 18. See Before You Code: Learning Visual Priors and Spatial Grounding for Educational Animation Generation (OmniManim)
- **Metadata**: `2026-05-15` | `arXiv` | [Paper](https://arxiv.org/abs/2605.15585) | `Forward Code->Video (2D)` · `Manim / Python` | `ID: arxiv:2605.15585`
- **Pain Point**: Even syntactically valid Manim scripts frequently suffer from viewport clipping, element occlusion, leftover objects, and poor proportions due to missing upfront spatial priors and imprecise defect localization.
- **Core Method & Insight**: OmniManim follows a "plan visually, code spatially, repair locally" architecture: a Vision Agent synthesizes sparse keyframe layouts via coarse-to-fine bounding-box denoising with interpolation-aware constraints; Spatial-Grounded Code Supervision (SGCS) aligns coding and diagnosis with the planned layout; and Failure-Localized Rendering Policy Optimization (FLRPO) maps defects to specific objects, time spans, and code spans while balancing render gain, global constraints, and edit cost. The paper also releases ManimLayout-1K and EduRequire-500.
- **Key Results & Positioning**: On EduRequire-500, agentic GPT-5.4 with OmniManim raises final render success over Code2Video from 0.923 to 0.986, layout quality from 0.742 to 0.931, and halves generation time from 148s to 72s.

<a id="CV-153"></a>
### 19. ManimAgent: Self-Evolving Multimodal Agents for Visual Education (ManimAgent)
- **Metadata**: `2026-06-29` | `EMNLP 2026` | [Paper](https://arxiv.org/abs/2606.30296) | [Code/Page](https://manimagent.github.io/) | `Forward Code->Video (2D)` · `Manim / Python` | `ID: arxiv:2606.30296`
- **Pain Point**: Multi-turn visual reflection helps agents repair individual Manim tasks, yet tasks run in isolation and debugging lessons vanish before the next problem begins.
- **Core Method & Insight**: Targeting paper-snippet-to-Manim synthesis without weight updates or manual seeds, ManimAgent builds a self-evolving dual-channel Episodic Memory Bank over its own task stream: after each animation converges, a VLM reviews rendered keyframes to distill positive attributions into $M^+$ (soft reference exemplars) and verified failure patterns into $M^-$ (hard pitfall checklists) retrieved by future tasks.
- **Key Results & Positioning**: Evaluated against no-memory, equal-budget RAG, and shuffled-memory baselines on fixed probes, blind human Pass@1 improves monotonically while reflection turns steadily decline as the memory bank grows.

<a id="CV-164"></a>
### 20. SGA: Plug&Play Geometric Verification for Educational Video Synthesis (SGA)
- **Metadata**: `2026-07-20` | `EMNLP 2026 Findings` | [Paper](https://arxiv.org/abs/2607.18116) | [Code/Page](https://jhedlp.github.io/projects/sga/) | `Forward Code->Video (2D)` · `Manim / Python` | `ID: arxiv:2607.18116`
- **Pain Point**: Code-centric educational pipelines emphasize scripting and pedagogy but lack reliable defenses against text overlap and geometric occlusion, while VLM frame inspection is slow and misses fine-grained spatial collisions.
- **Core Method & Insight**: SGA is a plug-and-play Symbolic Geometric Agent that intercepts LLM-generated Manim scripts and executes partial runs to extract symbolic scene graphs, detecting overlaps, out-of-bounds elements, and occlusion without full pixel rendering to trigger targeted geometric repairs. The authors also propose MVQS (Manim Visual Quality Score), a deterministic render-free spatial integrity metric.
- **Key Results & Positioning**: Across 4 LLM backbones and 2 agent pipelines on MMMC-Code, SGA improves MVQS in 7/8 configurations (peaking at 73.11 for Code2Video + GPT-5.1, +16.1% over baseline) and wins blind human evaluations 84.4% vs. native pipelines and 65.0% vs. VLM Critics.

<a id="CV-192"></a>
### 21. From Content Generation to Learning Support: Pedagogy-Guided Generative Video Tutors for STEM Learning (PIVOT)
- **Metadata**: `2026-09-21` | `EMNLP 2026` | [Paper](https://arxiv.org/abs/2609.24083) | [Code/Page](https://github.com/Chloe-mxxxxc/Pedagogy-Guided-Generative-Video-Tutors-for-STEM-Learning) | `Forward Code->Video (2D)` · `Manim / Code-Centric Educational Video` | `ID: arxiv:2609.24083`
- **Pain Point**: Most generative video pipelines stop at producing coherent visual explainers, omitting explicit pedagogical structuring, instructional quality gates, and closed-loop learner misconception remediation.
- **Core Method & Insight**: PIVOT frames STEM video generation as a learning-support tutor: instructional design principles guide storyboarding, code-centric synthesis pairs with a pedagogical verification harness to validate clarity and instructional alignment, and generated videos connect directly to learner assessments and targeted misconception remediation feedback.
- **Key Results & Positioning**: Experiments and expert reviews across four STEM subjects demonstrate strong pedagogical alignment and perceived learning efficacy, shifting code-driven educational video from one-way content creation to teach-assess-remediate tutoring.

<a id="CV-202"></a>
### 22. MaLiang-Harness: A Programmable Path to Image and Video Generation (MaLiang-Harness)
- **Metadata**: `2026-09-28` | `arXiv` | [Paper](https://arxiv.org/abs/2609.34309) | [Code/Page](https://github.com/gulucaptain/MaLiang-Harness) | `Forward Code->Video (2D)` · `Executable Visual Programs (Python / HTML / SVG)` | `ID: arxiv:2609.34309`
- **Pain Point**: Even when executable visual programs run without syntax errors, a wide chasm separates successful compilation from visual fidelity in layout, appearance, and motion—defined here as the Program-to-Visual (P2V) gap.
- **Core Method & Insight**: Spanning Python, HTML, and SVG backends, MaLiang-Harness organizes MLLM visual programming into a persistent build-verify-revise loop: Persistent Executable Generation (PEG) preserves evolving program state, Traceable Generation Process (TGP) binds every edit to its rendered visual evidence under unified version IDs, and Revision-aware Editing & Verification (REV) enables rollback and pre-delivery verification. The paper also introduces MaLiang-IBench and MaLiang-VBench.
- **Key Results & Positioning**: Evaluating 11 image and 4 video proprietary MLLMs, GPT-6-Astra achieves 100% execution success with 96.0% image and 76.9% video task compliance, while showing standard leaderboards poorly predict programmatic visual synthesis performance.

<a id="CV-226"></a>
### 23. Reels-RSI: Program-Level Self-Improvement for Code-Rendered Explainer Videos (Reels-RSI)
- **Metadata**: `2026-10-10` | `arXiv` | [Paper](https://arxiv.org/abs/2610.14495) | [Code/Page](https://github.com/agentic-loops-x/Reels-RSI) | `Forward Code->Video (2D)` · `Programmatic Animation Code / Deterministic Renderer` | `ID: arxiv:2610.14495`
- **Pain Point**: Pixel videos can be watched but not audited or regression-tested, while black-box prompt or weight tweaks lack deterministic error guards and are easily misled by biased LLM judges.
- **Core Method & Insight**: Treating explainer videos as readable, diffable, unit-testable programs compiled by a deterministic renderer, Reels-RSI retains revision code snapshots and pairs defect-fix diffs into post-mortem lessons. Statically checkable lessons compile into unit-tested memory rules (with must-fail/must-pass tests) that retroactively scan prior artifacts, while director prompt edits require blind holdout gating and human sign-off.
- **Key Results & Positioning**: Across 111 videos, unit-tested rules catch 4 latent bugs in historical artifacts and cut weak-director violations from 30 to 5, while quantifying four automated judge failure modes including 62%–81% order-position bias.

<a id="CV-557"></a>
### 24. SenseNova 6.8 Code2Video: A First Step toward Code-Driven Video Creation with Small Open Models (SenseNova 6.8 Code2Video)
- **Metadata**: `2026-10-27` | `Technical Report` | [Paper](https://github.com/OpenSenseNova/SenseNova-6.8-Code2Video) | [Code/Page](https://github.com/OpenSenseNova/SenseNova-6.8-Code2Video) | `Forward Code->Video (2D)` · `Open-Weight 27B Code-to-Video Generation (HTML/Manim/SVG/3D)` | `ID: slug:sensenova-6-8-code2video-2026`
- **Pain Point**: Frontier code-driven video agents rely almost exclusively on large closed-source models, leaving a lack of compact, open-weight models capable of end-to-end executable animation synthesis and multimodal tool orchestration.
- **Core Method & Insight**: SenseNova 6.8 Code2Video releases a 27B open-weight model tailored for code-driven video creation that synthesizes executable programs (spanning HTML, Manim, SVG, and 3D pipelines) to render structured animations while orchestrating external image, video, 3D modeling, and editing tools.
- **Key Results & Positioning**: As an early dedicated open-weight 27B foundation effort for general code-to-video synthesis and tool orchestration, it establishes an accessible baseline for community research beyond proprietary APIs.

<a id="CV-267"></a>
### 25. ManimCode: Learning Visual Self-Correction for Educational Animation (ManimCode)
- **Metadata**: `2026-11-05` | `arXiv` | [Paper](https://arxiv.org/abs/2611.08294) | [Code/Page](https://liang-zhengyang.github.io/manimcode) | `Forward Code->Video (2D)` · `Manim / Python` | `ID: arxiv:2611.08294`
- **Pain Point**: Compilable Manim animations still suffer from visual glitches and missing pedagogical steps, yet pixels alone do not pinpoint which lines to fix, and prior Manim corpora store only final scripts without iterative repair traces.
- **Core Method & Insight**: ManimCode constructs ManimData—24,034 render-verified, quality-filtered trajectories retaining intermediate scripts, compiler errors, visual critiques, and repair patches via API-doc-grounded generate-render-review-fix loops. Role-conditioned SFT trains a single 4B model as Coder, Critic, and Reviser simultaneously, followed by RL on out-of-distribution self-generated errors using render outcomes and reference-free visual rewards.
- **Key Results & Positioning**: The 4B model boosts render success from 52.6%/82.0% to 96.6%/97.0% on ManimData-test and ManimBench (quality 2.48->2.94 and 3.00->3.44), and lifts long-video completion in two major pipelines from 19/117 and 53/239 to 107/117 and 239/239.

<a id="CV-289"></a>
### 26. CodeReel: Accelerating Code-to-Video Agents with Exact Frame Reuse and Blocking-Aware Scheduling (CodeReel)
- **Metadata**: `2026-11-17` | `arXiv` | [Paper](https://arxiv.org/abs/2611.22967) | `Forward Code->Video (2D)` · `Manim / Frame-Cached Video Rendering Programs` | `ID: arxiv:2611.22967`
- **Pain Point**: Iterative build-inspect-revise loops in code-to-video agents average $2.85 and 11 minutes per session, with over a third spent blocked on rendering—even though 37.5% of final frames were rendered earlier and half of builds abort during early checks.
- **Core Method & Insight**: CodeReel inserts a training-free execution acceleration layer behind existing agent render commands featuring two mechanisms: exact frame reuse keyed by per-frame drawing commands rather than timeline position (enabling zero-error reuse across time-shift edits and even failed builds), and blocking-aware scheduling that prioritizes fast checks and speculatively pre-renders idle frames using recent pass probabilities. The authors also release the replayable EditLoop benchmark.
- **Key Results & Positioning**: On EditLoop, CodeReel cuts wait times by 36.3% over parallel rebuilds and 57.9% over serial baselines (re-rendering only 43.9% of frames on time-shift edits vs. 99.8% under Manim caching), trimming build waits to 0.62x and 0.67x in Claude Code and Codex CLI.

<a id="CV-299"></a>
### 27. ReVAgent: Multi-Agent Reasoning-Intensive Video Generation (ReVAgent)
- **Metadata**: `2026-11-23` | `arXiv` | [Paper](https://arxiv.org/abs/2611.30163) | `Forward Code->Video (2D)` · `Solution Program Execution Traces / Animation Code` | `ID: arxiv:2611.30163`
- **Pain Point**: In reasoning-intensive math and algorithm explainers, visual elements and state transitions frequently contradict spoken explanations because scene generation lacks ground-truth visibility into intermediate computation states.
- **Core Method & Insight**: ReVAgent tightly couples programmatic problem solving, explanatory keyframe design, and animation synthesis over shared execution state: all agents inspect live execution traces from the solver program, directly reusing intermediate values and state snapshots while keyframe checks jointly revise both solver logic and scene code. The authors also calibrate a human-aligned multimodal rubric assessing clarity, step coherence, and visual reasoning.
- **Key Results & Positioning**: On reasoning-heavy math and algorithm tasks, ReVAgent delivers consistent multi-step derivations and exact state evolution graphics tightly aligned with execution traces.

<a id="CV-309"></a>
### 28. VibeVideoAgent: Closing the Perceptual Loop for Code-Driven Video Generation (VibeVideoAgent)
- **Metadata**: `2026-11-25` | `arXiv` | [Paper](https://arxiv.org/abs/2611.34237) | [Code/Page](https://github.com/Kling-Keye/VibeVideoAgent) | `Forward Code->Video (2D)` · `Multi-Medium (Manim / HTML-JS / Remotion / Blender / FFmpeg)` | `ID: arxiv:2611.34237`
- **Pain Point**: Error-free scripts still harbor text overlaps, bad framing, broken interactivity, and narration drift; dumping raw video frames into the main coding session blows up context, while deferring inspection until full-resolution render multiplies rework cost.
- **Core Method & Insight**: VibeVideoAgent runs audio-visual inspection inside short-lived isolated sub-contexts that return only compact, evidence-anchored Findings to the main coder. It introduces a unified multi-clock cross-asset representation backed by 7 perception primitives (coarse-to-fine exploration, multimodal requirement checks, cross-version/reference comparison, local stream measurements) and a lightweight protocol validating high-risk decisions via minimal previews first.
- **Key Results & Positioning**: Across all 239 multi-medium tasks in VibeVideoBench, VibeVideoAgent consistently improves L3 audiovisual quality across Claude Opus 5.5 (4.03->4.43, L2 pass 98.87%->99.35%), GPT-6 Astra (4.03->4.27), and Claude Sonnet 5.5 (3.97->4.10), with up to +0.56 audio-visual sync gain.

<a id="CV-335"></a>
### 29. EcoVid: Efficient Code to Video with a Token-Saving and Geometry-Aware Agent Harness (EcoVid)
- **Metadata**: `2026-11-30` | `arXiv` | [Paper](https://arxiv.org/abs/2611.40472) | [Code/Page](https://github.com/yuriYanZeXuan/EcoVid) | `Forward Code->Video (2D)` · `Remotion / HyperFrames / Manim` | `ID: arxiv:2611.40472`
- **Pain Point**: Trajectory profiling shows over two-thirds of agent turns and tokens go to mechanical bookkeeping—manual frame-offset math, pixel-by-pixel screenshot audits, and uncached history replays—causing high cost alongside layout collisions and audio drift.
- **Core Method & Insight**: Spanning Remotion, HyperFrames, and Manim, EcoVid offloads mechanical bookkeeping to three deterministic runtime mechanisms: symbolic TTS timing anchors schedule cues symbolically and bind measured speech spans at runtime to eliminate cumulative drift; geometry-aware feedback inspects structured scene trees to pinpoint overlaps, occlusion, overflow, and low contrast with zero vision tokens; and boundary-only context compression preserves byte-identical prefixes to maximize KV-cache hits.
- **Key Results & Positioning**: On a 60-topic bilingual benchmark across all three backends, EcoVid cuts token usage by 84% and API cost by 57%, slashes layout defects to 2.8%, and maintains tight audio-visual synchronization.
