**[简体中文](./README.md) | English**

<p align="center">
  <a href="https://ai4gc.org/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./docs/assets/ai4gc-logo-dark.png">
      <source media="(prefers-color-scheme: light)" srcset="./docs/assets/ai4gc-logo.png">
      <img src="./docs/assets/ai4gc-logo.png" alt="AI4GC Lab" height="64">
    </picture>
  </a>
</p>

# Awesome Code-Video Papers: A Comprehensive Curated Corpus of Code-Video Interaction (2016-2026)

<p align="center">
  <strong>Author:</strong> <a href="https://github.com/xzhxjc"><strong>Zihan Xing</strong></a> ·
  <a href="https://ai4gc.org/"><strong>AI4GC Lab</strong></a>,
  <a href="https://www.zju.edu.cn/english/"><strong>Zhejiang University</strong></a>
</p>

> **A structured, live-verified repository of 610 papers coupling executable code, DSLs, and physics/game engines with dynamic video, animation, and 4D worlds (2016-05-27 to 2026-12-24; search cutoff 2026-12-28).**
> Covers **Forward Code-to-Video (2D / 3D / Simulation / Games)**, **Hybrid Proxy & Code World Models (Code -> Proxy -> Video)**, **Programmatic Video Editing & VFX (Video + Code -> Edited Video)**, **Inverse Video-to-Code & Real2Sim (Video -> Code)**, **Bidirectional Reasoning, Program Memory & Executable-World Self-Play (Video <-> Code)**, and **Cross-Cutting Benchmarks & Surveys**.

