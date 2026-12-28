# Visual Programming, Temporal Logic & Spatial Code for Video Reasoning

[<- Back to Branch Overview](./README.md)

This topic curates **21 papers** (2023–2026) that formalize video understanding and evaluation as **executable programs and symbolic verification**, tracing three progressively deeper methodological waves: **(1) Procedural Visual QA & Iterative Planning** (2023–2025), originating with training-free Python visual API orchestration in ViperGPT and ProViQ, advancing through feedback patching and in-context self-refinement in VURF, multi-stage modular external memory in MoReVQA, hierarchical event graphs in ENTER, neuro-symbolic procedural knowledge modules in KML, program-complexity difficulty estimation in VideoQA Program Complexity, and critic-augmented dynamic tool execution in CAViAR to fast/slow adaptive program routing in VideoPro; **(2) Temporal Logic & Neuro-Symbolic Formal Verification** (2024–2026), evolving along NSVS (state machines + TL formulae) -> NeuS-QA (video automaton model checking) -> RT-NeuS (real-time batched KV-Cache verification at up to 13x speedup), and branching into deterministic evidence routing in TimeLogicQA Evidence Routing, LTL-inspired video generation evaluation in FVScore, and three-valued logic sufficiency gating in EviChain; and **(3) Explicit 3D/Spatiotemporal Code & Physics-Engine Grounding** (2026), where Thinking with Spatial Code, Geometric Code, Spatial Harness, WRAP, Agentic Geometric Perception, and CourtCode compile videos into 3D bounding boxes, addressable point-cloud variables, executable physics-engine states, per-sample geometry programs, or compiled sports spatiotemporal codes to overcome the spatial hallucinations of implicit VLMs.

## Quick Comparison Index

