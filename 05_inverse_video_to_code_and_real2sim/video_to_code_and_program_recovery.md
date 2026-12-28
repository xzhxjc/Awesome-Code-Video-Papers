# Video-to-Code De-Rendering, UI/Scratch Program Recovery & Visual Coding RL

[<- Back to Branch Overview](./README.md) | [<- Back to Repository Overview](../README_en.md)

This topic focuses on **inversely recovering editable, executable general-purpose programs from dynamic video observations**, spanning Scratch block code, interactive HTML/CSS/JS webpages, virtual science laboratories, parametric CadQuery CAD scripts, and multi-medium Blender/Three.js/SVG graphics and 3D modeling programs. Unlike single-frame image-to-code synthesis, video-to-code recovery must simultaneously solve **temporal boundary alignment, interactive state-machine recovery, unseen-viewpoint or concurrency disambiguation, and internalizing multi-turn rendering feedback into model weights or reusable skills**. Beginning with ViScratch in September 2025 and culminating in CodingDINO, VidCADeau, and Decompile to Learn in late 2026, this sub-track demonstrates a clear progression from inference-time repair loops to sound formal verification oracles, online Agentic RL, and long-horizon skill distillation (RSI).

## Quick-Index Table (Sorted Chronologically, 9 Papers)

| # | Date | Short Name | Paper ID | Venue / Source | Target Code Medium | Core Verification / Learning Mechanism |
|---:|:---:|---|---|:---:|---|---|
| 1 | 2025-09-14 | [ViScratch](#CV-059) | `CV-059` | arXiv | Scratch block AST | Gameplay video symptom alignment + Scratch VM execution verification |
| 2 | 2026-01-16 | [VIGA](#CV-084) | `CV-084` | ECCV 2026 | Blender / Python / 4D | Training-free code-render-inspect interleaved reasoning + multimodal memory |
| 3 | 2026-06-16 | [Video2Code](#CV-149) | `CV-149` | EMNLP 2026 | HTML / CSS / JS | Action-aware high-FPS temporal revisit |
| 4 | 2026-07-01 | [Checked Program Recovery](#CV-155) | `CV-155` | arXiv | Runnable Scratch programs | Lens-equivalence static certification + asymmetric render-falsification oracle |
| 5 | 2026-11-02 | [Lab2Sim (EduVideo2Code)](#CV-264) | `CV-264` | arXiv | Interactive virtual lab web code | Hierarchical procedure extraction -> explicit state machine + execution verification |
| 6 | 2026-11-29 | [Screen2Bench](#CV-329) | `CV-329` | arXiv | Interactive desktop/web eval suites | Multi-agent recording reconstruction + mutation-testing-inspired check strength |
| 7 | 2026-11-30 | [CodingDINO](#CV-339) | `CV-339` | arXiv | SVG / HTML / Three.js / Blender / Animation | Unified execution harness + frozen DINO and depth-consistency multi-turn GRPO |
| 8 | 2026-12-07 | [VidCADeau](#CV-377) | `CV-377` | arXiv | Parametric CadQuery CAD | Causal operation-conditioned visual retrieval + counterfactual edit supervision |
| 9 | 2026-12-07 | [Decompile to Learn](#CV-382) | `CV-382` | arXiv | Executable 3D programs + skill library | Long-horizon decompilation trajectory distillation + blind-ranking RSI |

---

<a id="CV-059"></a>
### 1. ViScratch: Using Large Language Models and Gameplay Videos for Automated Feedback in Scratch (ViScratch)
- **Metadata**: `2025-09-14` | `arXiv` | [Paper](https://arxiv.org/abs/2509.11065) | `Inverse Video->Code` · `Gameplay Video + Scratch Block AST Repair` | `ID: arxiv:2509.11065`
- **Pain Point**: Although Scratch block programming eliminates syntax errors, semantic bugs remain frequent; traditional debugging tools rely heavily on hand-crafted rules or purely symbolic code analysis, ignoring runtime gameplay footage as the most direct behavioral specification.
- **Core Method & Insight**: ViScratch jointly feeds project block code and recorded gameplay videos into an automated feedback and repair loop. Its two-stage pipeline first uses a vision-language model to align anomalous visual symptoms in the video with program structure to pinpoint a single critical semantic defect, then synthesizes a minimal abstract syntax tree (AST) patch and validates it via execution in the Scratch virtual machine without requiring textual specifications or expected-behavior prompts.
- **Key Results & Positioning**: Evaluated on real Scratch projects, ViScratch substantially outperforms code-only LLM tools and human testers in both fault localization and repair quality, establishing an early paradigm that treats execution video as a first-class specification for visual programming.

<a id="CV-084"></a>
### 2. Vision-as-Inverse-Graphics Agent via Interleaved Multimodal Reasoning (VIGA)
- **Metadata**: `2026-01-16` | `ECCV 2026` | [Paper](https://arxiv.org/abs/2601.11109) | [Code/Page](https://github.com/Fugtemypt123/VIGA) | `Inverse Video->Code` · `Blender / Python / 4D Inverse Graphics` | `ID: arxiv:2601.11109`
- **Pain Point**: Single-pass VLM inference lacks fine-grained spatial alignment, making it difficult to directly de-render images or dynamic visual observations into accurate, editable graphics programs.
- **Core Method & Insight**: VIGA introduces a training-free, task-agnostic interleaved multimodal reasoning agent in which symbolic logic and visual perception cross-check each other in a closed loop. Operating over a tight cycle of writing symbolic code, rendering projections into visual states, and inspecting discrepancies for targeted edits, the agent maintains a high-level semantic skill library and continuously evolving multimodal memory to support long-horizon, evidence-grounded edits across 2D documents, 3D reconstruction, multi-step 3D editing, and 4D physical interactions, alongside the BlenderBench evaluation suite.
- **Key Results & Positioning**: Compared with one-shot generation baselines, VIGA achieves accuracy gains of 35.32% on BlenderGym, 117.17% on SlideBench, and 124.70% on BlenderBench, serving as a representative general-purpose inverse-graphics coding agent.

<a id="CV-149"></a>
### 3. Video2Code: Generating Interactive Webpages from UI Videos via Action-Aware Revisit (Video2Code)
- **Metadata**: `2026-06-16` | `EMNLP 2026` | [Paper](https://arxiv.org/abs/2606.20711) | `Inverse Video->Code` · `UI Interaction Video -> Interactive Webpage HTML/CSS/JS` | `ID: arxiv:2606.20711`
- **Pain Point**: Applying video VLMs directly to UI screen recordings with uniform sparse sampling or temporal compression frequently misses brief click and transition boundaries, breaking the state-action-state chain (state-transition misalignment).
- **Core Method & Insight**: The authors formalize UI video-to-code as executable state-transition recovery and propose an Action-Aware Revisit strategy. Instead of spending visual budget uniformly, the model first performs coarse global comprehension over the full recording to localize action-critical time windows, then actively invokes a temporal cropping tool to revisit those windows at high frame rates, paired with action-aligned video-code supervision to synthesize complete interactive HTML/CSS/JavaScript webpages.
- **Key Results & Positioning**: Under both visual appearance and functional execution metrics, Video2Code substantially boosts webpage functional correctness for open-source backbone models, with especially pronounced gains on high-frequency multi-step interaction recordings.

<a id="CV-155"></a>
### 4. Checked Program Recovery from Execution Video: A Sound Oracle for Untrusted Generators (Checked Program Recovery)
- **Metadata**: `2026-07-01` | `arXiv` | [Paper](https://arxiv.org/abs/2607.00635) | `Inverse Video->Code` · `Execution Video -> Verified Runnable Scratch Program` | `ID: arxiv:2607.00635`
- **Pain Point**: A single execution recording can correspond to multiple distinct source programs, and neural or search-based generators lack soundness guarantees; visual or render comparison alone cannot prevent false-positive recoveries that appear superficially consistent yet violate program semantics.
- **Core Method & Insight**: This work formalizes camera-observable behavioral equivalence as "lens-equivalence" and constructs an asymmetric dual-oracle verifier: a static checker issues soundness certificates with zero false accepts whenever partial-order independence quotients are sufficient, whereas the renderer serves strictly to falsify or produce bounded witnesses and never certifies correctness. Around this oracle, Vid2Prog parses per-sprite motion, visibility, and timing from execution video against a known asset inventory to generate candidate Scratch programs refined through closed-loop re-rendering.
- **Key Results & Positioning**: On 246 differential test pairs featuring adversarial concurrency traps, the system achieves zero false accepts; in-vocabulary recoveries match frame-for-frame with 80% statically certified, and real-world project recovery reaches 14% with zero false claims while frontier VLMs achieve 0% one-shot recovery.

<a id="CV-264"></a>
### 5. Lab2Sim: Turning Real-World Experiment Videos into Interactive Virtual Experiments (Lab2Sim (EduVideo2Code))
- **Metadata**: `2026-11-02` | `arXiv` | [Paper](https://arxiv.org/abs/2611.02928) | [Code/Page](https://github.com/black1948/lab2sim) | `Inverse Video->Code` · `Science Experiment Video -> Interactive Virtual Lab Code` | `ID: arxiv:2611.02928`
- **Pain Point**: Real-world science experiment videos only support passive viewing, and existing models that generate runnable webpages struggle to faithfully reconstruct laboratory apparatus structures and the physical or chemical preconditions required at each experimental step.
- **Core Method & Insight**: The authors first curate the Lab2Sim benchmark comprising 218 real experiment videos, evidence-grounded specifications, and 11,881 fine-grained rubric items (distinct from the homonymous robotics equipment paper `CV-308` by focusing on educational virtual lab webpages). Their EduVideo2Code pipeline hierarchically extracts procedural steps and constraint logic from the video, compiles them into an explicit state machine to guide frontend code synthesis, and iteratively repairs the interactive webpage via execution-level verification to enforce valid state transitions.
- **Key Results & Positioning**: Across two backbone models and all four evaluation dimensions, EduVideo2Code delivers consistent gains, raising apparatus fidelity by 24.15 points and establishing a benchmark and paradigm for video-driven interactive science education.

<a id="CV-329"></a>
### 6. Screen2Bench: From Screen Recordings to Faithful and Verifiable Computer-Use Benchmarks (Screen2Bench)
- **Metadata**: `2026-11-29` | `arXiv` | [Paper](https://arxiv.org/abs/2611.39246) | [Code/Page](https://github.com/som-shahlab/screen2bench) | `Inverse Video->Code` · `HTML / CSS / JS / Motion Graphics Code` | `ID: arxiv:2611.39246`
- **Pain Point**: In restricted domains such as healthcare software, proprietary systems cannot be directly exposed to evaluate computer-use agents (CUAs), and automatically generating benchmark tasks from screen recordings lacks quantitative measures of whether an evaluation verifier is overly permissive.
- **Core Method & Insight**: Implemented as a Claude Code plugin, Screen2Bench orchestrates specialized agents that reconstruct UI screen recordings into interactive evaluation environments paired with executable task verifiers. Dedicated agents handle UI code replication, independent fidelity auditing, and positive/negative trajectory testing; the authors also introduce "task preferability" and mutation-testing-inspired "check strength" to quantify how rigorously a verifier rejects incorrect input values.
- **Key Results & Positioning**: Across three simulated medical software suites and 72 metric comparisons, Screen2Bench paired with Claude Opus 5.5 achieves 71 wins, 1 tie, and 0 losses (sweeping environment fidelity), while Sonnet 5.5 and Haiku 5.5 achieve 67 and 64 wins respectively.

<a id="CV-339"></a>
### 7. CodingDINO: Learning to Represent What We See as Code with Agentic Reinforcement Learning (CodingDINO)
- **Metadata**: `2026-11-30` | `arXiv` | [Paper](https://arxiv.org/abs/2611.40817) | [Code/Page](https://github.com/Skywalker-yqz/CodingDINO) | `Inverse Video->Code` · `Multi-Medium (SVG / HTML-JS / Three.js / Blender / Animation)` | `ID: arxiv:2611.40817`
- **Pain Point**: Prior visual-to-code systems largely remain frozen-weight inference-time refinement loops or narrow 2D offline imitation learners, leaving open whether language models can learn generalizable internal visual-code representations directly from multi-medium rendering feedback.
- **Core Method & Insight**: Inspired by DINO view consistency, CodingDINO treats consistency between visual observations and code-rendered outputs as a ground-truth-code-free self-supervision signal across 2D/3D images and videos. Built on Qwen3.8-27B, the model first performs SFT on verified DeepSeek-V4.1-Flash trajectories and then enters a unified execution-rendering harness covering SVG, HTML, Three.js, Blender, and animations with five source/render/crop inspection tools for multi-turn online GRPO, using execution validity combined with frozen DINO feature and relative depth consistency as terminal rewards.
- **Key Results & Positioning**: CodingDINO ranks first on 10 of 12 core metrics across 6 benchmarks (reaching 0.837 AF and 0.520 MF on Code2Video-Compass, surpassing Opus 5.5), uses 5.0-6.9x fewer tokens than the teacher, and retains 85.4% of its multi-turn performance in single-pass inference without rendering feedback.

<a id="CV-377"></a>
### 8. VidCADeau: Operation-Grounded Video-to-CAD Generation with Human-Derived Camera Motion (VidCADeau)
- **Metadata**: `2026-12-07` | `arXiv` | [Paper](https://arxiv.org/abs/2612.10776) | `Inverse Video->Code` · `Moving-Camera Video -> Executable CadQuery CAD Programs` | `ID: arxiv:2612.10776`
- **Pain Point**: Recovering editable parametric CAD programs from handheld orbit videos requires not only estimating static geometry, but also identifying which specific modeling operations (extrusions, fillets, Boolean cuts, etc.) are actually observed from each camera viewpoint.
- **Core Method & Insight**: VidCADeau synthesizes executable CadQuery scripts from moving-camera videos by pairing a pose-conditioned multi-view encoder with "causal operation-conditioned visual retrieval," allowing an autoregressive code model to attend to relevant viewpoint evidence as it emits each modeling step. During training, verified localized edits on source CAD programs construct counterfactual supervision signals encoding spatial evidence targets and operation-view observability, backed by a synthetic dataset of 9,796 hundred-frame CAD videos following real human handheld camera trajectories.
- **Key Results & Positioning**: Across 1,088 independently validated reference objects evaluated in unnormalized native coordinates, VidCADeau achieves 95.08 +/- 1.88% strict code validity and 0.2045 +/- 0.0169 F-score@0.05, outperforming four ablations and four external baseline families.

<a id="CV-382"></a>
### 9. Decompile to Learn: Self-Improving 3D Agents via Skill Distillation from Long-Horizon Trajectories (Decompile to Learn)
- **Metadata**: `2026-12-07` | `arXiv` | [Paper](https://arxiv.org/abs/2612.11310) | [Code/Page](https://spatiaos.github.io/projects/decompile-to-learn/) | `Inverse Video->Code` · `Image/Video/3D -> Executable 3D Program + Skill RSI` | `ID: arxiv:2612.11310`
- **Pain Point**: Coding agents repeatedly resort to trial-and-error whenever they decompile images, videos, or meshes into 3D programs, unable to consolidate long-horizon modeling and debugging experience into reusable capabilities without updating model weights.
- **Core Method & Insight**: The framework introduces a skill-level recursive self-improvement (RSI) loop: coding agents first execute long-horizon decompilation over images, videos, or existing 3D models while logging code edits, execution feedback, and self-checks; a distillation agent then abstracts those trajectories into structured reusable skills specifying workflow selection and validation criteria. In subsequent rounds, fresh agents test candidate skill versions on the same tasks, and skills evolve automatically from blind-ranking comparisons and execution outcomes without human annotations or weight updates.
- **Key Results & Positioning**: Across 30 single-image 3D modeling tasks, all three evaluated agents improve consistently, lifting GPT-6 Astra's overall quality score from 61.63 to 69.99, with decompilation-trajectory distillation outperforming trial-and-error-only feedback by 4.74 points.
