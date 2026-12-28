# Terminal Coding Agents, Programmatic Video Memory & Harness Evolution

[<- Back to Branch Overview](./README.md)

This topic curates **16 papers** (2026) capturing how video understanding and evaluation agents evolved beyond one-off script generation into **general-purpose terminal coding agents, programmatic long-horizon memory, and recursive harness self-improvement (Harness RSI)**. First, OmniCoding, HPP, VideoPkg, and VideoGeneralist demonstrate that executing general Python/Bash code inside sandboxed REPLs or terminals with on-demand visual primitives (Code-as-Action) matches or surpasses native omni-modal architectures and bespoke video agents—and scales down to 2B–9B models via SFT+RL. Second, MetaVideoAgent, Video-RSI, VideoEvolve, VideoEvoHarness, VideoHarness-SRSI, MoHA, VideoAHE, and OneCritic treat the **executable agent harness** controlling evidence sampling, tool orchestration, verification, and budget allocation as a first-class software optimization target under frozen (or co-evolving) backbones, tackling distribution shift, annotation-free evolution, validation overfitting, and model-stack heterogeneity. Third, MemEvo, VideoJSON, Programmatic Multimodal Memory (PMM), and Video Corpus Compiler (VCC) turn streaming video, week-long personal recordings, and multi-thousand-hour video corpora into searchable, compilable programmatic memory interfaces.

## Quick Comparison Index

