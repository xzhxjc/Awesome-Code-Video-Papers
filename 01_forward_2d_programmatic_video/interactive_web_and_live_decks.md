# Interactive Web Animations, Live Decks & Educational Manipulatives (10 Papers)

[<- Back to Branch Overview](./README.md)

This subfile tracks **10** works from **2019–2026** that synthesize 2D dynamic programs running natively in browsers and live-coding sandboxes using HTML/CSS/JavaScript, p5.js, live audiovisual DSLs, or declarative specs. The trajectory spans three stages: early live-coding and human-AI creative interfaces (Visor CJing, Estuary 0.3, Spellburst, AnyAni, MoGraphGPT) lowered authoring barriers via node-graph branching, multilingual live ensembles, nonlinear workflows, and modular auto-slider controls; mid-to-late 2026 systems reframed the live browser as an incorruptible deterministic world model and executable test harness (WebWorld, InterWebCoder), pairing typed interaction contracts, acceptance certificates, and test-driven GRPO reinforcement learning to break VLM self-evaluation bias and slow GUI judges; and domain-grounded studies such as ExplainSpec, ManipulativeAgent, and Code2LiveDeck challenged assumptions about declarative specs versus free-form HTML/JS while delivering interactive elementary math manipulatives and live-controllable presentation decks accelerated via on-policy self-distillation (OPSD).

## Quick Index

