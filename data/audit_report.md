# Awesome Code-Video Papers — Methodology, Expansion & Automated Audit Report

> [<- Back to English Overview](../README_en.md) | [Chinese Overview](../README.md) | [Taxonomy & Evolution](../00_taxonomy_and_evolution.md) | [Master JSON](./papers_master.json) | [Audit Script](../scripts/audit_repo.py)

- **Search & Audit Cutoff Date**: `2026-12-28` (latest observed arXiv submission date: `2026-12-24` due to arXiv's year-end holiday freeze from `2026-12-25` to `2026-12-28`; total corpus time span: `2016-05-27` to `2026-12-24`)
- **Total Verified Corpus**: **610 papers** (`560` arXiv entries verified via `export.arxiv.org` + `50` non-arXiv publisher/DOI/conference entries; `193` peer-reviewed publications; `432` verified code/project URLs = `70.8%`)
- **Excluded Borderline Log**: **244 records** transparently documented with exclusion categories and reasons in [excluded_borderline.json](./excluded_borderline.json)
- **Automated Verification & CI**: [scripts/audit_repo.py](../scripts/audit_repo.py) and GitHub Actions workflow [audit.yml](../.github/workflows/audit.yml)
- **Expansion & Provenance Logs**: [gap_additions_v2.json](./gap_additions_v2.json) (`161` verified additions `CV-450`–`CV-610` + Route E metadata backfills) and historical Stage-4 archive [gap_additions.json](./gap_additions.json) (`31` additions `CV-419`–`CV-449`, expanding the historical Stage-1 `418`-paper baseline to the `2026-12-17` `449`-paper baseline)

---

## 1. Transparent Inclusion & Exclusion Criteria

To maintain rigorous coverage of the **Code <-> Video** frontier without diluting the corpus into generic video generation or static code synthesis, every candidate paper is evaluated against strict inclusion and boundary rules.

### 1.1 Core Inclusion Criteria

A paper is included only when all three requirements are satisfied:
1. **Explicit Executable Code / DSL / Symbolic Specification**: The system explicitly generates, compiles, executes, repairs, or inverts executable programs, rendering scripts (e.g., Python/Manim, HTML/CSS/JS, SVG/Lottie/JSON motion specs, p5.js, GLSL/WGSL/HLSL shaders, Blender/Unreal/Unity/Godot/Three.js, MuJoCo/Newton/PyChrono/CARLA-Scenic, FFmpeg/OTIO/After Effects), formal temporal logic / automata, or symbolic physics equations.
2. **Dynamic Video / Animation / 4D Temporal Coupling**: The executable representation directly renders dynamic video or animation, acts as a runtime structural/physics proxy conditioning a generative video renderer (`Code -> Proxy -> Video`), performs programmatic editing/VFX on video timelines (`Video + Code -> Edited Video`), recovers executable code or simulation models from dynamic video (`Video -> Code / Real2Sim`), or drives bidirectional video reasoning and self-play (`Video <-> Code`).
3. **Live-Verified Provenance & Zero Retractions**: Every record is verified against primary APIs (`export.arxiv.org`, Crossref, DBLP, ACL Anthology, OpenReview, or official publisher pages) with exact normalized title matching, and any withdrawn or retracted submission is rejected.

### 1.2 Exclusion Boundary Audit (244 Excluded Records in [excluded_borderline.json](./excluded_borderline.json))

Across baseline curation (`30` exclusions) and the `2026-12-28` five-route expansion (`214` newly audited exclusions), **244 borderline or out-of-scope candidates** were rejected and logged with zero silent discards. All 244 exclusions are disjoint from [papers_master.json](./papers_master.json) by `canonical_id`, base `arxiv_id`, and normalized title:

| Exclusion Category (`exclusion_category`) | Count | Representative Excluded Candidates | Boundary Rationale |
|:---|---:|:---|:---|
| `no_code_execution_tool_only` | 39 | Thinking With Videos (`2508.04416`), ReelBranch (`2612.29305`), VideoWeaver (`2606.08091`) | Orchestrates fixed pixel-model APIs or frame tools without generating or executing code, DSLs, or simulation programs. |
| `static_image_only` | 27 | VISPROG (`2211.11559`), CodeVQA (`2306.05392`), VectorGym (`2603.29852`) | Restricted to static image QA, static raster synthesis, or static SVG editing without temporal evolution. |
| `static_3d_asset_codegen` | 24 | Nova3D (`2607.22738`), Blender-RSI (`2612.36324`) | Synthesizes or repairs static 3D objects/meshes without dynamic animation, physics rollouts, or video. |
| `non_visual_symbolic_gridworld` | 22 | WorldCoder (`2402.12275`), OneLife (`2510.12088`) | Builds symbolic world transition rules over text/grid dictionaries without visual rendering or video coupling. |
| `static_3d_scene_reconstruction` | 18 | Recursive Code World Models (`2609.11499`), LLScenes (`2612.34577`) | Reconstructs static 3D scenes from images without 4D temporal dynamics or video generation. |
| `pixel_reference_editing_no_code` | 18 | Seoul World Model 2 (`2612.05086`), WorldShop (`2612.41455`) | Performs pixel/reference-image video editing without an explicit code, DSL, or timeline-program layer. |
| `pixel_i2v_benchmark_only` | 14 | CausalCascade (`2610.15562`), WorldMark (`2604.21686`) | Evaluates pixel-level I2V diffusion models or generic video generators rather than Code <-> Video systems. |
| `offline_sim_trained_diffusion_no_runtime_code` | 11 | PhysCtrl (`2509.20358`), FracGen (`2609.38152`) | Uses simulators only offline for training data synthesis; inference runs pure neural diffusion without runtime code/proxies. |
| `static_structured_artifacts_only` | 11 | PairCoder++ (`2607.01883`), slisvg (`2612.30335`) | Produces static charts, slides, CAD parts, or static diagrams with no video or motion modeling. |
| `static_ui_dashboard_no_video` | 7 | Dashboard2Code (`2607.04727`), IterUI (`2612.30813`) | Reconstructs static web pages or UI dashboards without dynamic video input or animation synthesis. |
| `general_videoqa_no_code` | 6 | AgentVidBench (`2609.21386`), VideoArgus (`2608.05485`) | Generic MLLM VideoQA systems or benchmarks without executable visual programming or code memory. |
| `robot_control_policy_code_only` | 6 | CodeMotion (`2612.32134`), WBC-Agent (`2612.32725`) | Synthesizes robot joint/control policies without video generation, video editing, or visual world modeling. |
| `neural_world_model_no_code` | 6 | VoxelMem (`2612.36479`), VoxWM (`2612.37697`) | Pure neural/voxel world models lacking an executable code/DSL/game-engine state layer. |
| `prompt_rewriting_only_no_code` | 5 | FantasyEvo (`2611.37090`), Strongly Language-Centric Causal World Models (`2612.41447`) | Rewrites natural-language prompts for pixel video generators without executable code generation. |
| `non_visual_numeric_physics_code` | 5 | PhysAgentGym (`2612.23406`), CWM (Meta) (`2510.02387`) | Pure numeric physics or general Python/execution modeling uncoupled from video rendering or visual streams. |
| `neural_rig_no_code_or_dsl` | 4 | Bunraku (`2607.27348`), Tex4D (`2410.10821`) | Neural deformation or rigging pipelines without explicit code or declarative DSL synthesis. |
| `classical_layout_retargeting_no_code` | 3 | CARVid (`doi:10.1145/3830398.3830716`), ChartBlender (`doi:10.1109/tvcg.2026.3689056`) | Classical optimization or layout retargeting without generative/executable code pipelines. |
| `non_visual_symbolic_pddl` | 2 | Agent2World (`2512.22336`), RoleWorld (`2610.13172`) | Text/PDDL domain synthesis with no video or visual rendering loop. |
| `duplicate_companion_demo` | 2 | DataMagic PVLDB Demo (`2606.20388`), CodeVideoBench (`slug:codevideobench-dataset-2026`) | Short demo or dataset companion record superseded by its full primary publication already in the master corpus. |
| `latent_diffusion_intervention_no_code` | 2 | Causal Dioramas (`2611.28098`), Agentic Video OS (`2612.33823`) | Operates via latent noise or diffusion feature interventions without code or simulator execution. |
| `game_playing_agent_no_world_code` | 2 | The Harness (`2612.39739`), SCTC (`2612.40577`) | Game-playing or task-compiling agents that do not synthesize, render, or invert executable video/world code. |
| `non_visual_audio_dsp_primary` | 2 | KabelSalat (`doi:10.5281/zenodo.15527772`), Strudel (`doi:10.5281/zenodo.7842142`) | Live-coding languages focused primarily on audio synthesis/DSP rather than visual/video rendering. |
| `social_wm_no_explicit_code_mechanism` | 1 | Toward Social World Models (`2611.35062`) | Conceptual position paper on social world models without an explicit code-video mechanism. |
| `offline_sim_parameter_calibration_no_codegen` | 1 | Act, Observe, Evolve (`2612.28265`) | Calibrates fixed simulation parameters offline without program synthesis or video-rendering loops. |
| `neural_motion_proxy_no_code` | 1 | KinePart (`2612.34143`) | Uses learned neural motion representations without explicit executable code or simulator scripts. |
| `security_vulnerability_analysis_no_video` | 1 | IMPGUARD (`2612.36194`) | Analyzes 3D rendering engine memory/security paths without video generation or animation synthesis. |
| `audio_only_no_video` | 1 | InvDSP (`2612.38842`) | Inverse audio DSP recovery with no video or visual modality. |
| `neural_diffusion_world_model_no_code` | 1 | Audio-Visual World Models (AV-CDiT) (`2512.00883`) | End-to-end diffusion world model without explicit code or simulator state programs. |
| `out_of_time_window_pre_2016` | 1 | LiveCodeLab 2.0 (`doi:10.1145/2633638.2633650`, 2014) | Published prior to the corpus's `2016–2026` curation window. |
| `withdrawn_submission` | 1 | Asset4D-Bench (`2611.33728`) | Withdrawn arXiv submission excluded under the zero-retraction policy. |
| **Total Excluded Borderline Records** | **244** | — | Full per-paper rationale logged in [excluded_borderline.json](./excluded_borderline.json). |

---

## 2. Five-Route Expansion & Backfill Summary (`2026-12-28` Update)

### 2.1 Historical Baseline Provenance
- **Stage-1 to Stage-4 Historical Baseline (`418 -> 449`, `2026-12-17`)**: The initial curated corpus (`418` papers) was expanded by `31` gap-audit additions (`CV-419`–`CV-449`, archived in [gap_additions.json](./gap_additions.json)) to form the `2026-12-17` `449`-paper baseline.
- **Strict Immutability Contract**: Throughout the `2026-12-28` expansion (`449 -> 610`), every baseline record `CV-001`–`CV-449` retained its exact `paper_id`, `primary_folder`, `primary_file`, and `<a id="CV-xxx"></a>` anchor. All `161` newly verified entries were sorted ascending by `(date, canonical_id)` and assigned contiguous IDs `CV-450`–`CV-610` in [gap_additions_v2.json](./gap_additions_v2.json).

### 2.2 Five-Route Breakdown (`+161` Additions, `+214` Exclusions, Route E Backfills)

| Route | Scope & Target Sources | Verified Additions | Borderline Exclusions | Key Findings & Verification Notes |
|:---|:---|---:|---:|:---|
| **Route A** | Full arXiv sweep (`2026-12-18`–`2026-12-28`) across `cs.CV`, `cs.GR`, `cs.AI`, `cs.CL`, `cs.RO`, `cs.SE`, `cs.HC`, `cs.MM`, `cs.SD` | **33** | **33** | Latest observed arXiv timestamp is `2026-12-24T18:59:57Z` (`2026-12-24`) due to arXiv's year-end holiday freeze (`2026-12-25`–`2026-12-28`). Added December streaming renderers, Real2Sim, and self-play papers. |
| **Route B** | Cross-diff against 12 domain surveys in [surveys_and_position_papers.md](../07_benchmarks_and_surveys/surveys_and_position_papers.md) & companion Awesome repositories | **111** | **166** | Reconciled references from `Awesome-Code2Video`, `Awesome-Code-World-Models`, `Awesome-Agentic-Graphics`, `Awesome-3D-Coding`, `genrender-hub`, `awesome-agentic-videogen`, `awesome-agentic-world-modeling`, `Coding2Anything`, and survey bibliographies. |
| **Route C** | Non-arXiv top venues (`2016–2026`) via Crossref, DBLP, ACL Anthology & OpenReview | **9** | **8** | Closed historical & peer-reviewed gaps across `CGF 2016` (`CV-450` Motion Grammars), `CHI 2021` (`CV-455` Datamations), `SIGGRAPH Asia 2022` (`CV-462` Shader Park), `IEEE TVCG 2025` (`CV-483` CAST+), `SIGGRAPH 2025` (`CV-496` Spatial p5), `ICLR 2026` (`CV-502` CRISP), `ACL 2026 Findings` (`CV-523` PlotGen-Bench), `UIST 2026` (`CV-560` Precise Duration Control), and `CoRL 2026 LBR` (`CV-573` Wearable-Free Human Real2Sim2Real). |
| **Route D** | Low-density & frontier adversarial niches | **8** | **7** | Added live-coding visual-music systems (`CV-452` Hydra, `CV-453` Visor, `CV-454` marching.js, `CV-460` Estuary 0.3, `CV-493` TransMit, `CV-494` Punctual 0.5), industrial multi-track NLE / OTIO assembly (`CV-495` FilMaster), and post-`2610.08137` code-video provenance (`CV-569` Evidence Not in Pixels). Audited `ReelBranch` (`arXiv:2612.29305`) and excluded it under `no_code_execution_tool_only`. |
| **Route E** | Metadata backfill & HTTP liveness verification across baseline `CV-001`–`CV-449` | — | — | Backfilled **97** verified code/project URLs, upgraded **44** arXiv preprints to formal peer-reviewed venues (e.g., `NeurIPS 2026`, `EMNLP 2026`, `ECCV 2026`, `ICLR 2026`, `MICCAI 2026`, `CoRL 2026`), repaired/cleaned **6** broken links (`CV-002`, `CV-045`, `CV-404`, `CV-420`, `CV-430` updated to live URLs; `CV-154` dead lab page nulled), and confirmed **0** retractions. |
| **Total (`2026-12-28` Update)** | **Routes A–E Combined** | **161** (`CV-450`–`CV-610`) | **214** (new; **244** cumulative) | Full audit trail recorded in [gap_additions_v2.json](./gap_additions_v2.json). |

---

## 3. Taxonomy Evolution Gate & Exact Corpus Statistics (610 Papers)

### 3.1 Taxonomy Evolution Decision Gate (`PRESERVE_7_FOLDERS_25_SUBFILES`)

Following master database finalization, we audited [emerging_and_cross_domain.md](../06_code_driven_video_reasoning_and_self_play/emerging_and_cross_domain.md) against the repository's immutability rule (`CV-001`–`CV-449` `primary_file` assignments cannot be relocated; a new sub-file is promoted only if `>= 3` newly added `CV-450+` papers form an independent cohesive cluster). Because only **1** new paper (`CV-569` *Evidence Not in Pixels*, code-rendered video provenance) entered `emerging_and_cross_domain.md` (growing from `8` to `9` papers across 8 `<3`-paper sub-themes), **zero** `>= 3`-paper new clusters exist outside the existing 25 sub-files. Therefore, the gate formally locked **`PRESERVE_7_FOLDERS_25_SUBFILES`** in [taxonomy_proposal.json](./taxonomy_proposal.json) and [gap_additions_v2.json](./gap_additions_v2.json).

### 3.2 Overall Distribution & Cross-Cutting Axis Scale

- **Total Corpus**: **610** verified papers (`560` arXiv + `50` non-arXiv; `193` peer-reviewed; `432` with verified code/project URLs = `70.8%`).
- **Year Distribution**: `2016`: 2 | `2017`: 1 | `2019`: 2 | `2020`: 5 | `2021`: 9 | `2022`: 7 | `2023`: 20 | `2024`: 28 | `2025`: 80 | `2026` (through `12-24`): **456** (**74.8%** of the corpus; Q4 2026 alone contributes **278** papers / **45.6%**).
- **Four Cross-Cutting Index Scales**:
  - `cross_posttraining_rl`: **41 papers** (indexed in [00_taxonomy_and_evolution.md](../00_taxonomy_and_evolution.md#cross-posttraining-rl))
  - `cross_harness_and_rsi`: **61 papers** (indexed in [00_taxonomy_and_evolution.md](../00_taxonomy_and_evolution.md#cross-harness-and-rsi))
  - `cross_realtime_streaming`: **49 papers** (indexed in [00_taxonomy_and_evolution.md](../00_taxonomy_and_evolution.md#cross-realtime-streaming))
  - `cross_benchmarks_in_method_papers`: **97 papers** (unified with 95 Folder 07 papers in [07_benchmarks_and_surveys/README.md](../07_benchmarks_and_surveys/README.md))

### 3.3 Exact 7 Folders × 25 Sub-Files Breakdown

| Top-Level Folder | Folder Papers (Share; Cross-Refs) | Sub-File | Papers | Year Range |
|:---|:---|:---|---:|:---:|
| **[01. Forward 2D Programmatic Video](../01_forward_2d_programmatic_video/README.md)** | **111** (18.2%; 43 cross-refs) | [manim_and_stem_explainers.md](../01_forward_2d_programmatic_video/manim_and_stem_explainers.md) | 29 | 2023-2026 |
| | | [data_videos_and_presentations.md](../01_forward_2d_programmatic_video/data_videos_and_presentations.md) | 37 | 2016-2026 |
| | | [vector_svg_lottie_and_motion_graphics.md](../01_forward_2d_programmatic_video/vector_svg_lottie_and_motion_graphics.md) | 35 | 2020-2026 |
| | | [interactive_web_and_live_decks.md](../01_forward_2d_programmatic_video/interactive_web_and_live_decks.md) | 10 | 2019-2026 |
| **[02. Forward 3D/4D Simulation & Games](../02_forward_3d_simulation_and_games/README.md)** | **79** (13.0%; 64 cross-refs) | [procedural_4d_scenes_and_physics_code.md](../02_forward_3d_simulation_and_games/procedural_4d_scenes_and_physics_code.md) | 41 | 2016-2026 |
| | | [virtual_filmmaking_and_cinematography.md](../02_forward_3d_simulation_and_games/virtual_filmmaking_and_cinematography.md) | 21 | 2022-2026 |
| | | [playable_games_and_world_modding.md](../02_forward_3d_simulation_and_games/playable_games_and_world_modding.md) | 17 | 2024-2026 |
| **[03. Hybrid Code->Proxy->Video & CWMs](../03_proxy_and_code_world_models/README.md)** | **155** (25.4%; 45 cross-refs) | [code_world_models_and_stateful_engines.md](../03_proxy_and_code_world_models/code_world_models_and_stateful_engines.md) | 26 | 2025-2026 |
| | | [generative_renderers_and_appearance_memory.md](../03_proxy_and_code_world_models/generative_renderers_and_appearance_memory.md) | 52 | 2025-2026 |
| | | [physics_and_previs_proxy_video.md](../03_proxy_and_code_world_models/physics_and_previs_proxy_video.md) | 49 | 2023-2026 |
| | | [embodied_driving_and_domain_cwms.md](../03_proxy_and_code_world_models/embodied_driving_and_domain_cwms.md) | 28 | 2024-2026 |
| **[04. Programmatic Video Editing & VFX](../04_programmatic_video_editing_and_vfx/README.md)** | **42** (6.9%; 22 cross-refs) | [agentic_nle_and_timeline_editing.md](../04_programmatic_video_editing_and_vfx/agentic_nle_and_timeline_editing.md) | 25 | 2023-2026 |
| | | [procedural_vfx_and_shaders.md](../04_programmatic_video_editing_and_vfx/procedural_vfx_and_shaders.md) | 17 | 2019-2026 |
| **[05. Inverse Video-to-Code & Real2Sim](../05_inverse_video_to_code_and_real2sim/README.md)** | **70** (11.5%; 68 cross-refs) | [video_to_code_and_program_recovery.md](../05_inverse_video_to_code_and_real2sim/video_to_code_and_program_recovery.md) | 9 | 2025-2026 |
| | | [video_to_4d_physics_and_real2sim.md](../05_inverse_video_to_code_and_real2sim/video_to_4d_physics_and_real2sim.md) | 46 | 2020-2026 |
| | | [visual_game_rule_induction_and_play.md](../05_inverse_video_to_code_and_real2sim/visual_game_rule_induction_and_play.md) | 15 | 2017-2026 |
| **[06. Bidirectional Reasoning, Self-Play & Emerging](../06_code_driven_video_reasoning_and_self_play/README.md)** | **58** (9.5%; 11 cross-refs) | [visual_programming_and_symbolic_video_qa.md](../06_code_driven_video_reasoning_and_self_play/visual_programming_and_symbolic_video_qa.md) | 21 | 2023-2026 |
| | | [coding_agents_memory_and_harness_evolution.md](../06_code_driven_video_reasoning_and_self_play/coding_agents_memory_and_harness_evolution.md) | 16 | 2026 |
| | | [executable_world_self_play.md](../06_code_driven_video_reasoning_and_self_play/executable_world_self_play.md) | 12 | 2026 |
| | | [emerging_and_cross_domain.md](../06_code_driven_video_reasoning_and_self_play/emerging_and_cross_domain.md) | 9 | 2025-2026 |
| **[07. Cross-Cutting Benchmarks & Surveys](../07_benchmarks_and_surveys/README.md)** | **95** (15.6%; 83 cross-refs + 97 method benchmarks) | [forward_2d_and_web_benchmarks.md](../07_benchmarks_and_surveys/forward_2d_and_web_benchmarks.md) | 20 | 2025-2026 |
| | | [3d_world_and_game_benchmarks.md](../07_benchmarks_and_surveys/3d_world_and_game_benchmarks.md) | 23 | 2026 |
| | | [proxy_and_video_editing_benchmarks.md](../07_benchmarks_and_surveys/proxy_and_video_editing_benchmarks.md) | 14 | 2026 |
| | | [inverse_video2code_and_real2sim_benchmarks.md](../07_benchmarks_and_surveys/inverse_video2code_and_real2sim_benchmarks.md) | 20 | 2025-2026 |
| | | [surveys_and_position_papers.md](../07_benchmarks_and_surveys/surveys_and_position_papers.md) | 18 | 2025-2026 |
| **Total (7 Folders / 25 Sub-Files)** | — | — | **610** | **2016-2026** |

---

## 4. Automated Integrity Verification Matrix

Repository integrity is enforced continuously by [scripts/audit_repo.py](../scripts/audit_repo.py) and executed automatically on every push and pull request via [audit.yml](../.github/workflows/audit.yml).

### 4.1 Offline CI Verification Checks (Checks 1–7)

| Check ID | Verification Scope | Enforced Invariants |
|:---|:---|:---|
| **Check 1** | JSON <-> CSV Parity & Uniqueness | 1-to-1 row and field parity between [papers_master.json](./papers_master.json) and UTF-8-SIG [papers_master.csv](./papers_master.csv); unique `paper_id`, `canonical_id`, non-null base `arxiv_id`, normalized `title`; zero overlap with [excluded_borderline.json](./excluded_borderline.json); exact count parity with [taxonomy_proposal.json](./taxonomy_proposal.json) and [gap_additions_v2.json](./gap_additions_v2.json); absence of deprecated intermediate shard files. |
| **Check 2** | Immutability & Sort Invariants | Contiguous `CV-001`–`CV-610` IDs; strict ascending `(date, paper_id)` ordering in `papers_master.json`; monotonic chronological ordering for `CV-450`–`CV-610`; when `--baseline-json <path>` is passed, asserts 100% immutability of `(paper_id, primary_folder, primary_file)` and Markdown anchors for all `CV-001`–`CV-449` baseline records. |
| **Check 3** | Markdown <-> Master Bijection & Format | Exact 1-to-1 bijection across all 25 sub-files (`missing=0, extra=0, duplicates=0`), strict `(date, paper_id)` ascending order within every sub-file, and exact 4-bullet English entry format (`Metadata`, `Pain Point`, `Core Method & Insight`, `Key Results & Positioning`). |
| **Check 4** | Folder README & Cross-Cutting Coverage | Verifies all 7 folder `README.md` primary tables and cross-reference tables, the 3 cross-cutting tables in [00_taxonomy_and_evolution.md](../00_taxonomy_and_evolution.md), and Parts 1–3 of [07_benchmarks_and_surveys/README.md](../07_benchmarks_and_surveys/README.md) cover 100% of matching master records. |
| **Check 5** | Zero Broken Relative Links & Anchors | Resolves every relative link and `#anchor` across all 38 Markdown files (root READMEs, taxonomy overview, 7 folder READMEs, 25 sub-files, `CONTRIBUTING.md`, and this report), verifying target files, `<a id="...">` anchors, and GitHub heading slugs while rejecting repo-escaping paths. |
| **Check 6** | Mermaid Syntax Guard | Validates every Mermaid block uses a recognized diagram header, contains zero HTML tags (`<br>`, `<b>`, etc.), and quotes any node label containing parentheses. |
| **Check 7** | Quality, Language, LF & Privacy Hygiene | Enforces LF (`\n`) line endings across Markdown/JSON/CSV/YAML files, zero placeholder tokens, zero local filesystem paths, zero internal workflow trace tokens, context-aware stale-count hygiene, and strict English-only prose outside root [README.md](../README.md) (with [README_en.md](../README_en.md) permitting only its top language-switch banner). |

### 4.2 Optional Live-Network Flags (`--check-arxiv`, `--check-links`, `--baseline-json`)

- `python3 scripts/audit_repo.py` — Runs offline Checks 1–7 (`0 errors, 0 warnings` required for CI pass).
- `python3 scripts/audit_repo.py --baseline-json <path/to/baseline/papers_master.json>` — Additionally enforces `CV-001`–`CV-449` baseline immutability against a saved snapshot.
- `python3 scripts/audit_repo.py --check-arxiv` — Batch-queries `https://export.arxiv.org/api/query` (`50` IDs/batch, `>= 3.1s` delay) across all `560` arXiv records, asserting `100%` API hit rate, exact normalized title match, and zero retraction/withdrawal notices.
- `python3 scripts/audit_repo.py --check-links` — Runs concurrent HTTP `HEAD`/`GET` liveness checks across every `url` and `code_or_project_url` (`doi.org` `403`/`405` responses fall back to `doi.org/api/handles/{doi}` and Crossref API verification; hard failures like `404`/`410`/DNS errors exit non-zero, while anti-bot `403`/`429` or verified DOI handles report `WARN` with exit code `0`).

---

## 5. Curated Top 15 Milestone Reading Path (2016–2026)

Synchronized with [README_en.md](../README_en.md), these 15 milestone papers span all 7 branches and trace the decade-long evolution of Code <-> Video research:

| # | Date | Milestone Paper | Venue | Branch | Historical Breakthrough & Paradigm Impact |
|---:|:---:|:---|:---:|:---|:---|
| 1 | 2016-08-10 | **[DataClips](../01_forward_2d_programmatic_video/data_videos_and_presentations.md#CV-001)** (`CV-001`) | IEEE InfoVis 2016 (TVCG) | 01 · Forward 2D | Modular data-driven motion-clip grammar that launched the declarative data-video lineage. |
| 2 | 2023-03-14 | **[ViperGPT](../06_code_driven_video_reasoning_and_self_play/visual_programming_and_symbolic_video_qa.md#CV-012)** (`CV-012`) | ICCV 2023 | 06 · Reasoning | Pioneered LLM-synthesized Python visual programs decoupling perception from reasoning for VideoQA. |
| 3 | 2023-09-26 | **[Motion Vectorization](../04_programmatic_video_editing_and_vfx/agentic_nle_and_timeline_editing.md#CV-015)** (`CV-015`) | SIGGRAPH Asia 2023 (ACM TOG) | 04 · Editing | Inverted flat pixel motion graphics into SVG motion programs with programmatic transform APIs. |
| 4 | 2023-11-21 | **[GPT4Motion](../03_proxy_and_code_world_models/physics_and_previs_proxy_video.md#CV-020)** (`CV-020`) | CVPRW 2024 | 03 · Hybrid Proxy | Introduced the training-free LLM-to-Blender physics proxy pipeline guiding video diffusion. |
| 5 | 2024-09-27 | **[PhysGen](../03_proxy_and_code_world_models/physics_and_previs_proxy_video.md#CV-030)** (`CV-030`) | ECCV 2024 | 03 · Hybrid Proxy | Coupled single-image rigid-body simulation proxies with I2V diffusion for physical plausibility. |
| 6 | 2025-02-26 | **[TheoremExplainAgent](../01_forward_2d_programmatic_video/manim_and_stem_explainers.md#CV-039)** (`CV-039`) | ACL 2025 | 01 · Forward 2D | Multi-agent Manim synthesis and self-debugging for long-horizon STEM theorem explainer videos. |
| 7 | 2025-10-01 | **[Code2Video](../01_forward_2d_programmatic_video/manim_and_stem_explainers.md#CV-066)** (`CV-066`) | ICML 2026 | 01 · Forward 2D | Formalized the code-centric Code2Video paradigm with multi-agent visual feedback loops. |
| 8 | 2026-02-12 | **[Code2Worlds](../02_forward_3d_simulation_and_games/procedural_4d_scenes_and_physics_code.md#CV-095)** (`CV-095`) | ICML 2026 | 02 · Forward 3D/4D | Physics-grounded 4D dynamic world code synthesis tackling multi-scale context and long-horizon dynamics. |
| 9 | 2026-06-16 | **[Video2Code](../05_inverse_video_to_code_and_real2sim/video_to_code_and_program_recovery.md#CV-149)** (`CV-149`) | EMNLP 2026 | 05 · Inverse Video2Code | Action-aware lookback capturing state-action-state transitions to recover interactive web code from video. |
| 10 | 2026-08-26 | **[RefineCut](../04_programmatic_video_editing_and_vfx/agentic_nle_and_timeline_editing.md#CV-180)** (`CV-180`) | EMNLP 2026 | 04 · Editing | Deterministic constraint-ledger verification for patch-based timeline planning and open-weight distillation. |
| 11 | 2026-08-26 | **[Code World Model (CWM)](../03_proxy_and_code_world_models/code_world_models_and_stateful_engines.md#CV-181)** (`CV-181`) | arXiv | 03 · CWM | Defined Coding Agent as World Brain: persistent executable state/rules paired with neural rendering. |
| 12 | 2026-10-20 | **[Matrix-Game 4.0](../03_proxy_and_code_world_models/generative_renderers_and_appearance_memory.md#CV-242)** (`CV-242`) | arXiv | 03 · Streaming Renderer | Decoupled a lightweight game-engine state core from low-latency causal video rendering for playable worlds. |
| 13 | 2026-11-26 | **[VideoCoS](../06_code_driven_video_reasoning_and_self_play/executable_world_self_play.md#CV-314)** (`CV-314`) | arXiv | 06 · Self-Play | Unified read/write world-state formulation where reasoning queries and generation edits executable state. |
| 14 | 2026-11-30 | **[CodingDINO](../05_inverse_video_to_code_and_real2sim/video_to_code_and_program_recovery.md#CV-339)** (`CV-339`) | arXiv | 05 · Inverse Video2Code | Agentic RL representing both images and videos as inspectable, editable executable programs. |
| 15 | 2026-12-01 | **[Code World Models Survey](../07_benchmarks_and_surveys/surveys_and_position_papers.md#CV-349)** (`CV-349`) | arXiv | 07 · Survey | Synthesized six functional roles of code in world models across the late-2026 Code World Model wave. |

---

*Audit Report Generated: `2026-12-28` | Corpus: `610` verified papers (`2016-05-27` to `2026-12-24`) | Verified via [scripts/audit_repo.py](../scripts/audit_repo.py).*
