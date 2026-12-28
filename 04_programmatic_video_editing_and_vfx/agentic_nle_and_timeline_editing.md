# Agentic Non-Linear Video Editing, Executable Timelines & Motion Code

> [<- Back to Branch Overview](./README.md) | [<- Back to Root Overview](../README_en.md) | Sibling Subfile: [Procedural VFX, Particle Systems, 3DGS Physics & Shaders](./procedural_vfx_and_shaders.md)

This subfile catalogs **25** verified papers (`2023–2026`) focused on the code-driven post-production and non-linear editing (NLE) paradigm: **existing footage + executable programs/timelines -> edited video**. Beginning with **motion graphics vectorization** ([Motion Vectorization](#CV-015)), **LLM-assisted Python timeline editing** ([LAVE](#CV-423)), and **cinematic OpenTimelineIO post-production** ([FilMaster](#CV-495)), the field expanded into **multi-agent NLE orchestration and music-beat synchronization** ([EditDuet](#CV-058), [Prompt-Driven Agentic Video Editing](#CV-061), [CutClaw](#CV-111), [DIRECT](#CV-113), [GLANCE](#CV-114), [Crayotter (System)](#CV-143)), **edge CLI command synthesis** ([ELLMPEG](#CV-085)), and **visual execution harnesses for general coding agents** ([VIVID](#CV-284), [VE-Coder](#CV-592), [UniVA-Skill](#CV-597)). In late 2026, it further crystallized along three frontiers: **verifier-grounded RL and constrained optimization for executable timelines** ([Crayotter (GRPB)](#CV-172), [RefineCut](#CV-180), [Precise Duration Control](#CV-560), [InstructMontage](#CV-322)), **industrial project/template compilation and text-scene co-design** ([Melo Game Creative Studio (melo-gcs)](#CV-442), [TemplateCraft](#CV-195), [PRProducer](#CV-364), [AdMuse Video](#CV-416), [ACT (Make Room for the Text)](#CV-594)), and **decoupling video motion and 3D edits via local 3D proxies, point-track code, or lifted 3D scene programs** ([ProxyEditor](#CV-378), [Agentic Video Motion Editing](#CV-396), [Video Editing is a Coding Problem](#CV-602)).

## Quick Index (Chronological Order, 25 Papers)

| # | Date | Short Name | Venue | Code / Medium | Core Positioning |
|---:|:---:|:---|:---:|:---|:---|
| 1 | 2023-09-26 | [Motion Vectorization](#CV-015) | SIGGRAPH Asia 2023 (ACM TOG) | Vector Motion Graphics Programs | De-renders pixel motion graphics into SVG motion programs with a declarative transformation API |
| 2 | 2024-02-15 | [LAVE](#CV-423) | ACM IUI 2024 | LLM Agent -> Python Timeline Editing Functions | Auto-captions footage and bridges LLM-planned Python timeline edits with direct UI refinement |
| 3 | 2025-06-23 | [FilMaster](#CV-495) | arXiv | Multi-Track OpenTimelineIO (OTIO) Timeline Specifications | Reference-guided shot generation plus Rough/Fine Cut OTIO post-production driven by simulated audience feedback |
| 4 | 2025-09-13 | [EditDuet](#CV-058) | SIGGRAPH 2025 | FFmpeg / MoviePy / NLE Timeline Scripts | Editor-Critic dual-agent sequential NLE assembly with learned inter-agent communication |
| 5 | 2025-09-20 | [Prompt-Driven Agentic Video Editing](#CV-061) | arXiv | FFmpeg / MoviePy / NLE Timeline Scripts | Semantic indexing and guided memory compression for transparent multi-hour narrative editing |
| 6 | 2026-01-17 | [ELLMPEG](#CV-085) | MMSys 2026 | FFmpeg / VVenC CLI Scripts | Edge-deployed local LLM combining tool-aware RAG and self-reflection for verified FFmpeg/VVenC CLI commands |
| 7 | 2026-03-31 | [CutClaw](#CV-111) | arXiv | FFmpeg / MoviePy / NLE Timeline Scripts | Playwriter-Editor-Reviewer MLLM agent system syncing hours-long raw footage to music shifts |
| 8 | 2026-04-06 | [DIRECT](#CV-113) | arXiv | FFmpeg / MoviePy / NLE Timeline Scripts | Formulates mashup creation as MMCSP via a Screenwriter-Director-Editor cascade |
| 9 | 2026-04-06 | [GLANCE](#CV-114) | ACM MM 2026 | FFmpeg / MoviePy / NLE Timeline Scripts | Bi-loop global-local coordination with O-T-A-V inner refinement and conflict negotiation |
| 10 | 2026-05-31 | [Crayotter (System)](#CV-143) | AACL-IJCNLP 2026 (System Demonstrations) | Timeline Blueprints / Video Editing Tools | Artifact-first traceable long-form editing workbench persisting blueprints, tool calls, and intermediate renders |
| 11 | 2026-08-03 | [Crayotter (GRPB)](#CV-172) | arXiv | Timeline Execution / Video Editing Agents | Trains a 9B long-horizon editing agent via Group-Relative Preference Backpropagation (GRPB) |
| 12 | 2026-08-26 | [RefineCut](#CV-180) | EMNLP 2026 | Typed Executable Editing Timeline / Patches | Deterministic constraint-ledger verifier powering multi-teacher distillation and 8B self-evolution |
| 13 | 2026-09-20 | [Melo Game Creative Studio (melo-gcs)](#CV-442) | Technical Report | CLI Editable Video Projects / Headless Chromium + After Effects & Blender | Reusable element library, CLI video-to-project reconstruction, and headless Chromium/AE/Blender ad variants |
| 14 | 2026-09-25 | [TemplateCraft](#CV-195) | arXiv | Client-Executable Video Effect Templates / DSL | Compiles natural language into client-executable effect templates with targeted rollback and persistent assets |
| 15 | 2026-11-02 | [Precise Duration Control](#CV-560) | UIST 2026 | LLM Scoring + MILP Constrained Timeline Optimization | Combines LLM semantic clip scoring with MILP optimization for exact millisecond-level duration targets |
| 16 | 2026-11-16 | [VIVID](#CV-284) | arXiv | Shell / FFmpeg / Video Editing Scripts (Coding Agents) | Training-free visual harness giving general coding agents versioned audiovisual inspection and timeline coordinates |
| 17 | 2026-11-27 | [InstructMontage](#CV-322) | arXiv | Executable Multi-Track Editing Timeline | Unified VLM with Beat-Aware Hierarchical Reward (BAHR) and instruction-aware shot compression for multi-track cuts |
| 18 | 2026-12-03 | [PRProducer](#CV-364) | arXiv | Executable Code / DSL | Emulates human nested-sequence editing workflows trained on 10,504 annotated CreativePR project traces |
| 19 | 2026-12-07 | [ProxyEditor](#CV-378) | arXiv | Executable Code World Model + Video Renderer | Edit-local executable 3D proxy compiler cutting proxy cost >20x for task-agnostic structural video editing |
| 20 | 2026-12-10 | [Agentic Video Motion Editing](#CV-396) | arXiv | Python Point-Track Transformation Code | Coding agent measures dense point tracks and writes Python track transforms to steer track-conditioned V2V |
| 21 | 2026-12-17 | [AdMuse Video](#CV-416) | arXiv | Declarative Multimedia Canvas / Executable Project | Marketing skill library and reference-guided replication compiling ads onto a declarative multimedia canvas |
| 22 | 2026-12-22 | [VE-Coder](#CV-592) | arXiv | Coding-Agent Video Editing Harness (Code Edits + Generative Models) | Coding-agent editing harness unifying grounded observation, persistent asset/job state, and video-model compositing |
| 23 | 2026-12-22 | [ACT (Make Room for the Text)](#CV-594) | arXiv | Layout Contract & Deterministic Text Rendering + Video Diffusion | Joint text-scene planning with shared layout contracts, deterministic string rendering, and verifier-guided dual evolution |
| 24 | 2026-12-22 | [UniVA-Skill](#CV-597) | arXiv | Remotion + FFmpeg + ASS Subtitles + WebCodecs Deterministic Composition | Full-stack commercial production harness packaging 99 skills, 7 pipelines, and approval-bound execution contracts |
| 25 | 2026-12-23 | [Video Editing is a Coding Problem](#CV-602) | arXiv | Executable 3D Scene Programs Lifted from Source Video | Two-loop coding-agent editing that lifts source footage into 3D scene code for training-free geometric and physics edits |

---

## Detailed Paper Summaries

<a id="CV-015"></a>
### 1. Editing Motion Graphics Video via Motion Vectorization and Transformation (Motion Vectorization)
- **Metadata**: `2023-09-26` | `SIGGRAPH Asia 2023 (ACM TOG)` | [Paper](https://arxiv.org/abs/2309.14642) | [Code/Page](https://github.com/sxzhang25/MotionVectorization-ProgramTransformation) | `Programmatic Video Editing & VFX` · `Vector Motion Graphics Programs` | `ID: arxiv:2309.14642`
- **Pain Point**: Motion graphics videos used in web design, digital advertising, animated logos, and title sequences are stored as low-level pixel frame sequences, stripping away object hierarchies, motion trajectories, and occlusion relationships and making post-hoc structural edits difficult.
- **Core Method & Insight**: The paper introduces a motion vectorization pipeline that converts pixel-level motion graphics videos into structured SVG motion programs capturing object shapes, temporal trajectories, and layer occlusions, so outputs can be rendered in any browser and edited in standard SVG tools. On top of this representation, a declarative Program Transformation API enables programmatic rewrites of timing, motion, and appearance—supporting music-beat retiming, motion texture overlays, and collision-preserving appearance swaps.
- **Key Results & Positioning**: Published at SIGGRAPH Asia 2023 (ACM TOG), this foundational work bridged inverse video-to-program recovery with programmatic video editing by lifting flat raster animations into editable vector motion code.

<a id="CV-423"></a>
### 2. LAVE: LLM-Powered Agent Assistance and Language Augmentation for Video Editing (LAVE)
- **Metadata**: `2024-02-15` | `ACM IUI 2024` | [Paper](https://arxiv.org/abs/2402.10294) | [Code/Page](https://www.dgp.toronto.edu/~bryanw/lave/) | `Programmatic Video Editing & VFX` · `LLM Agent -> Python Timeline Editing Functions` | `ID: arxiv:2402.10294`
- **Pain Point**: While video creation has become widespread, the expertise and effort required for footage screening, rough cutting, and sequencing still pose steep barriers for novice editors.
- **Core Method & Insight**: LAVE integrates LLMs into the non-linear editing workflow through dual agent assistance and language augmentation. It automatically generates language descriptions of user footage as a semantic foundation; when a user specifies editing objectives, the agent plans steps and invokes Python timeline editing functions to retrieve, trim, and sequence clips, while seamlessly allowing direct timeline UI manipulation for manual refinement of agent actions.
- **Key Results & Positioning**: Published at ACM IUI 2024; an eight-participant user study spanning novices to proficient editors validated LAVE's effectiveness and yielded core human-AI co-creation design principles for early agentic video editing.

<a id="CV-495"></a>
### 3. FilMaster: Bridging Cinematic Principles and Generative AI for Automated Film Generation (FilMaster)
- **Metadata**: `2025-06-23` | `arXiv` | [Paper](https://arxiv.org/abs/2506.18899) | [Code/Page](https://filmaster-ai.github.io/) | `Programmatic Video Editing & VFX` · `Multi-Track OpenTimelineIO (OTIO) Timeline Specifications` | `ID: arxiv:2506.18899`
- **Pain Point**: Existing automated film generation systems often lack authentic camera language and cinematic pacing, producing templated visuals, flat narratives, and uneditable flattened outputs.
- **Core Method & Insight**: FilMaster integrates real-world cinematic principles into an end-to-end two-stage pipeline yielding industry-standard editable OpenTimelineIO (OTIO) outputs: (1) a Reference-Guided Generation Stage using a Multi-shot Synergized RAG Camera Language Design module backed by a corpus of 440,000 film clips; and (2) a Generative Post-Production Stage featuring an Audience-Centric Cinematic Rhythm Control module that executes Rough Cut and Fine Cut audiovisual assembly informed by simulated audience feedback.
- **Key Results & Positioning**: Alongside the FilmEval benchmark for AI-generated films, extensive experiments show FilMaster outperforms baselines in camera language design and cinematic rhythm control while preserving industry-standard timeline editability.

<a id="CV-058"></a>
### 4. EditDuet: A Multi-Agent System for Video Non-Linear Editing (EditDuet)
- **Metadata**: `2025-09-13` | `SIGGRAPH 2025` | [Paper](https://arxiv.org/abs/2509.10761) | `Programmatic Video Editing & VFX` · `FFmpeg / MoviePy / NLE Timeline Scripts` | `ID: arxiv:2509.10761`
- **Pain Point**: Prior automated editing research focused primarily on clip retrieval or assistive UI widgets, leaving the actual sequential assembly of non-linear editing (NLE) timelines to human editors.
- **Core Method & Insight**: EditDuet formulates language-driven NLE as a sequential decision-making process coordinated by two specialized agents: an Editor agent that takes raw clips and natural language instructions to iteratively invoke standard NLE tools and build timeline sequences, and a Critic agent that evaluates intermediate cuts, returns natural language revision feedback, or triggers final rendering. The authors also introduce a learning-based inter-agent communication approach and examine an LLM-as-a-judge metric aligned with human preferences.
- **Key Results & Positioning**: Evaluated at SIGGRAPH 2025 with quantitative metrics and a user study, EditDuet substantially outperforms prior methods in clip coverage, duration-constraint satisfaction, and human preference.

<a id="CV-061"></a>
### 5. Prompt-Driven Agentic Video Editing System: Autonomous Comprehension of Long-Form, Story-Driven Media (Prompt-Driven Agentic Video Editing)
- **Metadata**: `2025-09-20` | `arXiv` | [Paper](https://arxiv.org/abs/2509.16811) | [Code/Page](https://github.com/Memories-ai-labs/vea-open-source) | `Programmatic Video Editing & VFX` · `FFmpeg / MoviePy / NLE Timeline Scripts` | `ID: arxiv:2509.16811`
- **Pain Point**: Editing multi-hour, narrative-rich footage is bottlenecked by the cognitive load of searching, tracking characters, inferring motivations, and linking dispersed events—tasks where naive transcript or embedding retrieval breaks down.
- **Core Method & Insight**: The system presents a modular, prompt-driven editing pipeline centered on semantic indexing, allowing creators to restructure hours of footage through free-form language rather than manual timeline scrubbing. Through temporal segmentation, guided memory compression, and cross-granularity fusion, it builds a global narrative representation and emits interpretable intermediate traces of plot, dialogue, emotion, and context that users can inspect and refine.
- **Key Results & Positioning**: Evaluated across 400+ videos using expert ratings, QA benchmarks, and human preference studies, the framework demonstrates scalable narrative coherence while balancing automation with creator control.

<a id="CV-085"></a>
### 6. ELLMPEG: An Edge-based Agentic LLM Video Processing Tool (ELLMPEG)
- **Metadata**: `2026-01-17` | `MMSys 2026` | [Paper](https://arxiv.org/abs/2602.00028) | [Code/Page](https://github.com/zoha-az/ELLMPEG) | `Programmatic Video Editing & VFX` · `FFmpeg / VVenC CLI Scripts` | `ID: arxiv:2602.00028`
- **Pain Point**: Using cloud LLMs to generate video-processing CLI scripts eases tool complexity but introduces high energy consumption, privacy risks from uploading raw footage, and recurring API costs.
- **Core Method & Insight**: ELLMPEG is an edge-deployed agentic LLM framework that generates and locally verifies executable FFmpeg and Versatile Video Codec (VVenC) commands without external cloud APIs. It couples tool-aware Retrieval-Augmented Generation (RAG) to ground syntax and flags with iterative self-reflection that executes commands locally and repairs failures from runtime diagnostics, evaluated on a newly curated 480-query FFmpeg/VVenC benchmark.
- **Key Results & Positioning**: Published at MMSys 2026; pairing ELLMPEG with open-weight Qwen2.5 yields 78% average command-generation accuracy at zero recurring API cost, outperforming competing open-source models in validity, throughput, latency, and energy efficiency.

<a id="CV-111"></a>
### 7. CutClaw: Agentic Hours-Long Video Editing via Music Synchronization (CutClaw)
- **Metadata**: `2026-03-31` | `arXiv` | [Paper](https://arxiv.org/abs/2603.29664) | [Code/Page](https://github.com/GVCLab/CutClaw) | `Programmatic Video Editing & VFX` · `FFmpeg / MoviePy / NLE Timeline Scripts` | `ID: arxiv:2603.29664`
- **Pain Point**: Turning hours of raw footage into tightly music-synchronized short videos requires repetitive screening and rhythmic alignment that remain labor-intensive for creators.
- **Core Method & Insight**: CutClaw orchestrates multiple Multimodal Language Models (MLLMs) across three specialized roles: first applying hierarchical multimodal decomposition to extract fine-grained details and global visual/audio structures, then assigning a Playwriter Agent to structure the long-term storyline and anchor scenes to musical shifts, and finally pairing Editor and Reviewer Agents to iteratively select and refine fine-grained clips against aesthetic and semantic criteria.
- **Key Results & Positioning**: Experiments demonstrate clear improvements over prior automated baselines in visual quality, narrative consistency, and music-beat synchronization, supported by an open-source multi-agent codebase.

<a id="CV-113"></a>
### 8. DIRECT: Video Mashup Creation via Hierarchical Multi-Agent Planning and Intent-Guided Editing (DIRECT)
- **Metadata**: `2026-04-06` | `arXiv` | [Paper](https://arxiv.org/abs/2604.04875) | [Code/Page](https://github.com/AK-DREAM/DIRECT) | `Programmatic Video Editing & VFX` · `FFmpeg / MoviePy / NLE Timeline Scripts` | `ID: arxiv:2604.04875`
- **Pain Point**: Video mashup creation requires simultaneous coordination across semantic, visual, and auditory levels, yet existing automated editors overlook cross-level orchestration, causing abrupt visual jumps and musical misalignment.
- **Core Method & Insight**: The authors formulate video mashup creation as a Multimodal Coherency Satisfaction Problem (MMCSP) and implement a three-tier cascade in DIRECT: a Screenwriter agent anchors global structure to source materials, a Director agent instantiates adaptive editing intents and shot guidance, and an Editor agent executes intent-guided sequence optimization. They also release Mashup-Bench with dedicated visual-continuity and auditory-alignment metrics.
- **Key Results & Positioning**: Across Mashup-Bench objective metrics and human subjective evaluations, DIRECT outperforms state-of-the-art automated editing baselines and establishes a structured MMCSP formulation for hierarchical mashup agents.

<a id="CV-114"></a>
### 9. GLANCE: A Global-Local Coordination Multi-Agent Framework for Music-Grounded Non-Linear Video Editing (GLANCE)
- **Metadata**: `2026-04-06` | `ACM MM 2026` | [Paper](https://arxiv.org/abs/2604.05076) | [Code/Page](https://github.com/ZihaoLinQZ/GLANCE-Video-Editing-Agent) | `Programmatic Video Editing & VFX` · `FFmpeg / MoviePy / NLE Timeline Scripts` | `ID: arxiv:2604.05076`
- **Pain Point**: Fixed pipelines and simple retrieval-and-concatenation approaches struggle on diverse prompts and heterogeneous footage collections, frequently suffering from cross-segment repetition, narrative breaks, and global constraint conflicts when sub-timelines are merged.
- **Core Method & Insight**: GLANCE introduces a bi-loop architecture where an outer loop constructs long-horizon plans and task graphs while an inner loop runs an Observe-Think-Act-Verify cycle for local segment refinement. To resolve cross-segment conflicts, it pairs preventive and corrective coordination via a context controller, conflict-region decomposition, and bottom-up dynamic negotiation, alongside the factorized MVEBench benchmark and an agent-as-a-judge evaluator.
- **Key Results & Positioning**: Accepted at ACM MM 2026; using a shared GPT-4o-mini backbone, GLANCE outperforms the strongest baseline by 33.2% and 15.6% across two task settings, corroborated by human evaluation.

<a id="CV-143"></a>
### 10. Crayotter: Traceable Multi-Agent Workflows for Long-Form Video Editing (Crayotter (System))
- **Metadata**: `2026-05-31` | `AACL-IJCNLP 2026 (System Demonstrations)` | [Paper](https://arxiv.org/abs/2606.07636) | [Code/Page](https://github.com/idwts/Crayotter) | `Programmatic Video Editing & VFX` · `Timeline Blueprints / Video Editing Tools` | `ID: arxiv:2606.07636`
- **Pain Point**: Long-form editing spans asset retrieval, multimodal analysis, timeline assembly, narration/subtitle alignment, and iterative rendering, yet conventional multi-agent pipelines bury intermediate state inside transient chat logs that are opaque to inspect or resume after failure.
- **Core Method & Insight**: Crayotter is an open-source multimodal workbench organized around coverage-aware material preparation, artifact-grounded editing research, and tool-grounded timeline execution. Retrieval reports, video analyses, editing blueprints, scheduler events, tool calls, intermediate renders, and final exports are persisted as first-class inspectable artifacts, enabling progress monitoring, failure diagnosis, job resumption, and resource-aware asynchronous scheduling.
- **Key Results & Positioning**: Published at AACL-IJCNLP 2026 (System Demonstrations); in a 23-theme evaluation, Crayotter achieves the highest overall human score (3.40/5)—with its largest margins in theme alignment, narrative coherence, and editing smoothness—and provides the traceable runtime later paired with GRPB post-training.

<a id="CV-172"></a>
### 11. Crayotter: Learning Long-Horizon Video Editing Agents via Group-Relative Preference Backpropagation (Crayotter (GRPB))
- **Metadata**: `2026-08-03` | `arXiv` | [Paper](https://arxiv.org/abs/2608.02694) | [Code/Page](https://github.com/idwts/Crayotter) | `Programmatic Video Editing & VFX` · `Timeline Execution / Video Editing Agents` | `ID: arxiv:2608.02694`
- **Pain Point**: Long-horizon video editing agents only observe final-render quality after dozens of coupled decisions, and because editing quality is subjective and uncalibrated across diverse briefs, global scalar rewards are ambiguous and provide weak temporal credit assignment.
- **Core Method & Insight**: Observing that fixing the request, source pool, and production constraints converts subjective quality into an ordinal comparison among comparable rollouts, the authors propose Group-Relative Preference Backpropagation (GRPB). GRPB maps within-task rankings to zero-sum advantages and distributes bounded credit across semantic editing segments using a lagged allocator and guarded transmission, trained and evaluated on a project-disjoint, horizon-stratified editing suite.
- **Key Results & Positioning**: The resulting 9B open-weight Crayotter model improves both editing trajectories and final renders, surpassing multiple proprietary systems on AgenticVBench and blinded human evaluations.

<a id="CV-180"></a>
### 12. Plans You Can Check: Verifier-Grounded Learning of an Open-Weight Planner for Executable Video-Editing (RefineCut)
- **Metadata**: `2026-08-26` | `EMNLP 2026` | [Paper](https://arxiv.org/abs/2608.25622) | [Code/Page](https://github.com/Lancelot-wy/RefineCut) | `Programmatic Video Editing & VFX` · `Typed Executable Editing Timeline / Patches` | `ID: arxiv:2608.25622`
- **Pain Point**: Prompted frontier wrappers for video editing are costly and lack hard constraint guarantees, while imitating a single teacher's repair trajectory fails because editing admits no unique ground-truth fix.
- **Core Method & Insight**: RefineCut formalizes executable video-editing planning by having an open-weight planner emit structured patches over a typed timeline (clip selection, trimming, ordering, transitions, duration, and music alignment) validated by a deterministic verifier against an explicit constraint ledger. Training proceeds via verifier-replayed multi-teacher distillation—keeping verifier-best repairs—followed by RefineCut-Evo self-evolution on verifier-scored preference pairs so the 8B model operates in a closed loop without teacher calls at inference.
- **Key Results & Positioning**: Published at EMNLP 2026; on RefineCut-Bench (3,578 tasks, 7,971 captioned clips, 499 music tracks), distillation lifts the Video-Editing Score from 0.620 to 0.858 and RefineCut-Evo reaches 0.924, transferring across Llama-3.1-8B and GLM-4-9B to match or exceed frontier teachers.

<a id="CV-442"></a>
### 13. A Reusable Production System for Casual Puzzle Game Ad Creatives: Design, Implementation, and Production Practice (Melo Game Creative Studio (melo-gcs))
- **Metadata**: `2026-09-20` | `Technical Report` | [Paper](https://arxiv.org/abs/2612.17416) | `Programmatic Video Editing & VFX` · `CLI Editable Video Projects / Headless Chromium + After Effects & Blender` | `ID: arxiv:2612.17416`
- **Pain Point**: Casual puzzle-game advertisements require frequent variants swapping tile faces, materials, stacks, and pacing, where generative video editing struggles to preserve local edits across frames and professional source projects go under-reused.
- **Core Method & Insight**: Melo Game Creative Studio (melo-gcs) connects external agents, a multimodal element library, and professional tools by separating gameplay recordings, presentation timing, and element references inside editable projects. Agents either modify existing source projects or reconstruct editable projects from reference videos via the melo-gcs CLI with save-and-reload frame checks, rendering variants via headless Chromium GPU pipelines and handing off to native After Effects or Blender when higher visual polish is required.
- **Key Results & Positioning**: In production logs across 18 groups of four variants, 72 videos were exported in a two-hour run with 50 (69.4%) passing internal review and deployment at under US$1 in model token charges per video.

<a id="CV-195"></a>
### 14. TemplateCraft: Agentic Visual Template Generation (TemplateCraft)
- **Metadata**: `2026-09-25` | `arXiv` | [Paper](https://arxiv.org/abs/2609.31451) | `Programmatic Video Editing & VFX` · `Client-Executable Video Effect Templates / DSL` | `ID: arxiv:2609.31451`
- **Pain Point**: One-click short-video visual templates convert uploaded user images into styled videos, but authoring reusable client-executable templates still demands heavy manual asset preparation and effect-workflow assembly.
- **Core Method & Insight**: TemplateCraft compiles natural-language instructions into client-executable visual templates across four stages: planning, material generation, effect-workflow generation, and protocol compilation. Its Planner-Evaluator loop leverages execution feedback for targeted rollback rather than full restarts, uses stage-level and long-term memory for parameter-free revision, and binds persistent style assets to maintain visual consistency across diverse user inputs.
- **Key Results & Positioning**: On TemplateBench (derived from 60 real-world templates), TemplateCraft raises Qwen3-VL image/video generation success rates from 56.7%/30.0% (Planner-only best-of-3) to 66.7%/50.0% and matches or surpasses a GPT-4o Planner-only baseline after iterative revision.

<a id="CV-560"></a>
### 15. Precise Duration Control for Video Editing via LLM Scoring and Constrained Optimization (Precise Duration Control)
- **Metadata**: `2026-11-02` | `UIST 2026` | [Paper](https://doi.org/10.1145/3830398.3830510) | `Programmatic Video Editing & VFX` · `LLM Scoring + MILP Constrained Timeline Optimization` | `ID: doi:10.1145/3830398.3830510`
- **Pain Point**: Practical video editing frequently imposes strict hard duration budgets while still requiring the assembled cut to preserve engaging, semantically informative content—a tradeoff purely heuristic or unconstrained LLM planners struggle to satisfy reliably.
- **Core Method & Insight**: Published at UIST 2026, this hybrid approach decouples semantic judgment from combinatorial timing: Large Language Models assign semantic relevance labels and utility scores to candidate video clips, after which Mixed-Integer Linear Programming (MILP) solves a constrained optimization problem to assemble timelines meeting exact millisecond-level duration targets.
- **Key Results & Positioning**: Demonstrates how pairing LLM semantic scoring with exact MILP solvers guarantees deterministic, millisecond-accurate duration compliance in automated timeline assembly.

<a id="CV-284"></a>
### 16. VIVID: A Visual Harness for Agentic Video Editing (VIVID)
- **Metadata**: `2026-11-16` | `arXiv` | [Paper](https://arxiv.org/abs/2611.20688) | [Code/Page](https://github.com/yuwenhan07/VIVID) | `Programmatic Video Editing & VFX` · `Shell / FFmpeg / Video Editing Scripts (Coding Agents)` | `ID: arxiv:2611.20688`
- **Pain Point**: General-purpose coding agents (such as Codex and Claude Code) excel at writing code and shell scripts, yet struggle on video post-production because they lack on-demand audiovisual inspection, versioned observation tracking, and precise temporal localization.
- **Core Method & Insight**: VIVID provides a training-free, plug-and-play visual harness exposing on-demand video frame inspection, audio analysis, and transcription tools to native coding agents. Every observation is indexed alongside its media version and exact temporal coordinates, allowing agents to retrieve prior evidence, execute edits using native coding and FFmpeg/shell tools, and inspect rendered outputs to drive iterative refinement.
- **Key Results & Positioning**: On AgenticVBench (100 tasks across Assembly, Repair, Sequencing, and Repurpose), VIVID lifts Codex to 58.6% (+20.2 percentage points over native Codex) and boosts Claude Code and OpenCode to 55.1% and 37.1%, respectively.

<a id="CV-322"></a>
### 17. InstructMontage: Beat-Aware Learning for Instruction-Guided Multi-Track Video Editing (InstructMontage)
- **Metadata**: `2026-11-27` | `arXiv` | [Paper](https://arxiv.org/abs/2611.36998) | `Programmatic Video Editing & VFX` · `Executable Multi-Track Editing Timeline` | `ID: arxiv:2611.36998`
- **Pain Point**: Training a model for instruction-guided multi-track editing is hindered by sparse exact-position rewards that fail to teach narrative ordering, high visual token costs across many candidate shots, and limited multi-track supervision.
- **Core Method & Insight**: InstructMontage trains a unified VLM via SFT and GRPO to output deterministically renderable multi-track timelines coordinating shot arrangements, subtitles, and stylized text. Its three pillars are Beat-Aware Hierarchical Reward (BAHR)—using pseudo narrative beats from reference edits for beat-grouping and within-beat ordering rewards without test-time annotations—Instruction-Aware Shot Compression (IASC) via distilled attention-based token selection, and the aligned MTVE-Bench benchmark.
- **Key Results & Positioning**: Unifies narrative-beat RL supervision, efficient multi-shot visual token compression, and deterministic multi-track timeline generation inside a single end-to-end VLM.

<a id="CV-364"></a>
### 18. PRProducer: Automated Video Creation with a Human-Like Creative Workflow (PRProducer)
- **Metadata**: `2026-12-03` | `arXiv` | [Paper](https://arxiv.org/abs/2612.05608) | [Code/Page](https://github.com/mttry/PRProducer) | `Programmatic Video Editing & VFX` · `Executable Code / DSL` | `ID: arxiv:2612.05608`
- **Pain Point**: Existing automated video creation and MLLM editing methods oversimplify professional NLE workflows, sacrificing fine-grained compositional control and post-generation editability.
- **Core Method & Insight**: PRProducer mirrors a human editor's four-stage workflow: collecting assets from user instructions, organizing them into a nested sequence hierarchy, formulating asset-specific editing guidance against current composition goals, and autoregressively predicting and executing tool calls to assemble an editable project. To train tool-use fluency, the authors introduce CreativePR, a dataset of 10,504 video projects annotated with fine-grained operation traces.
- **Key Results & Positioning**: Extensive experiments across diverse creation tasks and visual styles show PRProducer outperforms existing baselines, empowering non-specialists to produce editable, professional-grade video projects.

<a id="CV-378"></a>
### 19. ProxyEditor: Learning Task-Agnostic Video Editing via Edit-Local Executable 3D Proxies (ProxyEditor)
- **Metadata**: `2026-12-07` | `arXiv` | [Paper](https://arxiv.org/abs/2612.10888) | [Code/Page](https://github.com/Yuanhong-Zheng/proxyeditor) | `Programmatic Video Editing & VFX` · `Executable Code World Model + Video Renderer` | `ID: arxiv:2612.10888`
- **Pain Point**: End-to-end text-to-pixel editors entangle spatiotemporal planning with pixel synthesis, failing on multi-step temporal choreography, causal reasoning, and reference-guided structural transfer, while reconstructing full 3D scenes for every edit is redundant and slow.
- **Core Method & Insight**: ProxyEditor decouples planning from rendering through an Edit-Local Proxy Compiler: a multimodal coding agent plans timing, motion trajectories, physical contacts, and target geometry in 3D code modeling only the edit-local structural delta (cutting proxy cost >20x below full-scene reconstruction) via a plan-compile-verify-patch pipeline. The rendered structural proxy video then conditions a pretrained video generator adapted for structural rendering to synthesize source-consistent photorealistic output.
- **Key Results & Positioning**: Trained solely on ProxyTemp-5K, ProxyEditor lifts open-weight INT8 MiniMax-H3 on OmniEdit-Bench by 27.2% overall (+93.2% temporal) and generalizes zero-shot on reasoning (+45.8%) and reference (+25.1%), outperforming MiniMax-H3 (Proprietary), Wan 3.0, and Seedance 2.5.

<a id="CV-396"></a>
### 20. Agentic Video Motion Editing with Point Tracks (Agentic Video Motion Editing)
- **Metadata**: `2026-12-10` | `arXiv` | [Paper](https://arxiv.org/abs/2612.17336) | [Code/Page](https://agentic-video-motion-editing.github.io/) | `Programmatic Video Editing & VFX` · `Python Point-Track Transformation Code` | `ID: arxiv:2612.17336`
- **Pain Point**: Edits that alter what happens—such as changing a pass target or knocking down all ten bowling pins—must modify local actions and causal consequences while locking the rest of the scene, where instruction-based editors and T2V models frequently fail.
- **Core Method & Insight**: The framework uses dense point tracks as an explicit code interface: a coding agent measures source-video motion into point tracks using vision tools, writes Python code to transform source tracks into instruction-aligned target tracks (moving edited regions while keeping unchanged tracks fixed), and feeds the target tracks into a track-conditioned V2V generator. A fresh agent session reviews the output and revises the track-transformation code upon user feedback.
- **Key Results & Positioning**: Across edits involving actions, object interactions, and physical events, this measure-transform-render loop surpasses both open video editors and commercial video generators in edit accuracy and scene preservation.

<a id="CV-416"></a>
### 21. AdMuse Video: A Video Agent for End-to-End Advertising Video Production (AdMuse Video)
- **Metadata**: `2026-12-17` | `arXiv` | [Paper](https://arxiv.org/abs/2612.28881) | [Code/Page](https://github.com/Tencent/AdMuse) | `Programmatic Video Editing & VFX` · `Declarative Multimedia Canvas / Executable Project` | `ID: arxiv:2612.28881`
- **Pain Point**: General-purpose video agents lack domain-specific advertising craft and conversion-oriented pacing, making end-to-end commercial video production both visually misaligned and hard to reuse across products.
- **Core Method & Insight**: AdMuse Video distills real-world advertisements into a library of marketing skills and creative exemplars, enabling an agent to turn multimodal product inputs into narrative plans and marketing assets compiled onto a declarative multimedia canvas for executable, reusable project assembly. A reference-guided replication framework extracts high-performing ad skeletons and adapts them to new target products, evaluated on the newly built AdMuse-Replica benchmark spanning 10 creative categories and 14 industries.
- **Key Results & Positioning**: In head-to-head human evaluations, AdMuse Video wins 62.3% preference over general-purpose video creation baselines while delivering a 2.6x speedup over general agentic frameworks.

<a id="CV-592"></a>
### 22. VE-Coder: Harnessing Coding Agents for Video Editing (VE-Coder)
- **Metadata**: `2026-12-22` | `arXiv` | [Paper](https://arxiv.org/abs/2612.36125) | `Programmatic Video Editing & VFX` · `Coding-Agent Video Editing Harness (Code Edits + Generative Models)` | `ID: arxiv:2612.36125`
- **Pain Point**: Instruction-driven video editing demands flexible orchestration between generative video models and deterministic programmatic operations while preserving unedited source content and temporal consistency across shifted segments.
- **Core Method & Insight**: VE-Coder places a general-purpose coding agent at the center of an adaptive editing harness integrating three pillars: grounded edit execution (using source-video observations to inform both code scripts and generative prompts), persistent editing state (tracking asset histories, generation jobs, and searchable task context), and complementary output assessment (combining visual inspection with delivery and preservation checks across timeline-shifted clips) without rigid tool ordering.
- **Key Results & Positioning**: Evaluated on CoVEBench and IVEBench across two Seedance backends and two coding agents, VE-Coder substantially improves over direct model invocation, lifting Codex average editing scores by 11–16 points across both benchmarks and backends.

<a id="CV-594"></a>
### 23. Make Room for the Text: Self-Evolving Agentic Text-Scene Co-Design for Informative Video Generation (ACT (Make Room for the Text))
- **Metadata**: `2026-12-22` | `arXiv` | [Paper](https://arxiv.org/abs/2612.36434) | [Code/Page](https://zhenbangdu.github.io/ACT-project-page/) | `Programmatic Video Editing & VFX` · `Layout Contract & Deterministic Text Rendering + Video Diffusion` | `ID: arxiv:2612.36434`
- **Pain Point**: Informative videos such as tutorials, advertisements, and public-service clips require exact on-screen text to appear at specified times and positions without occluding subjects—a requirement where direct generative models frequently misspell text or collide with foreground content.
- **Core Method & Insight**: ACT (Agentic Text-Scene Co-Design) plans text and scene jointly while rendering them separately: a shared layout contract reserves negative space for text and guides subject placement before scene generation, after which text placement adapts to the generated video, renders strings deterministically, and undergoes verification-driven targeted repair. To eliminate recurring failures, verifier-guided dual evolution uses shared execution feedback to co-evolve both the agent harness and the video generator, paired with the five-domain IVBench benchmark.
- **Key Results & Positioning**: On IVBench, ACT consistently outperforms commercial and open-weight baselines, lifting timing accuracy from 0.831 to 0.933 and text-subject separation from 0.805 to 0.918, with further gains from dual evolution.

<a id="CV-597"></a>
### 24. UniVA-Skill: A Full-Stack Agent Harness for Video Production Automation (UniVA-Skill)
- **Metadata**: `2026-12-22` | `arXiv` | [Paper](https://arxiv.org/abs/2612.37753) | [Code/Page](https://github.com/UniVA-Verse/Univa-Skill) | `Programmatic Video Editing & VFX` · `Remotion + FFmpeg + ASS Subtitles + WebCodecs Deterministic Composition` | `ID: arxiv:2612.37753`
- **Pain Point**: Although modern video models can synthesize impressive individual shots, single-prompt generation rarely meets commercial production standards requiring strict brief adherence, cross-shot craft consistency, accountability, and post-delivery editability.
- **Core Method & Insight**: UniVA-Skill is an open-source full-stack harness equipping the UniVA Plan-Act agent with 99 packaged Skills and 7 Pipelines spanning 33 media tools (including Remotion, FFmpeg, ASS subtitles, and WebCodecs) unified under one protocol for coding agents, resumable services, and a web timeline editor. Two control mechanisms—Skill-to-Workflow Planning (converting briefs into reviewable storyboards, frozen-prompt execution contracts, and output checks) and Approval-Bound Execution (gating media calls to human-approved plan versions)—keep every production decision traceable.
- **Key Results & Positioning**: In paired Seedance 2.5 commercial case studies, UniVA-Skill films satisfy 16/16 brief criteria versus 11/16 for direct generation while exposing exact timestamped execution traces for failure localization.

<a id="CV-602"></a>
### 25. Video Editing is a Coding Problem: Editing Videos via 3D Scene Programs (Video Editing is a Coding Problem)
- **Metadata**: `2026-12-23` | `arXiv` | [Paper](https://arxiv.org/abs/2612.39604) | [Code/Page](https://nagara214.github.io/video-editing-as-coding/) | `Programmatic Video Editing & VFX` · `Executable 3D Scene Programs Lifted from Source Video` | `ID: arxiv:2612.39604`
- **Pain Point**: Editing videos directly in pixel or latent space packs 3D geometry, physical dynamics, and multi-step planning implicitly into neural weights, causing failures under viewpoint shifts, physics-grounded edits, and multi-instruction edits while making errors opaque to diagnose.
- **Core Method & Insight**: Shifting video editing from pixels to executable 3D scene code, the authors build a training-free, two-loop workflow driven by general LLM coding agents: a reconstruction agent first lifts the source video into a reusable 3D scene program, an inner-loop editing agent rapidly tests and refines the 3D scene code (and edits the first frame when needed) without expensive video generation, and an outer loop inspects the synthesized video against the instruction to guide further code revisions.
- **Key Results & Positioning**: Achieves #1 rank among general-purpose video editors across all four public benchmarks evaluating instruction following, compositional editing, reasoning, and physical consistency without any video-editing model training.