| # | Date | Short Name | Venue | Code Medium | Core Contribution |
|---:|:---:|---|---|---|---|
| 1 | 2019-06-19 | [CJing Practice (Visor)](#CV-453) | ICLC 2019 | Visor Live-Coding Procedural Graphics DSL | Code jockey (CJing) hybrid live-coding/VJing paradigm and Visor audiovisual graphics environment |
| 2 | 2022-06-28 | [Estuary 0.3](#CV-460) | Web Audio Conference 2022 | Multilingual Audiovisual Live-Coding DSLs (Punctual / CineCer0) | Browser-based collaborative audiovisual live-coding platform uniting Punctual, CineCer0, and ensemble widgets |
| 3 | 2023-08-07 | [Spellburst](#CV-422) | UIST 2023 | p5.js Creative Coding / Generative Animation Code | Node-based LLM creative coding workspace with branching/merging and prompt-generated parameter widgets |
| 4 | 2025-06-27 | [AnyAni](#CV-049) | arXiv | CSS / JavaScript Web Animation Code | Nonlinear human-AI web animation authoring and interactive code-understanding system for front-end developers |
| 5 | 2026-02-24 | [MoGraphGPT](#CV-099) | IEEE TVCG 2026 | Modular Motion Graphics Scene Code | Context-aware modular LLM architecture with central coordinator and auto-generated graphical control sliders |
| 6 | 2026-08-31 | [WebWorld](#CV-183) | EMNLP 2026 | Browser-Executed HTML/JS World Model | Treats the browser as a deterministic world model, using typed interaction contracts and certificate ratchets for SFT |
| 7 | 2026-10-20 | [InterWebCoder](#CV-244) | arXiv | HTML / CSS / JS / Motion Graphics Code | Test-spec-guided interactive webpage synthesis, fault-attributed repair, and executable-test GRPO |
| 8 | 2026-10-23 | [ExplainSpec](#CV-251) | arXiv | HTML / JavaScript / ExplainSpec DSL | Preregistered controlled study showing declarative specs are neither cheaper nor more reliable than free HTML/JS under reasoning models |
| 9 | 2026-11-06 | [ManipulativeAgent](#CV-272) | ACM CIKM 2026 | Interactive HTML/JS Math Manipulatives | Multi-agent system decoupling pedagogical design from HTML/JS implementation via pre-tested virtual manipulatives |
| 10 | 2026-12-07 | [Code2LiveDeck](#CV-383) | arXiv | HTML / CSS / JS / Motion Graphics Code | Browser-feedback SFT + OPSD self-distillation for interactive HTML slide decks, plus LiveDeckBench |

---

<a id="CV-453"></a>
### 1. CJing Practice: Combining Live Coding and VJing (CJing Practice (Visor))
- **Metadata**: `2019-06-19` | `ICLC 2019` | [Paper](https://doi.org/10.5281/zenodo.3946156) | `Forward Code->Video (2D)` · `Visor Live-Coding Procedural Graphics DSL` | `ID: doi:10.5281/zenodo.3946156`
- **Pain Point**: Traditional live coding relies heavily on manual text typing that slows down real-time audiovisual performance, whereas conventional VJing tools sacrifice fine-grained procedural content control and limit cross-performance code reuse.
- **Core Method & Insight**: The paper introduces code jockeying (CJing), a hybrid live-performance practice in which a performer improvises, manipulates, and composites procedural graphics code through higher-level abstractions over raw syntax. To instantiate CJing, the authors present Visor, a live-coding environment for producing and layering procedural visuals alongside audio performances via interactive UI controls layered atop executable code.
- **Key Results & Positioning**: Through concrete performance scenarios and architectural details of Visor, this work establishes an early bridge between programmatic 2D graphics synthesis and real-time controllable VJing interfaces.

<a id="CV-460"></a>
### 2. Estuary 0.3: Collaborative audio-visual live coding with a multilingual browser-based platform (Estuary 0.3)
- **Metadata**: `2022-06-28` | `Web Audio Conference 2022` | [Paper](https://doi.org/10.5281/zenodo.6767377) | [Code/Page](https://github.com/dktr0/estuary) | `Forward Code->Video (2D)` · `Multilingual Audiovisual Live-Coding DSLs (Punctual / CineCer0)` | `ID: doi:10.5281/zenodo.6767377`
- **Pain Point**: Browser-based live coding historically centered on musical syntax alone, lacking flexible multi-user environments where heterogeneous visual and audio DSLs can be synchronized on the fly without local setup.
- **Core Method & Insight**: Estuary 0.3 evolves into a modular, zero-install browser sandbox supporting collaborative audiovisual ensembles across multiple live-coding languages simultaneously. It integrates dedicated visual and video-compositing DSLs (such as Punctual and CineCer0) tightly coupled to musical timing, alongside shared ensemble communication widgets and dynamic media resource loading.
- **Key Results & Positioning**: Applied across live audiovisual performances and educational workshops, Estuary 0.3 provides an open-source reference platform for collaborative, browser-native multilingual live-coded animation and sound.

<a id="CV-422"></a>
### 3. Spellburst: A Node-based Interface for Exploratory Creative Coding with Natural Language Prompts (Spellburst)
- **Metadata**: `2023-08-07` | `UIST 2023` | [Paper](https://arxiv.org/abs/2308.03921) | `Forward Code->Video (2D)` · `p5.js Creative Coding / Generative Animation Code` | `ID: arxiv:2308.03921`
- **Pain Point**: Creative coding is inherently exploratory—artists start from high-level semantic concepts and iteratively tune shapes, colors, and transparency—yet translating semantics into code syntax is tedious and linear editors hinder multi-branch experimentation.
- **Core Method & Insight**: Spellburst builds an LLM-powered, node-based creative coding environment that lets artists branch and merge generative visual code variations freely. Expressive natural language prompts map directly to executable p5.js animation code, while dynamically generated prompt-driven parameter widgets sit alongside a direct code editor so creators move seamlessly between semantic exploration and syntactic fine-tuning.
- **Key Results & Positioning**: Empirical evaluations with practicing artists demonstrate accelerated exploratory creative coding, establishing Spellburst as a foundational UIST 2023 HCI paradigm bridging natural language intent and generative animation programs.

<a id="CV-049"></a>
### 4. AnyAni: An Interactive System with Generative AI for Animation Effect Creation and Code Understanding in Web Development (AnyAni)
- **Metadata**: `2025-06-27` | `arXiv` | [Paper](https://arxiv.org/abs/2506.21962) | `Forward Code->Video (2D)` · `CSS / JavaScript Web Animation Code` | `ID: arxiv:2506.21962`
- **Pain Point**: Front-end developers frequently implement web animations without dedicated designers, struggling to articulate motion intent, ideate visual effects, and translate designs into clean CSS/JS code.
- **Core Method & Insight**: Informed by a formative study ($N=6$) identifying developer bottlenecks in web animation authoring, AnyAni provides a nonlinear human-AI workflow covering ideation, interactive manipulation, and implementation. Beyond multi-branch iteration, the system embeds interactive code-explanation mechanisms so developers simultaneously understand and learn the generated CSS and JavaScript animation code while refining motion effects.
- **Key Results & Positioning**: A user evaluation ($N=9$) confirms strong usability in assisting developers with web animation creation, representing an early human-AI system coupling generative motion design with front-end code comprehension.

<a id="CV-099"></a>
### 5. MoGraphGPT: Creating Interactive Scenes Using Modular LLM and Graphical Control (MoGraphGPT)
- **Metadata**: `2026-02-24` | `IEEE TVCG 2026` | [Paper](https://doi.org/10.1109/tvcg.2026.3667904) | `Forward Code->Video (2D)` · `Modular Motion Graphics Scene Code` | `ID: doi:10.1109/tvcg.2026.3667904`
- **Pain Point**: Monolithic LLMs prompted to generate multi-element 2D interactive scenes frequently break inter-element logic, and linear chat interfaces make isolating edits to a single element or integrating precise graphical controls difficult.
- **Core Method & Insight**: MoGraphGPT introduces a context-aware modular architecture that assigns each visual element's natural language specification to an independent LLM submodule, governed top-down by a central coordinator handling cross-element interactions and state updates. Its graphical interface pairs modular LLM generation with direct spatial input and auto-generated parameter sliders for code-free fine-tuning.
- **Key Results & Positioning**: Comparative studies against Cursor Composer demonstrate superior usability, controllability, and multi-element 2D interactive scene synthesis, corroborated by ablations and open-ended user studies.

<a id="CV-183"></a>
### 6. WebWorld: The Browser as a World Model for Self-Improving Web Code (WebWorld)
- **Metadata**: `2026-08-31` | `EMNLP 2026` | [Paper](https://arxiv.org/abs/2608.30530) | [Code/Page](https://huggingface.co/collections/Multilingual-Multimodal-NLP/webworld) | `Forward Code->Video (2D)` · `Browser-Executed HTML/JS World Model` | `ID: arxiv:2608.30530`
- **Pain Point**: VLM self-improvement loops for web code suffer from self-judge collusion—the same model proposes and evaluates fixes—and static visual plausibility fails to guarantee interactive runtime functionality.
- **Core Method & Insight**: WebWorld treats a live browser as an incorruptible deterministic world model to filter verified self-improvement trajectories. In each iteration, a VLM critique is compiled by a planner into typed interaction contracts; the browser executes the candidate HTML/JS artifact and issues an acceptance certificate only if the target flaw is resolved without regressing previously verified behaviors, forming a quality ratchet that exports certified transitions for SFT.
- **Key Results & Positioning**: WebWorld-27B outperforms Raw-27B by +5.3 points on HTMLBench-400 and +14.9 points on MiniAppBench-Val, matching Kimi-K2.6 and GPT-5.4, while 9B ablations show gains vanish without browser certificates.

<a id="CV-244"></a>
### 7. InterWebCoder: Learning Interactive Webpage Generation from Executable Tests via Reinforcement Learning (InterWebCoder)
- **Metadata**: `2026-10-20` | `arXiv` | [Paper](https://arxiv.org/abs/2610.28610) | `Forward Code->Video (2D)` · `HTML / CSS / JS / Motion Graphics Code` | `ID: arxiv:2610.28610`
- **Pain Point**: Real-world web source code is entangled with external dependencies, hindering large-scale interactive trajectory curation, while invoking external GUI agents or MLLM judges for RL verification is prohibitively slow and noisy.
- **Core Method & Insight**: InterWebCoder builds an execution-verified synthesis pipeline that records live interaction traces to produce self-contained webpages paired with executable test scripts, followed by fault-attributed repair grounded in runtime evidence. Training combines test-ID-weighted SFT with GRPO reinforcement learning driven directly by test pass rates and state-level visual similarity, replacing slow external GUI/MLLM evaluators.
- **Key Results & Positioning**: Synthesizing 1,736 verified samples from 2,058 tasks (84.35% success), a 9B model reaches 48.54 on IWR-Bench and 48.42 on Vision2Web—surpassing 30B models and Gemini-3.7-Flash while cutting reward latency by >97% and speeding training up to 1.4x.

<a id="CV-251"></a>
### 8. Shorter Is Not Cheaper: A Controlled Comparison of Declarative Animation Specifications and Free-Form Code for LLM-Generated Explanations (ExplainSpec)
- **Metadata**: `2026-10-23` | `arXiv` | [Paper](https://arxiv.org/abs/2610.32129) | `Forward Code->Video (2D)` · `HTML / JavaScript / ExplainSpec DSL` | `ID: arxiv:2610.32129`
- **Pain Point**: Practitioners widely assume that replacing free-form HTML/JS with compact declarative animation DSLs yields cheaper, faster, and more reliable LLM-generated conceptual animations simply because outputs are shorter.
- **Core Method & Insight**: Through a preregistered controlled study with frozen hypotheses and analysis plans, the authors design ExplainSpec—a time-indexed declarative animation spec paired with programmatic observation contracts—and compare it against free-form HTML/JS across 20 interactive explanation tasks spanning five domains using tempo-independent checkers over 360 Claude runs and 240 Qwen3-14B (thinking on/off) runs.
- **Key Results & Positioning**: Although ExplainSpec cuts answer tokens by 25%–48%, it yields no reliable speedup under reasoning models and triggers heavy reasoning overhead (85%–88% of runs on larger Claude models); after one repair pass, free-form HTML/JS hits 95%–100% validity across all models whereas Qwen3-14B achieves only 33% validity and 17% semantic test pass rate on ExplainSpec (vs. 62% on HTML/JS).

<a id="CV-272"></a>
### 9. ManipulativeAgent: A Multi-Agent System for Generating Interactive Mathematical Manipulatives (ManipulativeAgent)
- **Metadata**: `2026-11-06` | `ACM CIKM 2026` | [Paper](https://doi.org/10.1145/3799682.3840243) | `Forward Code->Video (2D)` · `Interactive HTML/JS Math Manipulatives` | `ID: doi:10.1145/3799682.3840243`
- **Pain Point**: Virtual interactive manipulatives help elementary students bridge concrete intuition and abstract math, yet building them requires both pedagogical and coding expertise while commercial platforms offer only rigid templates.
- **Core Method & Insight**: ManipulativeAgent lets teachers specify instructional goals in natural language with human-in-the-loop review checkpoints across generation stages. Rather than prompting a single LLM end-to-end, specialized agents collaborate around a shared library of pre-tested virtual manipulative components, decoupling pedagogical reasoning from HTML/JS implementation to guarantee runtime stability.
- **Key Results & Positioning**: Evaluated across 40 authentic teaching scenarios, ManipulativeAgent outperforms commercial platforms and general LLMs (with largest gains in interactivity richness), and 92.1% of 89 teachers across 15 provinces reported willingness to adopt it in daily lesson prep.

<a id="CV-383"></a>
### 10. Code2LiveDeck: Agentic Generation of Dynamic Presentations (Code2LiveDeck)
- **Metadata**: `2026-12-07` | `arXiv` | [Paper](https://arxiv.org/abs/2612.11425) | [Code/Page](https://ruize-ma.github.io/Code2LiveDeck/) | `Forward Code->Video (2D)` · `HTML / CSS / JS / Motion Graphics Code` | `ID: arxiv:2612.11425`
- **Pain Point**: Existing slide generators produce static layouts while code-to-video agents output non-interactive MP4s, neither supporting live browser-controllable animations and interactive audience demos during a talk.
- **Core Method & Insight**: Code2LiveDeck introduces the LiveDeck agent framework for interactive HTML slide decks, collecting full generate-inspect-revise trajectories under live browser feedback to build LiveDeck-SFT-8k for fine-tuning a 9B model. To reduce costly multi-turn browser debugging, it applies On-Policy Self-Distillation (OPSD) to distill late-stage repair knowledge back into early generation decisions, alongside LiveDeckBench scoring static aesthetics multiplicatively with dynamic runtime behavior.
- **Key Results & Positioning**: Experiments expose a pronounced gap between static visual appearance and live runtime behavior in frontier LLMs, while OPSD reduces authoring turns by 16.1% over SFT and boosts the LiveDeckBench overall score from 50.3 to 54.5.
