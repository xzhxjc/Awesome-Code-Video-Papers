# Declarative Data Videos & Scientific Presentation Synthesis (37 Papers)

[<- Back to Branch Overview](./README.md)

This subfile maps a decade (**2016–2026**, **37** papers) of programmatic data storytelling and scientific presentation synthesis. Early information visualization research (2016–2022) established declarative grammars and authoring interfaces for data-bound marks, staged transitions, and temporal channels (DataClips, Canis, Gemini/Gemini2, CAST/CAST+, Data Animator, Datamations, InfoMotion, AniVis, AutoClips, Kineticharts, Fidyll, Animated Vega-Lite, DataTV). Between 2023 and 2024, the field pivoted toward narration-centric and LLM-linked storytelling across unit visualizations, notebooks, maps, and live presentations (GeoCamera, DataParticles, WonderFlow, Data Player, Live Charts, VisConductor, NotePlayer, Data Director, Data Playwright, Narrative Player). From 2025 through late 2026, two vibrant branches emerged: automated data video orchestration extending to geospatial storytelling, metaphorical SVGs, joint code-visual GRPO dynamic charts, and raw-table multi-agent pipelines (MapStory, DataSway, OpusAnimation, DVD, DataMagic), alongside programmatic paper/document/figure-to-presentation suites (PresentAgent, ANA, VideoAgent, Paper2Video, PresentAgent-2, OmniPresent, MINARD/FigTalk).

## Quick Index