![Papers](https://img.shields.io/badge/Verified%20Papers-610-blue)
![Time Span](https://img.shields.io/badge/Time%20Span-2016--2026--12--24-brightgreen)
![arXiv Live Checked](https://img.shields.io/badge/arXiv%20Verified-560%20%2B%2050%20Non--arXiv-orange)
![Code Available](https://img.shields.io/badge/Code%20%2F%20Project%20Page-432%20(70.8%25)-purple)
![Taxonomy](https://img.shields.io/badge/Emergent%20Taxonomy-7%20Folders%20%C2%B7%2025%20Sub--Files-teal)
[![Interactive Pages](https://img.shields.io/badge/Interactive%20Site-GitHub%20Pages-indigo)](https://xzhxjc.github.io/Awesome-Code-Video-Papers/)
![License](https://img.shields.io/badge/License-CC--BY--4.0%20%2F%20MIT-lightgrey)

---

## Quick Entry

- **Live Interactive Homepage (GitHub Pages: EN/ZH toggle, Light/Dark mode, 610-paper search & 4-part reader)**: [https://xzhxjc.github.io/Awesome-Code-Video-Papers/](https://xzhxjc.github.io/Awesome-Code-Video-Papers/) (Source: [docs/index.html](./docs/index.html) | Builder: [scripts/build_site_data.py](./scripts/build_site_data.py) | Auto-Deploy: [.github/workflows/pages.yml](./.github/workflows/pages.yml))
- **Chinese Overview**: [README.md](./README.md)
- **Taxonomy Methodology, 10-Year Evolution & 3 Cross-Cutting Tables**: [00_taxonomy_and_evolution.md](./00_taxonomy_and_evolution.md)
- **Structured Master Database & Audit Logs**: [papers_master.json](./data/papers_master.json) | [papers_master.csv](./data/papers_master.csv) | [taxonomy_proposal.json](./data/taxonomy_proposal.json) | [excluded_borderline.json](./data/excluded_borderline.json) | [gap_additions_v2.json](./data/gap_additions_v2.json) | [audit_report.md](./data/audit_report.md)
- **Four Cross-Cutting Thematic Hubs**:
  - [Post-Training RL & Execution-Verified Distillation (GRPO / RLOO / OPSD · 41 papers)](./00_taxonomy_and_evolution.md#cross-posttraining-rl)
  - [Agent Harnesses, Recursive Self-Improvement (RSI), Skill Libraries & Caching (61 papers)](./00_taxonomy_and_evolution.md#cross-harness-and-rsi)
  - [Real-Time & Streaming Code-Driven Rendering and VFX (49 papers)](./00_taxonomy_and_evolution.md#cross-realtime-streaming)
  - [Method-Embedded Benchmarks & Datasets (97 papers, unified with 95 dedicated benchmarks/surveys in Folder 07)](./07_benchmarks_and_surveys/README.md)

---

## Corpus Verification Summary

Updated through the **2026-12-28** cutoff via a systematic 5-route expansion and verification campaign: **Route A** (full arXiv sweep across `2026-12-18` to `2026-12-28`, with the latest observed arXiv submissions ending `2026-12-24` due to arXiv's year-end holiday freeze; `+33` papers), **Route B** (cross-diff against 12 surveys and companion Awesome repositories; `+111` papers), **Route C** (non-arXiv top-venue & cross-disciplinary sweep across SIGGRAPH, CHI, UIST, VIS, ICLC, ICML, CVPR, EMNLP, CoRL; `+9` papers), **Route D** (frontier adversarial hunt; `+8` papers), and **Route E** (metadata backfill & HTTP liveness verification across the full corpus: `97` newly verified code/project URLs, `44` peer-reviewed venue promotions, and `6` link repairs). Every record is live-verified against `export.arxiv.org`, Crossref, DBLP, ACL Anthology, OpenReview, or official publisher pages, with **244 borderline/out-of-scope candidates** transparently logged in [excluded_borderline.json](./data/excluded_borderline.json), yielding **610 verified papers**.

| Metric | Verified Value | Notes |
|:---|:---|:---|
| **Total Verified Papers** | **610 papers** | Single primary assignment (one deep 4-part entry per paper) + relative cross-axis links |
| **Time Span** | **2016-05-27 to 2026-12-24** | From 2016 motion grammars & declarative data videos to Dec 2026 frontier (2026-12-28 cutoff; arXiv freeze after 12-24) |
| **Source Composition** | **560 arXiv + 50 Non-arXiv** | Exact normalized title, date, and author parity against official APIs; zero hallucinations or retractions |
| **Peer-Reviewed Publications** | **193 papers** | Spanning SIGGRAPH, CVPR, ICCV, ECCV, NeurIPS, ICML, ICLR, ACL, EMNLP, CHI, UIST, VIS, TVCG, ICLC, etc. |
| **Verified Code / Project Pages** | **432 papers (70.8%)** | HTTP-checked GitHub or official project URLs enriched via Route E; omitted cleanly when unavailable |
| **Excluded Borderline Log** | **244 records** | Static-only, non-visual symbolic, non-code pixel tools, offline-only simulation, and retracted entries documented |
| **Bottom-Up Taxonomy Scale** | **7 Top-Level Folders · 25 Sub-Files** | Balanced sub-files (9-52 papers each) organized strictly along interaction direction axes |

### Year Distribution & 2026 Explosion Curve

| Year | 2016 | 2017 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 (to 12-24) | Total |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **Papers** | 2 | 1 | 2 | 5 | 9 | 7 | 20 | 28 | 80 | **456** | **610** |
| **Share** | 0.3% | 0.2% | 0.3% | 0.8% | 1.5% | 1.1% | 3.3% | 4.6% | 13.1% | **74.8%** | **100%** |

> **2026 Monthly Explosion Curve**: Jan `12` -> Feb `13` -> Mar `12` -> Apr `22` -> May `22` -> Jun `13` -> Jul `25` -> Aug `20` -> Sep `39` -> Oct `67` -> Nov `99` -> Dec (to 12-24) `112`. Q4 2026 alone contributed **278 papers** (**45.6%** of the entire decade-long corpus), propelled by the convergence of **Code World Models (CWMs)**, **real-time proxy-conditioned neural renderers**, **agentic Real2Sim**, and **executable-world self-play**.

---

## Emergent Taxonomy

Rather than forcing papers into pre-baked buckets, we performed bottom-up open coding across all 610 verified papers along the **Code <-> Video Interaction Axis**, converging on 7 top-level folders and 25 sub-files (see [00_taxonomy_and_evolution.md](./00_taxonomy_and_evolution.md) for the Taxonomy Evolution Decision Gate and inclusion boundaries):

```mermaid
flowchart TD
    ROOT["Awesome Code-Video Papers (610 Verified Papers, 2016-2026)"]

    F01["01. Forward 2D Programmatic Video (111)"]
    F02["02. Forward 3D Simulation and Games (79)"]
    F03["03. Hybrid Code-Proxy-Video and CWMs (155)"]
    F04["04. Programmatic Video Editing and VFX (42)"]
    F05["05. Inverse Video-to-Code and Real2Sim (70)"]
    F06["06. Bidirectional Reasoning, Self-Play and Emerging (58)"]
    F07["07. Cross-Cutting Benchmarks and Surveys (95)"]

    ROOT --> F01
    ROOT --> F02
    ROOT --> F03
    ROOT --> F04
    ROOT --> F05
    ROOT --> F06
    ROOT --> F07

    F01 --> S01A["Manim and STEM Explainers (29)"]
    F01 --> S01B["Data Videos and Presentations (37)"]
    F01 --> S01C["Vector SVG, Lottie and Motion Graphics (35)"]
    F01 --> S01D["Interactive Web and Live Decks (10)"]

    F02 --> S02A["Procedural 4D Scenes and Physics Code (41)"]
    F02 --> S02B["Virtual Filmmaking and Cinematography (21)"]
    F02 --> S02C["Playable Games and World Modding (17)"]

    F03 --> S03A["Code World Models and Stateful Engines (26)"]
    F03 --> S03B["Generative Renderers and Appearance Memory (52)"]
    F03 --> S03C["Physics and Previs Proxy Video (49)"]
    F03 --> S03D["Embodied, Driving and Domain CWMs (28)"]

    F04 --> S04A["Agentic NLE and Timeline Editing (25)"]
    F04 --> S04B["Procedural VFX and Shaders (17)"]

    F05 --> S05A["Video-to-Code and Program Recovery (9)"]
    F05 --> S05B["Video-to-4D Physics and Real2Sim (46)"]
    F05 --> S05C["Visual Game Rule Induction and Play (15)"]

    F06 --> S06A["Visual Programming and Symbolic VideoQA (21)"]
    F06 --> S06B["Coding Agents, Memory and Harness Evolution (16)"]
    F06 --> S06C["Executable World Self-Play (12)"]
    F06 --> S06D["Emerging and Cross-Domain Paradigms (9)"]

    F07 --> S07A["Forward 2D and Web Benchmarks (20)"]
    F07 --> S07B["3D World and Game Benchmarks (23)"]
    F07 --> S07C["Proxy and Video Editing Benchmarks (14)"]
    F07 --> S07D["Inverse Video2Code and Real2Sim Benchmarks (20)"]
    F07 --> S07E["Surveys and Position Papers (18)"]
```

---

## Repository Navigation (7 Folders · 25 Sub-Files + Data & Automation)

### Top-Level, Automation & Data Files

| Path | Role & Contents |
|:---|:---|
| [README.md](./README.md) | Chinese top-level overview with live statistics, Mermaid taxonomy, navigation, Top 15 milestones, and cross-axis links |
| [README_en.md](./README_en.md) | English mirror of the root overview (synchronized live counts) |
| [00_taxonomy_and_evolution.md](./00_taxonomy_and_evolution.md) | Emergent taxonomy methodology, decision gate, 244-paper exclusion audit, 7-stage evolution, and 3 full cross-cutting tables |
| [CONTRIBUTING.md](./CONTRIBUTING.md) | Contribution guide covering inclusion boundaries, JSON/CSV/Markdown formatting rules, and PR verification |
| [LICENSE](./LICENSE) | Dual license: `CC-BY-4.0` for documentation/data and `MIT` for scripts/CI workflows |
| [scripts/audit_repo.py](./scripts/audit_repo.py) | Self-contained repository audit CLI (offline CI checks + optional `--check-arxiv` and `--check-links`) |
| [scripts/build_site_data.py](./scripts/build_site_data.py) | GitHub Pages data bundle builder compiling `docs/data/site_data.json` and downloadable exports from master data & 25 sub-files |
| [docs/index.html](./docs/index.html) | Zero-dependency interactive GitHub Pages homepage (2026 surge charts, 7x25 taxonomy, 610-paper explorer, CSV/BibTeX export, and `#CV-xxx` reader) |
| [data/papers_master.json](./data/papers_master.json) | Master structured metadata database for all 610 verified papers (with `cross_refs`, abstracts, and URLs) |
| [data/papers_master.csv](./data/papers_master.csv) | UTF-8-SIG tabular export with 1-to-1 field parity for Excel, Notion, and Pandas |
| [data/taxonomy_proposal.json](./data/taxonomy_proposal.json) | Machine-readable 7-folder, 25-subfile taxonomy schema and exact count contract |
| [data/excluded_borderline.json](./data/excluded_borderline.json) | Transparent exclusion log of 244 borderline/out-of-scope candidates with reasons |
| [data/gap_additions.json](./data/gap_additions.json) | Historical gap-audit archive (31 early gap-fill records) |
| [data/gap_additions_v2.json](./data/gap_additions_v2.json) | 2026-12-28 5-route expansion log (161 new papers + Route E code/venue/link backfills) |
| [data/audit_report.md](./data/audit_report.md) | Public methodology, corpus expansion breakdown, and automated verification report |

### 7 Thematic Folders & All 25 Sub-Files

| Top-Level Folder & README | Papers | Sub-File (Full Deep-Dive Entries) | Sub-File Papers | Span | Core Scope |
|:---|---:|:---|---:|:---:|:---|
| **[01. Forward 2D Programmatic Video](./01_forward_2d_programmatic_video/README.md)** | **111** | [manim_and_stem_explainers.md](./01_forward_2d_programmatic_video/manim_and_stem_explainers.md) | 29 | 2023-2026 | Manim / Remotion / HyperFrames STEM tutorial synthesis, render-verified RL, geometric verification, and frame-caching compilers |
|  |  | [data_videos_and_presentations.md](./01_forward_2d_programmatic_video/data_videos_and_presentations.md) | 37 | 2016-2026 | Declarative data-video grammars (DataClips -> Canis / Gemini / Animated Vega-Lite -> DataMagic) and paper/document-to-presentation video agents |
|  |  | [vector_svg_lottie_and_motion_graphics.md](./01_forward_2d_programmatic_video/vector_svg_lottie_and_motion_graphics.md) | 35 | 2020-2026 | Parametric SVG/Lottie tokenization, kinetic typography and logo motion synthesis, sketch-driven animation, and motion verification DSLs |
|  |  | [interactive_web_and_live_decks.md](./01_forward_2d_programmatic_video/interactive_web_and_live_decks.md) | 10 | 2019-2026 | p5.js / HTML / CSS / JS creative coding and live web animations (Visor / Spellburst -> WebWorld), animated decks, and interactive manipulatives |
| **[02. Forward 3D/4D Simulation & Games](./02_forward_3d_simulation_and_games/README.md)** | **79** | [procedural_4d_scenes_and_physics_code.md](./02_forward_3d_simulation_and_games/procedural_4d_scenes_and_physics_code.md) | 41 | 2016-2026 | Executable 4D dynamic scenes and multiphysics simulation code in Blender, Genesis, MuJoCo, PyChrono, and Scenic (including 2016 Motion Grammars) |
|  |  | [virtual_filmmaking_and_cinematography.md](./02_forward_3d_simulation_and_games/virtual_filmmaking_and_cinematography.md) | 21 | 2022-2026 | Multi-agent virtual film crews, 3D previsualization and cutscenes, event-graph living worlds (GEST), and cinematography camera DSLs |
|  |  | [playable_games_and_world_modding.md](./02_forward_3d_simulation_and_games/playable_games_and_world_modding.md) | 17 | 2024-2026 | End-to-end playable 2D/3D/Unreal/browser game synthesis, audio-visual playtesting loops, RL trajectory engines, and depth-controlled world modding |
| **[03. Hybrid Code->Proxy->Video & CWMs](./03_proxy_and_code_world_models/README.md)** | **155** | [code_world_models_and_stateful_engines.md](./03_proxy_and_code_world_models/code_world_models_and_stateful_engines.md) | 26 | 2025-2026 | Core Code World Models (CWM / CWM 2.0 / PWM / CoDeR / BoxWorld / JiT-World / FastCWM / AuraWorld) decoupling world logic from pixels |
|  |  | [generative_renderers_and_appearance_memory.md](./03_proxy_and_code_world_models/generative_renderers_and_appearance_memory.md) | 52 | 2025-2026 | Real-time causal streaming neural renderers (Matrix-Game 4.0 / Zing-1.0 / Vidu S3 / StreamRender-H3 / PixRenderer) and revisit appearance memory |
|  |  | [physics_and_previs_proxy_video.md](./03_proxy_and_code_world_models/physics_and_previs_proxy_video.md) | 49 | 2023-2026 | Physics simulators and 3D previs proxies guiding video diffusion (GPT4Motion / PhysGen / PhysAnimator / VideoCoCo / PhysOPSD / CodeV) |
|  |  | [embodied_driving_and_domain_cwms.md](./03_proxy_and_code_world_models/embodied_driving_and_domain_cwms.md) | 28 | 2024-2026 | Domain CWMs for robotic manipulation/navigation, autonomous driving (InfiniCube / DriveBlox / Seoul Drive Model), and mobile GUIs (Code2World) |
| **[04. Programmatic Video Editing & VFX](./04_programmatic_video_editing_and_vfx/README.md)** | **42** | [agentic_nle_and_timeline_editing.md](./04_programmatic_video_editing_and_vfx/agentic_nle_and_timeline_editing.md) | 25 | 2023-2026 | Multi-agent and RL video-editing timelines (LAVE / EditDuet / Crayotter / RefineCut / VIVID / VE-Coder) and reusable ad-project compilers |
|  |  | [procedural_vfx_and_shaders.md](./04_programmatic_video_editing_and_vfx/procedural_vfx_and_shaders.md) | 17 | 2019-2026 | Editable VFX projects (AE JSON / UE5 Niagara / 3AGameFactory-VFX), live-coded visual shaders (Hydra / Shader Park / SonoCraftAR), and 3DGS physics |
| **[05. Inverse Video-to-Code & Real2Sim](./05_inverse_video_to_code_and_real2sim/README.md)** | **70** | [video_to_code_and_program_recovery.md](./05_inverse_video_to_code_and_real2sim/video_to_code_and_program_recovery.md) | 9 | 2025-2026 | De-rendering interaction videos into HTML/JS, virtual labs, Scratch, CadQuery CAD, and general visual coding RL (Video2Code / CodingDINO / VidCADeau) |
|  |  | [video_to_4d_physics_and_real2sim.md](./05_inverse_video_to_code_and_real2sim/video_to_4d_physics_and_real2sim.md) | 46 | 2020-2026 | From symbolic physics regression (Symbolic Pregression / VRDP) to monocular/embodied Agentic Real2Sim (PhysTwin / Harness4D / PhysCoder / Ego2Robot) |
|  |  | [visual_game_rule_induction_and_play.md](./05_inverse_video_to_code_and_real2sim/visual_game_rule_induction_and_play.md) | 15 | 2017-2026 | Inducing executable Python/Pygame/VGDL game rules and test-time digital twins from visual gameplay (Game Engine Learning / PoE-World / PlaySmith / GameRecon) |
| **[06. Bidirectional Reasoning, Self-Play & Emerging](./06_code_driven_video_reasoning_and_self_play/README.md)** | **58** | [visual_programming_and_symbolic_video_qa.md](./06_code_driven_video_reasoning_and_self_play/visual_programming_and_symbolic_video_qa.md) | 21 | 2023-2026 | Visual programming for VideoQA (ViperGPT / ProViQ / MoReVQA), neuro-symbolic temporal-logic verifiers (NSVS / CAViAR / EviChain), and 3D spatial code |
|  |  | [coding_agents_memory_and_harness_evolution.md](./06_code_driven_video_reasoning_and_self_play/coding_agents_memory_and_harness_evolution.md) | 16 | 2026 | Sandboxed terminal coding agents for long videos, programmatic video memory & JSON indexing (PMM / VCC), and recursive harness self-improvement (VideoAHE / OneCritic) |
|  |  | [executable_world_self_play.md](./06_code_driven_video_reasoning_and_self_play/executable_world_self_play.md) | 12 | 2026 | Bidirectional read-write worlds and counterfactual self-play in executable environments (PhysMind / Asking the World / Tempo-Zero / PhysEvolve / VideoCoS / World2Code) |
|  |  | [emerging_and_cross_domain.md](./06_code_driven_video_reasoning_and_self_play/emerging_and_cross_domain.md) | 9 | 2025-2026 | High-potential <3-paper frontier niches: executable YUV program latents (Code-as-VAE), OmniSyntax, code-rendered video provenance (Evidence Not in Pixels), etc. |
| **[07. Cross-Cutting Benchmarks & Surveys](./07_benchmarks_and_surveys/README.md)** | **95** | [forward_2d_and_web_benchmarks.md](./07_benchmarks_and_surveys/forward_2d_and_web_benchmarks.md) | 20 | 2025-2026 | Benchmarks for 2D Manim/STEM, data videos, motion graphics, general code-to-video, and interactive web artifacts (MotionGraphicsBench / DynoGen / FrontierAnimation) |
|  |  | [3d_world_and_game_benchmarks.md](./07_benchmarks_and_surveys/3d_world_and_game_benchmarks.md) | 23 | 2026 | Benchmarks for executable 3D/4D worlds, physics solvers, Three.js voxel worlds, and playable game generation/recreation (GameAtlas / GameEvoBench / GRACE-Bench) |
|  |  | [proxy_and_video_editing_benchmarks.md](./07_benchmarks_and_surveys/proxy_and_video_editing_benchmarks.md) | 14 | 2026 | Diagnostic proxy-vs-renderer benchmarks (PROWBench / WorldDraft / ClayBench) and programmatic post-production benchmarks (AgenticVBench / AVCodeEdit / FrontierCutBench) |
|  |  | [inverse_video2code_and_real2sim_benchmarks.md](./07_benchmarks_and_surveys/inverse_video2code_and_real2sim_benchmarks.md) | 20 | 2025-2026 | Benchmarks for video-to-web/code recovery, physics equations, Blender 4D reconstruction, and robotics/driving Real2Sim (SceneWright / RIFT / 4DCodeArena / DriveMirror) |
|  |  | [surveys_and_position_papers.md](./07_benchmarks_and_surveys/surveys_and_position_papers.md) | 18 | 2025-2026 | Comprehensive surveys on Code-to-Video, Code World Models, Generative Renderers, 3D Coding, Vector Programs, Agent Harnesses, and Visual Coding |

---

## Curated Top 15 Milestones (2016-2026)

Fifteen landmark papers spanning all 7 branches and a decade of paradigm shifts. Click any paper name to jump directly to its full 4-part entry:

| # | Date | Milestone Paper | Venue | Branch | Historical Breakthrough & Paradigm Impact |
|---:|:---:|:---|:---:|:---|:---|
| 1 | 2016-08-10 | **[DataClips](./01_forward_2d_programmatic_video/data_videos_and_presentations.md#CV-001)** | IEEE InfoVis 2016 (TVCG) | 01 · Forward 2D | Modular data-driven motion-clip grammar that launched the declarative data-video lineage |
| 2 | 2023-03-14 | **[ViperGPT](./06_code_driven_video_reasoning_and_self_play/visual_programming_and_symbolic_video_qa.md#CV-012)** | ICCV 2023 | 06 · Reasoning | Pioneered LLM-synthesized Python visual programs decoupling perception from reasoning for VideoQA |
| 3 | 2023-09-26 | **[Motion Vectorization](./04_programmatic_video_editing_and_vfx/agentic_nle_and_timeline_editing.md#CV-015)** | SIGGRAPH Asia 2023 (ACM TOG) | 04 · Editing | Inverted flat pixel motion graphics into SVG motion programs with programmatic transform APIs |
| 4 | 2023-11-21 | **[GPT4Motion](./03_proxy_and_code_world_models/physics_and_previs_proxy_video.md#CV-020)** | CVPRW 2024 | 03 · Hybrid Proxy | Introduced the training-free LLM-to-Blender physics proxy pipeline guiding video diffusion |
| 5 | 2024-09-27 | **[PhysGen](./03_proxy_and_code_world_models/physics_and_previs_proxy_video.md#CV-030)** | ECCV 2024 | 03 · Hybrid Proxy | Coupled single-image rigid-body simulation proxies with I2V diffusion for physical plausibility |
| 6 | 2025-02-26 | **[TheoremExplainAgent](./01_forward_2d_programmatic_video/manim_and_stem_explainers.md#CV-039)** | ACL 2025 | 01 · Forward 2D | Multi-agent Manim synthesis and self-debugging for long-horizon STEM theorem explainer videos |
| 7 | 2025-10-01 | **[Code2Video](./01_forward_2d_programmatic_video/manim_and_stem_explainers.md#CV-066)** | ICML 2026 | 01 · Forward 2D | Formalized the code-centric Code2Video paradigm with multi-agent visual feedback loops |
| 8 | 2026-02-12 | **[Code2Worlds](./02_forward_3d_simulation_and_games/procedural_4d_scenes_and_physics_code.md#CV-095)** | ICML 2026 | 02 · Forward 3D/4D | Physics-grounded 4D dynamic world code synthesis tackling multi-scale context and long-horizon dynamics |
| 9 | 2026-06-16 | **[Video2Code](./05_inverse_video_to_code_and_real2sim/video_to_code_and_program_recovery.md#CV-149)** | EMNLP 2026 | 05 · Inverse Video2Code | Action-aware lookback capturing state-action-state transitions to recover interactive web code from video |
| 10 | 2026-08-26 | **[RefineCut](./04_programmatic_video_editing_and_vfx/agentic_nle_and_timeline_editing.md#CV-180)** | EMNLP 2026 | 04 · Editing | Deterministic constraint-ledger verification for patch-based timeline planning and open-weight distillation |
| 11 | 2026-08-26 | **[Code World Model (CWM)](./03_proxy_and_code_world_models/code_world_models_and_stateful_engines.md#CV-181)** | arXiv | 03 · CWM | Defined Coding Agent as World Brain: persistent executable state/rules paired with neural rendering |
| 12 | 2026-10-20 | **[Matrix-Game 4.0](./03_proxy_and_code_world_models/generative_renderers_and_appearance_memory.md#CV-242)** | arXiv | 03 · Streaming Renderer | Decoupled a lightweight game-engine state core from low-latency causal video rendering for playable worlds |
| 13 | 2026-11-26 | **[VideoCoS](./06_code_driven_video_reasoning_and_self_play/executable_world_self_play.md#CV-314)** | arXiv | 06 · Self-Play | Unified read/write world-state formulation where reasoning queries and generation edits executable state |
| 14 | 2026-11-30 | **[CodingDINO](./05_inverse_video_to_code_and_real2sim/video_to_code_and_program_recovery.md#CV-339)** | arXiv | 05 · Inverse Video2Code | Agentic RL representing both images and videos as inspectable, editable executable programs |
| 15 | 2026-12-01 | **[Code World Models Survey](./07_benchmarks_and_surveys/surveys_and_position_papers.md#CV-349)** | arXiv | 07 · Survey | Synthesized six functional roles of code in world models across the late-2026 Code World Model wave |

---

## Cross-Cutting Indices Summary

Beyond the 7 primary interaction-axis folders, four orthogonal technical threads are indexed down to exact paper anchors:

| Cross-Cutting Axis | Papers | Core Technical Characteristics | Direct Index |
|:---|---:|:---|:---|
| **Post-Training RL & Execution-Verified Distillation (`cross_posttraining_rl`)** | **41 papers** | Render-aware GRPO / RLOO / GRPB, privileged-code self-distillation (OPSD), verifier replay, and visual coding RL | [View all 41 papers ->](./00_taxonomy_and_evolution.md#cross-posttraining-rl) |
| **Agent Harnesses, RSI, Skill Libraries & Caching (`cross_harness_and_rsi`)** | **61 papers** | General coding-agent visual harnesses, structured video JSON/corpus compilers, label-free RSI, and frame caching | [View all 61 papers ->](./00_taxonomy_and_evolution.md#cross-harness-and-rsi) |
| **Real-Time & Streaming Code-Driven Rendering (`cross_realtime_streaming`)** | **49 papers** | Few-step causal neural renderers, multi-granularity proxy conditioning, consumer-GPU 1080p playable worlds, and live shaders | [View all 49 papers ->](./00_taxonomy_and_evolution.md#cross-realtime-streaming) |
| **Method-Embedded Benchmarks (`cross_benchmarks_in_method_papers`)** | **97 papers** | Method papers in Folders 01-06 releasing reusable benchmarks, unified with 95 standalone benchmarks/surveys in Folder 07 | [Browse Folder 07 Hub ->](./07_benchmarks_and_surveys/README.md) |

---

## BibTeX Citation

If this repository supports your research or engineering workflow, please cite:

```bibtex
@misc{xing2026awesome_code_video_papers,
  title        = {Awesome Code-Video Papers: A Comprehensive Survey and Curated Repository of Code-Video Interaction (2016--2026)},
  author       = {Xing, Zihan},
  year         = {2026},
  month        = {dec},
  note         = {AI4GC Lab, Zhejiang University. 610 verified papers across 7 interaction axes (2016-05-27 to 2026-12-24, cutoff 2026-12-28)},
  howpublished = {\url{https://github.com/xzhxjc/Awesome-Code-Video-Papers}}
}
```

---

## Star History & Dual License

- **Contributing**: Contributions are welcome via [CONTRIBUTING.md](./CONTRIBUTING.md). Please run `python3 scripts/audit_repo.py` locally before submitting a pull request.
- **Dual License**:
  - Documentation, taxonomy, paper summaries, and structured data (`*.md`, `data/*.json`, `data/*.csv`) are licensed under **[CC-BY-4.0](./LICENSE)**.
  - Automation scripts and CI workflows (`scripts/*`, `.github/*`) are licensed under **[MIT](./LICENSE)**.
- **Star History**: If you find this corpus useful, please star the repository to follow ongoing updates.

[![Star History Chart](https://api.star-history.com/svg?repos=xzhxjc/Awesome-Code-Video-Papers&type=Date)](https://star-history.com/#xzhxjc/Awesome-Code-Video-Papers&Date)
