# Inverse Video-to-Code & Agentic 4D Real2Sim Benchmarks

[<- Back to Branch Overview](./README.md)

This subfile curates **20 benchmarks** evaluating **Inverse Video-to-Code (`Inverse Video->Code`)** and **Agentic 4D Real2Sim** (`2025-09` to `2026-12`, ordered ascending by publication date). Spanning interactive and animated webpage screen-recording recovery, audiovisual website-editing intent reconstruction, executable programs as video captions, physical law and parameter inversion from raw video, and end-to-end reconstruction from real/synthetic observations into editable Blender 4D scenes, simulation-ready robot assets, and autonomous-driving digital twins, these benchmarks demand runnable, editable, and intervention-verifiable simulation programs rather than passive recognition or static image-to-code—consistently revealing that visual appearance fidelity far outpaces functional dynamics, metric structure, and physical contact correctness.

## Quick Comparison Overview

| # | Date | Short Name & Anchor | Code Stack / Medium | Benchmark Scale | Core Evaluation Protocol | Key Bottleneck Finding |
|---:|---|---|---|---|---|---|
| 1 | 2025-09-29 | [IWR-Bench](#CV-065) | Interaction video -> HTML/JS | 100 sites / 113 tasks / 1,001 actions | Agent-as-a-Judge for IFS & VFS | Best overall 36.35%; func 24.39% vs. vis 64.25% |
| 2 | 2026-02-09 | [VisPhyWorld](#CV-091) | Physics video -> simulator code | VisPhyBench 108 templates / 209 scenes | Visual reconstruction + physical motion replay | 97.7% execute, yet dynamics & params lag badly |
| 3 | 2026-06-26 | [Animation2Code](#CV-152) | Web animation video -> HTML/CSS/JS | 1,069 paired animation videos | Decoupled appearance vs. temporal similarity | Temporal timing fails despite high appearance |
| 4 | 2026-08-10 | [VideoVIBE](#CV-175) | Web recordings + source diagnosis | ~1.7K QA (6,338 verified web bugs) | 4-class behavioral bug diagnosis | Best solo 64.54; multi-agent V2Lens hits 71.72 |
| 5 | 2026-09-14 | [BVB (Blender-VideoBench)](#CV-187) | Real video -> Blender scene code | Mini-BVB sandbox + budget | Dual VQA + latent similarity | 88.6 latent sim vs. 53.7% spatiotemporal facts |
| 6 | 2026-09-20 | [Omni2Web](#CV-191) | Audiovisual screen-rec -> web edit | 918 bilingual samples / 13,907 steps | Direct edit / intent recovery / utility tracks | Peak 51.17 EFS / 49.14 IRS vs. 89.69 GT oracle |
| 7 | 2026-10-02 | [4DCodeBench](#CV-217) | Real & synth video -> 4D programs | Deformation, fluid & fracture physics | Inverse graphics program reconstruction | Strong 3D static skills fail to transfer to 4D |
| 8 | 2026-10-03 | [Video2World](#CV-219) | Embodied demo -> sim code | 189 demos / 222 reconstruction tasks | Geometry, dynamics & functional correctness | Success >15%; prettier visuals != usable sim |
| 9 | 2026-10-11 | [PhySimCode](#CV-230) | Physics video -> Python sim code | 160.6K samples / 2,430 test / 162 phenom | Law, sim equivalence, exec & param accuracy | Law recall 4.27-4.93 vs. 1.51-2.47 video; 7.7% |
| 10 | 2026-10-12 | [CineRecon](#CV-231) | Film/real/game video -> 3D proxy | 50 videos / 360 annotated clips | Proxy/Simplified/Detailed 11-metric checks | All 3 consistencies fail; hard even in Proxy |
| 11 | 2026-10-12 | [PhysCodeGym](#CV-232) | Physics video -> 4D Blender code | 156 tasks (rigid/fluid/deform/wind) | 6 visual/physics metrics + counterfactuals | Passing models still fail contact/support tests |
| 12 | 2026-10-14 | [BlenderWorld](#CV-236) | Text/img/vid/spec -> Blender 3D | 223 tasks / 2,651 binary rubrics | Multi-view rendering + rubric & holistic score | GPT-6-Astra leads 79.9; fine 3D structure lags |
| 13 | 2026-10-27 | [CodeCap-Bench](#CV-256) | Structured 2D video -> code cap | 323 videos across 5 categories | Code vs. NL captions on QA & reconstruction | Code captions win, yet complex timing is hard |
| 14 | 2026-11-06 | [AnimWeb-Bench](#CV-270) | Dynamic web video -> full webpage | 124 real webpages (7 domains / 33 anims) | Keyframe appearance + cross-frame UI tracking | Motion lags static look; fast continuity hardest |
| 15 | 2026-11-30 | [SceneWright](#CV-337) | Multi-view / survey vid -> Blender | 50 outdoor scenes / 100 metric tasks | Metric-space layout, semantics, geom & visual | Metric structure lags; <1% video frames used |
| 16 | 2026-11-30 | [RIFT](#CV-572) | Single photo -> robot sim code | 100 tasks from 88 laser-scanned rooms | MuJoCo / Isaac / SAPIEN + Franka manipulation | Agents hit 50.72-56.62 (~5x single-pass); contact |
| 17 | 2026-12-01 | [RoboSimReady](#CV-347) | Room/obj/demo vid -> native sim | 2 engines x 3 tracks (scene/obj/demo) | Asset load, contact stability & manipulation | Top 6-agent composite 43/100; rarely operable |
| 18 | 2026-12-12 | [CAESR-Bench](#CV-397) | Target obs -> executable 3D/4D | 15 domains / 12 families / 60 tasks | LLM-free exec tests (recon/sim/ctrl/diag) | GPT 6 Astra 76.36/57.52/65.90/72.05 vs. wide gap |
| 19 | 2026-12-14 | [4DCodeArena](#CV-402) | Image / video prefix -> 4D Blender | 158 tasks (79 img + 79 vid) / 4,233 checks | Separates world construction vs. evolution | Weak layouts collapse; contact causality hardest |
| 20 | 2026-12-17 | [DriveMirror](#CV-418) | Real driving vid / img+traj -> Blender | V2C replication + IT2C extrapolation | Time-window fidelity, BEV & trajectory | Peak fidelity 59.4%/71.0%; BEV 40.0%/53.7% |

---

## Detailed Paper Analyses

<a id="CV-065"></a>
### 1. IWR-Bench: Can LVLMs reconstruct interactive webpage from a user interaction video? (IWR-Bench)
- **Metadata**: `2025-09-29` | `ICLR 2026` | [Paper](https://arxiv.org/abs/2509.24709) | [Code/Page](https://github.com/SIGMME/IWR-Bench) | `Cross-Cutting (Survey / Benchmark)` · `User Interaction Video -> Interactive Webpage HTML/JS` | `ID: arxiv:2509.24709`
- **Pain Point**: Existing webpage-to-code benchmarks focus strictly on static screenshots, overlooking event-driven dynamic user interactions that define real web applications.
- **Core Method & Insight**: Curated from 100 real websites into 113 tasks and 1,001 user actions (including web games across diverse styles and complexities), IWR-Bench supplies both user-interaction screen recordings and crawled static media assets to mirror realistic front-end workflows. An automated Agent-as-a-Judge framework separately quantifies Interactive Functionality Score (IFS) and Visual Fidelity Score (VFS).
- **Key Results & Positioning**: Accepted at ICLR 2026; across 28 multimodal LLMs, the highest overall score reaches only 36.35%, with functionality (24.39% IFS) trailing visual appearance (64.25% VFS) and exposing severe weaknesses in temporal and event-logic reasoning.

<a id="CV-091"></a>
### 2. VisPhyWorld: Probing Physical Reasoning via Code-Driven Video Reconstruction (VisPhyWorld)
- **Metadata**: `2026-02-09` | `arXiv` | [Paper](https://arxiv.org/abs/2602.13294) | [Code/Page](https://github.com/TIGER-AI-Lab/VisPhyWorld) | `Cross-Cutting (Survey / Benchmark)` · `Physical Video -> Executable Simulator Code` | `ID: arxiv:2602.13294`
- **Pain Point**: Prior physical reasoning evaluations rely on recognition protocols such as VQA or Violation-of-Expectation (VoE), letting models answer without committing to explicit, falsifiable physical hypotheses.
- **Core Method & Insight**: VisPhyWorld introduces execution-based code-driven video reconstruction, requiring MLLMs to synthesize runnable physics simulator code directly from visual observations. Expressing inferred world representations as executable programs makes them inspectable, editable, and falsifiable while decoupling physical dynamics from pixel rendering; the accompanying VisPhyBench spans 209 scenes from 108 physics templates measuring appearance reconstruction and physically valid motion reproduction.
- **Key Results & Positioning**: The pipeline produces valid executable reconstructions on 97.7% of runs before fallback, yet reveals that frontier MLLMs struggle to invert physical parameters and simulate consistent dynamics despite strong semantic recognition.

<a id="CV-152"></a>
### 3. Animation2Code: Evaluating Temporal Visual Reasoning in Video-to-Code Generation (Animation2Code)
- **Metadata**: `2026-06-26` | `NeurIPS 2026 (Datasets and Benchmarks)` | [Paper](https://arxiv.org/abs/2606.28593) | [Code/Page](https://anya-ji.github.io/animation2code-website) | `Cross-Cutting (Survey / Benchmark)` · `Web Animation Video -> HTML/CSS/JS Code` | `ID: arxiv:2606.28593`
- **Pain Point**: While VLMs advance rapidly on static web pages, charts, and SVGs, their ability to recover temporal motion laws from dynamic animation videos remained unexamined.
- **Core Method & Insight**: Accepted at NeurIPS 2026 (Datasets and Benchmarks), Animation2Code collects 1,069 webpage animation videos spanning diverse visual appearances and motion patterns, each paired with ground-truth runnable HTML/CSS/JavaScript code. To prevent single-frame metrics from conflating static and dynamic errors, the paper introduces human-aligned Appearance Similarity and Temporal Similarity metrics that explicitly separate visual fidelity from timeline alignment.
- **Key Results & Positioning**: Systematic evaluation of frontier VLMs shows that even models achieving high appearance similarity—and even after fine-tuning or iterative refinement—still exhibit stubborn deficits in reconstructing temporal motion consistency.

<a id="CV-175"></a>
### 4. VideoVIBE: A Video-Grounded Diagnostic Benchmark for One-Shot Interactive Website Generation (VideoVIBE)
- **Metadata**: `2026-08-10` | `arXiv` | [Paper](https://arxiv.org/abs/2608.09573) | `Cross-Cutting (Survey / Benchmark)` · `Interactive Website Recordings + Source Code Diagnosis` | `ID: arxiv:2608.09573`
- **Pain Point**: Natural-language "vibe coding" quickly generates interactive websites, yet existing evaluations score final outputs monolithically without diagnosing concrete runtime failure modes or root causes.
- **Core Method & Insight**: VideoVIBE converts human interaction recordings of generated websites into ~1.7K fine-grained diagnostic VideoQA instances grounded in 6,338 verified web defects across four categories: semantic logic, visual dynamics, structural timing, and functional bugs. Diagnosis takes screen recordings as primary behavioral evidence alongside source code context; the authors also introduce V2Lens, a training-free multi-agent verifier that challenges and refines initial diagnoses via targeted visual and code checks.
- **Key Results & Positioning**: Across 13 open and closed video models, Gemini-2.5-Flash leads standalone evaluation at 64.54, while V2Lens adds 7.18 points to reach 71.72, establishing behavior-faithful application diagnostics.

<a id="CV-187"></a>
### 5. BVB: Benchmarking Agentic Video Understanding via Programmatic Reconstruction in Blender (BVB (Blender-VideoBench))
- **Metadata**: `2026-09-14` | `arXiv` | [Paper](https://arxiv.org/abs/2609.15478) | [Code/Page](https://yoloytang.me/BVB/) | `Cross-Cutting (Survey / Benchmark)` · `Real Video -> Animated Blender Scene Code` | `ID: arxiv:2609.15478`
- **Pain Point**: Multimodal agents can now script Blender to synthesize videos, yet video understanding benchmarks remain limited to QA rather than testing "understanding via programmatic reconstruction."
- **Core Method & Insight**: BVB requires agents to reconstruct real videos into Blender scenes with animated cameras inside a unified Mini-BVB sandbox under shared cost budgets. Rendered camera trajectories are evaluated along two axes: Dual VQA measuring spatiotemporal fact retention and Latent Similarity measuring perceptual matching, aggregated via square-root mean to reward balanced performance.
- **Key Results & Positioning**: Across 51 configurations from 10 model families, top latent similarity reaches 88.6 (correlating strongly with 15-human blind ratings), yet only 53.7% of spatiotemporal facts are preserved—and scaling inference compute fails to close the semantic gap.

<a id="CV-191"></a>
### 6. Omni2Web: Benchmarking Audiovisual Website Development (Omni2Web)
- **Metadata**: `2026-09-20` | `arXiv` | [Paper](https://arxiv.org/abs/2609.23417) | [Code/Page](https://omni2web-bench.github.io/) | `Cross-Cutting (Survey / Benchmark)` · `HTML / CSS / JS / Motion Graphics Code` | `ID: arxiv:2609.23417`
- **Pain Point**: Existing web-editing benchmarks assume explicit text instructions, whereas real screen-recorded developer edits rely on deictic cues ("this", "over there") that require fusing voice, cursor tracks, page state, and edit history.
- **Core Method & Insight**: Omni2Web constructs 918 bilingual audiovisual web-editing instances spanning 13,907 interaction steps across three complementary tracks: direct editing (screen recording -> code edit), instruction recovery (extracting explicit intent), and instruction utility (driving a fixed code executor). Evaluation reports Edit Fidelity Score (EFS) and Instruction Recovery Score (IRS) alongside step-level attribution and temporal audiovisual ablations.
- **Key Results & Positioning**: Across 17 models, peak direct-editing and recovery performance reach only 51.17 EFS and 49.14 IRS (max 51.08 under a fixed executor vs. 89.69 with ground-truth instructions), showing the promise of pairing omni-modal rewriters with coding models.

<a id="CV-217"></a>
### 7. 4DCodeBench: Benchmarking Agents on Inverse Graphics of Dynamic Scenes (4DCodeBench)
- **Metadata**: `2026-10-02` | `arXiv` | [Paper](https://arxiv.org/abs/2610.03715) | [Code/Page](https://github.com/4DCodeBench/4DCodeBench) | `Cross-Cutting (Survey / Benchmark)` · `Dynamic Video -> Executable 4D Graphics/Physics Programs` | `ID: arxiv:2610.03715`
- **Pain Point**: Prior inverse-graphics benchmarks focus on static 3D shapes or layouts, lacking unified code-level inverse graphics tests for dynamic scenes and complex physical evolution.
- **Core Method & Insight**: 4DCodeBench challenges agents to invert dynamic input videos directly into compact, executable graphics programs. Capturing non-rigid motion beyond rigid translation forces agents to invoke procedural abstractions and physics simulations to encode scene structure and mechanics across both real-world footage and curated synthetic videos covering deformation, fluid flow, and structural fracture.
- **Key Results & Positioning**: Extensive evaluation across frontier models reveals that strong static 3D reconstruction capabilities do not reliably transfer to complex dynamic program recovery, establishing an important public benchmark for code-based dynamic scene understanding.

<a id="CV-219"></a>
### 8. Video2World: Benchmarking Coding Agents for Interactive World Modeling from Embodied Videos (Video2World)
- **Metadata**: `2026-10-03` | `arXiv` | [Paper](https://arxiv.org/abs/2610.04432) | [Code/Page](https://aetherlabsai.github.io/Video2World) | `Cross-Cutting (Survey / Benchmark)` · `Embodied Videos -> Interactive Simulator Code` | `ID: arxiv:2610.04432`
- **Pain Point**: Building interactive simulators from real observations promises scalable embodied AI data, yet manual modeling and calibration dominate current pipelines and no benchmark tested autonomous end-to-end video-to-simulation coding.
- **Core Method & Insight**: Formalizing autonomous video-to-simulation as a closed-loop software engineering task, Video2World asks coding agents to observe embodied demonstration videos, build interactive simulation environments and robot behaviors, and iteratively refine them via execution feedback. Across 189 robot and human demonstration videos yielding 222 instances, evaluation measures geometric fidelity, dynamics fidelity, and functional correctness orthogonally.
- **Key Results & Positioning**: Benchmarking nine frontier coding agents shows success rises from under 5% to over 15% starting with Claude Opus 5—still far behind human-assisted reconstruction—while uncovering a "visually prettier yet less functional" alignment gap.

<a id="CV-230"></a>
### 9. PhySimCode: A Benchmark and Evaluation Method for Physics Video to Code Generation (PhySimCode)
- **Metadata**: `2026-10-11` | `arXiv` | [Paper](https://arxiv.org/abs/2610.15722) | [Code/Page](https://github.com/SourajaKundu/PhySimCode) | `Cross-Cutting (Survey / Benchmark)` · `Physics Video -> Executable Simulation Code` | `ID: arxiv:2610.15722`
- **Pain Point**: Existing video physics benchmarks assess plausibility judgment, coarse property estimation, or future-frame prediction, without testing whether models can invert governing equations and quantitative parameters directly from raw video into simulation code.
- **Core Method & Insight**: PhySimCode procedurally generates 160.6K samples (including 2,430 public test videos) spanning 162 physical phenomena across analytical SciPy simulations and PyBullet-rendered rigid, articulated, fluid, and contact-rich scenes. Each sample pairs simulation code, ground-truth parameters, video, and structured chains of thought (observation, law, ODE, numerical solver, verification), graded along law identification, simulation equivalence, executability, and parameter accuracy.
- **Key Results & Positioning**: Across 10 models, physics law verbalization scores 4.27-4.93/5 whereas inverting laws from raw video drops to 1.51-2.47/5, and the best model (Sonnet 4.6) recovers only 7.7% of parameters within +/-20% error.

<a id="CV-231"></a>
### 10. CineRecon: Benchmarking Frontier Models for Agentic Cinematic Reconstruction (CineRecon)
- **Metadata**: `2026-10-12` | `arXiv` | [Paper](https://arxiv.org/abs/2610.16577) | [Code/Page](https://cinerecon.github.io/) | `Cross-Cutting (Survey / Benchmark)` · `Programmatic Slides / Animation Scripts` | `ID: arxiv:2610.16577`
- **Pain Point**: Reconstructing reference videos into editable dynamic 3D proxies is central to controllable filmmaking, yet agents' ability to recover camera framing, layout, and events across varying geometric detail remained unbenchmarked.
- **Core Method & Insight**: Collecting 50 videos (360 annotated clips) from films, live footage, and games, CineRecon requires agents to invoke tools to build, animate, render, and refine dynamic 3D scenes. Three progressive appearance tiers—Proxy, Simplified, and Detailed—keep spatial, camera, and event standards fixed while a VLM judge aligns timestamped frames across 11 metrics spanning camera, static, and dynamic consistency via entity-event checklists.
- **Key Results & Positioning**: Twelve frontier models and agent harnesses fail consistently across all three consistency axes, struggling to reproduce subject motion and interactions even under the minimal Proxy tier.

<a id="CV-232"></a>
### 11. PhysCodeGym: Benchmarking Coding Agents for Physically Verifiable 4D Reconstruction (PhysCodeGym)
- **Metadata**: `2026-10-12` | `arXiv` | [Paper](https://arxiv.org/abs/2610.17288) | [Code/Page](https://github.com/ShaoShuai0605/PhysCodeGym) | `Cross-Cutting (Survey / Benchmark)` · `Video -> Physically Verifiable 4D Blender Code` | `ID: arxiv:2610.17288`
- **Pain Point**: Evaluating 4D physics reconstruction solely by visible-frame similarity misses hidden physical violations, failing to distinguish superficial video mimicry from perturbation-resilient physical models.
- **Core Method & Insight**: PhysCodeGym introduces 156 physically verifiable 4D reconstruction tasks across rigid bodies, liquids, deformables, and wind-driven dynamics, requiring agents to inspect videos, write and execute Blender code, and iterate on simulation feedback. Evaluation integrates rule-based checks and rubrics into six visual/physical metrics alongside program inspection, scene metrics, and counterfactual intervention tests verifying physical consistency under both original and perturbed initial conditions.
- **Key Results & Positioning**: Benchmarking frontier coding agents exposes quality-completion tradeoffs across reasoning budgets and strong sensitivity to verification habits; counterfactual testing uncovers latent contact and support failures even in reconstructions that pass standard physics checks.

<a id="CV-236"></a>
### 12. BlenderWorld: Benchmarking Visual Agents for 3D Creation from Real-World References (BlenderWorld)
- **Metadata**: `2026-10-14` | `arXiv` | [Paper](https://arxiv.org/abs/2610.23986) | [Code/Page](https://github.com/QwenLM/BlenderWorld) | `Cross-Cutting (Survey / Benchmark)` · `Text/Image/Video -> Executable Blender 3D Projects` | `ID: arxiv:2610.23986`
- **Pain Point**: Real-world 3D authoring requires inferring shape, materials, layout, and lighting from heterogeneous text, image, video, and specification references—an open-ended setting underrepresented in prior benchmarks.
- **Core Method & Insight**: BlenderWorld curates 223 real-reference 3D creation and reconstruction tasks spanning architecture, products, natural environments, and scientific visualization across text, image, video, and structured specs. Its unified multi-view evaluation protocol renders submitted Blender projects from multiple cameras and combines 2,651 task-specific binary rubrics with holistic visual quality scoring.
- **Key Results & Positioning**: Among 13 frontier models, GPT-6-Astra (79.9), Opus-5 (73.0), and GPT-5.6-Sol (67.7) lead, yet fine-grained 3D spatial consistency and exact structural recovery remain persistent weaknesses.

<a id="CV-256"></a>
### 13. CodeCap-Bench: Can Code Serve as a Good Video Caption? (CodeCap-Bench)
- **Metadata**: `2026-10-27` | `arXiv` | [Paper](https://arxiv.org/abs/2610.37341) | [Code/Page](https://codecap-bench.github.io/) | `Cross-Cutting (Survey / Benchmark)` · `Video -> Executable Program as Video Caption` | `ID: arxiv:2610.37341`
- **Pain Point**: Natural-language video captions become verbose and ambiguous when describing exact spatial layouts and continuous temporal evolution, yet models' ability to author executable programs as captions lacked systematic evaluation.
- **Core Method & Insight**: Exploring "code as a video caption" via graphical primitives, layout constraints, and temporal functions, the paper first compares information preservation against natural-language captions on downstream VideoQA and video reconstruction, then releases CodeCap-Bench—323 structured 2D videos across five categories with fine-grained annotations and multi-level fidelity metrics.
- **Key Results & Positioning**: Experiments verify that code captions outperform natural-language captions in downstream reasoning accuracy and reconstruction fidelity, yet frontier closed MLLMs still struggle with complex temporal dynamics while open models lag well behind.

<a id="CV-270"></a>
### 14. AnimWeb-Bench: Benchmarking Animated Webpage Code Generation from Videos (AnimWeb-Bench)
- **Metadata**: `2026-11-06` | `arXiv` | [Paper](https://arxiv.org/abs/2611.09769) | [Code/Page](https://starry1001.github.io/AnimWeb-Bench-website/) | `Cross-Cutting (Survey / Benchmark)` · `Video -> Animated Webpage HTML/CSS/JS Code` | `ID: arxiv:2611.09769`
- **Pain Point**: CSS animations alone appear in over three-quarters of real webpages, yet existing web-to-code benchmarks tested static screenshots, click interactions, or isolated micro-animations rather than full animated webpage reconstruction from video.
- **Core Method & Insight**: AnimWeb-Bench curates 124 real animated webpages spanning 7 application domains and 33 animation types (91.9% combining multiple animations), pairing each with a reference video and original static assets. A human-aligned 2D protocol pairs Static Appearance Fidelity (structure, text, color, and visual similarity at aligned keyframes) with Animation Fidelity tracking UI components across frames for position, size, velocity, and appearance trajectories.
- **Key Results & Positioning**: Evaluating 14 MLLMs and 3 coding agents confirms reconstructing webpage animations is far harder than static appearance; explicit frame inspection and render feedback boost agent scores, and continuous high-speed changes prove harder than discrete state transitions.

<a id="CV-337"></a>
### 15. SceneWright: Benchmarking Coding Agents on Multi-View Procedural 3D Modeling of Outdoor Scenes (SceneWright)
- **Metadata**: `2026-11-30` | `arXiv` | [Paper](https://arxiv.org/abs/2611.40692) | `Cross-Cutting (Survey / Benchmark)` · `Survey Video / Multi-View -> Blender Outdoor Scene Code` | `ID: arxiv:2611.40692`
- **Pain Point**: Prior 3D reconstruction benchmarks either inspect 2D renders (masking geometry errors) or align predicted meshes post hoc (skipping pose and scale evaluation), failing to measure true metric-space modeling in calibrated camera frames.
- **Core Method & Insight**: SceneWright builds 50 scripted outdoor scenes with exact Blender ground truth, pairing each scene with a sparse multi-view task and a dense survey-video task (100 tasks total) requiring semantically labeled reconstruction in calibrated camera coordinates. Evaluation scores layout, semantics, geometry, and visuals directly against ground truth across 11 models and 22 configurations under native CLIs and OpenCode harnesses.
- **Key Results & Positioning**: Base models dictate performance tiers while higher token budgets yield diminishing returns; errors concentrate in metric structure with <1% video frame utilization, and distilling top agents' photogrammetry strategies into reusable harness skills lifts weaker models without fine-tuning.

<a id="CV-572"></a>
### 16. RIFT: How Faithfully Can Agents Reconstruct Interactive Worlds? (RIFT)
- **Metadata**: `2026-11-30` | `arXiv` | [Paper](https://arxiv.org/abs/2611.41314) | [Code/Page](https://github.com/JunhaoWu7/RIFT) | `Cross-Cutting (Survey / Benchmark)` · `Single-Photo-to-Simulation Coding Agent Benchmark` | `ID: arxiv:2611.41314`
- **Pain Point**: Reconstructing physically interactive 3D worlds from a single casual photograph requires inferring occluded cavities and part kinematics from static outer surfaces, yet prior benchmarks focused on static visuals, isolated objects, or motion-revealing videos without testing real-robot manipulation usability.
- **Core Method & Insight**: RIFT introduces 100 single-image tasks across ten indoor categories from 88 real laser-scanned rooms, evaluating six frontier coding agents and four single-image 3D methods inside isolated containers across MuJoCo, Isaac Sim, and SAPIEN on appearance, structure, interaction, reproducibility, and simulated Franka manipulation.
- **Key Results & Positioning**: Top coding agents score 50.72 to 56.62 out of 100—roughly 5x the strongest single-pass baseline—driven by 3D perception and error correction rather than scaffolding, yet visually convincing scenes still fail under robot contact due to 3D localization errors, dynamic locking, and handle-contact defects; fine-tuning policies in reconstructed scenes lifts real bimanual Franka zero-shot contact manipulation from 0.0% to 16.7% (30.0% with multi-dimensional calibration).

<a id="CV-347"></a>
### 17. RoboSimReady: Can Coding Agents Construct Simulation from Real Observation for Robot Interaction? (RoboSimReady)
- **Metadata**: `2026-12-01` | `arXiv` | [Paper](https://arxiv.org/abs/2612.00957) | [Code/Page](https://robosimready.github.io) | `Cross-Cutting (Survey / Benchmark)` · `Room/Demo Video -> Native Simulator Assets via Coding Agents` | `ID: arxiv:2612.00957`
- **Pain Point**: While coding agents can write simulation scripts, whether assets reconstructed from real rooms, objects, or demonstration videos actually satisfy robot asset loading, contact stability, and physical manipulation requirements remained untested.
- **Core Method & Insight**: RoboSimReady benchmarks simulation-ready Real2Sim across two physics engines and three tracks (scene, object, demonstration), requiring agents to author native simulator assets from real observations. Operationalizing simulation readiness as explicit executable checks—separating reconstruction fidelity from readiness defects—it runs deterministic loading and physics stability checks followed by articulated manipulation, grasping, and demo replay, validated against intact and deliberately broken control assets.
- **Key Results & Positioning**: Across six coding agents, the highest composite score reaches only 43/100 due to loading errors, physics instabilities, and inventory mismatches—demonstrating that agent-built rooms are rarely operable by real robots.

<a id="CV-397"></a>
### 18. CAESR-Bench: Benchmarking Coding Agents for Executable Scene Replication (CAESR-Bench)
- **Metadata**: `2026-12-12` | `arXiv` | [Paper](https://arxiv.org/abs/2612.19738) | [Code/Page](https://caesr-bench.github.io/) | `Cross-Cutting (Survey / Benchmark)` · `Coding Agents for Executable 3D/4D Scene Replication` | `ID: arxiv:2612.19738`
- **Pain Point**: Practical digital twins must not only replicate 3D/4D visuals but also respond physically to novel inputs and support planning/control, whereas prior benchmarks were narrow or relied on subjective LLM judges.
- **Core Method & Insight**: Spanning 15 domains, 12 task families, and 60 tasks, CAESR-Bench decomposes executable scene replication into four complementary capabilities: Reconstruction, Simulation, Control, and Diagnosis. Eliminating subjective preferences and LLM judges entirely, executable test suites directly quantify geometry, appearance, motion, physical response, and task success under novel inputs across 1,320 1-hour runs from 11 agent configurations.
- **Key Results & Positioning**: GPT 6 Astra leads all four pillars (76.36 / 57.52 / 65.90 / 72.05), whereas the lowest-scoring agent drops to 39.16 / 14.99 / 2.89 / 17.81, highlighting huge disparities in simulation and control competence.

<a id="CV-402"></a>
### 19. 4DCodeArena: Benchmarking Coding Agents for Executable 4D World Modeling (4DCodeArena)
- **Metadata**: `2026-12-14` | `arXiv` | [Paper](https://arxiv.org/abs/2612.22564) | [Code/Page](https://huggingface.co/datasets/jz24/4DCodeArena) | `Cross-Cutting (Survey / Benchmark)` · `Coding Agents for Visually Grounded Executable 4D Worlds` | `ID: arxiv:2612.22564`
- **Pain Point**: Prior 4D benchmarks tested static modeling, action replay, or text-only simulation, neglecting the visually grounded challenge of reconstructing an observed world and then evolving it causally toward a new goal.
- **Core Method & Insight**: Covering 7 domains and 6 task families across 158 tasks (79 image-conditioned and 79 video-prefix tasks), 4DCodeArena gives agents up to 4 hours inside isolated containers to build editable Blender scenes and render goal-directed evolution while preserving entity identities, phases, and state transitions across the prefix boundary. A closed-form verifier applies 4,233 atomic checks (deterministic program checks + multi-view judges) decoupling world construction from world evolution.
- **Key Results & Positioning**: Performance varies sharply across frontier systems: weaker agents emit runnable animations with collapsed 3D layouts, contact-rich physical causality remains the hardest dimension across all systems, and defect-free worlds remain rare.

<a id="CV-418"></a>
### 20. DriveMirror: Benchmarking Executable Driving Scene Construction from Video and Language (DriveMirror)
- **Metadata**: `2026-12-17` | `arXiv` | [Paper](https://arxiv.org/abs/2612.29442) | [Code/Page](https://github.com/H-EmbodVis/DriveMirror) | `Cross-Cutting (Survey / Benchmark)` · `Real Driving Video -> Executable Blender Driving Scenes` | `ID: arxiv:2612.29442`
- **Pain Point**: Dynamic driving scenes must separate ego motion from surrounding traffic kinematics, preserve agent interactions, and maintain plausible off-screen context, yet coding agents lacked a benchmark for building executable driving scenes from real footage and language.
- **Core Method & Insight**: Built from complex real-world driving clips, DriveMirror defines two complementary tasks—Video-to-Code (V2C reconstruction from forward-view video) and Image-Text-to-Code (IT2C extrapolation from an initial frame, text description, and future ego trajectory)—requiring agents to author Blender driving scenes from scratch. Evaluation combines time-windowed fidelity rubrics, bird's-eye-view (BEV) plausibility rubrics, and geometric/appearance/ego-trajectory metrics alongside closed-loop driving policy testing and fine-tuning.
- **Key Results & Positioning**: Across 15 frontier agents, peak V2C/IT2C fidelity pass rates reach only 59.4%/71.0% and plausibility only 40.0%/53.7%, exposing 3D metric bottlenecks while confirming that edited reconstructed scenes serve effectively as controllable testbeds and policy-tuning data.