| # | Date | Short Name | Core Code / Symbolic Medium | Key Mechanism & Highlight | Jump |
|---:|:---:|---|---|---|---|
| 1 | 2026-05-30 | **Sandboxed Coding Agents (OmniCoding)** | Sandboxed Python Audio-Video Code | Text+image coding agents rival native omni-modal models; introduces Code-X & TerminalBench-O | [Details](#CV-141) |
| 2 | 2026-06-19 | **HPP** | Iterative Hierarchical Code Probing | Information-density segmentation + late-interaction retrieval + coarse-to-fine probing | [Details](#CV-151) |
| 3 | 2026-08-05 | **MetaVideoAgent** | Evolved Modular Code Agents | Distribution profiling + minimal validation tasks + Gold Path attribution (+13.03 on VA-EvoBench) | [Details](#CV-173) |
| 4 | 2026-09-29 | **MemEvo** | Streaming Memory-Program DSL | LLM closed-loop search over causal bounded memory primitives for training-free streaming QA | [Details](#CV-204) |
| 5 | 2026-09-29 | **Video-RSI (Understanding)** | Self-Improving Executable Harness | Active video re-investigation resolves competing failure hypotheses under cost-aware selection | [Details](#CV-207) |
| 6 | 2026-10-01 | **VideoEvolve** | Cloze-Structured Evolved Harness | Freezes inter-stage interfaces while evolving intra-stage workflow code and instructions | [Details](#CV-211) |
| 7 | 2026-10-11 | **VideoEvoHarness** | Unlabeled Video Co-Evolution | Co-evolves Questioner and Solver executable workflows from unlabeled videos with frozen weights | [Details](#CV-229) |
| 8 | 2026-10-14 | **VideoHarness-SRSI** | Structured Evidence-Governed RSI | Content-free feedback + warmup + isolated probe-race branches cut val-test gap by 37.9% | [Details](#CV-234) |
| 9 | 2026-11-20 | **MoHA** | Model-Conditioned Harness Adaptation | Tailors planner scaffolds and observer expert tools per model stack (+6.2–27.1 on Video-MME) | [Details](#CV-297) |
| 10 | 2026-11-20 | **VideoJSON** | Structured JSON + Python/Bash | Per-minute structured JSON memory queried via sandbox scripts; beats bespoke memory on week-long QA | [Details](#CV-448) |
| 11 | 2026-11-30 | **Programmatic Multimodal Memory** | Persistent Python REPL Memory | Lossless write-time logs + multi-turn read-time Python/frame inspection (9B beats GPT-5) | [Details](#CV-343) |
| 12 | 2026-12-03 | **VideoPkg** | Importable Python Video Package | VideoPkg + CAVH sandbox + SFT/RL brings reliable Code-as-Action to 2B video agents | [Details](#CV-366) |
| 13 | 2026-12-04 | **Video Corpus Compiler (VCC)** | Compiled Corpus + Executable Ops | Jointly evolves corpus representations, tools, and policies (+30+ on 5,670h VCI benchmark) | [Details](#CV-368) |
| 14 | 2026-12-14 | **VideoGeneralist** | Minimal Terminal Agent + Skills | Zero custom tools beyond a VLM query interface in terminal; 65.6% on CrossVid with evolved skills | [Details](#CV-405) |
| 15 | 2026-12-18 | **VideoAHE** | Annotation-Free Evolved Harnesses | Generates evidence-grounded multi-task queries + open-world component exploration before evolution | [Details](#CV-579) |
| 16 | 2026-12-24 | **OneCritic** | Dual-Sandbox RSI + Verifiable RL | Asymmetric harness-RL co-evolution flywheel for omni-modal video generation evaluation | [Details](#CV-606) |

---

## Detailed Paper Summaries (Chronological Order)

<a id="CV-141"></a>
### 1. Sandboxed Coding Agents are Competitive Omni-modal Task Solvers (Sandboxed Coding Agents (OmniCoding))
- **Metadata**: `2026-05-30` | `NeurIPS 2026` | [Paper](https://arxiv.org/abs/2606.00579) | [Code/Page](https://github.com/Dongping-Chen/OmniCoding) | `Bidirectional / Video<->Code Reasoning` · `Sandboxed Python Code Execution for Audio-Video QA` | `ID: arxiv:2606.00579`
- **Pain Point**: Multimodal research widely assumes audio-video understanding requires end-to-end native omni-modal foundation models, overlooking the heavy compute cost and context dilution caused by stuffing raw media streams into model context.
- **Core Method & Insight**: This work systematically demonstrates that coding agents equipped only with text and image inputs can solve complex audio-video tasks by treating multimodal streams as an information-retrieval and data-processing problem inside a sandboxed Python execution environment: agents write scripts to extract transcripts, keyframes, and cross-modal signals on demand. Failure taxonomy and trajectory analyses further show that lightweight human-written or self-distilled skills yield substantial gains, motivating the open-source Code-X training recipe (with OmniCoding trajectories and verifiable rewards on Qwen-3.5-9B / Qwen-3.6-27B) and the process-level TerminalBench-O benchmark.
- **Key Results & Positioning**: Sandboxed coding agents matched or surpassed leading native omni-modal models and pre-engineered multimodal harnesses across multiple audio-video benchmarks, establishing the paradigm of coding agents over multimodal streams.

<a id="CV-151"></a>
### 2. HPP: Hierarchical Programmatic Probing for Long Video Understanding by Decoupling Perception and Reasoning (HPP)
- **Metadata**: `2026-06-19` | `EMNLP 2026` | [Paper](https://arxiv.org/abs/2606.21734) | [Code/Page](https://awaisrauf.com/HPP) | `Bidirectional / Video<->Code Reasoning` · `Iterative Python Programmatic Probing for Long Video` | `ID: arxiv:2606.21734`
- **Pain Point**: Standard VLMs encode video frames into visual tokens and attempt to perform both fine-grained perception and long-range multi-step planning implicitly in a single forward pass, bounded by latent-space search capacity.
- **Core Method & Insight**: HPP (Hierarchical Programmatic Probing) reframes long-video understanding as iterative programmatic probing in an interactive coding environment, decoupling semantic perception from high-level temporal reasoning. A code-capable LLM writes and runs multi-step exploration scripts and invokes a VLM selectively only when local fine-grained inspection is needed, supported by information-density-aware hierarchical segmentation, late-interaction semantic retrieval, and structured coarse-to-fine temporal probing functions.
- **Key Results & Positioning**: Delivered significant gains on LongVideoBench—especially on fine-grained perception and long-range relational queries—and validated broad improvements across EgoSchema, VideoMME, and MLVU.

<a id="CV-173"></a>
### 3. MetaVideoAgent: Automated Video-Agent Evolution for Long-Form Video Understanding (MetaVideoAgent)
- **Metadata**: `2026-08-05` | `arXiv` | [Paper](https://arxiv.org/abs/2608.04587) | [Code/Page](https://github.com/Alibaba-VELLDEPTH/MetaVideoAgent) | `Bidirectional / Video<->Code Reasoning` · `Evolved Modular Code Agents for Long-Form Video` | `ID: arxiv:2608.04587`
- **Pain Point**: Real-world long videos vary drastically in modality density, structure, and evidence layout, causing fixed video agents to waste compute or mismatch strategies, while naive text-agent evolution breaks down due to full-video validation cost, coupled cross-stage failures, and unconstrained code edits.
- **Core Method & Insight**: MetaVideoAgent evolves modular video agents tailored to target data distributions: it selects an initial architecture from sparse frame and query profiling, compresses localized failures into standalone minimal validation tasks to slash evaluation cost, and audits student trajectories against an evidence-grounded Gold Path to aggregate frequent errors and assign blame to a primary module. Modular agent representations then restrict each edit strictly to the responsible module and its necessary dependencies.
- **Key Results & Positioning**: Introduced VA-EvoBench spanning 8 video distributions; across just 4 evolution rounds per distribution (3.54M tokens average), macro-average accuracy rose from 38.44% to 51.47%, beating the strongest fixed video agent by 6.39 points with the lowest per-question token and frame cost.

<a id="CV-204"></a>
### 4. MemEvo: Automatic Discovery of Streaming Video Memory Mechanisms (MemEvo)
- **Metadata**: `2026-09-29` | `arXiv` | [Paper](https://arxiv.org/abs/2609.36581) | `Bidirectional / Video<->Code Reasoning` · `Executable Memory-Program DSL for Streaming Video` | `ID: arxiv:2609.36581`
- **Pain Point**: Query-agnostic streaming video understanding forces VLMs to continuously compress unbounded video streams into bounded memory before future queries are known, where hand-crafted mechanisms struggle to optimize coupled rules for retention, consolidation, and retrieval.
- **Core Method & Insight**: MemEvo casts streaming video memory design as automated search over executable memory programs. The authors define a lightweight DSL covering representation, admission, retention, consolidation, budget control, and retrieval primitives while strictly enforcing causality and bounded-memory invariants at syntax and runtime; a pretrained LLM proposes and refines candidate memory programs in a closed loop driven by deterministic empirical feedback under a frozen VLM.
- **Key Results & Positioning**: Achieved strong streaming understanding accuracy on StreamingBench and OVO-Bench alongside substantial context compression and inference efficiency gains, pioneering automated program discovery for video memory architectures.

<a id="CV-207"></a>
### 5. Video-RSI: Recursive Self-Improvement of Video Understanding Agents via Harness Evolution (Video-RSI (Understanding))
- **Metadata**: `2026-09-29` | `arXiv` | [Paper](https://arxiv.org/abs/2609.37950) | [Code/Page](https://github.com/bingjunluo/Video-RSI) | `Bidirectional / Video<->Code Reasoning` · `Self-Improving Executable Harness for Video Understanding` | `ID: arxiv:2609.37950`
- **Pain Point**: Video understanding agents rely on executable harnesses to gather and process visual evidence, yet execution logs only record frames the current harness happened to inspect, leaving competing failure hypotheses indistinguishable during trajectory reflection.
- **Core Method & Insight**: Video-RSI enables a video agent to recursively rewrite its own executable harness using its underlying language model. Its key mechanism is active video investigation: upon errors on training examples, rather than guessing from incomplete logs, the system actively revisits the raw training video to collect missing visual evidence and disambiguate competing failure explanations, then translates verified diagnoses into reusable code edits accepted by a cost-aware criterion balancing accuracy and frame-inspection overhead.
- **Key Results & Positioning**: Across multiple video understanding benchmarks, evolved harnesses improved answer accuracy while simultaneously reducing frame inspection budgets, tracing a superior accuracy-efficiency frontier.

<a id="CV-211"></a>
### 6. VideoEvolve: Evolving Agent Harnesses for Video Temporal Grounding (VideoEvolve)
- **Metadata**: `2026-10-01` | `arXiv` | [Paper](https://arxiv.org/abs/2610.01766) | [Code/Page](https://github.com/bingjunluo/VideoEvolve) | `Bidirectional / Video<->Code Reasoning` · `Cloze-Structured Evolved Code Harness for Video Grounding` | `ID: arxiv:2610.01766`
- **Pain Point**: Temporal grounding agents built atop frozen VLMs depend heavily on external harnesses for query guidance and boundary refinement, making manual debugging of localization errors across coupled code flows and prompts costly.
- **Core Method & Insight**: VideoEvolve introduces automated harness evolution for video temporal grounding using a Cloze-Structured Harness Representation that freezes standard inter-stage contracts to guarantee executability while exposing intra-stage workflow code and instruction templates as evolvable slots. Paired Branch-Guided Harness Evolution maintains promising code branches, applies localized edits driven by execution feedback, and selects winning variants on validation metrics.
- **Key Results & Positioning**: Consistently improved temporal grounding across multiple benchmarks; ablations further revealed that instruction refinement yields steady gains while the benefit of evolving code structure varies by task regime.

<a id="CV-229"></a>
### 7. VideoEvoHarness: Self Evolving Agent Harness from Unlabeled Videos for Video Understanding (VideoEvoHarness)
- **Metadata**: `2026-10-11` | `arXiv` | [Paper](https://arxiv.org/abs/2610.15389) | [Code/Page](https://github.com/Wei-Xin-Xu/VideoEvoHarness) | `Bidirectional / Video<->Code Reasoning` · `Executable Code Workflows & Harness Evolution for Video` | `ID: arxiv:2610.15389`
- **Pain Point**: Most harness self-evolution methods depend on human-annotated QA pairs for supervision or require fine-tuning base model weights, preventing continuous self-bootstrapping directly from abundant unlabeled videos.
- **Core Method & Insight**: VideoEvoHarness co-evolves dual Questioner and Solver harnesses purely from unlabeled videos while keeping all model parameters frozen. The Questioner synthesizes questions and reference answers from video memory records and refines its generation strategy using quality checks and Solver traces, while the Solver co-evolves skills, hyperparameters, tools, and executable coded policy workflows (eliminating fragile repeated parsing of natural-language instructions) selected fairly on a held-out validation pool.
- **Key Results & Positioning**: Accuracy increased monotonically over evolution iterations on strictly video-disjoint public benchmarks and curated test suites, with evolved harnesses transferring gains cleanly across backbone models.

<a id="CV-234"></a>
### 8. VideoHarness-SRSI: Structured Recursive Self-Improvement for Video Understanding Harness (VideoHarness-SRSI)
- **Metadata**: `2026-10-14` | `arXiv` | [Paper](https://arxiv.org/abs/2610.19424) | [Code/Page](https://zihaolinqz.github.io/VHarness-SRSI/) | `Bidirectional / Video<->Code Reasoning` · `Structured RSI for Executable Video Understanding Harnesses` | `ID: arxiv:2610.19424`
- **Pain Point**: In multimodal video agents with tightly coupled components, iterative harness evolution over noisy, finite validation splits suffers three concurrent failure modes: validation overfitting, search-budget dilution, and early-experience traps.
- **Core Method & Insight**: Analyzing over 4,000 candidates from a baseline VHarness-BRSI system, the authors trace all three pathologies to coupling harness rewriting and search scheduling to the exact same imperfect validation evidence. They propose evidence-governed Structured RSI (VHarness-SRSI): restricting the proposer to content-free feedback to block instance memorization, running instrumented warmup exploration to guide search, and isolating individual mechanism refinements in probe-race branches before factorial composition and joint tuning.
- **Key Results & Positioning**: Across four video understanding benchmarks, VHarness-SRSI raised equal-weight held-out test accuracy by 6.2% over VHarness-BRSI and reduced the average validation-to-test generalization gap by 37.9%.

<a id="CV-297"></a>
### 9. MoHA: Model-Conditioned Harness Adaptation for Long-Video Agents (MoHA)
- **Metadata**: `2026-11-20` | `arXiv` | [Paper](https://arxiv.org/abs/2611.27646) | [Code/Page](https://github.com/roverx12345/MoHA) | `Bidirectional / Video<->Code Reasoning` · `Model-Conditioned Executable Harness Adaptation for Long Video` | `ID: arxiv:2611.27646`
- **Pain Point**: Active evidence-gathering harnesses for long videos must coordinate a language Planner and a video Observer, yet standard practice applies one fixed harness across heterogeneous model stacks, inducing severe model-harness capability mismatch.
- **Core Method & Insight**: MoHA reformulates the agent harness as a model-conditioned optimization layer: even for the same task distribution and initial harness, distinct Planner-Observer pairs warrant tailored executable architectures. Starting from a shared baseline harness, MoHA diagnoses stack-specific failure traces on a calibration split to adapt Planner reasoning scaffolds (global overview, memory, self-verification) and Observer specialist capabilities (OCR and ASR tools), followed by standalone observer execution parameter calibration.
- **Key Results & Positioning**: Across three frozen planner stacks, MoHA boosted Video-MME Full by 6.2–27.1 percentage points and Video-Holmes by 3.1–20.1 points over the fixed initial harness, while cross-model transfer checks confirmed adapted harnesses are only partially transferable.

<a id="CV-448"></a>
### 10. VideoJSON: A Minimal Harness Beats Purpose-Built Memory for Ultra-Long Video Understanding (VideoJSON)
- **Metadata**: `2026-11-20` | `arXiv` | [Paper](https://arxiv.org/abs/2611.28167) | [Code/Page](https://github.com/weathon/videojson_release) | `Bidirectional / Video<->Code Reasoning` · `Structured JSON Video Memory + Sandboxed Python/Bash Search Programs` | `ID: arxiv:2611.28167`
- **Pain Point**: Ultra-long video QA spanning days or weeks requires stitching sparse clues across vast timelines, where intricate purpose-built memory graphs and rigid retrieval pipelines often constrain how agents explore evidence.
- **Core Method & Insight**: VideoJSON pairs minimal structured memory with unconstrained programmatic search: during indexing, a VLM converts each minute of video into a JSON record containing dense captions plus structured fields (events, entities, locations, speech transcripts). At query time, without touching raw video or task-specific fine-tuning, a coding agent writes Python or Bash scripts inside a sandbox to filter, join, and inspect JSON records iteratively; ablations show structured JSON plus agent-written code drives the gain, with hourly summaries, extra tools, or frame viewing adding <1.5 points.
- **Key Results & Positioning**: With DeepSeek V4.1 Flash, VideoJSON outperformed MAGIC-Video by 7.0, 20.0, and 24.75 points on EgoLifeQA, Ego-R1-Bench, and MM-Lifelong Week, and raised EgoMemReason by 12.6 points; fine-tuning Qwen-3.5-Flash on 64 cross-source traces added up to 8.25 points.

<a id="CV-343"></a>
### 11. Programmatic Multimodal Memory: Learning to Read Long Videos with Code (Programmatic Multimodal Memory)
- **Metadata**: `2026-11-30` | `arXiv` | [Paper](https://arxiv.org/abs/2611.41408) | [Code/Page](https://shadow-weave.github.io/PMM/) | `Bidirectional / Video<->Code Reasoning` · `Python Code Execution over Multi-Scale Long-Video Memory` | `ID: arxiv:2611.41408`
- **Pain Point**: On multi-hour or multi-day personal video, conventional memory systems compress footage at write time into lossy summaries or graphs—irrecoverably discarding fine seconds-level cues—while single-shot retrieval misses distributed clues.
- **Core Method & Insight**: PMM (Programmatic Multimodal Memory) introduces a "lossless write, programmatic read" paradigm: at write time, it builds an unmerged multi-scale store of timestamped captions and transcripts aligned to the raw video; at read time, a Root model operates inside a persistent Python REPL to write multi-turn retrieval code across days of logs, batch-query frozen sub-models, and inspect raw frames on demand. To empower compact open models, the authors train a Qwen3.5-9B Root model inside the REPL via evidence-grounded SFT and outcome-reward RL.
- **Key Results & Positioning**: PMM-9B surged +12.1 points over its zero-shot baseline, swept open-source models and agents across five personal-memory and long-video benchmarks, beat standalone GPT-5 and Gemini 2.5 Pro on average, and led by nearly 20 points on week-long EgoLifeQA.

<a id="CV-366"></a>
### 12. VideoPkg: Bringing Code-as-Action to Small Video Agents (VideoPkg)
- **Metadata**: `2026-12-03` | `arXiv` | [Paper](https://arxiv.org/abs/2612.06392) | [Code/Page](https://github.com/HKU-MMLab/VideoPkg) | `Bidirectional / Video<->Code Reasoning` · `Importable Python Code-as-Action Package for Video Agents` | `ID: arxiv:2612.06392`
- **Pain Point**: Code-as-Action lets video agents gather visual evidence via Python execution, yet memory-constrained 2B-class VLMs struggle to write bug-free video slicing, frame cropping, and vision-processing scripts from scratch, causing frequent execution failures.
- **Core Method & Insight**: VideoPkg packages common video manipulation and perceptual helpers into a reliable, importable Python library of high-level primitives while preserving full freedom to write arbitrary Python around them. Paired with the Code-as-Action Video Harness (CAVH)—which bridges an isolated sandbox with video/perception services, maintains multi-turn state, and returns structured feedback and filtered observations—the authors curate verified teacher trajectories to train 2B agents via SFT + RL.
- **Key Results & Positioning**: Improved larger models training-free and enabled SFT+RL-trained 2B agents to surpass base models across long-video understanding and deep video research, with action-space ablations confirming far higher learning efficiency over raw Python.

<a id="CV-368"></a>
### 13. Learning to Compile Video Corpora for Agentic Analysis (Video Corpus Compiler (VCC))
- **Metadata**: `2026-12-04` | `arXiv` | [Paper](https://arxiv.org/abs/2612.06693) | [Code/Page](https://github.com/seongsuha/VCC) | `Bidirectional / Video<->Code Reasoning` · `Compiled Video Corpus + Executable Analysis Operations` | `ID: arxiv:2612.06693`
- **Pain Point**: Large-scale video corpus analytics often requires cross-game comparisons joined with play-by-play logs and box scores; agents operating over raw footage or generic hand-crafted indices repeatedly recompute costly searches and incur high error rates.
- **Core Method & Insight**: VCC (Video Corpus Compiler) reframes corpus preprocessing for agentic analytics as a learnable compilation process. Starting from a coding agent over the raw corpus, VCC iteratively co-evolves structured corpus representations, representation-specific tools, and analysis policies using training queries—retaining only changes that raise accuracy or lower query cost—to emit a reusable compiled corpus with pre-indexed data and executable operators.
- **Key Results & Positioning**: Released the 5,670-hour, 2,100-question VCI sports corpus benchmark; VCC outperformed raw corpora by +31.5 points and the best hand-crafted index by +30 points in basketball and soccer while cutting per-query tokens by 29.3%/51.9%, and transferred zero-shot across sports (+36 points) and agents (+6 points).

<a id="CV-405"></a>
### 14. VideoGeneralist: Coding Agents Are Strong Video Reasoners (VideoGeneralist)
- **Metadata**: `2026-12-14` | `arXiv` | [Paper](https://arxiv.org/abs/2612.23244) | [Code/Page](https://joefioresi718.github.io/VideoGeneralist_webpage/) | `Bidirectional / Video<->Code Reasoning` · `Terminal Coding Agents for Long/Cross-Video Reasoning` | `ID: arxiv:2612.23244`
- **Pain Point**: Prior agentic video frameworks heavily engineer task-specific toolkits, rigid memory layouts, and hard-coded search routines, increasing complexity and hindering generalization across long-video, cross-video, and temporal grounding tasks.
- **Core Method & Insight**: VideoGeneralist shows that off-the-shelf terminal coding agents built for open-ended problem solving serve as strong general-purpose video reasoners with minimal adaptation. Equipped with zero custom visual tools or fixed search plans beyond a single VLM visual-query interface, the agent writes bespoke scripts per question to select videos, time windows, and frame rates interactively, while a separate proposer distills reusable cross-dataset skills from past traces under frozen weights.
- **Key Results & Positioning**: Matched or outperformed specialized hand-crafted agent frameworks across cross-video reasoning, long-video understanding, and temporal action grounding, reaching 65.6% on CrossVid (+2.7 over prior best) with strong cross-dataset skill transfer.

<a id="CV-579"></a>
### 15. VideoAHE: Annotation-Free Harness Evolution for Multi-Task Video Understanding (VideoAHE)
- **Metadata**: `2026-12-18` | `arXiv` | [Paper](https://arxiv.org/abs/2612.30523) | `Bidirectional / Video<->Code Reasoning` · `Annotation-Free Evolved Python Video Understanding Harnesses` | `ID: arxiv:2612.30523`
- **Pain Point**: Existing harness-evolution methods tend to overfit a single pre-selected dataset, lack prior structure to navigate open-world search spaces efficiently, and accept harness revisions merely when fixes outnumber regressions regardless of net capability gain.
- **Core Method & Insight**: VideoAHE evolves generalizable video harnesses directly from unannotated videos across VideoQA, temporal grounding, and retrieval by automatically synthesizing and verifying evidence-grounded tasks from raw footage. Evolution proceeds in two stages: an exploration stage interacts with the open world to measure the isolated impact of individual component modifications before committing to a search direction, and an evolution stage retains a revision only if it passes newly generated validation tasks under a seed-matched cumulative input-token budget.
- **Key Results & Positioning**: Across all three video understanding tasks, harnesses evolved by VideoAHE consistently outperformed seed harnesses on multiple unseen external benchmarks under matched cumulative token budgets.

<a id="CV-606"></a>
### 16. OneCritic: Unified Video Generation Evaluation via Self-Evolving Harnesses and Verifiable RL (OneCritic)
- **Metadata**: `2026-12-24` | `arXiv` | [Paper](https://arxiv.org/abs/2612.40984) | `Bidirectional / Video<->Code Reasoning` · `Self-Evolving Video Critic Harness (Dual-Sandbox RSI + Verifiable RL)` | `ID: arxiv:2612.40984`
- **Pain Point**: Building a unified critic for omni-modal multi-shot video generation faces dual non-stationarity from shifting generator defect modes and evolving application rules, where prompt-driven workflows bloat into brittle scaffolds and per-criterion reward models are costly and short-lived.
- **Core Method & Insight**: OneCritic introduces an asymmetric bidirectional harness-RL flywheel over an auditable evidence format combining agentic context extraction, partition routing, global temporal recall, tool-augmented verification, and policy-decoupled adjudication. Separating runtime-enforced orchestration from editable knowledge enables dual-sandbox controlled RSI via first-failing-step attribution, paired with unified verifiable RL using evidence-set matching and frozen shared-anchor GRPO to block reward hacking; Cycle 1 RSI adds defensive tools/clauses under frozen backbones, while Cycle 2 after RL prunes prompts and cuts token usage.
- **Key Results & Positioning**: Across 21 production visual and audio criteria, OneCritic narrowed cross-backbone gaps training-free, lifted its foundation model past closed frontier backbones on seven RL-trained visual criteria, and operates at scale inside KlingAI's data and evaluation pipelines.