| # | Date | Short Name | Venue | Code Medium | Core Contribution |
|---:|:---:|---|---|---|---|
| 1 | 2016-08-10 | [DataClips](#CV-001) | IEEE InfoVis 2016 (TVCG) | Modular Data Video DSL | First modular data-driven clip authoring tool reproducing >90% of curated media data videos |
| 2 | 2020-06-01 | [Canis](#CV-002) | EuroVis 2020 (CGF) | Canis DSL / SVG-JSON | High-level declarative chart animation DSL over data-enriched SVG compiling to Lottie JSON |
| 3 | 2020-09-03 | [Gemini](#CV-004) | IEEE VIS 2020 (TVCG) | Declarative Data Video / Animation Grammar | Declarative grammar and perceptual-cost recommender for single-view statistical chart transitions |
| 4 | 2021-05-06 | [CAST](#CV-005) | CHI 2021 | Canis DSL / SVG-JS | Interactive Canis-backed timeline editor with keyframe auto-completion and multi-track alignment |
| 5 | 2021-05-06 | [Data Animator](#CV-006) | CHI 2021 | Data Illustrator / SVG-JSON | No-code data graphic animator with automatic visual-object matching and data-driven staggering |
| 6 | 2021-05-06 | [Datamations](#CV-455) | CHI 2021 | R/Python Analysis Pipeline -> Vega-Lite Animation Specs | Compiles tidyverse R and pandas Python pipelines into animated Vega-Lite step explanations |
| 7 | 2021-06-01 | [AutoClips](#CV-007) | EuroVis 2021 (CGF) | Declarative Data Video Grammar | Two-stage optimization selecting, sequencing, and pacing data-fact clips automatically |
| 8 | 2021-06-01 | [InfoMotion](#CV-456) | Computer Graphics Forum (EuroVis 2021) | Programmatic Infographic Structure & Animation Synthesis | Analyzes static infographic visual hierarchy to sequence context-aware entrance/transition animations |
| 9 | 2021-06-27 | [AniVis](#CV-457) | arXiv | Tree-Structured Visualization Transition Specs | Models chart pairs as tree-edit operations mapped to atomic transition units and sequenced transitions |
| 10 | 2021-09-29 | [Kineticharts](#CV-008) | IEEE VIS 2021 (TVCG) | SVG / JS Chart Animation Templates | 60 programmable affective chart templates targeting five positive emotions without comprehension loss |
| 11 | 2021-10-01 | [Gemini2](#CV-009) | IEEE VIS 2021 (TVCG) | Declarative Data Video / Animation Grammar | Combines Gemini and GraphScape to synthesize multi-stage intermediate keyframes between complex charts |
| 12 | 2022-05-19 | [Fidyll](#CV-459) | arXiv | Idyll / Fidyll Reactive Markup Compiler | Cross-format reactive compiler outputting articles, slideshows, and data videos from unified markup |
| 13 | 2022-10-10 | [Animated Vega-Lite](#CV-011) | IEEE VIS 2022 (TVCG) | Vega-Lite Declarative Animation Grammar | Extends Vega-Lite with time encoding channels and timer event streams unifying static, interactive, and animated graphics |
| 14 | 2022-10-15 | [DataTV](#CV-461) | arXiv | Real-Time Programmatic Motion Graphics Compositing | Real-time live-streamed data video compositing system blending multiple live media and chart sources |
| 15 | 2023-03-11 | [GeoCamera](#CV-463) | CHI 2023 | Programmatic Geospatial Camera Scripts / Web | Design space and adaptive camera-movement authoring tool for geographic data storytelling videos |
| 16 | 2023-04-19 | [DataParticles](#CV-421) | CHI 2023 | Language-Oriented Animated Unit-Vis Specification | Block-based language-oriented unit-visualization story editor binding text, data, and animations |
| 17 | 2023-08-08 | [WonderFlow](#CV-013) | IEEE TVCG 2024 | Declarative Data Video / Animation Grammar | Narration-centric interactive tool linking text and chart elements with TTS and structure-aware animations |
| 18 | 2023-08-09 | [Data Player](#CV-014) | IEEE VIS 2023 (TVCG) | Declarative Data Video / Animation Grammar | Extracts chart tables, links narration via LLMs, and schedules constraint-verified TTS-aligned animations |
| 19 | 2023-09-06 | [Live Charts](#CV-466) | IEEE TVCG | Declarative Chart Animation Specification (SVG/Web) | GNN chart parsing + LLM sequencing reviving static charts into animated, voice-narrated Live Charts |
| 20 | 2024-06-25 | [VisConductor](#CV-473) | ACM ISS 2024 | Gesture-Triggered Declarative Chart Animation Widgets | Configurable hand-gesture widgets triggering affect-varying animated data transitions in live talks |
| 21 | 2024-08-02 | [NotePlayer](#CV-474) | UIST 2024 | Jupyter Notebook Python -> Dynamic Tutorial Video | Links Jupyter notebook cells to dynamic tutorial video segments with LLM narration and visual assembly |
| 22 | 2024-08-07 | [Data Director](#CV-028) | IEEE VIS 2024 | Declarative Data Video / Animation Grammar | Role-specialized LLM multi-agent pipeline synthesizing animated data stories directly from raw data |
| 23 | 2024-10-04 | [Data Playwright](#CV-031) | IEEE VIS 2024 (TVCG) | Declarative Data Video / Animation Grammar | Annotated narration paradigm embedding inline natural-language design directives directly in scripts |
| 24 | 2024-10-04 | [Narrative Player](#CV-427) | IEEE TVCG 2024 | Declarative Data Video Sequence & Animation Spec | Extracts contextual facts from full narratives + tables to optimize coherent chart sequences and transitions |
| 25 | 2025-02-01 | [CAST+](#CV-483) | IEEE TVCG 2025 | Canis Chart Animation Grammar / Lottie JSON | Web-based direct-manipulation chart animation studio compiling to Canis specs and Lottie JSON |
| 26 | 2025-05-28 | [MapStory](#CV-045) | UIST 2025 | Declarative Map Animation Scripts | Dual LLM agents with web geo-verification compiling scripts into editable map camera/highlight timelines |
| 27 | 2025-07-05 | [PresentAgent](#CV-051) | EMNLP 2025 (System Demonstrations) | Programmatic Slides / Animation Scripts | Modular multimodal agent converting long documents into programmatic slides/videos + PresentEval |
| 28 | 2025-07-05 | [ANA (Animation Needs Attention)](#CV-430) | arXiv | PowerPoint Animation JSON / Slide Animation Spec | 12K PowerPoint animation JSON-video triples dataset, CODA metric, and LoRA-tuned VLM |
| 29 | 2025-07-29 | [DataSway](#CV-055) | ACM DIS 2026 | SVG / Vector Animation Code | Co-creative metaphoric SVG animation generating per-glyph clips via VLM and multi-attribute timelines |
| 30 | 2025-09-14 | [VideoAgent](#CV-060) | ACM ICMR 2026 | Programmatic Slides / Animation Scripts | Intent-driven scientific video planning interleaving static slides and animations + SciVidEval |
| 31 | 2025-10-02 | [OpusAnimation](#CV-437) | COLM 2026 | Executable Dynamic Chart Animation Code | DCG-Bench, DCG-8K dataset, and joint code-visual GRPO training yielding a strong 3B chart animator |
| 32 | 2025-10-06 | [Paper2Video](#CV-067) | NeurIPS 2025 Workshop (SEA) | Programmatic Slides / Animation Scripts | 101-paper presentation benchmark and parallel PaperTalker agent (tree layout, cursor, talking head) |
| 33 | 2026-05-12 | [PresentAgent-2](#CV-131) | arXiv | Programmatic Slides / Animation Scripts | Open-query deep-research presentation agent unifying solo talk, multi-role discussion, and Q&A |
| 34 | 2026-07-01 | [OmniPresent](#CV-440) | arXiv | Renderable HTML Presentation & Video Suite Code | Unified renderable HTML planning + verify-repair loop co-generating poster, slides, and video (OmniPreBench) |
| 35 | 2026-07-29 | [DVD](#CV-168) | IEEE TVCG 2026 | Data Video Declarative Specification | Ideate-through-cocreate opening-shot scaffolding system combining film craft with user chart data |
| 36 | 2026-09-27 | [DataMagic](#CV-198) | IEEE VIS 2026 | Declarative Data Video / Animation Grammar | Unified DVSpec + Generate-then-Orchestrate from raw tables (+83% quality, -79.7% authoring time) |
| 37 | 2026-11-01 | [MINARD (FigTalk)](#CV-262) | EMNLP 2026 | Programmatic Scientific Figure Animation | Paper-grounded multi-agent region-highlighting figure explainer pipeline + FigTalk benchmark |

---

<a id="CV-001"></a>
### 1. Authoring Data-Driven Videos with DataClips (DataClips)
- **Metadata**: `2016-08-10` | `IEEE InfoVis 2016 (TVCG)` | [Paper](https://doi.org/10.1109/tvcg.2016.2598647) | `Forward Code->Video (2D)` · `Modular Data Video DSL` | `ID: doi:10.1109/tvcg.2016.2598647`
- **Pain Point**: Data videos—motion graphics communicating quantitative insights—enjoy broad journalistic reach, yet manual production demands rare expertise spanning visualization, animation, and video editing, blocking non-experts.
- **Core Method & Insight**: Analyzing >70 data videos from outlets like *The New York Times* and *The Guardian*, the authors distill a library of parameterized, data-driven "data clips" that non-experts assemble sequentially like building blocks into cohesive videos. They conduct a comparative study pitting briefly trained novices using DataClips against professionals using Adobe Illustrator and After Effects.
- **Key Results & Positioning**: DataClips reproduces over 90% of the 70+ media corpus videos, and novices produced more videos within one hour than experts using professional tools with comparable audience ratings, pioneering declarative data-video authoring.

<a id="CV-002"></a>
### 2. Canis: A High‐Level Language for Data‐Driven Chart Animations (Canis)
- **Metadata**: `2020-06-01` | `EuroVis 2020 (CGF)` | [Paper](https://doi.org/10.1111/cgf.14005) | [Code/Page](https://canisjs.github.io/) | `Forward Code->Video (2D)` · `Canis DSL / SVG-JSON` | `ID: doi:10.1111/cgf.14005`
- **Pain Point**: Imperative JavaScript animation code in general-purpose libraries is verbose, hard to reuse, and disconnected from static chart authoring tools, calling for a high-level declarative chart animation DSL.
- **Core Method & Insight**: Canis operates directly over data-enriched SVG (dSVG) exported from existing chart tools: designers select visual marks declaratively, partition them into mark units by data attributes, bind animation effects, and schedule timing delays. Its compiler emits native cross-platform Lottie JSON animations, evaluated against D3 in expressiveness, spec compactness, and rendering speed.
- **Key Results & Positioning**: With compact declarative specs and cross-platform Lottie compilation, Canis established the canonical dSVG -> declarative grammar -> vector animation code pipeline for modern chart animation.

<a id="CV-004"></a>
### 3. Gemini: A Grammar and Recommender System for AnimatedTransitions in Statistical Graphics (Gemini)
- **Metadata**: `2020-09-03` | `IEEE VIS 2020 (TVCG)` | [Paper](https://arxiv.org/abs/2009.01429) | [Code/Page](https://github.com/uwdata/gemini) | `Forward Code->Video (2D)` · `Declarative Data Video / Animation Grammar` | `ID: arxiv:2009.01429`
- **Pain Point**: Crafting legible animated transitions between related statistical charts requires tedious per-component attribute bindings, parameter tuning, and multi-stage timing synchronization.
- **Core Method & Insight**: Gemini pairs a declarative grammar for single-view statistical chart transitions—defining steps over marks, axes, and legends with synchronous and sequential composition—with a recommender that enumerates staged transitions between start/end states and ranks them via perception-calibrated cost functions validated through Mechanical Turk studies and comparisons with 8 seasoned D3 developers.
- **Key Results & Positioning**: Gemini accurately expresses 9/11 hand-crafted D3 transitions (8/11 directly via recommender fine-tuning) while preventing design pitfalls made by experienced developers, setting the benchmark for statistical transition grammars.

<a id="CV-005"></a>
### 4. CAST: Authoring Data-Driven Chart Animations (CAST)
- **Metadata**: `2021-05-06` | `CHI 2021` | [Paper](https://doi.org/10.1145/3411764.3445452) | [Code/Page](https://chartanimation.github.io/cast/) | `Forward Code->Video (2D)` · `Canis DSL / SVG-JS` | `ID: doi:10.1145/3411764.3445452`
- **Pain Point**: Although declarative DSLs like Canis reduce code verbosity, text-based specification remains unintuitive for non-coding designers trying to explore and tune multi-track parallel keyframe rhythms.
- **Core Method & Insight**: Built atop the Canis dSVG engine, CAST provides a visual specification interface displaying sequential and parallel keyframes with duration and delay tracks. Its key innovation is smart auto-completion for individual keyframes and full keyframe sequences, combined with direct-manipulation cross-track alignment, drag-to-delay editing, and easing controls.
- **Key Results & Positioning**: Validated through an expressive example gallery and user studies demonstrating high learnability, CAST bridges declarative chart animation DSLs with direct-manipulation timeline authoring.

<a id="CV-006"></a>
### 5. Data Animator: Authoring Expressive Animated Data Graphics (Data Animator)
- **Metadata**: `2021-05-06` | `CHI 2021` | [Paper](https://doi.org/10.1145/3411764.3445747) | `Forward Code->Video (2D)` · `Data Illustrator / SVG-JSON` | `ID: doi:10.1145/3411764.3445747`
- **Pain Point**: Expressive animated data graphics require coordinating object entrances, exits, merges, and splits alongside staging and staggering, imposing heavy manual scripting overhead.
- **Core Method & Insight**: Built on Data Illustrator, Data Animator automatically matches visual objects between two static data graphics to generate default transitions while letting designers inspect and override mappings visually. It introduces hierarchical keyframes for staged transitions and pioneers data-attribute-driven staggering of start times and pacing on the timeline.
- **Key Results & Positioning**: Demonstrated via diverse galleries and designer replication studies, Data Animator established the classic auto-matched static-pair + data-driven stagger timeline paradigm.

<a id="CV-455"></a>
### 6. Datamations: Animated Explanations of Data Analysis Pipelines (Datamations)
- **Metadata**: `2021-05-06` | `CHI 2021` | [Paper](https://doi.org/10.1145/3411764.3445063) | [Code/Page](https://github.com/microsoft/datamations) | `Forward Code->Video (2D)` · `R/Python Analysis Pipeline -> Vega-Lite Animation Specs` | `ID: doi:10.1145/3411764.3445063`
- **Pain Point**: Static plots and summary tables convey final analytical outcomes while hiding the exact intermediate data-wrangling code steps—grouping, filtering, and aggregation—that produced them.
- **Core Method & Insight**: Datamations automatically parses executable data-manipulation code pipelines (such as tidyverse commands in R and pandas chains in Python) and compiles each intermediate transformation state into a sequence of animated Vega-Lite chart specifications that visually trace how raw records evolve into summary statistics.
- **Key Results & Positioning**: Open-sourced by Microsoft Research, Datamations turns imperative tabular analysis scripts directly into deterministic, step-by-step animated Vega-Lite visual explanations.

<a id="CV-007"></a>
### 7. AutoClips: An Automatic Approach to Video Generation from Data Facts (AutoClips)
- **Metadata**: `2021-06-01` | `EuroVis 2021 (CGF)` | [Paper](https://doi.org/10.1111/cgf.14324) | `Forward Code->Video (2D)` · `Declarative Data Video Grammar` | `ID: doi:10.1111/cgf.14324`
- **Pain Point**: Even with modular clip tools, authors still invest substantial manual effort selecting chart types, configuring animations, and editing narrative sequences for data journalism and marketing videos.
- **Core Method & Insight**: AutoClips synthesizes data videos automatically from a sequence of data facts in two stages: first, analyzing 230 online data videos and practitioner interviews yields a fact-driven clip library mapping 10 fact categories to animated chart templates; second, a three-step optimization algorithm selects optimal clips, orders them into a coherent narrative, and tunes global duration and pacing.
- **Key Results & Positioning**: Two user studies show AutoClips produces clear, engaging videos comparable to human-authored baselines, advancing data videos toward automated fact-to-video compilation.

<a id="CV-456"></a>
### 8. Animated Presentation of Static Infographics with InfoMotion (InfoMotion)
- **Metadata**: `2021-06-01` | `Computer Graphics Forum (EuroVis 2021)` | [Paper](https://doi.org/10.1111/cgf.14325) | `Forward Code->Video (2D)` · `Programmatic Infographic Structure & Animation Synthesis` | `ID: doi:10.1111/cgf.14325`
- **Pain Point**: Converting dense static infographics into animated presentations or data videos manually requires tedious layer decomposition, reading-order sequencing, and per-element effect assignment.
- **Core Method & Insight**: InfoMotion parses the underlying visual hierarchy, layout structure, and graphical properties of static infographics, automatically inferring logical presentation order and applying context-aware entrance and transition animations tailored to slideshows and data videos.
- **Key Results & Positioning**: By automating structure-aware choreography over existing static infographics, InfoMotion bridges static graphic design and programmatic data-story animation.

<a id="CV-457"></a>
### 9. AniVis: Generating Animated Transitions Between Statistical Charts with a Tree Model (AniVis)
- **Metadata**: `2021-06-27` | `arXiv` | [Paper](https://arxiv.org/abs/2106.14313) | `Forward Code->Video (2D)` · `Tree-Structured Visualization Transition Specs` | `ID: arxiv:2106.14313`
- **Pain Point**: Expressing nuanced data and visual differences between two statistical charts as well-staged animated transitions demands deep animation expertise and manual sequencing time.
- **Core Method & Insight**: AniVis represents each statistical chart as a hierarchical tree and formalizes data and visual differences between a chart pair as tree-edit operations mapped to atomic transition units. Informed by a formative study of viewer transition preferences, a sequence-composition algorithm orders these atomic units into smooth, interpretable multi-stage transitions.
- **Key Results & Positioning**: A prototype system, comparative study, and qualitative feedback validate AniVis's tree-edit formulation as a principled alternative to manual keyframe orchestration for chart transitions.

<a id="CV-008"></a>
### 10. Kineticharts: Augmenting Affective Expressiveness of Charts in Data Stories with Animation Design (Kineticharts)
- **Metadata**: `2021-09-29` | `IEEE VIS 2021 (TVCG)` | [Paper](https://doi.org/10.1109/tvcg.2021.3114775) | `Forward Code->Video (2D)` · `SVG / JS Chart Animation Templates` | `ID: doi:10.1109/tvcg.2021.3114775`
- **Pain Point**: Data stories aim to evoke emotional resonance alongside analytical accuracy, yet systematic guidelines and reusable templates for encoding affect into programmatic chart motion were previously lacking.
- **Core Method & Insight**: Grounded in practitioner interviews and motion-graphics corpus analysis, Kineticharts designs 60 programmable affective animation templates across bar, line, and pie charts targeting five positive emotions—joy, amusement, surprise, tenderness, and excitement—evaluated in two controlled studies against DataClips.
- **Key Results & Positioning**: Studies confirm Kineticharts reliably communicates target emotions and increases viewer engagement without degrading data comprehension accuracy relative to DataClips.

<a id="CV-009"></a>
### 11. Gemini2: Generating Keyframe-Oriented Animated Transitions Between Statistical Graphics (Gemini2)
- **Metadata**: `2021-10-01` | `IEEE VIS 2021 (TVCG)` | [Paper](https://doi.org/10.1109/vis49827.2021.9623291) | `Forward Code->Video (2D)` · `Declarative Data Video / Animation Grammar` | `ID: doi:10.1109/vis49827.2021.9623291`
- **Pain Point**: When start and target charts differ across multiple dimensions, single-step transitions overwhelm viewer tracking; yet original Gemini only supported direct single-stage transitions without synthesizing intermediate keyframes.
- **Core Method & Insight**: Given only start and end charts, Gemini2 recommends ranked candidate intermediate keyframe sequences. Combining Gemini's transition grammar with GraphScape's chart-transformation semantics, it decomposes complex spans into fine-grained semantic edits and regroups them into legible multi-stage animation sequences.
- **Key Results & Positioning**: Human preference rankings closely align with Gemini2's top recommendations, unlocking legible multi-stage transitions beyond the expressive reach of single-step Gemini.

<a id="CV-459"></a>
### 12. Fidyll: A Compiler for Cross-Format Data Stories & Explorable Explanations (Fidyll)
- **Metadata**: `2022-05-19` | `arXiv` | [Paper](https://arxiv.org/abs/2205.09858) | [Code/Page](https://idyll-lang.github.io/fidyll-examples/) | `Forward Code->Video (2D)` · `Idyll / Fidyll Reactive Markup Compiler` | `ID: arxiv:2205.09858`
- **Pain Point**: Authors of data journalism and explorable explanations must maintain separate codebases to publish across static articles, interactive web essays, slideshows, and data videos.
- **Core Method & Insight**: Informed by interviews with seven domain experts, Fidyll builds an open-source cross-format compiler extending Idyll reactive markup so a single narrative source compiles simultaneously into static articles, low-motion articles, interactive web articles, slideshows, and rendered data videos.
- **Key Results & Positioning**: Applied across journalism, science communication, and advocacy scenarios, Fidyll cuts non-narrative markup boilerplate by 80%–90% compared to Idyll while unifying multi-target visual story compilation.

<a id="CV-011"></a>
### 13. Animated Vega-Lite: Unifying Animation with a Grammar of Interactive Graphics (Animated Vega-Lite)
- **Metadata**: `2022-10-10` | `IEEE VIS 2022 (TVCG)` | [Paper](https://doi.org/10.1109/tvcg.2022.3209369) | `Forward Code->Video (2D)` · `Vega-Lite Declarative Animation Grammar` | `ID: doi:10.1109/tvcg.2022.3209369`
- **Pain Point**: Dedicated chart animation DSLs evolved separately from mainstream static and interactive visualization grammars, preventing seamless composition of static views, interactive queries, and dynamic animations in one language.
- **Core Method & Insight**: Animated Vega-Lite extends Vega-Lite by modeling animated graphics as "time-varying data queries": non-interactive animations introduce time as a first-class encoding channel mapping data fields to keyframes, while interactive animations treat time as an event stream so Vega-Lite selections respond uniformly to user input and timer ticks, examined alongside a gallery and interviews with 5 animation grammar authors.
- **Key Results & Positioning**: Unifies static, interactive, and animated visualization inside one mainstream declarative grammar while distilling core trade-offs in language design, transition coverage, and keyframe modeling.

<a id="CV-461"></a>
### 14. DataTV: Streaming Data Videos for Storytelling (DataTV)
- **Metadata**: `2022-10-15` | `arXiv` | [Paper](https://arxiv.org/abs/2210.08175) | `Forward Code->Video (2D)` · `Real-Time Programmatic Motion Graphics Compositing` | `ID: arxiv:2210.08175`
- **Pain Point**: Conventional data-video production requires offline editing and significant technical skill, precluding creators from authoring and streaming live data-driven motion graphics on the fly.
- **Core Method & Insight**: DataTV introduces a real-time programmatic compositing system that blends multiple media streams, live camera feeds, and data visualizations into broadcast-ready data videos during live storytelling sessions without offline post-production.
- **Key Results & Positioning**: In an expert review where researchers built one-minute data videos for their own work, DataTV accelerated rapid creation and shifted user attention from video mechanics to narrative storytelling.

<a id="CV-463"></a>
### 15. GeoCamera: Telling Stories in Geographic Visualizations with Camera Movements (GeoCamera)
- **Metadata**: `2023-03-11` | `CHI 2023` | [Paper](https://arxiv.org/abs/2303.06460) | `Forward Code->Video (2D)` · `Programmatic Geospatial Camera Scripts / Web` | `ID: arxiv:2303.06460`
- **Pain Point**: Geographic data videos rely heavily on coordinated camera pans, zooms, and perspectives to tell spatial stories, yet authoring smooth geospatial camera scripts demands specialized expertise and tedious keyframing.
- **Core Method & Insight**: Analyzing 66 geographic data videos, the authors derive a camera-movement design space crossing geospatial targets with narrative purposes, formalize adaptive camera shot primitives, and build GeoCamera—an interactive web tool for composing programmatic geospatial camera paths.
- **Key Results & Positioning**: Case studies and usability evaluations confirm GeoCamera lowers authoring barriers and speeds up expressive camera choreography in geographic data storytelling.

<a id="CV-421"></a>
### 16. DataParticles: Block-based and Language-oriented Authoring of Animated Unit Visualizations (DataParticles)
- **Metadata**: `2023-04-19` | `CHI 2023` | [Paper](https://doi.org/10.1145/3544548.3581472) | `Forward Code->Video (2D)` · `Language-Oriented Animated Unit-Vis Specification` | `ID: doi:10.1145/3544548.3581472`
- **Pain Point**: Unit visualizations are popular in data videos and scrollytelling, but constantly context-switching between prose drafting and chart animation scripting impedes iterative story exploration.
- **Core Method & Insight**: Informed by interviews with 6 experts and an analysis of 44 animated unit visualizations, DataParticles provides a block-based, language-oriented story editor that explicitly couples narrative text blocks, underlying data, and animated unit-vis transitions for synchronized live prototyping.
- **Key Results & Positioning**: A 9-expert user study confirms DataParticles streamlines animated unit-vis story authoring and rapid iteration, pioneering language-oriented data video editing.

<a id="CV-013"></a>
### 17. WonderFlow: Narration-Centric Design of Animated Data Videos (WonderFlow)
- **Metadata**: `2023-08-08` | `IEEE TVCG 2024` | [Paper](https://arxiv.org/abs/2308.04040) | [Code/Page](https://datavideos.github.io/WonderFlow/) | `Forward Code->Video (2D)` · `Declarative Data Video / Animation Grammar` | `ID: arxiv:2308.04040`
- **Pain Point**: Producing narrated data videos forces creators to juggle chart animation tools, voiceover recording, and painstaking frame-level audio-visual alignment across disconnected software.
- **Core Method & Insight**: WonderFlow inverts the workflow into a narration-centric authoring loop: authors link phrases in their narration script directly to chart elements, TTS synthesizes audio automatically, and a structure-aware animation library aligns chart animations to exact speech timestamps inside one unified preview interface.
- **Key Results & Positioning**: Validated via galleries, user studies, and expert interviews, WonderFlow substantially reduces narration-animation authoring effort and establishes the narration-centric interactive paradigm.

<a id="CV-014"></a>
### 18. Data Player: Automatic Generation of Data Videos with Narration-Animation Interplay (Data Player)
- **Metadata**: `2023-08-09` | `IEEE VIS 2023 (TVCG)` | [Paper](https://arxiv.org/abs/2308.04703) | [Code/Page](https://datavideos.github.io/Data_Player/) | `Forward Code->Video (2D)` · `Declarative Data Video / Animation Grammar` | `ID: arxiv:2308.04703`
- **Pain Point**: Automating narrated data videos end to end requires simultaneously recovering underlying chart data, resolving text-to-mark coreferences, selecting valid animations, and syncing with speech pacing.
- **Core Method & Insight**: Data Player recovers underlying tabular data from static visualizations, prompts an LLM to establish fine-grained semantic links between narration segments and visual elements, and formalizes animation design rules as constraints to automatically schedule TTS-aligned chart animation presets.
- **Key Results & Positioning**: Galleries, user studies, and expert evaluations show Data Player matches human-authored video quality, pioneering the integration of LLM semantic linking with constraint-based animation compilation.

<a id="CV-466"></a>
### 19. Reviving Static Charts into Live Charts (Live Charts)
- **Metadata**: `2023-09-06` | `IEEE TVCG` | [Paper](https://arxiv.org/abs/2309.02967) | `Forward Code->Video (2D)` · `Declarative Chart Animation Specification (SVG/Web)` | `ID: arxiv:2309.02967`
- **Pain Point**: Static charts pack dense quantitative relationships into single frames, making it hard for readers to parse complex insights sequentially without guided visual pacing and narration.
- **Core Method & Insight**: Live Charts decomposes static chart images using GNN-based component analysis and data extraction, then uses LLMs to sequence progressive chart animations synchronized with generated audio narration into a declarative web/SVG presentation format.
- **Key Results & Positioning**: Evaluated across model accuracy, case studies, crowdsourced user studies, and expert interviews, Live Charts improves reader insight comprehension over static charts while charting strengths and limits of the format.

<a id="CV-473"></a>
### 20. VisConductor: Affect-Varying Widgets for Animated Data Storytelling in Gesture-Aware Augmented Video Presentation (VisConductor)
- **Metadata**: `2024-06-25` | `ACM ISS 2024` | [Paper](https://arxiv.org/abs/2406.17986) | `Forward Code->Video (2D)` · `Gesture-Triggered Declarative Chart Animation Widgets` | `ID: arxiv:2406.17986`
- **Pain Point**: Remote presenters using webcam-overlaid visuals lack agile tools to trigger expressive, affect-varying chart animations, foreshadow transitions, or call out data points improvisationally via natural hand gestures.
- **Core Method & Insight**: VisConductor embeds configurable, presenter-only gesture widgets over live webcam feeds that compile hand gestures inside widget regions into affect-varying visualization animations, attention highlights, and progressive annotation disclosures on the fly.
- **Key Results & Positioning**: Two studies with presenters ($N=11$) and audience members ($N=11$) confirm VisConductor enables engaging, improvisational live data presentations with dynamic visual aids.

<a id="CV-474"></a>
### 21. NotePlayer: Engaging Jupyter Notebooks for Dynamic Presentation of Analytical Processes (NotePlayer)
- **Metadata**: `2024-08-02` | `UIST 2024` | [Paper](https://arxiv.org/abs/2408.01101) | `Forward Code->Video (2D)` · `Jupyter Notebook Python -> Dynamic Tutorial Video` | `ID: arxiv:2408.01101`
- **Pain Point**: Data analysts increasingly share analytical workflows as Jupyter notebook tutorial videos, yet recording, narrating, and syncing cell executions into clear videos demands diverse editing skills and heavy effort.
- **Core Method & Insight**: Informed by a formative study and content analysis of 38 Jupyter tutorial videos, NotePlayer binds notebook code cells directly to video segments and couples a computational execution engine with LLMs to automate narrative scripting, visual highlighting, and video editing.
- **Key Results & Positioning**: Usage scenarios and a user study demonstrate that NotePlayer streamlines tutorial video production and enhances analytical communication directly from executable Jupyter notebooks.

<a id="CV-028"></a>
### 22. From Data to Story: Towards Automatic Animated Data Video Creation with LLM-based Multi-Agent Systems (Data Director)
- **Metadata**: `2024-08-07` | `IEEE VIS 2024` | [Paper](https://arxiv.org/abs/2408.03876) | `Forward Code->Video (2D)` · `Declarative Data Video / Animation Grammar` | `ID: arxiv:2408.03876`
- **Pain Point**: Generating complete animated data stories directly from raw tabular data spans insight discovery, narrative scripting, chart authoring, and motion synthesis—exceeding single-prompt LLM capabilities.
- **Core Method & Insight**: Data Director decomposes data-video production across specialized LLM agents responsible for data analysis, visualization design, narration, and animation decisions, assembling their outputs into complete data videos while distilling practical lessons on task decomposition and inter-agent orchestration.
- **Key Results & Positioning**: As an early multi-agent blueprint for raw-data -> animated-story synthesis, Data Director surfaced key challenges in global orchestration, human-in-the-loop control, and multimodal grounding.

<a id="CV-031"></a>
### 23. Data Playwright: Authoring Data Videos with Annotated Narration (Data Playwright)
- **Metadata**: `2024-10-04` | `IEEE VIS 2024 (TVCG)` | [Paper](https://arxiv.org/abs/2410.03093) | [Code/Page](https://datavideos.github.io/Data-Playwright/) | `Forward Code->Video (2D)` · `Declarative Data Video / Animation Grammar` | `ID: arxiv:2410.03093`
- **Pain Point**: Prior natural-language data video tools split story narration from animation editing commands, resulting in either rigid presets or motion decoupled from narrative context.
- **Core Method & Insight**: Guided by a formative study, Data Playwright introduces "annotated narration": authors upload charts and weave inline natural-language design directives directly inside their narration prose, which an LLM-backed interpreter compiles jointly into synchronized audio-visual data videos with interactive preview refinement.
- **Key Results & Positioning**: User studies show participants naturally express nuanced customization through inline annotations, innovating unified prose-and-animation authoring.

<a id="CV-427"></a>
### 24. Narrative Player: Reviving Data Narratives with Visuals (Narrative Player)
- **Metadata**: `2024-10-04` | `IEEE TVCG 2024` | [Paper](https://arxiv.org/abs/2410.03268) | [Code/Page](https://datavideos.github.io/Narrative_Player/) | `Forward Code->Video (2D)` · `Declarative Data Video Sequence & Animation Spec` | `ID: arxiv:2410.03268`
- **Pain Point**: Business, financial, and scientific documents embed rich quantitative facts inside dense prose, yet prior visualizers focused on isolated phrases rather than coherent paragraph-level animated sequences.
- **Core Method & Insight**: Given a narrative paragraph and data table, Narrative Player uses LLMs to extract context-aware data facts per clause, optimizes a visually consistent chart sequence across the whole narrative, and assigns smooth animated transitions synchronized with TTS voiceover.
- **Key Results & Positioning**: User and expert evaluations confirm improved comprehension and engagement on data-dense text, completing the full narrative + table -> optimized chart sequence and video pipeline.

<a id="CV-483"></a>
### 25. Authoring Data-Driven Chart Animations Through Direct Manipulation (CAST+)
- **Metadata**: `2025-02-01` | `IEEE TVCG 2025` | [Paper](https://doi.org/10.1109/tvcg.2024.3491504) | [Code/Page](https://canisstudio.github.io/CASTPlus) | `Forward Code->Video (2D)` · `Canis Chart Animation Grammar / Lottie JSON` | `ID: doi:10.1109/tvcg.2024.3491504`
- **Pain Point**: Scaling direct-manipulation chart animation authoring beyond basic prototypes requires generalized data-mark selection, intelligent keyframe sequence completion, and clean export to cross-platform runtime formats.
- **Core Method & Insight**: Extending Canis and CAST, CAST+ (Canis Studio Plus) delivers a full-featured web authoring studio supporting generalized mark selection, keyframe auto-completion, and multi-track timing alignment via direct manipulation, compiling authored projects directly into declarative Canis specifications and portable Lottie JSON.
- **Key Results & Positioning**: Solidifies the Canis -> CAST -> CAST+ lineage as a production-grade bridge between visual timeline manipulation and declarative Lottie chart animation code.

<a id="CV-045"></a>
### 26. MapStory: Prototyping Editable Map Animations with LLM Agents (MapStory)
- **Metadata**: `2025-05-28` | `UIST 2025` | [Paper](https://arxiv.org/abs/2505.21966) | [Code/Page](https://adigunturu.github.io/MapStory/) | `Forward Code->Video (2D)` · `Declarative Map Animation Scripts` | `ID: arxiv:2505.21966`
- **Pain Point**: Documentary and newsroom map animations require verifying geographic boundaries, planning camera pans, and coordinating highlights—imposing steep tool learning curves and slow early prototyping.
- **Core Method & Insight**: Informed by interviews with motion designers and an analysis of 200 map videos, MapStory deploys two LLM agents: one decomposes user scripts into editable camera, highlight, and overlay animation primitives on a timeline, while a Researcher agent performs web retrieval to verify geospatial regions, routes, and coordinates interactively.
- **Key Results & Positioning**: Expert interviews ($N=5$) and usability testing ($N=12$) show MapStory accelerates map animation prototyping and creative exploration, extending declarative animation agents to geospatial storytelling.

<a id="CV-051"></a>
### 27. PresentAgent: Multimodal Agent for Presentation Video Generation (PresentAgent)
- **Metadata**: `2025-07-05` | `EMNLP 2025 (System Demonstrations)` | [Paper](https://arxiv.org/abs/2507.04036) | [Code/Page](https://github.com/AIGeeksGroup/PresentAgent) | `Forward Code->Video (2D)` · `Programmatic Slides / Animation Scripts` | `ID: arxiv:2507.04036`
- **Pain Point**: Existing document automation stops at static slides or text summaries, lacking end-to-end agents that turn long documents into synchronized visual presentations with spoken narration and standardized VLM evaluation.
- **Core Method & Insight**: PresentAgent performs modular long-document segmentation, programmatic slide/visual-frame generation, contextual LLM+TTS narration synthesis, and frame-accurate audio-visual assembly, paired with PresentEval—a unified VLM judge scoring content fidelity, visual clarity, and audience comprehension.
- **Key Results & Positioning**: On a curated 30-document presentation benchmark, PresentAgent approaches human presenter quality across dimensions, opening the document-to-presentation video agent track.

<a id="CV-430"></a>
### 28. Animation Needs Attention: A Holistic Approach to Slides Animation Comprehension with Visual-Language Models (ANA (Animation Needs Attention))
- **Metadata**: `2025-07-05` | `arXiv` | [Paper](https://arxiv.org/abs/2507.03916) | [Code/Page](https://github.com/PAMPAS-Lab/ANA-Slides-Animation) | `Forward Code->Video (2D)` · `PowerPoint Animation JSON / Slide Animation Spec` | `ID: arxiv:2507.03916`
- **Pain Point**: Slide animations (fades, fly-ins, wipes) are essential for narrative pacing, yet AI slide tools ignore native motion specs and VLMs lack public training data and temporal reasoning to parse or emit them.
- **Core Method & Insight**: The authors release 12,000 triples of natural-language descriptions, PowerPoint animation JSON specs, and rendered videos covering all built-in PPT effects, fine-tune Qwen-2.5-VL-7B with LoRA for temporal animation understanding, and introduce CODA (Coverage-Order-Detail Assessment) to score motion accuracy and ordering.
- **Key Results & Positioning**: On handcrafted slide tests, the LoRA model outperforms GPT-4.1 and Gemini-2.5-Pro (+60% BLEU-4, +30% ROUGE-L, substantial CODA-detail gains), establishing the data and metric foundation for native slide animation modeling.

<a id="CV-055"></a>
### 29. DataSway: Vivifying Metaphoric Visualization with Animation Clip Generation and Coordination (DataSway)
- **Metadata**: `2025-07-29` | `ACM DIS 2026` | [Paper](https://arxiv.org/abs/2507.22051) | [Code/Page](https://shellywhen.github.io/projects/DataSway) | `Forward Code->Video (2D)` · `SVG / Vector Animation Code` | `ID: arxiv:2507.22051`
- **Pain Point**: Animating metaphoric SVG infographics requires matching motion to visual metaphors without distorting underlying data encodings while remaining compatible with interactive web hypermedia.
- **Core Method & Insight**: Guided by a formative study with 8 designers, DataSway splits authoring into clip generation—using a VLM to synthesize semantically fitting SVG glyph animations—and timeline coordination, sequencing clips by entity order, data values, spatial layout, or randomness for web export.
- **Key Results & Positioning**: A 14-participant user study and 7 interactive web hypermedia showcases validate high creativity support and usability, expanding VLM-driven SVG code animation into expressive data art.

<a id="CV-060"></a>
### 30. VideoAgent: Personalized Synthesis of Scientific Videos (VideoAgent)
- **Metadata**: `2025-09-14` | `ACM ICMR 2026` | [Paper](https://arxiv.org/abs/2509.11253) | `Forward Code->Video (2D)` · `Programmatic Slides / Animation Scripts` | `ID: arxiv:2509.11253`
- **Pain Point**: Existing paper-to-media pipelines emit rigid static posters or linear slides that fail to adapt narrative depth or interleave dynamic animations for audiences with varying technical backgrounds.
- **Core Method & Insight**: VideoAgent casts scientific video creation as intent-driven planning, decoupling paper understanding from multimodal synthesis to adaptively interleave static slides and programmatic animations according to audience background and semantic density, evaluated via SciVidEval using both automated metrics and human knowledge-transfer tests.
- **Key Results & Positioning**: Extensive experiments demonstrate high narrative fidelity and audience-tailored clarity, advancing scientific video synthesis toward personalized hybrid static/animated pacing.

<a id="CV-437"></a>
### 31. OpusAnimation: Code-Based Dynamic Chart Generation (OpusAnimation)
- **Metadata**: `2025-10-02` | `COLM 2026` | [Paper](https://arxiv.org/abs/2510.03341) | `Forward Code->Video (2D)` · `Executable Dynamic Chart Animation Code` | `ID: arxiv:2510.03341`
- **Pain Point**: MLLMs perform strongly on static chart tasks yet struggle severely when generating executable dynamic chart animation code or recovering chart animation code from video.
- **Core Method & Insight**: OpusAnimation introduces DCG-Bench (spanning simple text-to-chart, fine-grained text-to-chart, and video-to-chart) alongside DCG-8K (instruction-code-video triples with code/video QA). A two-stage training recipe combines SFT with GRPO driven by a Joint-Code-Visual Reward to train Qwen2.5-VL-DCG-3B.
- **Key Results & Positioning**: At just 3B parameters, Qwen2.5-VL-DCG-3B outperforms top open MLLMs by +8.31% on average across dynamic chart tasks and rivals closed frontier models, proving compact code-visual RL efficiency.

<a id="CV-067"></a>
### 32. Paper2Video: Automatic Video Generation from Scientific Papers (Paper2Video)
- **Metadata**: `2025-10-06` | `NeurIPS 2025 Workshop (SEA)` | [Paper](https://arxiv.org/abs/2510.05096) | [Code/Page](https://showlab.github.io/Paper2Video/) | `Forward Code->Video (2D)` · `Programmatic Slides / Animation Scripts` | `ID: arxiv:2510.05096`
- **Pain Point**: Academic talk videos (2–10 min) require hours of slide authoring and recording while synchronizing five tightly coupled streams—slides, pointer cursor, subtitles, speech, and talking-head presenter—from dense papers.
- **Core Method & Insight**: The authors release the Paper2Video benchmark of 101 research papers paired with author talks, slides, and metadata plus four metrics (Meta Similarity, PresentArena, PresentQuiz, IP Memory), and propose PaperTalker—a parallel multi-agent system using tree search for slide layout, cursor grounding, TTS, subtitles, and talking-head synthesis.
- **Key Results & Positioning**: PaperTalker generates markedly more faithful and informative academic talk videos than baselines, establishing the standard dataset, metrics, and multi-agent benchmark for paper-to-talk synthesis.

<a id="CV-131"></a>
### 33. PresentAgent-2: Towards Generalist Multimodal Presentation Agents (PresentAgent-2)
- **Metadata**: `2026-05-12` | `arXiv` | [Paper](https://arxiv.org/abs/2605.11363) | [Code/Page](https://github.com/AIGeeksGroup/PresentAgent-2) | `Forward Code->Video (2D)` · `Programmatic Slides / Animation Scripts` | `ID: arxiv:2605.11363`
- **Pain Point**: First-generation presentation agents depend on fixed single documents and produce one-way solo monologues, failing to handle open-topic research, multi-speaker discussions, or live Q&A.
- **Core Method & Insight**: PresentAgent-2 introduces an open-query generalist presentation agent that scopes open prompts into focused topics, retrieves presentation-ready images, GIFs, and videos via deep search, and unifies three interactive modes—Single Presentation, role-split Multi-Speaker Discussion, and evidence-grounded Interactive Q&A—paired with a multi-scenario benchmark.
- **Key Results & Positioning**: Advances presentation agents from closed-document static conversion to open-query deep-research synthesis with rich multimedia interleaving and interactive multi-role delivery.

<a id="CV-440"></a>
### 34. OmniPresent: Generating Coherent Presentation Suites from Scientific Papers (OmniPresent)
- **Metadata**: `2026-07-01` | `arXiv` | [Paper](https://arxiv.org/abs/2607.02590) | [Code/Page](https://mqleet.github.io/OmniPresent_Page/) | `Forward Code->Video (2D)` · `Renderable HTML Presentation & Video Suite Code` | `ID: arxiv:2607.02590`
- **Pain Point**: Turning a paper into a coordinated academic poster, slide deck, and presentation video is labor-intensive, whereas isolated single-modality generators produce inconsistent narratives and styles across artifacts.
- **Core Method & Insight**: OmniPresent formalizes unified presentation suite generation via a centralized, renderable HTML representation that coordinates posters, slides, and videos under a shared plan, backed by a self-correcting verify-and-repair loop to resolve cross-modal layout and content conflicts, alongside the 1,000+ paper OmniPreBench dataset.
- **Key Results & Positioning**: Achieves substantial gains in content accuracy and visual aesthetics over strong baselines, uniting multi-artifact academic communication through renderable HTML code.

<a id="CV-168"></a>
### 35. DVD: Scaffolding Non-Experts' Ideation of Data Videos Through Co-Creation With AI (DVD)
- **Metadata**: `2026-07-29` | `IEEE TVCG 2026` | [Paper](https://doi.org/10.1109/tvcg.2026.3717858) | `Forward Code->Video (2D)` · `Data Video Declarative Specification` | `ID: doi:10.1109/tvcg.2026.3717858`
- **Pain Point**: Crafting engaging data video openings requires cinematic pacing intuition alongside data literacy, leaving novices blocked during early ideation.
- **Core Method & Insight**: Operationalizing an "ideate-through-cocreate" philosophy, Data Video Designer (DVD) takes high-level themes and data summaries, generates exemplar opening scripts and stylized scenes informed by film-craft guidelines, and embeds exact user-data charts directly into the scaffolded shots for iterative co-creation.
- **Key Results & Positioning**: Design workshops and comparative studies confirm DVD effectively balances data fidelity with stylized visual storytelling during opening-shot ideation for non-experts.

<a id="CV-198"></a>
### 36. DataMagic: Authoring Data Videos through Declarative Multi-Agent Orchestration (DataMagic)
- **Metadata**: `2026-09-27` | `IEEE VIS 2026` | [Paper](https://arxiv.org/abs/2609.33403) | [Code/Page](https://github.com/HKUSTDial/DataMagic) | `Forward Code->Video (2D)` · `Declarative Data Video / Animation Grammar` | `ID: arxiv:2609.33403`
- **Pain Point**: Authoring tools rely on pre-made charts rather than raw tables and pixel video models break data provenance, while end-to-end automation struggles to unify multimodal specs and optimize global story arcs.
- **Core Method & Insight**: DataMagic turns raw tables directly into data videos using DVSpec—a unified declarative spec binding data references, charts, narration, and temporal sync—and a Generate-then-Orchestrate strategy that generates candidate scenes in parallel before global narrative optimization, seamlessly supporting fully automated and fine-grained interactive modes via shared DVSpec state.
- **Key Results & Positioning**: Across 109 real-world cases, DataMagic lifts video quality from 2.13/5 (GPT-5) to 3.89/5 (+83%), exceeds 95% execution success (vs. 48.62%–86.24%), and cuts user authoring time by 79.7% with lower cognitive load.

<a id="CV-262"></a>
### 37. Helping Figures Tell their Story! Paper-Grounded Video Generation Explaining Complex Scientific Figures (MINARD (FigTalk))
- **Metadata**: `2026-11-01` | `EMNLP 2026` | [Paper](https://aclanthology.org/2026.emnlp-main.131/) | `Forward Code->Video (2D)` · `Programmatic Scientific Figure Animation` | `ID: doi:10.18653/2026.emnlp-main.131`
- **Pain Point**: Complex paper architecture figures compress entire pipelines onto one canvas, requiring paper-grounded step-by-step narration paired with synchronized sub-region highlights that existing video models fail to ground accurately.
- **Core Method & Insight**: Defining paper-grounded figure-to-video explanation, MINARD extracts evidence-backed narration from paper context and runs staged visual region extraction and semantic clustering (MINARD-Grounding) to anchor each spoken step onto figure sub-components with animated highlights, alongside the Paper2Video-derived FigTalk benchmark.
- **Key Results & Positioning**: On FigTalk automated and human evaluations, MINARD generates near-human narration while MINARD-Grounding markedly outperforms VLM grounding, general animation, and diffusion baselines on sequential figure localization.