| # | Date | Short Name | Core Code / Symbolic Medium | Key Mechanism & Highlight | Jump |
|---:|:---:|---|---|---|---|
| 1 | 2023-03-14 | **ViperGPT** | Python Visual API Subroutines | Training-free LLM composition of vision-language modules into Python programs | [Details](#CV-012) |
| 2 | 2023-12-01 | **ProViQ** | Python Video Tool Programs | Video-native retrieval/tracking/trimming primitives; up to +25% zero-shot VideoQA gain | [Details](#CV-022) |
| 3 | 2024-03-16 | **NSVS (Neuro-Symbolic Video Understanding)** | State Machines + Temporal Logic | Decouples per-frame VLM perception from state-machine/TL reasoning; +9–15% F1 on driving | [Details](#CV-424) |
| 4 | 2024-03-21 | **VURF** | Self-Refining Visual Programs | GPT-3.5 error patching for unsupported calls + iterative in-context demonstration refinement | [Details](#CV-425) |
| 5 | 2024-04-09 | **MoReVQA** | Multi-Stage Modular Programs + Memory | Decouples event parsing, grounding, and reasoning with shared external memory | [Details](#CV-426) |
| 6 | 2025-01-24 | **ENTER** | Event Graph + Parsing Code | Converts video into temporal/causal/hierarchical event graph iteratively updated for code | [Details](#CV-036) |
| 7 | 2025-03-19 | **KML (Neuro-Symbolic Procedural VideoQA)** | Neural Knowledge Modules + Programs | Learns procedural KG relations as neural modules orchestrated by LLM; releases PKR-QA | [Details](#CV-429) |
| 8 | 2025-05-19 | **VideoQA Program Complexity** | Visual Program Complexity Proxy | Measures question difficulty via generated program complexity; builds 1.9x harder benchmark | [Details](#CV-043) |
| 9 | 2025-09-09 | **CAViAR** | Iterative Programs + Trajectory Critic | Replaces static scripts with closed-loop tool calls and trajectory critic filtering | [Details](#CV-434) |
| 10 | 2025-09-22 | **VideoPro (FS-VisPR)** | Adaptive Fast/Slow Program Workflows | Fast-thinking VideoLLM for easy queries; slow-thinking programs + parameter search for hard ones | [Details](#CV-062) |
| 11 | 2025-09-22 | **NeuS-QA** | Temporal Logic + Video Automaton | Translates queries to TL specs and model-checks automata before feeding verified clips to VLM | [Details](#CV-435) |
| 12 | 2026-02-26 | **RT-NeuS** | Real-Time TL Formal Verification | Coarse-to-fine sampling + batched proposition KV-Cache reuse for up to 13x speedup | [Details](#CV-100) |
| 13 | 2026-03-05 | **Thinking with Spatial Code** | Structured 3D Spatial Code | Unified 6D object parsing/tracking + spatial rubric RL; new VSI-Bench SOTA | [Details](#CV-103) |
| 14 | 2026-05-31 | **TimeLogicQA Evidence Routing** | Deterministic Temporal Verifiers | Length/operator routing + structured visual evidence + deterministic reduction (81.8 AvgAcc) | [Details](#CV-142) |
| 15 | 2026-09-28 | **Geometric Code** | Training-Free Monocular Spatial Code | Back-projects segmentation/depth/pose into explicit 3D code; +24.1 absolute distance on 2B/4B | [Details](#CV-201) |
| 16 | 2026-11-08 | **Spatial Harness** | Physics-Engine Executable World State | Perceiver instantiates 3D scene in physics engine; Reasoner simulates viewpoints (71.14% MindCube) | [Details](#CV-274) |
| 17 | 2026-11-17 | **FVScore** | LTL-Style Neuro-Symbolic Evaluation | Compiles explicit/implicit propositions + soft temporal operators with timestamped violation reports | [Details](#CV-287) |
| 18 | 2026-11-30 | **WRAP (World As a Program)** | Addressable 3D Point-Cloud Variables | Reconstructs persistent-ID 3D object variables for MLLM spatial programs (+35.3% IoU) | [Details](#CV-336) |
| 19 | 2026-12-03 | **Agentic Geometric Perception** | Per-Sample Geometry Programs | Test-time coding agent synthesizes custom geometry pipelines per input; up to 5.8x gain | [Details](#CV-365) |
| 20 | 2026-12-04 | **EviChain** | Question Logic Programs (QLP) | Criterion-guided evidence composition + three-valued sufficiency gating (86.21% purely symbolic) | [Details](#CV-370) |
| 21 | 2026-12-22 | **CourtCode** | Compiled Spatiotemporal Code | Training-free ball/rim/possession code + cascaded when-then-what basketball event reasoning | [Details](#CV-596) |

---

## Detailed Paper Summaries (Chronological Order)

<a id="CV-012"></a>
### 1. ViperGPT: Visual Inference via Python Execution for Reasoning (ViperGPT)
- **Metadata**: `2023-03-14` | `ICCV 2023` | [Paper](https://arxiv.org/abs/2303.08128) | [Code/Page](https://viper.cs.columbia.edu/) | `Bidirectional / Video<->Code Reasoning` · `Python / Executable Video Reasoning Code` | `ID: arxiv:2303.08128`
- **Pain Point**: End-to-end multimodal models entangle low-level visual perception with high-level logical reasoning inside opaque weights, sacrificing interpretability and compositional generalization, while jointly training neural modules with program generators is notoriously difficult to optimize.
- **Core Method & Insight**: ViperGPT uses a code-generation LLM conditioned on a natural-language query and a visual API specification to synthesize executable Python programs that orchestrate pretrained vision-language modules (object detection, depth estimation, cropping, and VQA) as subroutines. Executing control flow, spatial comparisons, and logical checks in a standard Python interpreter produces answers without any additional fine-tuning, cleanly decoupling perception from reasoning and yielding an auditable program trace.
- **Key Results & Positioning**: Achieved then-state-of-the-art zero-shot performance across multiple complex image and video reasoning benchmarks, establishing the foundational paradigm of training-free LLM visual programming via Python tool composition.

<a id="CV-022"></a>
### 2. Zero-Shot Video Question Answering with Procedural Programs (ProViQ)
- **Metadata**: `2023-12-01` | `ECCV 2024` | [Paper](https://arxiv.org/abs/2312.00937) | [Code/Page](https://rccchoudhury.github.io/proviq2023) | `Bidirectional / Video<->Code Reasoning` · `Python / Executable Video Reasoning Code` | `ID: arxiv:2312.00937`
- **Pain Point**: Early visual programming frameworks focused mainly on static image QA and lacked video-specific primitives and robust execution interfaces for cross-frame temporal dependencies, long-horizon event localization, and audio/subtitle streams.
- **Core Method & Insight**: ProViQ (Procedural Video Querying) casts open-ended zero-shot VideoQA as synthesizing and executing concise procedural Python programs. The prompt exposes a curated library of video-oriented visual APIs (including keyframe/clip retrieval, multi-object tracking across frames, captioning, and action recognition), allowing the LLM to decompose queries into sequential sub-tasks and seamlessly generalize the same code-orchestration mechanism to multi-object tracking and basic programmatic video editing.
- **Key Results & Positioning**: Set new state-of-the-art results across short, long, open-ended, and multimodal VideoQA benchmarks, achieving up to 25% relative gains over prior methods as an early milestone for procedural video programming.

<a id="CV-424"></a>
### 3. Towards Neuro-Symbolic Video Understanding (NSVS (Neuro-Symbolic Video Understanding))
- **Metadata**: `2024-03-16` | `ECCV 2024` | [Paper](https://arxiv.org/abs/2403.11021) | [Code/Page](https://github.com/UTAustin-SwarmLab/Neuro-Symbolic-Video-Search-Temporal-Logic) | `Bidirectional / Video<->Code Reasoning` · `State Machines & Temporal Logic (TL) Formulae for Video` | `ID: arxiv:2403.11021`
- **Pain Point**: Video foundation models such as VideoLLaMA and ViCLIP excel at short-clip semantics but entangle frame-level perception with long-range temporal logic inside one deep network, making them brittle on multi-frame retrieval and complex temporal event sequences.
- **Core Method & Insight**: NSVS introduces a co-designed neuro-symbolic architecture that separates visual semantic grounding from long-horizon temporal reasoning: a pretrained VLM extracts discrete per-frame semantic propositions at the front end, while formal state machines and Temporal Logic (TL) formulae maintain explicit state memory at the back end to deterministically verify sequential and compositional event constraints over extended video streams.
- **Key Results & Positioning**: Outperformed GPT-4-based reasoning baselines by 9%–15% F1 on complex event recognition in Waymo and NuScenes autonomous-driving videos, pioneering the "frame-level VLM propositions + temporal-logic state machine" line of research.

<a id="CV-425"></a>
### 4. VURF: A General-purpose Reasoning and Self-refinement Framework for Video Understanding (VURF)
- **Metadata**: `2024-03-21` | `NeurIPS 2024 Workshop (Video-Language Models)` | [Paper](https://arxiv.org/abs/2403.14743) | [Code/Page](https://github.com/ahmad-573/vurf) | `Bidirectional / Video<->Code Reasoning` · `Executable Visual Programs with Self-Refinement for Video` | `ID: arxiv:2403.14743`
- **Pain Point**: Few-shot visual program synthesis for video frequently hallucinates unsupported module calls or mismatches API signatures, while static hand-crafted in-context examples rigidly constrain the model's programmatic expressiveness.
- **Core Method & Insight**: VURF (Video Understanding and Reasoning Framework) leverages LLM in-context generalization from minimal "instruction-to-high-level-program" pairs and fortifies execution with two general strategies: first, a GPT-3.5 feedback generator automatically catches and repairs calls to unsupported functions; second, an iterative self-refinement loop updates in-context demonstrations so initial structured programs align progressively better with unconstrained reasoning outputs.
- **Key Results & Positioning**: Consistently improved visual programming accuracy across diverse tasks including VideoQA, video anticipation, pose estimation, and multi-video QA, validating feedback repair plus demonstration self-refinement for general video code.

<a id="CV-426"></a>
### 5. MoReVQA: Exploring Modular Reasoning Models for Video Question Answering (MoReVQA)
- **Metadata**: `2024-04-09` | `CVPR 2024` | [Paper](https://arxiv.org/abs/2404.06511) | [Code/Page](http://juhongm999.github.io/morevqa) | `Bidirectional / Video<->Code Reasoning` · `Multi-Stage Modular Executable Sub-Programs & External Memory` | `ID: arxiv:2404.06511`
- **Pain Point**: Early single-stage visual programmers emit the entire reasoning program before inspecting any video frames, causing plans to drift from actual visual content and collapse on complex long-form videos.
- **Core Method & Insight**: MoReVQA decomposes fragile single-stage planning into three specialized, training-free modular stages linked by a shared external memory: an event parser decomposes the query and target sub-events; a grounding stage synthesizes sub-programs to localize each event in space and time and writes grounded facts into memory; and a reasoning stage executes programmatic inference over the retrieved memory entries, producing inspectable intermediate artifacts at every step.
- **Key Results & Positioning**: Achieved state-of-the-art performance across NExT-QA, iVQA, EgoSchema, and ActivityNet-QA without task-specific training, and extended naturally to grounded QA and paragraph captioning.

<a id="CV-036"></a>
### 6. ENTER: Event Based Interpretable Reasoning for VideoQA (ENTER)
- **Metadata**: `2025-01-24` | `arXiv` | [Paper](https://arxiv.org/abs/2501.14194) | `Bidirectional / Video<->Code Reasoning` · `Event Graph / Symbolic VideoQA` | `ID: arxiv:2501.14194`
- **Pain Point**: Top-down interpretable video programs often plan reasoning steps detached from low-level visual evidence, whereas bottom-up end-to-end visual models achieve stronger perceptual robustness at the expense of interpretability.
- **Core Method & Insight**: ENTER bridges video observations and executable reasoning code with an Event Graph whose nodes represent discrete video events and whose directed edges explicitly encode temporal, causal, and hierarchical relationships. A Hierarchical Iterative Update mechanism constructs and refines the event graph directly from the video before generating executable graph-parsing code to answer the query, infusing fine-grained visual semantics into program planning while keeping the full reasoning path transparent.
- **Key Results & Positioning**: Outperformed prior top-down interpretable methods across NExT-QA, IntentQA, and EgoSchema, approaching bottom-up end-to-end accuracy with clear event-level traceability.

<a id="CV-429"></a>
### 7. Neuro Symbolic Knowledge Reasoning for Procedural Video Question Answering (KML (Neuro-Symbolic Procedural VideoQA))
- **Metadata**: `2025-03-19` | `arXiv` | [Paper](https://arxiv.org/abs/2503.14957) | [Code/Page](https://github.com/LUNAProject22/KML) | `Bidirectional / Video<->Code Reasoning` · `LLM-Generated Executable Neuro-Symbolic Reasoning Programs` | `ID: arxiv:2503.14957`
- **Pain Point**: Instructional and procedural VideoQA demands compositional reasoning over "tool-purpose-step-task" knowledge, where pure LLM prompting and black-box neural networks lack structured relational constraints and verifiable multi-step bounds.
- **Core Method & Insight**: KML (Knowledge Module Learning) learns procedural knowledge-graph relations as dedicated neural knowledge modules (e.g., tool usage, step membership) and prompts an LLM to compose and execute neuro-symbolic reasoning programs over them with auditable intermediate states. The authors theoretically establish optimality conditions for mapping knowledge-graph relations to neural modules and derive expected error bounds for multi-step execution, while integrating COIN, ConceptNet, and LLM-verified extractions into a Procedural Knowledge Graph (PKG) and the PKR-QA benchmark.
- **Key Results & Positioning**: Systematically surpassed pure LLM and black-box neural baselines on PKR-QA with strong structural generalization and step-by-step explainability, accompanied by open-source code and dataset release.

<a id="CV-043"></a>
### 8. Understanding Complexity in VideoQA via Visual Program Generation (VideoQA Program Complexity)
- **Metadata**: `2025-05-19` | `ICML 2025` | [Paper](https://arxiv.org/abs/2505.13429) | [Code/Page](https://ceyzaguirre4.github.io/codeplexity) | `Bidirectional / Video<->Code Reasoning` · `Visual Program Generation for VideoQA` | `ID: arxiv:2505.13429`
- **Pain Point**: Existing VideoQA benchmarks rely on human intuition to craft "hard" questions, yet experiments show humans poorly predict which queries actually stump machine models, yielding skewed difficulty distributions that fail to scale with stronger systems.
- **Core Method & Insight**: This work introduces a data-driven complexity analysis framework that converts natural-language VideoQA queries into executable visual programs and uses generated program complexity as a quantitative proxy for question difficulty. By decomposing programs into fine-grained visual and logical primitives, the algorithm pinpoints the hardest primitive combinations correlated with failure in any target model family and guides automated synthesis of tougher questions.
- **Key Results & Positioning**: Program complexity correlates significantly better with real model performance than human difficulty ratings, enabling automatic construction of a VideoQA benchmark 1.9x harder than NExT-QA.

<a id="CV-434"></a>
### 9. CAViAR: Critic-Augmented Video Agentic Reasoning (CAViAR)
- **Metadata**: `2025-09-09` | `arXiv` | [Paper](https://arxiv.org/abs/2509.07680) | `Bidirectional / Video<->Code Reasoning` · `Iterative Python Video-Reasoning Programs + Trajectory Critic` | `ID: arxiv:2509.07680`
- **Pain Point**: On long-video reasoning benchmarks such as LVBench, Neptune, and ActivityNet-RTL, static single-shot visual programs (like ViperGPT or MoReVQA) cannot adapt subsequent execution to intermediate visual returns or automatically detect derailed reasoning chains.
- **Core Method & Insight**: CAViAR wraps video perception modules as callable sub-agents and tools, replacing fixed scripts with closed-loop iterative agentic programming where each retrieval, cropping, or inspection call informs the next action dynamically. Inspired by text reasoning critics, it adds a dedicated trajectory Critic trained to distinguish successful from failed execution traces and filter out unreliable reasoning paths.
- **Key Results & Positioning**: Delivered strong gains across LVBench, Neptune, and ActivityNet-RTL, advancing visual programming from open-loop scripts toward critic-guided iterative video agents.

<a id="CV-062"></a>
### 10. VideoPro: Adaptive Program Reasoning for Long Video Understanding (VideoPro (FS-VisPR))
- **Metadata**: `2025-09-22` | `ACL 2026` | [Paper](https://arxiv.org/abs/2509.17743) | `Bidirectional / Video<->Code Reasoning` · `Visual Program Workflows for Long VideoQA` | `ID: arxiv:2509.17743`
- **Pain Point**: Prior visual program workflows depend heavily on closed-source frontier LLMs, lack systematic multi-step planning, and incur high latency and execution failure rates when running full programs uniformly on every long-video query.
- **Core Method & Insight**: VideoPro proposes a cognition-inspired Fast-Slow Adaptive Visual Program Reasoning framework (FS-VisPR). It equips long-video pipelines with efficient clip-retrieval and caption-search modules and aligns an open-source language model (FS-LLM) using fast/slow reasoning traces; at inference, simple questions are answered quickly by a VideoLLM while low-confidence or complex queries trigger slow programmatic reasoning with automatic fallback and multi-variant module parameter search.
- **Key Results & Positioning**: Substantially boosted open-source visual program reliability on long videos, reaching 50.4% accuracy on LVBench (surpassing GPT-4o) and matching Qwen2.5VL-72B on VideoMME.

<a id="CV-435"></a>
### 11. NeuS-QA: Grounding Long-Form Video Understanding in Temporal Logic and Neuro-Symbolic Reasoning (NeuS-QA)
- **Metadata**: `2025-09-22` | `arXiv` | [Paper](https://arxiv.org/abs/2509.18041) | [Code/Page](https://utaustin-swarmlab.github.io/NeuS-QA/) | `Bidirectional / Video<->Code Reasoning` · `Temporal Logic Specifications + Video Automaton Model Checking` | `ID: arxiv:2509.18041`
- **Pain Point**: Uniform frame sampling under strict token budgets drops subtle event transitions in long videos, while heuristic keyframe retrieval offers no formal guarantee that retrieved clips satisfy compositional ordering or causal logic constraints.
- **Core Method & Insight**: NeuS-QA provides a training-free, plug-and-play neuro-symbolic pipeline for long-form VideoQA: it translates natural-language questions into formal temporal-logic specifications encoding event relationships, constructs a video automaton capturing frame-level event evolution, and runs formal model checking to retrieve all logically verified video segments before passing only those grounded clips to a frozen VLM.
- **Key Results & Positioning**: Improved accuracy by over 10% on LongVideoBench and CinePile—especially on event ordering, causal, and multi-step queries—and laid the formal foundation for real-time RT-NeuS.

<a id="CV-100"></a>
### 12. RT-NeuS: Towards Real-Time Neuro-Symbolic Video Understanding via Adaptive Temporal Verification (RT-NeuS)
- **Metadata**: `2026-02-26` | `NeuS 2026` | [Paper](https://arxiv.org/abs/2602.23553) | `Bidirectional / Video<->Code Reasoning` · `Temporal-Logic Formal Verification for Long VideoQA` | `ID: arxiv:2602.23553`
- **Pain Point**: Formal model checking over video automata achieves strong temporal accuracy, but invoking a VLM window-by-window to ground atomic propositions makes neuro-symbolic VideoQA up to 130x slower than standard VLM inference.
- **Core Method & Insight**: RT-NeuS preserves formal temporal-logic guarantees while slashing inference latency through two optimizations: coarse-to-fine adaptive sampling isolates a compact set of query-relevant, visually distinct windows from thousands of frames, and batched proposition detection with KV-Cache reuse evaluates all atomic propositions in a single forward pass without redundant visual encoding, backed by theoretical latency upper bounds in video length, proposition count, and sampling density.
- **Key Results & Positioning**: Achieved up to 13x speedup on a single NVIDIA H200 GPU across LongVideoBench, Video-MME, and MLVU while matching or exceeding prior neuro-symbolic accuracy.

<a id="CV-103"></a>
### 13. Thinking with Spatial Code for Physical-World Video Reasoning (Thinking with Spatial Code)
- **Metadata**: `2026-03-05` | `arXiv` | [Paper](https://arxiv.org/abs/2603.05591) | [Code/Page](https://github.com/Beckschen/spatialcode) | `Bidirectional / Video<->Code Reasoning` · `Structured 3D Spatial Code for Physical Video QA` | `ID: arxiv:2603.05591`
- **Pain Point**: Physical-world spatial VideoQA requires consistent multi-frame 3D orientation, scale, and viewpoint reasoning, where end-to-end VLMs operating implicitly on RGB frames are prone to severe geometric hallucinations.
- **Core Method & Insight**: Thinking with Spatial Code compiles raw RGB videos into explicit, temporally coherent structured 3D Spatial Code via a specialized encoder fusing image features with geometric predictions in a unified 6D object parsing and cross-frame tracking backbone. Representing objects as oriented 3D bounding boxes and semantic tags lets the LLM compute directly over explicit spatial variables, further aligned via reinforcement learning with a Spatial Rubric Reward encouraging perspective-sensitive, geometrically grounded reasoning.
- **Key Results & Positioning**: Surpassed leading proprietary VLMs to set a new state of the art on VSI-Bench, validating the "explicit 3D spatial code + RL alignment" paradigm.

<a id="CV-142"></a>
### 14. Temporal Evidence Routing with Structured Visual Evidence for TimeLogicQA (TimeLogicQA Evidence Routing)
- **Metadata**: `2026-05-31` | `arXiv` | [Paper](https://arxiv.org/abs/2606.01106) | `Bidirectional / Video<->Code Reasoning` · `Programmatic Temporal Verifiers for VideoQA` | `ID: arxiv:2606.01106`
- **Pain Point**: Fine-grained temporal logic queries—spanning event existence, ordering, persistence, boundary conditions, and temporal overlap in TimeLogicQA—cause pure end-to-end MLLMs to miss dense interval boundaries and flip answers under noise.
- **Core Method & Insight**: This pipeline separates visual perception from symbolic temporal reasoning via dynamic evidence routing: queries are parsed into target events, answer modes, candidates, and temporal-logic operators, routing short videos to ordered full-frame evidence and long videos to candidate event windows. An MLLM emits structured visual evidence from which programmatic verifiers recover dense action intervals and deterministic reducers compute operator-specific conclusions, reconciled by conservative fusion only when visual evidence, temporal programs, and confidence checks agree.
- **Key Results & Positioning**: Reached 81.8 AvgAcc on the official TimeLogicQA test set, demonstrating high reliability from dynamic routing, deterministic temporal reduction, and conservative fusion.

<a id="CV-201"></a>
### 15. Geometric Encoding for Spatial Reasoning in Vision-Language Models (Geometric Code)
- **Metadata**: `2026-09-28` | `arXiv` | [Paper](https://arxiv.org/abs/2609.34148) | `Bidirectional / Video<->Code Reasoning` · `Deterministic Geometry-to-Spatial-Code Pipeline for Video` | `ID: arxiv:2609.34148`
- **Pain Point**: Current VLMs readily recognize what objects appear in a video but remain unreliable on metric distances, object dimensions, and cross-frame identity consistency—especially compact 2B/4B open-weight models unable to extract metric geometry directly from pixels.
- **Core Method & Insight**: Geometric Code builds a completely training-free, deterministic perception-to-geometry pipeline: perception models extract object segmentation, labels, depth maps, camera poses, and intrinsics from monocular RGB video, and a deterministic geometric engine performs 3D back-projection, cross-frame fusion, and denoising to compile explicit spatial code (3D positions, sizes, counts, pairwise distances, appearance order, and room geometry) injected into VLM prompts alongside or in place of video frames.
- **Key Results & Positioning**: Boosted 2B and 4B open-source VLMs by +4.1 percentage points on average on VSI-Bench—including a +24.1-point surge on absolute distance estimation—proving explicit geometric text channels close small-model spatial gaps.

<a id="CV-274"></a>
### 16. Spatial Harness: Grounding Spatial Reasoning in Executable World States with Physics Engines (Spatial Harness)
- **Metadata**: `2026-11-08` | `NeurIPS 2026` | [Paper](https://arxiv.org/abs/2611.11344) | [Code/Page](https://github.com/tmlr-group/Spatial-Harness) | `Bidirectional / Video<->Code Reasoning` · `Python / Physics Simulation Code` | `ID: arxiv:2611.11344`
- **Pain Point**: VLMs rely on internal implicit representations for scene understanding and mental rotation, which frequently misinterpret partial views and fail to enforce rigid-body and geometric constraints during imagined viewpoint shifts.
- **Core Method & Insight**: Spatial Harness grounds spatial reasoning in an executable world state inside a physics engine through a closed Perceiver-Reasoner loop: the Perceiver combines query-derived scene constraints with geometric estimators to instantiate objects and cameras in a shared 3D coordinate frame inside the simulator, while the Reasoner executes explicit viewpoint transformations and spatial queries to obtain exact metric readouts and re-rendered views.
- **Key Results & Positioning**: Validated across MindCube, SAT, MMSI-Bench, and SpatialRGPT-Bench; lifted Qwen3.5-27B on MindCube from 52.70% to 71.14% (+7.52 over pySpatial), reaching 98.25% with ground-truth poses (vs. 71.81% internal reasoning).

<a id="CV-287"></a>
### 17. FVScore: Specification-Driven Neuro-Symbolic Video Evaluation (FVScore)
- **Metadata**: `2026-11-17` | `arXiv` | [Paper](https://arxiv.org/abs/2611.22673) | [Code/Page](https://dxlong2000.github.io/FVSCORE/) | `Bidirectional / Video<->Code Reasoning` · `Temporal-Logic Neuro-Symbolic Verification for Video Gen` | `ID: arxiv:2611.22673`
- **Pain Point**: Existing video generation evaluators rely on holistic MLLM scoring or coarse vision-language metrics that correlate imperfectly with human judgment and cannot pinpoint exact timestamps of temporal, physical, or cross-modal violations.
- **Core Method & Insight**: FVScore (Faithfulness Video Score) introduces a specification-driven neuro-symbolic evaluation framework: it compiles prompt requirements into explicit propositions while augmenting implicit physical, temporal, and cross-modal consistency propositions, grounds each proposition frame-by-frame into confidence trajectories using specialized perception tools, and evaluates composite alignment with soft temporal operators inspired by Linear Temporal Logic (LTL) plus Perception-Aware Calibration to suppress imperceptible noise.
- **Key Results & Positioning**: Outperformed monolithic and agentic evaluators in human preference correlation across public and complex multi-event benchmarks, delivering timestamped, visually grounded violation diagnostics.

<a id="CV-336"></a>
### 18. World As a Program: Programmable Spatial Reasoning for Multimodal LLMs (WRAP (World As a Program))
- **Metadata**: `2026-11-30` | `arXiv` | [Paper](https://arxiv.org/abs/2611.40532) | [Code/Page](https://dreammr.github.io/WoRld-As-a-Program/) | `Bidirectional / Video<->Code Reasoning` · `Programmable 3D World States from Video for MLLMs` | `ID: arxiv:2611.40532`
- **Pain Point**: MLLMs lack geometric grounding in implicit latent spaces, while earlier explicit pipelines often yield incomplete or distorted single-frame geometry that breaks downstream spatial reasoning and scene editing.
- **Core Method & Insight**: WRAP (WoRld As a Program) compiles ordinary video observations into addressable, executable 3D scene states for MLLMs: 3D reconstruction extracts candidate object point clouds bound to persistent cross-frame visual identifiers as Grounded Variables, allowing the MLLM to inspect tagged frames, select query-relevant object variables, and write and execute Python spatial programs directly over the bound 3D point clouds for both QA and scene editing.
- **Key Results & Positioning**: Set a new state of the art on ReVSI (up to +5.2% accuracy) and improved EditRoom-DB scene editing by up to +35.3% IoU over prior methods, showing the dual utility of programmable 3D object variables.

<a id="CV-365"></a>
### 19. Agentic Geometric Perception (Agentic Geometric Perception)
- **Metadata**: `2026-12-03` | `arXiv` | [Paper](https://arxiv.org/abs/2612.06322) | [Code/Page](https://agentic-geometric-perception.github.io) | `Bidirectional / Video<->Code Reasoning` · `Coding Agent Per-Sample Programs for Video/3D Geometry` | `ID: arxiv:2612.06322`
- **Pain Point**: Classical feed-forward and optimization-based 3D geometric perception pipelines follow hard-coded inference flows that cannot adaptively recover from unusual viewpoints, heavy occlusion, or out-of-distribution wild video inputs.
- **Core Method & Insight**: Agentic Geometric Perception shifts test-time compute from searching over predictions to searching over the inference pipeline itself: an off-the-shelf coding agent treats standard geometric algorithms (pose estimation, point tracking, depth, and view synthesis) as callable tools and, without training, writes, executes, inspects intermediate outputs, and iteratively revises a bespoke geometric program tailored to each individual image or video sample.
- **Key Results & Positioning**: Across 12 tasks and 16 benchmark settings spanning camera/object pose estimation, point tracking, and novel-view synthesis, this minimal agentic implementation beat top specialized baselines on 15/16 settings with up to 5.8x accuracy gains.

<a id="CV-370"></a>
### 20. Criterion-guided Evidence Chain Composition and Symbolic Reasoning for Parent-Child Interaction Video Assessment (EviChain)
- **Metadata**: `2026-12-04` | `arXiv` | [Paper](https://arxiv.org/abs/2612.06956) | `Bidirectional / Video<->Code Reasoning` · `Question Logic Programs (QLP) for Video Assessment` | `ID: arxiv:2612.06956`
- **Pain Point**: Professional behavioral assessment such as Parent-Child Interaction (PCI) requires verifying standardized multi-part criteria across long, multimodal sessions, where conventional long-video retrieval optimizes clip relevance without checking joint sub-criterion satisfaction or distinguishing counter-evidence from missing observation.
- **Core Method & Insight**: EviChain pairs criterion-guided relational evidence-chain composition with sufficiency-aware three-valued logic: each assessment criterion is compiled into a Question Logic Program (QLP) that composes complementary multimodal evidence chains while maximizing required role coverage and penalizing relational conflicts. Executing bound QLPs under criterion-specific sufficiency gating resolves deterministic outcomes purely symbolically and routes only unresolved cases—with predicate-level failure traces—to an evidence-conditioned VLM verifier.
- **Key Results & Positioning**: Released PCI-Bench (243 sessions, 17,739 expert assessments, 73 criteria); resolved 86.21% of evaluations purely symbolically and led baselines on PCI-Bench (69.90% Acc / 63.75% Macro-F1) and cross-scale IT-HOME transfer (79.76% / 67.34%).

<a id="CV-596"></a>
### 21. CourtCode: When and What - Thinking with a Spatiotemporal Code for VLM-Grounded Basketball Event Understanding (CourtCode)
- **Metadata**: `2026-12-22` | `arXiv` | [Paper](https://arxiv.org/abs/2612.37331) | `Bidirectional / Video<->Code Reasoning` · `Compiled Spatiotemporal Code for Sports Video Event Reasoning` | `ID: arxiv:2612.37331`
- **Pain Point**: Untrimmed basketball broadcast understanding requires answering both *when* every event occurs and *what* it is, yet traditional sports pipelines are closed-taxonomy, end-to-end VLMs struggle with multi-player geometry over long inputs, and static "spatial code" methods omit event dynamics and temporal boundaries.
- **Core Method & Insight**: CourtCode introduces a training-free pipeline of off-the-shelf perception models that compiles ball motion, rim interactions, and possession changes into an explicit spatiotemporal code providing temporal evidence for event detection. A cascaded reasoner decouples *when* from *what*: a text-only, class-agnostic detector first scores temporal windows so classification errors cannot shift event boundaries, and detected windows are then classified via in-context symbolic-visual fusion over the spatiotemporal code and sampled frames.
- **Key Results & Positioning**: With frozen perception and pixel-free dense localization, CourtCode outperformed frames-only baselines and zero-shot VLMs on MultiSports basketball—surpassing a single-score coupled model by 17.8–23.7 class-aware mAP—and improved recognition over frames-only by 2.7 mAP on the 33-game, 9-class BasketEvent benchmark (~2x the gain of generic per-frame code).
