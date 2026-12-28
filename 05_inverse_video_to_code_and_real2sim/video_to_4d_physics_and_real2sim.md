# Monocular & Embodied Video-to-4D Physics Simulation (Agentic Real2Sim)

[<- Back to Branch Overview](./README.md) | [<- Back to Repository Overview](../README_en.md)

This topic traces the evolution of **inverting raw video, dashcam footage, film shots, agricultural orchards, and robot or human demonstrations into executable physical equations and 4D simulation worlds (Video-to-Physics & Agentic Real2Sim)**. Unlike conventional 3DGS/NeRF reconstruction aimed purely at novel-view synthesis, papers in this track require outputs backed by **symbolic governing equations, differentiable rigid/soft-body dynamics, editable scene code trees, and contact or collision verification** (spanning Blender, MuJoCo, Newton, Isaac, CARLA/SCENIC, MPM, and biomechanical plant engines) to serve scientific discovery, counterfactual physical reasoning, film previsualization, and Real2Sim2Real robot skill evolution. From early symbolic regression, differentiable rigid-body engines, articulated URDF synthesis, and dashcam-to-SCENIC translation (2020-2025) to the late-2026 surge of coding-agent Real2Sim systems, these 46 papers document the shift from manually coupled equations and simulations to algorithm-space search, hybrid photographic-physics layers, and real-robot recalibration loops.

## Quick-Index Table (Sorted Chronologically, 46 Papers)

| # | Date | Short Name | Paper ID | Venue / Source | Target Simulation Medium / Scenario | Core Mechanism Highlight |
|---:|:---:|---|---|:---:|---|---|
| 1 | 2020-05-19 | [Symbolic Pregression](#CV-419) | `CV-419` | Physical Review E 2021 | Raw/distorted video -> Symbolic ODEs | Autoencoder pregression (knot-theory lifting + PCA) + Pareto symbolic regression |
| 2 | 2021-10-28 | [VRDP](#CV-420) | `CV-420` | NeurIPS 2021 | Video + language -> Differentiable rigid-body physics | Object trajectories + language concept priors + impulse-based inverse physics |
| 3 | 2024-10-03 | [Articulate-Anything](#CV-476) | `CV-476` | ICLR 2025 | Image/video -> Articulated URDF programs | Mesh retrieval + actor-critic VLM loop compiling interactable digital twins |
| 4 | 2024-11-25 | [Dashcam-to-Scenic (CARLA Real2Sim)](#CV-428) | `CV-428` | AAAI 2025 Workshop (ML4AD) | Crash dashcam -> SCENIC/CARLA scripts | VLM extracts core hazardous maneuvers + tunable weather/road stress parameters |
| 5 | 2025-02-12 | [Re3Sim](#CV-486) | `CV-486` | arXiv | Scans/videos -> Photorealistic sim data | 3D reconstruction + neural rendering in physics sim for zero-shot transfer |
| 6 | 2025-02-14 | [Video2Policy](#CV-487) | `CV-487` | arXiv | Internet videos -> Manipulation sim tasks | Task generation from SSv2 human videos + iterative in-context LLM RL rewards |
| 7 | 2025-03-15 | [ReBot](#CV-488) | `CV-488` | arXiv | Real2Sim2Real sim + robotic video synthesis | Replay real trajectories in sim over diverse objects + inpainted backgrounds |
| 8 | 2025-03-23 | [PhysTwin](#CV-490) | `CV-490` | arXiv | Sparse video -> Deformable digital twin | Spring-mass physics + generative shape + 3DGS via multi-stage inverse optimization |
| 9 | 2025-12-16 | [CRISP](#CV-502) | `CV-502` | ICLR 2026 | Monocular video -> Planar physics primitives | Contact-guided occluded geometry + planar clustering + humanoid RL tracking |
| 10 | 2026-02-23 | [Pixel2Phys](#CV-439) | `CV-439` | CVPR 2026 | Physical video -> Symbolic governing laws | Multi-agent MLLM scientist workflow proposing, testing, and simplifying laws |
| 11 | 2026-03-19 | [V-Dreamer](#CV-508) | `CV-508` | arXiv | Video gen priors -> Sim trajectories | LLM/3D-gen scenes + video-model motion priors aligned via CoTracker3 & VGGT |
| 12 | 2026-04-13 | [ComSim](#CV-511) | `CV-511` | arXiv | Real videos -> Compositional sim tasks | Classical physics simulator + learned neural sim video translator for Real2Sim2Real |
| 13 | 2026-05-14 | [Real2Sim in HOI](#CV-517) | `CV-517` | arXiv | Monocular HOI video -> Simulated 4D twins | Human-first, object-follow HA-HOI kinematics projected into physics rollout |
| 14 | 2026-05-20 | [Dynamics](#CV-519) | `CV-519` | CVPR 2026 | Monocular rigid-body video -> Physics text | Structured language physics configs + optical flow + evolutionary search |
| 15 | 2026-06-01 | [MPMWorlds](#CV-144) | `CV-144` | arXiv | 2D MPM physics simulation code | Controlled comparison of code synthesis vs. video diffusion on inversion & rollout |
| 16 | 2026-07-21 | [Agentic Real2Sim](#CV-529) | `CV-529` | arXiv | Video -> Runnable robotics simulation | Open-weight VLM agents unify rigid, deformable, and humanoid Real2Sim twins |
| 17 | 2026-08-27 | [Code as Worlds](#CV-182) | `CV-182` | arXiv | Executable physical world programs | Abductive discovery loop + verified worlds supervising Code-as-World-VL |
| 18 | 2026-09-21 | [AgentSTAR](#CV-540) | `CV-540` | arXiv | Monocular video -> 3D kinematic model | Agentic analysis-by-synthesis combining VLM reasoning and numerical pose opt |
| 19 | 2026-09-21 | [Fysiverse-3D-SimReady](#CV-541) | `CV-541` | arXiv | Image/obs -> Physics-verified sim scene | Gravity-aligned placement + diff-render pose + support/contact stabilization |
| 20 | 2026-09-28 | [CoDimRecon](#CV-544) | `CV-544` | arXiv | Multi-view RGB -> Deformable sim code | Dimension-specific (rod/shell/solid) agent reconstruction + behavioral testing |
| 21 | 2026-09-29 | [Real2Gym](#CV-206) | `CV-206` | arXiv | Interactive robotics simulation Gym | Native physics replay check + weight-free cross-domain skill distillation |
| 22 | 2026-09-29 | [FACT](#CV-545) | `CV-545` | arXiv | Observations -> Articulated twin code | Evidence-diagnosis-revision loop for geometry, collision proxies, and dynamics |
| 23 | 2026-10-07 | [Agentic RSR](#CV-445) | `CV-445` | arXiv | Workspace video -> MuJoCo + coded policy | Unified scene rebuild, privileged-to-vision coded policy, and real execution |
| 24 | 2026-10-13 | [RoboSimStudio (RSS)](#CV-446) | `CV-446` | CoRL 2026 Workshop PhysWM Oral | Open-source Newton physics scripts | Exposes solver choice, contact models, stiffness/friction for human/agent tuning |
| 25 | 2026-10-15 | [GRASE](#CV-447) | `CV-447` | arXiv | Multi-view video -> Geometry-native 3D code | Persistent multi-view video reference blocking cascading intermediate error |
| 26 | 2026-10-20 | [NeoWorld-3](#CV-241) | `CV-241` | arXiv | Hierarchical scene tree + NeoSDK | GPU-parallel closed-loop parameter fitting + NeoWorld-10K articulated assets |
| 27 | 2026-10-22 | [WorldMirror](#CV-250) | `CV-250` | arXiv | Camera-anchored executable world program | Layered background/support/interactive assets + generative tool orchestration |
| 28 | 2026-11-17 | [MAVE](#CV-286) | `CV-286` | arXiv | Film shots -> Blender 3D blockouts | Unified metric observation + evidence verification + MAVEBench/MAVEData-3K |
| 29 | 2026-11-19 | [SceneAnything](#CV-293) | `CV-293` | arXiv | Single video -> Parameterized Blender meshes | Scene coordinator/author agents + visibility LoD + cross-scene library reuse |
| 30 | 2026-11-23 | [RoboUniverse-10K](#CV-301) | `CV-301` | arXiv | 10,807 verifiable physics sim worlds | Harbor isolated eval harness + 17K trajectory SFT for embodied coding |
| 31 | 2026-11-23 | [Real2Worlds2Real](#CV-562) | `CV-562` | arXiv | Observations -> Self-improving sim worlds | Digital twins expanded into digital cousins + reusable skill distillation |
| 32 | 2026-11-24 | [RESET](#CV-564) | `CV-564` | arXiv | Single demo -> Verified world & skill code | Rebuild-Examine-Self-improve-Execute-Transfer across 4 heterogeneous robots |
| 33 | 2026-11-25 | [Lab2Sim (Robotics)](#CV-308) | `CV-308` | arXiv | Operation videos -> Blender & sim equipment | Four specialized agents recovering inner cavities and articulated mechanisms |
| 34 | 2026-11-29 | [Demo2Skill](#CV-330) | `CV-330` | arXiv | Egocentric video -> MuJoCo dexterous skills | Multi-view Real2Sim + cross-embodiment contact refinement + VLA transfer |
| 35 | 2026-12-01 | [ReEnact](#CV-350) | `CV-350` | arXiv | Human video -> Task spec + physics compiler | Task-level re-enactment over pixel tracking + label-preserving augmentation |
| 36 | 2026-12-01 | [ARGO](#CV-351) | `CV-351` | arXiv | Field video -> L-TreeSim 4D growing orchard | Parametric axial trees + Euler-Bernoulli beam physics across growth stages |
| 37 | 2026-12-01 | [ARC3D](#CV-355) | `CV-355` | arXiv | Multi-view video + LiDAR -> Driving 3D specs | Build-audit-fix loop completing unseen backs/roofs and fixing floating cars |
| 38 | 2026-12-05 | [Harness4D](#CV-374) | `CV-374` | arXiv | Monocular RGB -> Animated Blender scene | Penetration/reappearance physics checks + cross-clip anti-regression filter |
| 39 | 2026-12-09 | [AHa-3D](#CV-392) | `CV-392` | arXiv | Video/photo -> Indoor Blender scene | 3D priority queue + X-Ray depth overlay + numerical pose/lighting solvers |
| 40 | 2026-12-09 | [Wearable-Free Human Real2Sim2Real](#CV-573) | `CV-573` | CoRL 2026 LBR | Room cameras -> Human-interactive twin | Gadget-free 13.8h room recordings -> multi-view physics twin & humanoid code |
| 41 | 2026-12-10 | [Equations, Not Networks](#CV-393) | `CV-393` | arXiv | Single video -> Differentiable robot equations | Analytical physics code replaces black-box dynamics (16k-65k x fewer steps) |
| 42 | 2026-12-10 | [PhysCoder](#CV-394) | `CV-394` | arXiv | Monocular video -> Reconstruction algo search | Agent searches numerical fitting algorithms + framewise low-level diagnostics |
| 43 | 2026-12-10 | [Film2World](#CV-575) | `CV-575` | arXiv | Edited multi-shot film -> 3D world | Joint semantic VLM modeling + object/setting geometric constraints across cuts |
| 44 | 2026-12-16 | [Narcissus](#CV-412) | `CV-412` | arXiv | Any video/robot -> Real2Sim2Real twin | Fast physics decoupled from path tracing + weldless rigid-soft solver + recalib |
| 45 | 2026-12-17 | [Ego2Robot](#CV-415) | `CV-415` | arXiv | Egocentric video -> Object programs + MuJoCo | Selective 960 Hz physics on active objects while retaining photographic layer |
| 46 | 2026-12-18 | [ExecWorld](#CV-581) | `CV-581` | arXiv | Embodied video -> Sim-ready 3D world code | Iterative execute-feedback-refine loop over visual, physical, & task checks |

---

<a id="CV-419"></a>
### 1. Symbolic Pregression: Discovering Physical Laws from Distorted Video (Symbolic Pregression)
- **Metadata**: `2020-05-19` | `Physical Review E 2021` | [Paper](https://arxiv.org/abs/2005.11212) | `Inverse Video->Code` · `Symbolic Differential Equations of Motion from Raw Video` | `ID: arxiv:2005.11212`
- **Pain Point**: Classical symbolic regression requires clean, manually extracted object coordinate time series, making it unable to discover compact physical laws directly from unlabeled raw video pixels—especially under arbitrary lens distortions.
- **Core Method & Insight**: The authors propose a two-stage "pregression + Pareto-optimal symbolic regression" pipeline. An autoencoder first maps raw video frames into a low-dimensional latent space while jointly minimizing nonlinearity, acceleration, and prediction error so latent coordinates obey the simplest possible dynamics; inspired by higher-dimensional knot theory, extra latent dimensions are temporarily added during training to avoid topological tangling before PCA prunes redundant axes, and symbolic regression extracts explicit differential equations of motion from the resulting trajectory.
- **Key Results & Positioning**: Even on unlabeled videos distorted by generalized optical transformations, the system recovers Cartesian coordinates and underlying differential equations in an unsupervised manner, laying the foundation for raw-video-to-symbolic-physics discovery (Physical Review E 2021).

<a id="CV-420"></a>
### 2. Dynamic Visual Reasoning by Learning Differentiable Physics Models from Video and Language (VRDP)
- **Metadata**: `2021-10-28` | `NeurIPS 2021` | [Paper](https://arxiv.org/abs/2110.15358) | [Code/Page](https://github.com/dingmyu/VRDP) | `Inverse Video->Code` · `Differentiable Rigid-Body Physics Simulator from Video` | `ID: arxiv:2110.15358`
- **Pain Point**: Purely neural video reasoning models entangle appearance and dynamics inside opaque features, lacking interpretability, failing on counterfactual interventions and future collisions, and requiring large video datasets.
- **Core Method & Insight**: VRDP couples visual perception, language concept learning, and an impulse-based differentiable rigid-body physics engine. Perception parses frames into object-centric trajectories and latent scene states, concept learning grounds color, shape, and material priors from language, and the differentiable simulator fits simulated trajectories to observed video to invert latent physical parameters (mass, restitution, initial velocity) for forward and counterfactual simulation.
- **Key Results & Positioning**: Optimizing physics from minimal—even single-video—observations, VRDP sets new state of the art on synthetic and real dynamic visual reasoning benchmarks, boosting predictive and counterfactual QA accuracy by 4.5% and 11.5% respectively (NeurIPS 2021).

<a id="CV-476"></a>
### 3. Articulate-Anything: Automatic Modeling of Articulated Objects via a Vision-Language Foundation Model (Articulate-Anything)
- **Metadata**: `2024-10-03` | `ICLR 2025` | [Paper](https://arxiv.org/abs/2410.13882) | [Code/Page](https://articulate-anything.github.io/) | `Inverse Video->Code` · `Image/Video -> VLM-Synthesized Articulated URDF Programs` | `ID: arxiv:2410.13882`
- **Pain Point**: Creating interactive articulated 3D digital twins for robotics, AR/VR, and animation traditionally demands heavy manual CAD and URDF engineering, severely restricting scale across diverse object affordances.
- **Core Method & Insight**: Articulate-Anything automates articulated object modeling from text, images, and videos by prompting VLMs to synthesize code compiled into interactable URDF twins for standard 3D simulators. It combines mesh retrieval over existing 3D asset datasets with an actor-critic VLM loop that iteratively proposes, evaluates, and refines kinematic joints and affordances to self-correct errors even on ambiguous geometries.
- **Key Results & Positioning**: On PartNet-Mobility, Articulate-Anything boosts articulation success rate from 8.7-11.6% to 75%; additionally, assets reconstructed from in-the-wild videos enable training simulation policies for fine-grained manipulation beyond pick-and-place that transfer to real robots (ICLR 2025).

<a id="CV-428"></a>
### 4. From Dashcam Videos to Driving Simulations: Stress Testing Automated Vehicles against Rare Events (Dashcam-to-Scenic (CARLA Real2Sim))
- **Metadata**: `2024-11-25` | `AAAI 2025 Workshop (ML4AD)` | [Paper](https://arxiv.org/abs/2411.16027) | `Inverse Video->Code` · `SCENIC DSL / CARLA Driving Simulation Scripts` | `ID: arxiv:2411.16027`
- **Pain Point**: Stress-testing automated driving systems (ADS) against rare real-world crashes in simulation is critical, yet manually translating high-dimensional dashcam footage into executable scenario scripts is slow and unscalable.
- **Core Method & Insight**: The authors present a prompt-engineered VLM-driven Real2Sim pipeline that translates real crash dashcam videos directly into SCENIC domain-specific scripts for the CARLA simulator. Rather than rigid 1:1 pixel cloning, the framework captures core hazardous driving maneuvers while leaving environmental variables (weather, road conditions) parameterized for search-based edge-case testing, using a real-vs-simulated behavior similarity metric to refine scripts in a feedback loop.
- **Key Results & Positioning**: Preliminary experiments demonstrate automated zero-human-intervention crash-video-to-simulation conversion in minutes while preserving key crash kinematics, establishing an early template for agentic driving Real2Sim (AAAI 2025 Workshop).

<a id="CV-486"></a>
### 5. Re$^3$Sim: Generating High-Fidelity Simulation Data via 3D-Photorealistic Real-to-Sim for Robotic Manipulation (Re3Sim)
- **Metadata**: `2025-02-12` | `arXiv` | [Paper](https://arxiv.org/abs/2502.08645) | [Code/Page](https://re3sim.github.io/) | `Inverse Video->Code` · `Real-World Scans/Videos -> 3D-Photorealistic Simulation Data` | `ID: arxiv:2502.08645`
- **Pain Point**: Collecting real-world robot manipulation demonstrations is costly and hardware-bound, whereas standard simulations suffer from both geometric mismatch and visual appearance gaps that hinder zero-shot sim-to-real policy transfer.
- **Core Method & Insight**: Re$^3$Sim pairs 3D reconstruction and neural rendering with a physics-based simulator to rebuild faithful real-world scenes capable of real-time cross-view camera rendering. Using privileged simulator state, the pipeline efficiently collects expert demonstrations in simulation to train imitation-learning policies and scale data across diverse objects.
- **Key Results & Positioning**: Trained exclusively on simulated Re$^3$Sim data, robotic manipulation policies achieve zero-shot sim-to-real transfer with an average success rate exceeding 58% across multiple task scenarios, demonstrating scalable object generalization.

<a id="CV-487"></a>
### 6. Video2Policy: Scaling up Manipulation Tasks in Simulation through Internet Videos (Video2Policy)
- **Metadata**: `2025-02-14` | `arXiv` | [Paper](https://arxiv.org/abs/2502.09886) | `Inverse Video->Code` · `Internet Videos -> Executable Simulation Manipulation Tasks` | `ID: arxiv:2502.09886`
- **Pain Point**: Scaling simulation tasks with LLMs alone risks hallucinating unphysical or irrelevant behaviors, while manual digital-twin alignment is too labor-intensive to scale across everyday manipulation skills.
- **Core Method & Insight**: Video2Policy reconstructs executable robotic manipulation tasks directly from everyday human behavior in internet RGB videos via two phases: first, task generation in simulation grounded in video observations; second, reinforcement learning driven iteratively by in-context LLM-generated reward functions tailored to each reconstructed task.
- **Key Results & Positioning**: Reconstructing over 100 videos across 9 tasks from Something-Something-v2 (including challenging dynamic skills such as throwing), Video2Policy trains effective RL policies whose scaled simulation data trains generalist policies that transfer back to real robots in a Real2Sim2Real loop.

<a id="CV-488"></a>
### 7. ReBot: Scaling Robot Learning with Real-to-Sim-to-Real Robotic Video Synthesis (ReBot)
- **Metadata**: `2025-03-15` | `arXiv` | [Paper](https://arxiv.org/abs/2503.14526) | [Code/Page](https://yuffish.github.io/rebot/) | `Inverse Video->Code` · `Real-to-Sim-to-Real Executable Simulation + Robotic Video Synthesis` | `ID: arxiv:2503.14526`
- **Pain Point**: Pretrained Vision-Language-Action (VLA) models require expensive real-world teleoperation data to scale and adapt to new target domains.
- **Core Method & Insight**: ReBot introduces an automated real-to-sim-to-real data augmentation pipeline that replays real-world robot trajectories inside a physics simulator to diversify manipulated objects (real-to-sim), then composites the simulated robot motions onto inpainted real-world backgrounds to synthesize physically consistent, photorealistic training videos (sim-to-real).
- **Key Results & Positioning**: In SimplerEnv on WidowX, ReBot improves in-domain Octo (+7.2%) and OpenVLA (+21.8%) as well as out-of-domain generalization (+19.9% and +9.4%); on a real Franka robot, it boosts Octo by +17% and OpenVLA by +20%.

<a id="CV-490"></a>
### 8. PhysTwin: Physics-Informed Reconstruction and Simulation of Deformable Objects from Videos (PhysTwin)
- **Metadata**: `2025-03-23` | `arXiv` | [Paper](https://arxiv.org/abs/2503.17973) | [Code/Page](https://jianghanxiao.github.io/phystwin-web/) | `Inverse Video->Code` · `Sparse Dynamic Video -> Physics-Informed Interactive Digital Twin` | `ID: arxiv:2503.17973`
- **Pain Point**: Reconstructing real-time, physically accurate digital twins of deformable objects (ropes, cloth, plush toys, packages) from sparse, partially occluded interaction videos remains out of reach for rigid-only or purely visual 3D reconstruction methods.
- **Core Method & Insight**: PhysTwin combines a physics-informed hybrid representation—spring-mass physical dynamics, generative shape priors, and Gaussian splats for photorealistic rendering—with a multi-stage optimization-based inverse modeling pipeline that recovers full geometry, infers dense physical parameters, and models appearance even under limited and occluded viewpoints.
- **Key Results & Positioning**: PhysTwin outperforms competing methods on reconstruction, rendering, future prediction, and novel-interaction simulation across diverse deformable objects, enabling real-time interactive twins and model-based robotic motion planning.

<a id="CV-502"></a>
### 9. CRISP: Contact-Guided Real2Sim from Monocular Video with Planar Scene Primitives (CRISP)
- **Metadata**: `2025-12-16` | `ICLR 2026` | [Paper](https://arxiv.org/abs/2512.14696) | [Code/Page](https://github.com/Z1hanW/CRISP-Real2Sim) | `Inverse Video->Code` · `Monocular Video -> Planar Physics Scene Primitives & RL Simulator` | `ID: arxiv:2512.14696`
- **Pain Point**: Prior monocular human-scene reconstructions either omit physics from optimization or produce noisy non-convex meshes whose artifacts cause physics-based humanoid tracking policies to fail during scene interactions.
- **Core Method & Insight**: CRISP recovers clean, convex, simulation-ready scene geometry by clustering depth, surface normals, and optical flow into planar primitives fitted to point clouds, using human-scene contact cues to infer occluded geometry (such as a chair seat beneath a seated person), and closing the loop by driving a humanoid controller via RL to enforce physical plausibility.
- **Key Results & Positioning**: Across human-centric benchmarks (EMDB, PROX), CRISP cuts motion-tracking failure rates from 55.2% to 6.9% while increasing RL simulation throughput by 43%, and generalizes to casual, internet, and Sora-generated videos (ICLR 2026).

<a id="CV-439"></a>
### 10. Pixel2Phys: Distilling Governing Laws from Visual Dynamics (Pixel2Phys)
- **Metadata**: `2026-02-23` | `CVPR 2026` | [Paper](https://arxiv.org/abs/2602.19516) | `Inverse Video->Code` · `MLLM-Agent Discovered Symbolic Governing Equations from Video` | `ID: arxiv:2602.19516`
- **Pain Point**: Physical laws are inherently low-dimensional and parsimonious, whereas raw videos are high-dimensional and noisy, preventing single models or black-box neural approximators from extracting clean, interpretable governing equations directly from pixels.
- **Core Method & Insight**: Pixel2Phys introduces a model-agnostic collaborative multi-agent scientific discovery framework built around Multimodal LLMs. Emulating human physicists, specialized agents extract physical observables from raw video, hypothesize candidate formal equations, test them quantitatively against observations, and iteratively refine and simplify expressions to isolate the most parsimonious governing law.
- **Key Results & Positioning**: Across diverse simulated and real-world physics videos, Pixel2Phys discovers accurate, human-interpretable governing equations and maintains strong accuracy on long-horizon rollouts where baseline models diverge (CVPR 2026).

<a id="CV-508"></a>
### 11. V-Dreamer: Automating Robotic Simulation and Trajectory Synthesis via Video Generation Priors (V-Dreamer)
- **Metadata**: `2026-03-19` | `arXiv` | [Paper](https://arxiv.org/abs/2603.18811) | `Inverse Video->Code` · `Video Generation Priors -> Automated Robotic Simulation & Trajectories` | `ID: arxiv:2603.18811`
- **Pain Point**: Manual real-world data collection is expensive and traditional simulators remain constrained by fixed asset libraries and hand-coded motion heuristics, limiting open-vocabulary generalist robot training.
- **Core Method & Insight**: V-Dreamer automates open-vocabulary manipulation scene and trajectory generation from natural language instructions by building geometrically validated, collision-free 3D scenes with LLMs and 3D generative models, generating motion priors via video generation models, and mapping those visual predictions into executable robot trajectories through a Sim-to-Gen visual-kinematic alignment module built on CoTracker3 and VGGT.
- **Key Results & Positioning**: Imitation-learning policies trained on V-Dreamer's synthesized trajectories robustly generalize to unseen objects in simulation and transfer to real-world tabletop manipulation on a Piper robotic arm without manual intervention.

<a id="CV-511"></a>
### 12. ComSim: Building Scalable Real-World Robot Data Generation via Compositional Simulation (ComSim)
- **Metadata**: `2026-04-13` | `arXiv` | [Paper](https://arxiv.org/abs/2604.11386) | [Code/Page](https://faceong.github.io/ComSim/) | `Inverse Video->Code` · `Real-World Videos -> Compositional Executable Simulation Tasks` | `ID: arxiv:2604.11386`
- **Pain Point**: Scaling robot manipulation policies is bottlenecked by costly real-world collection and sim-to-real appearance/dynamics gaps in purely synthetic datasets.
- **Core Method & Insight**: ComSim introduces Compositional Simulation, coupling classical physics simulation with a learned neural simulator inside a closed-loop real-sim-real augmentation pipeline. Starting from a small amount of real-world data, the framework generates diverse action-video training pairs in classical simulation and translates simulated videos into photorealistic real-world observations via the neural simulator.
- **Key Results & Positioning**: Extensive experiments show ComSim narrows the sim-to-real domain gap and yields substantially higher success rates when training real-world robot policy models.

<a id="CV-517"></a>
### 13. Real2Sim in HOI: Toward Physically Plausible HOI Reconstruction from Monocular Videos (Real2Sim in HOI)
- **Metadata**: `2026-05-14` | `arXiv` | [Paper](https://arxiv.org/abs/2605.14462) | [Code/Page](https://knoxzhao.github.io/real2sim_in_HOI/) | `Inverse Video->Code` · `Monocular HOI Video -> Physically Simulated 4D Digital Twins` | `ID: arxiv:2605.14462`
- **Pain Point**: Existing monocular 4D human-object interaction (HOI) trackers treat the human and object independently, producing visual trajectories that lack stable contact, functional manipulation fidelity, and physical plausibility when deployed in humanoid-object simulation.
- **Core Method & Insight**: The authors introduce HA-HOI, a "human-first, object-follow" formulation that recovers human motion as the primary interaction anchor and reconstructs, aligns, and refines the object relative to the human action, then projects the resulting kinematic trajectory as a teacher reference inside a physics-based humanoid-object simulator for stable physical rollout.
- **Key Results & Positioning**: Across benchmark and in-the-wild monocular videos, HA-HOI improves human-object alignment, contact consistency, temporal stability, and simulation readiness over prior HOI reconstruction baselines.

<a id="CV-519"></a>
### 14. $Δ$ynamics: Language-Based Representation for Inferring Rigid-Body Dynamics From Videos (Dynamics)
- **Metadata**: `2026-05-20` | `CVPR 2026` | [Paper](https://arxiv.org/abs/2605.20576) | [Code/Page](https://iandrover.github.io/2026_dynamics) | `Inverse Video->Code` · `Monocular Rigid-Body Video -> Symbolic Language/Physics Parameters` | `ID: arxiv:2605.20576`
- **Pain Point**: Prior rigid-body state and parameter inference methods hardcode assumptions about physical systems, object categories, and camera poses, failing to generalize to unconstrained real-world monocular videos.
- **Core Method & Insight**: $Δ$ynamics uses structured language as a unified representation of rigid-body dynamics, outputting structured text scene configurations for a physics simulator rather than regressing parameters directly. Generalization is boosted via natural-language motion reasoning, semantic-agnostic optical flow inputs, test-time sampling, and evolutionary search.
- **Key Results & Positioning**: On CLEVRER, $Δ$ynamics reaches 0.30 segmentation IoU (a 7x improvement over InternVL3-8B, Qwen2.5-VL-7B, and Claude-4-Sonnet), with test-time sampling and evolutionary search adding +27% and +120% IoU gains respectively, and transfers strongly to 235 real-world rigid-body videos (CVPR 2026).

<a id="CV-144"></a>
### 15. MPMWorlds: Material-Point-Method Simulations for Inferring and Extrapolating Physical Dynamics (MPMWorlds)
- **Metadata**: `2026-06-01` | `arXiv` | [Paper](https://arxiv.org/abs/2606.01538) | [Code/Page](https://zzigak.github.io/mpmworlds/) | `Inverse Video->Code` · `2D MPM Physics Videos <-> Simulation Code` | `ID: arxiv:2606.01538`
- **Pain Point**: When inverting continuum physics from video and extrapolating into the future, the field lacked a controlled benchmark comparing inverse simulation-code synthesis against pixel-level video diffusion on shared physical ground truth.
- **Core Method & Insight**: The authors release a 2D Material Point Method (MPM) dataset of paired simulation source code and rendered videos covering elastic deformables, fluids, rigid objects, and particle emitters. By varying the physical side information supplied at input, they evaluate LLM-based MPM code generation against video diffusion on visual inversion, geometry/material estimation, and temporal extrapolation.
- **Key Results & Positioning**: Experiments reveal a sharp complementarity: while code synthesis struggles to invert hidden physical constants from pixels alone, valid synthesized MPM programs extrapolate far more accurately in physics and timing than drift-prone video diffusion models.

<a id="CV-529"></a>
### 16. Agentic Real2Sim: Physics-based World Modeling with Vision-Language Agents (Agentic Real2Sim)
- **Metadata**: `2026-07-21` | `arXiv` | [Paper](https://arxiv.org/abs/2607.19190) | [Code/Page](https://agentic-real2sim.github.io) | `Inverse Video->Code` · `Video/Visual Input -> VLM-Authored Runnable Robotics Simulation` | `ID: arxiv:2607.19190`
- **Pain Point**: End-to-end Real2Sim for robotic interaction typically requires brittle manual glue across visual foundation models, mesh cleanup, frame alignment, physical parameter estimation, and separate pipelines for rigid, deformable, and humanoid domains.
- **Core Method & Insight**: Agentic Real2Sim uses vision-language agents to convert real-world robot-object recordings into runnable episodic physical twins—recovering geometries, states, physical parameters, actors, cameras, and trajectories—and connects converted twins directly to downstream policy fine-tuning and surrogate real-world evaluation across rigid, deformable, and humanoid scenes.
- **Key Results & Positioning**: Driven by an open-weight VLM backend at a fraction of frontier model cost, Agentic Real2Sim matches frontier conversion success rates, supports custom scene conversion and policy fine-tuning, and serves as an effective surrogate for real-world policy evaluation.

<a id="CV-182"></a>
### 17. Code as Worlds: Agentic Discovery of Executable World Representations for Physical Reasoning (Code as Worlds)
- **Metadata**: `2026-08-27` | `arXiv` | [Paper](https://arxiv.org/abs/2608.27549) | [Code/Page](https://mirros-lab.github.io/code-as-world) | `Inverse Video->Code` · `Visual Observations -> Executable Physical World Code` | `ID: arxiv:2608.27549`
- **Pain Point**: Multimodal LLMs can qualitatively describe physical events in videos but lack explicit quantitative representations of object states, physical constants, and governing laws needed for counterfactual and numerical physical QA.
- **Core Method & Insight**: Code as Worlds unifies world composition, dynamics, and rendering inside compact, controllable executable code. An abductive-reasoning agentic discovery loop iteratively hypothesizes, executes, renders, verifies errors, and refines world programs from language or real video; verified executable worlds then serve as a scalable physical supervision engine to train Code-as-World-VL.
- **Key Results & Positioning**: Code-as-World-VL achieves state-of-the-art performance on the quantitative physical reasoning benchmark QuantiPhy, surpassing leading proprietary models and demonstrating executable world code as scalable supervision for physical intelligence.

<a id="CV-540"></a>
### 18. AgentSTAR: Agentic Shape Tracking and Reconstruction from Monocular Videos (AgentSTAR)
- **Metadata**: `2026-09-21` | `arXiv` | [Paper](https://arxiv.org/abs/2609.24487) | `Inverse Video->Code` · `Monocular Video -> Agentic Analysis-by-Synthesis 3D Kinematic Model` | `ID: arxiv:2609.24487`
- **Pain Point**: Prior video shape reconstruction and 3D tracking pipelines rely on dense pixel correspondences that break under large motion, object articulation, and severe occlusions.
- **Core Method & Insight**: AgentSTAR formulates monocular shape reconstruction and tracking as agentic analysis-by-synthesis. Instead of pixel-matching objectives, it infers a structured 3D object model (geometry plus kinematic articulation) and embeds a VLM agent inside a render-and-compare optimization loop that pairs coarse visual reasoning with numerical pose optimization to update shape and generalized pose over time.
- **Key Results & Positioning**: AgentSTAR substantially outperforms state-of-the-art 3D point-tracking baselines on articulated objects in ARCTIC and surpasses all evaluated rigid-object tracking baselines on HOT3D.

<a id="CV-541"></a>
### 19. Fysiverse-3D-SimReady Technical Report: Agentic Physical Simulation for Pragmatic 3D World Reconstruction (Fysiverse-3D-SimReady)
- **Metadata**: `2026-09-21` | `arXiv` | [Paper](https://arxiv.org/abs/2609.31715) | `Inverse Video->Code` · `Image/Observation -> Agentic Physics-Verified Sim-Ready Scene` | `ID: arxiv:2609.31715`
- **Pain Point**: Single-image 3D object generators produce visually plausible standalone meshes that, when composed together, misalign with the camera, violate gravity, interpenetrate neighbors, or collapse under physics simulation.
- **Core Method & Insight**: Fysiverse-3D-SimReady places generated object meshes into a shared gravity-aligned scene from a single RGB image with instance and ground prompts, refines camera-space poses via differentiable rendering, repairs scene-level supports and contacts for physical stability, and hands the stabilized scene to an agentic simulation workflow that converts task goals into executable physics rollouts rendered from the original camera view.
- **Key Results & Positioning**: Experiments demonstrate consistent improvements over single-image reconstruction and scene-generation baselines in input-view alignment, contact plausibility, and physical stability while enabling goal-conditioned physical rollouts from a single image.

<a id="CV-544"></a>
### 20. CoDimRecon: Agentic Reconstruction of Sim-Ready 3D Scenes with Deformable Curves, Surfaces, and Volumes (CoDimRecon)
- **Metadata**: `2026-09-28` | `arXiv` | [Paper](https://arxiv.org/abs/2609.36024) | [Code/Page](https://shuzhaoxie.github.io/CoDimRecon/) | `Inverse Video->Code` · `Observations -> Agentic Sim-Ready Deformable Simulation Code` | `ID: arxiv:2609.36024`
- **Pain Point**: Existing real-to-sim scene reconstruction pipelines overwhelmingly assume rigid objects, failing on deformable materials whose simulation geometry depends on topological dimensionality (1D curves, 2D surfaces, or 3D volumes) and non-elastic behaviors.
- **Core Method & Insight**: From multi-view RGB observations, CoDimRecon reconstructs editable scenes spanning rigid, articulated (decomposed into movable parts and joints), and deformable objects: category-wise agent sessions build curves as centerlines with radii, surfaces as manifold shells with thickness, and volumes as watertight volumetric solids. Reusable simulator skills initialize physical models, while agent-guided behavioral tests expose mismatches to drive targeted geometry, numerical, or constitutive revisions (e.g., triggering plastic bending for paper folding).
- **Key Results & Positioning**: On Replica and ScanNet++, CoDimRecon achieves competitive compositional accuracy while uniquely generating simulation-ready rod, shell, and solid deformable assets demonstrated in robotic interaction tasks.

<a id="CV-206"></a>
### 21. Real2Gym: Building Gyms from Videos, Bringing Skills to Robots (Real2Gym)
- **Metadata**: `2026-09-29` | `arXiv` | [Paper](https://arxiv.org/abs/2609.37089) | [Code/Page](https://real2gym.github.io/) | `Inverse Video->Code` · `Demo Videos -> Interactive Simulation Gyms + Skill Code` | `ID: arxiv:2609.37089`
- **Pain Point**: Turning real-world manipulation videos into reusable physical robot skills remains bottlenecked by visually aligned scene construction, action feasibility verification, and accumulating cross-task experience without retraining model weights.
- **Core Method & Insight**: Real2Gym implements an agentic Real2Sim2Real closed loop: its Real2Sim module converts human or robot demonstrations into editable simulation Gyms with object/camera alignment, native physics replay verification, and feasibility-checked task variants; the agent then writes staged manipulation code in simulation, distilling successes and failures into reusable task workflows, object-relative motions, and recovery skills deployed on real hardware via a unified perception-control interface without weight updates.
- **Key Results & Positioning**: In simulation, skill-augmented policies beat the Agent-as-Policy baseline by +33.3% success while saving ~44.2% execution tokens; after Real2Sim2Real skill accumulation, real-robot success rises by +55.0% on the target task and generalizes to unseen environments.

<a id="CV-545"></a>
### 22. FACT: Fidelity-Aware Construction of Articulated Twins (FACT)
- **Metadata**: `2026-09-29` | `arXiv` | [Paper](https://arxiv.org/abs/2609.37067) | `Inverse Video->Code` · `Observations -> Agentic Articulated Physical Twin Code` | `ID: arxiv:2609.37067`
- **Pain Point**: Visually convincing articulated 3D assets frequently break during contact-rich manipulation or diverge dynamically because of flawed collision proxies and uncalibrated physical responses.
- **Core Method & Insight**: FACT drives an evidence-diagnosis-revision loop over a shared editable representation, where an agent selects targeted measurements and edits guided by quantitative numerical feedback. It reconstructs articulated geometry from images via feature planning and diagnostic refinement, repairs collision proxies through task-aware local repartitioning prior to fidelity-constrained compression, and builds dynamic response models from passive-response videos via simulation-residual parameter fitting.
- **Key Results & Positioning**: FACT improves geometric accuracy over baselines, yields reliable contact interactions with simpler collision proxies, and reproduces held-out dynamic physical responses far better than direct parameter inference.

<a id="CV-445"></a>
### 23. Agentic RSR: Real-to-Sim-to-Real through Scene Reconstruction and Execution-Grounded Robot Policies (Agentic RSR)
- **Metadata**: `2026-10-07` | `arXiv` | [Paper](https://arxiv.org/abs/2610.10479) | `Inverse Video->Code` · `MuJoCo Scene Reconstruction + Coding-Agent Executable Policies` | `ID: arxiv:2610.10479`
- **Pain Point**: Real-world workspace reconstruction and downstream robot policy authoring are typically decoupled, producing scenes that omit task-critical contacts or policies reliant on privileged simulator states that fail under real sensors.
- **Core Method & Insight**: Agentic RSR unifies scene reconstruction, coded policy development, and physical robot execution around a shared manipulation task: an agent recovers metric scale from workspace videos and known robot models, refines geometry in MuJoCo via visual feedback and interaction verification, progressively transitions coded policies from privileged poses to vision-only observations under domain randomization (interleaving multi-step perception and action per call), and deploys via a shared task interface with safety checks.
- **Key Results & Positioning**: Driving Claude Opus 5.5 inside the DeepSeek Harness, all 18 scenes across two robots pass joint visual verification (four-view depth MAE 0.0808 m, Lab Delta E_76 8.01, grayscale SSIM 0.7338), and real-robot task success retains 80% of simulation success.

<a id="CV-446"></a>
### 24. RoboSimStudio: An Interactive Toolkit for Human and Agent Rapid Real2Sim of Robot Manipulation Tasks (RoboSimStudio (RSS))
- **Metadata**: `2026-10-13` | `CoRL 2026 Workshop PhysWM Oral` | [Paper](https://arxiv.org/abs/2610.18835) | [Code/Page](https://robosimstudio.github.io) | `Inverse Video->Code` · `Newton Physics Simulator / Editable Agentic Real2Sim Scripts` | `ID: arxiv:2610.18835`
- **Pain Point**: Robotic manipulation involves complex contact mechanics, coupled contact dynamics, deformability, stiffness, and friction that black-box pipelines hide, preventing engineers and coding agents from rapidly tuning physics toward observed reality.
- **Core Method & Insight**: Built on the open-source Newton physics simulator, RoboSimStudio (RSS) provides an interactive Real2Sim toolkit that explicitly exposes solver selection, contact models, stiffness, friction, and deformation parameters through editable interfaces. Both human engineers and coding agents can rapidly construct and iteratively tune simulation scenes against real physical observations across visual assessment, force-feedback calibration, and agentic Real2Sim2Real loops.
- **Key Results & Positioning**: RSS bridges human physical intuition and coding-agent iteration, transforming contact-rich physics tuning into a reproducible, programmable open-source workflow (CoRL 2026 Workshop PhysWM Oral).

<a id="CV-447"></a>
### 25. GRASE: Geometry-native Real-to-sim Agentic Scene Modeling from Video (GRASE)
- **Metadata**: `2026-10-15` | `arXiv` | [Paper](https://arxiv.org/abs/2610.21498) | `Inverse Video->Code` · `Closed-Loop Agentic 3D Scene Programs from Video` | `ID: arxiv:2610.21498`
- **Pain Point**: Existing video-to-3D Real2Sim pipelines operate as one-way, loosely coupled stages where upstream geometric inaccuracies cannot be corrected by downstream feedback and compound across views.
- **Core Method & Insight**: GRASE keeps the original multi-view video observations as a persistent ground-truth reference throughout a geometry-native closed loop, refusing to freeze fragile intermediate hypotheses whenever rendered evidence diverges from input frames. It fits architectural shells and openings using depth and multi-view cues, places generated assets in a shared coordinate frame with spatial relation checks, and locally refines offending per-asset geometry and poses while preserving global multi-view consistency.
- **Key Results & Positioning**: On multi-view real-world environments, GRASE produces simulation-ready 3D scenes with substantially higher cross-view consistency and input fidelity than baseline pipelines, including outperforming direct GPT6-Astra Real2Sim conversion.

<a id="CV-241"></a>
### 26. NeoWorld-3: From Pixels to Code-Defined Physical Worlds (NeoWorld-3)
- **Metadata**: `2026-10-20` | `arXiv` | [Paper](https://arxiv.org/abs/2610.27690) | [Code/Page](https://neoworldproject.github.io/Studio) | `Inverse Video->Code` · `Python / Physics Simulation Code` | `ID: arxiv:2610.27690`
- **Pain Point**: Traditional 3D reconstruction prioritizes visual appearance over physical interactivity, while MLLMs writing Blender scripts lack efficient closed-loop physics optimization and embodied execution checks, hurting real-robot transfer.
- **Core Method & Insight**: NeoWorld-3 integrates editable reconstruction, physics optimization, and embodied verification via two pillars: a hierarchical scene-program tree allowing planners to decompose composite and articulated objects for parallel synthesis, and the GPU-accelerated NeoSDK toolkit for parallel parameter/pose fitting and automated geometric/physical repair, accompanied by the open-source NeoWorld-10K dataset of 10,000 articulated assets across 19 domains and 912 categories.
- **Key Results & Positioning**: NeoWorld-3 beats coding-agent baselines on object geometry, lifts RoboCasa365 scene-level DINOv3 similarity from 0.785 to 0.863, and raises zero-shot real-robot manipulation success from 12.5% to 52.5%.

<a id="CV-250"></a>
### 27. WorldMirror: Agentic Real-to-Sim Generation of Interactive Worlds from In-the-Wild Robot Demonstrations (WorldMirror)
- **Metadata**: `2026-10-22` | `arXiv` | [Paper](https://arxiv.org/abs/2610.31834) | [Code/Page](https://worldmirror-page.github.io/) | `Inverse Video->Code` · `Executable 3D World Program (Real-to-Sim from Video)` | `ID: arxiv:2610.31834`
- **Pain Point**: In-the-wild robot demonstration datasets like DROID span huge environmental diversity, yet manually building high-fidelity simulators is costly and purely generative models fail to guarantee accurate 3D layout and physical replayability of recorded trajectories.
- **Core Method & Insight**: WorldMirror casts Real2Sim as iterative refinement of an executable world program orchestrated by a 3D-capable coding agent that plans decomposition, invokes specialized image/3D generative tools, and patches code against verification feedback. A camera-pose-anchored layered world representation separates static backgrounds, supporting surfaces, and editable interactive assets while locking relative scene-object-robot poses for targeted error diagnosis.
- **Key Results & Positioning**: On DROID in-the-wild demonstrations, WorldMirror reconstructs visually realistic, geometrically consistent interactive digital twins that preserve the physical validity of the original recorded robot trajectories.

<a id="CV-286"></a>
### 28. MAVE: Reconstructing Editable 3D Blockouts from Film Shots (MAVE)
- **Metadata**: `2026-11-17` | `arXiv` | [Paper](https://arxiv.org/abs/2611.22464) | [Code/Page](https://github.com/yfChang-cv/MAVE) | `Inverse Video->Code` · `Film Shots -> Editable Animated 3D Blockout Programs` | `ID: arxiv:2611.22464`
- **Pain Point**: Animated 3D blockouts are essential for film staging and controllable video generation, yet manually recovering camera paths, spatial layouts, and character blocking from live-action shots is tedious.
- **Core Method & Insight**: The authors introduce MAVE (Metric observation, Agentic modeling, and Verification with Evidence) alongside MAVEBench (50 shots, 416 keyframes) and MAVEData-3K (3,000 paired clips). MAVE recovers camera motion, human trajectories, and geometry in a unified metric frame, guides a coding agent to author editable Blender scenes under those constraints with programmatic inconsistency reporting, and outputs frame-aligned blockouts with modifiable source scripts.
- **Key Results & Positioning**: On MAVEBench, MAVE boosts overall scores across three agents by +27.5 to +41.1 points over native baselines, reaching 73.2 with DeepSeek-1017 at $0.054 API cost per shot while cutting runtime by 53%.

<a id="CV-293"></a>
### 29. SceneAnything: Agentic Reconstruction of Large-Scale Mesh Scenes from a Single Video (SceneAnything)
- **Metadata**: `2026-11-19` | `arXiv` | [Paper](https://arxiv.org/abs/2611.25340) | `Inverse Video->Code` · `Single Video -> Parameterized Blender Mesh Scene Code` | `ID: arxiv:2611.25340`
- **Pain Point**: Single videos leave large blind spots, causing direct coding-agent reconstruction of large-scale 3D mesh scenes to suffer from layout drift, scale mismatch, lighting errors, and missing occluded surfaces.
- **Core Method & Insight**: SceneAnything coordinates multi-agent reasoning, pretrained vision models, and graphics tools under an explicit reconstruction protocol for both real and generated videos (enabling text-to-scene). Shared camera, depth, and segmentation priors anchor component modeling while a scene coordinator agent delegates tasks to author agents, selecting LoD by visibility/fit, plausibly completing unseen regions flagged as inferred, and integrating lighting fitting, program checks, visual verification, and a cross-scene code reuse library.
- **Key Results & Positioning**: Evaluated across 100 large-scale scenes, SceneAnything outperforms direct agentic reconstruction on input-view fidelity and surpasses Video-to-3D baselines on novel-view content consistency.

<a id="CV-301"></a>
### 30. RoboUniverse-10K: Toward the Scaling Era of Agentic Robotics via Real-to-Sim Environments (RoboUniverse-10K)
- **Metadata**: `2026-11-23` | `arXiv` | [Paper](https://arxiv.org/abs/2611.31002) | [Code/Page](https://lab.einsia.ai/robo-universe/) | `Inverse Video->Code` · `Real-World Videos -> Verifiable Physics Sim Environments` | `ID: arxiv:2611.31002`
- **Pain Point**: Software engineering agents scaled via massive executable repositories, whereas code-driven embodied robotics remained constrained by small hand-crafted benchmarks lacking ten-thousand-scale resettable, automatically verified physics sandboxes.
- **Core Method & Insight**: Using an automated Real2Sim and quality-audit pipeline, the authors convert real videos into 10,807 interactive, resettable, auto-graded physics environments (RoboUniverse-10K) wrapped in the Harbor isolated harness hiding privileged state and grading logic. They hold out 500 expert-verified tasks for RoboUniverse-Verified and collect ~17K multi-turn GPT-6 Astra trajectories (0.79B tokens) to SFT Qwen3.6-35B-A3B into RoboUniverse-35B-A3B.
- **Key Results & Positioning**: Evaluation reveals a wide gap between frontier closed models (85.8%) and open baselines (2.6%-10.0%); SFT lifts RoboUniverse-35B-A3B zero-shot success from 0.8% to 21.2% with zero-shot generalization across LIBERO-MAX, RoboCasa, RoboTwin 2.0, and a real Franka arm.

<a id="CV-562"></a>
### 31. Real2Worlds2Real: Scaling Self-Improving Agentic Real2Sim2Real for Robot Manipulation (Real2Worlds2Real)
- **Metadata**: `2026-11-23` | `arXiv` | [Paper](https://arxiv.org/abs/2611.31098) | `Inverse Video->Code` · `Real Observations -> Self-Improving Agentic Simulation Worlds` | `ID: arxiv:2611.31098`
- **Pain Point**: Scaling Real2Sim2Real across diverse manipulation tasks and physical interactions remains difficult when world construction and policy learning operate without adaptive tool selection or cross-task skill reuse.
- **Core Method & Insight**: Real2Worlds2Real pairs scalable simulation construction with agent-orchestrated policy development: from limited visual observations and task descriptions, its tool-orchestration harness builds faithful digital twins and expands them into diverse, physically executable digital cousins using visual and execution feedback; it then coordinates data generation, policy learning, and rollout-driven refinement while distilling validated procedures from both stages into reusable skills.
- **Key Results & Positioning**: Experiments demonstrate higher world fidelity, successful real-world policy transfer, scaling gains from increased world diversity and data volume, and faster world building and long-horizon success via skill reuse.

<a id="CV-564"></a>
### 32. RESET: One Demonstration, One Verified World, Self-Improved Skills Across Embodiments (RESET)
- **Metadata**: `2026-11-24` | `arXiv` | [Paper](https://arxiv.org/abs/2611.31894) | [Code/Page](https://zainzh.github.io/RESET/) | `Inverse Video->Code` · `Single Real Demo Video -> Verified Simulation World & Self-Improved Code` | `ID: arxiv:2611.31894`
- **Pain Point**: Coding agents can self-improve robot skills in simulation benchmarks, yet real-world tasks lack resettable practice worlds and ground-truth success scorers.
- **Core Method & Insight**: Observing that one real demonstration encodes scene geometry, terminal success criteria, and a kinematics-free physical reference trajectory, RESET executes five stages: Rebuild a contact-rich world and frozen read-only scorer; Examine world fidelity via open-loop replay and silhouette consistency; Self-improve modular white-box task graphs and skill code from per-node failures; Execute frozen zero-LLM-call code on real robots; and Transfer the verified world/criterion to unseen embodiments without new demos.
- **Key Results & Positioning**: Across 8 tasks rebuilt from single demos, RESET reaches 97% success on unseen simulation layouts (vs. 27% zero-shot code, 31% pi0.5, 50% Diffusion Policy), enables 3 heterogeneous robots to acquire the skills (copying 95% of functions on similar arms), and achieves 80% across 280 real-robot trials on 4 robots.

<a id="CV-308"></a>
### 33. Lab2Sim: Agentic Generation of Interactive Laboratory Equipment from Operation Videos (Lab2Sim (Robotics))
- **Metadata**: `2026-11-25` | `arXiv` | [Paper](https://arxiv.org/abs/2611.33705) | `Inverse Video->Code` · `Operation Videos -> Editable Blender & Sim Assets` | `ID: arxiv:2611.33705`
- **Pain Point**: Laboratory instruments (such as hollow vessels and valved apparatus) feature internal cavities and precision articulated joints that existing asset generators cannot reconstruct with accurate appearance, kinematics, and physics directly from operation videos.
- **Core Method & Insight**: Distinct from the homonymous educational webpage benchmark (`CV-264`), this Lab2Sim coordinates four specialized agents for laboratory robotics: an Evidence Agent fuses egocentric/multi-view videos with lab domain priors into part/material/function specs; an Asset Agent constructs editable Blender models; an independent Verification Agent directs targeted geometric/appearance fixes; and a Simulation Integration Agent adds physics and joints refined through simulator execution feedback.
- **Key Results & Positioning**: Across human and robot laboratory scenes, Lab2Sim outperforms same-backbone Codex and Real2Sim baselines in visual fidelity and interactive usability, demonstrating valve-controlled liquid draining and reusable RoboTwin lab environments.

<a id="CV-330"></a>
### 34. Demo2Skill: Equipping Robo-Use Agents with Dexterous Skills through Demonstration and Simulation (Demo2Skill)
- **Metadata**: `2026-11-29` | `arXiv` | [Paper](https://arxiv.org/abs/2611.39453) | [Code/Page](https://orangerangeangenge.github.io/Demo2Skill/) | `Inverse Video->Code` · `Egocentric Video -> Agentic Code-Based Real2Sim (MuJoCo)` | `ID: arxiv:2611.39453`
- **Pain Point**: Training dexterous robotic manipulation from scratch is costly, while converting egocentric human videos into callable robot skills faces severe hurdles in scene reconstruction accuracy and cross-embodiment hand-to-robot contact mismatch.
- **Core Method & Insight**: Demo2Skill builds an end-to-end Real-to-Sim-to-Real pipeline for Robo-Use agents: its agentic code-based Real2Sim module anchors parametric scenes to human video, refines geometry and dynamics via multi-view comparison and MuJoCo physics tests, and saves verified scene programs; dexterous trajectory synthesis then retargets human motion to robot kinematics while adjusting contact forces in simulation, before generalizing verified programs across object geometries to generate VLA data and callable skills.
- **Key Results & Positioning**: Experiments demonstrate clear gains in scene fidelity and task execution, validating direct sim-to-real transfer, policy transfer, and cross-task skill reuse for Robo-Use agents.

<a id="CV-350"></a>
### 35. Re-enact, Don't Reconstruct: Compiling Human Videos into Physically Grounded Humanoid Data (ReEnact)
- **Metadata**: `2026-12-01` | `arXiv` | [Paper](https://arxiv.org/abs/2612.01632) | [Code/Page](https://bigdraw.github.io/ReEnact/) | `Inverse Video->Code` · `Human Video -> Task Spec + Physics Compiler -> Multi-View Renders` | `ID: arxiv:2612.01632`
- **Pain Point**: Monocular 4D reconstruction and motion retargeting from human videos frequently suffer depth errors that cause humanoid interpenetration or lost contacts, and egocentric partial body visibility renders frame-by-frame reconstruction ill-posed.
- **Core Method & Insight**: ReEnact proposes "task-level re-enactment instead of pixel reconstruction": from ego/third-person RGB video, a coding agent extracts and writes a structured task specification capturing scene, objects, and goal; a physics-aligned compiler synthesizes and repairs whole-body contact-feasible humanoid trajectories; and a single verified trajectory renders synchronized multi-view images and annotations alongside dual-level label-preserving augmentation (re-verified spec edits plus depth-conditioned appearance transfer).
- **Key Results & Positioning**: Without prior 3D scene or object models, ReEnact reliably produces physically valid humanoid demonstrations on household tasks where 4D reconstruction fails, enabling teleoperation-free closed-loop humanoid VLA post-training across unseen scenes.

<a id="CV-351"></a>
### 36. ARGO: Agentic Reconstruction of Physics-Grounded Growing Orchards from Videos (ARGO)
- **Metadata**: `2026-12-01` | `arXiv` | [Paper](https://arxiv.org/abs/2612.01946) | [Code/Page](https://perrydoremi.github.io/ARGO/) | `Inverse Video->Code` · `Field Video -> Procedural L-TreeSim 4D Growing Orchard` | `ID: arxiv:2612.01946`
- **Pain Point**: Orchard robotics is constrained by seasonal crop cycles and intricate self-occluding thin-branch topology; indoor-oriented Real2Sim systems cannot recover slender bending branches or simulate phenological growth across seasons.
- **Core Method & Insight**: ARGO couples vision-language multi-agent reasoning with the procedural plant engine L-TreeSim to build interactive, phenologically growing 4D orchard digital twins from field videos. L-TreeSim represents each tree via parametric axial-tree organ topology and lifecycles while three agents parse row layouts, initialize/refine individual trees, assemble terrain, and tune lighting/materials, compiling synchronized visual meshes and sag-free Euler-Bernoulli beam articulated physics from dormancy to harvest.
- **Key Results & Positioning**: On benchmark orchard videos, ARGO substantially outperforms leading Real2Sim baselines in row localization and 3D branch geometry recovery, providing a year-round physical testbed for agricultural robotics.

<a id="CV-355"></a>
### 37. ARC3D: Agentic Reconstruction of Complete and Decomposable 3D Environments (ARC3D)
- **Metadata**: `2026-12-01` | `arXiv` | [Paper](https://arxiv.org/abs/2612.02599) | [Code/Page](https://nicolasugrinovic.github.io/ARC3D/) | `Inverse Video->Code` · `Multi-View Video + LiDAR -> Parametric 3D Scene Specs` | `ID: arxiv:2612.02599`
- **Pain Point**: Heavily occluded outdoor driving scenes cause surface-fitting methods to reconstruct only camera-facing shells, omitting unseen backs and rooftops while failing to separate decomposable object instances.
- **Core Method & Insight**: ARC3D runs a "build-audit-fix" agentic loop over compact parametric object specifications. Using multi-view video and LiDAR, an LLM agent invokes measurement tools (such as LiDAR vehicle height/extent queries) to populate per-object parameters, a deterministic builder emits complete meshes including unobserved sides, and an explicit auditor flags physical errors (e.g., floating cars) and frame reprojection discrepancies to drive iterative repair.
- **Key Results & Positioning**: Across nuScenes, KITTI-360 (augmented with open-map building footprints), and SS3DM, ARC3D recovers more complete 3D geometry than prior reconstruction baselines and achieves stronger placement and frame alignment than general-purpose coding agents.

<a id="CV-374"></a>
### 38. Harness4D: Closed-Loop 4D Perception, Physical Verification, and Interaction-Specific Refinement for Agentic Monocular Real2Sim (Harness4D)
- **Metadata**: `2026-12-05` | `arXiv` | [Paper](https://arxiv.org/abs/2612.08678) | [Code/Page](https://github.com/zcychar/Harness4D) | `Inverse Video->Code` · `Monocular RGB Video -> Animated Blender Scene Code` | `ID: arxiv:2612.08678`
- **Pain Point**: Under monocular viewpoints, severe 3D gripper-object interpenetration can still look visually aligned in 2D projections, causing naive appearance-driven code refinement to sacrifice physical plausibility for pixel metrics.
- **Core Method & Insight**: For monocular RGB to editable Blender animation, Harness4D establishes a dual closed loop: an inner scene loop pairs tracking and depth priors with deterministic checkers verifying mesh penetration, post-occlusion object reappearance, and silhouette alignment to localize offending objects and frames; an outer harness loop regression-tests pipeline modifications across videos and rejects any appearance-boosting change that increases physical collisions.
- **Key Results & Positioning**: On 20 Drive-20 clips, Harness4D slashes penetration frames from Mini-BVB's 78.23% to 9.48% (+0.69 dB four-view mask PSNR); on Core-20, outer-loop gating further cuts penetration from 12.66% to 8.75% without degrading CLIP similarity.

<a id="CV-392"></a>
### 39. AHa-3D: 3D-Based Feedback and Refinement Loop for Agentic Real2Sim (AHa-3D)
- **Metadata**: `2026-12-09` | `arXiv` | [Paper](https://arxiv.org/abs/2612.15487) | [Code/Page](https://kevinxu02.github.io/real2sim-indoor-site/aha3d/) | `Inverse Video->Code` · `Video/Photo -> Blender Scene Program Real2Sim` | `ID: arxiv:2612.15487`
- **Pain Point**: Frontier coding agents (such as GPT-6 Astra) authoring room-scale Blender code struggle in both feedback and refinement—missing subtle pixel offsets by eye, lacking prioritization across objects/frames, and guessing continuous pose and lighting scalars blindly.
- **Core Method & Insight**: AHa-3D embeds classical 3D vision tools inside the agent loop, delegating error localization and continuous estimation to exact solvers while leaving decisions and acceptance to the agent. Its feedback stage guides inspection via a 3D priority queue, keyframe proposals, and X-Ray overlays superimposing depth residuals and object edges onto input frames; its refinement stage runs numerical solvers for 6D pose and light power, allowing the agent to accept or reject each update.
- **Key Results & Positioning**: On HARMONY300, AHa-3D reduces the best baseline's Chamfer distance by a further 20% and halves photometric error while sweeping top ranks across two video benchmarks for full indoor room reconstruction from in-the-wild monocular RGB video.

<a id="CV-573"></a>
### 40. The Missing Data for Human-Interactive Physical Intelligence: Wearable-Free Human Real2Sim2Real (Wearable-Free Human Real2Sim2Real)
- **Metadata**: `2026-12-09` | `CoRL 2026 LBR` | [Paper](https://arxiv.org/abs/2612.14294) | [Code/Page](https://affordance.homes/lbr) | `Inverse Video->Code` · `Room-Camera Video -> Physics Digital Twin & Coding-Agent Controllers` | `ID: arxiv:2612.14294`
- **Pain Point**: Collecting human-robot interaction data via teleoperation or wearable cameras, grippers, and gloves alters natural human behavior, interrupts long sessions, and captures only the wearer's side of the interaction.
- **Core Method & Insight**: This system records unencumbered people interacting naturally with room cameras for sessions up to 13.8 hours and reconstructs every person as a posed 3D body alongside manipulated objects inside a physics twin of the room. Each recording supports rendering from any person's first-person view or robot viewpoint, keeps recorded humans as interactive simulation partners, and lets a coding agent synthesize humanoid controllers driven by reconstructed 3D human pointing cues.
- **Key Results & Positioning**: Policies trained purely on twin renders outperform models trained on raw room video when choosing named real objects; coding-agent humanoid controllers select pointed boxes well above chance (while pixel learners stay at chance) and transfer to a physical humanoid in an unseen building—greeting people in 100% of trials and picking up the pointed box in 2 of 5 trials (CoRL 2026 LBR).

<a id="CV-393"></a>
### 41. Equations, Not Networks: LLM-Written Robot Models for Data-Efficient Control from One Video (Equations, Not Networks)
- **Metadata**: `2026-12-10` | `arXiv` | [Paper](https://arxiv.org/abs/2612.16265) | `Inverse Video->Code` · `Differentiable Physics Equations in Code (from Video)` | `ID: arxiv:2612.16265`
- **Pain Point**: Robot control typically requires either hand-engineered simulators or tens of millions of real-world samples, whereas black-box neural dynamics models compound errors catastrophically once closed-loop control visits out-of-distribution states.
- **Core Method & Insight**: An LLM watches a single short video and writes compact, differentiable analytical robot physics equations in code in place of a neural network dynamics model. Unknown physical constants are identified from a handful of short trajectories on the target robot, standard RL or sampling-based planners train inside the analytical surrogate, and reusing existing equations enables zero-video extrapolation to new behaviors from a sentence, evaluated with frozen rewards, planners, and hyperparameters.
- **Key Results & Positioning**: Across 6 tasks on Unitree Go2 and Franka Panda, the approach reaches 0.80-1.00 median normalized return (true-sim upper bound 0.86-1.00) using only 3.0k-37.5k steps—16,521x to 65,132x fewer than model-free RL (88M-610M steps)—while neural dynamics ensembles on identical data score at most 0.02.

<a id="CV-394"></a>
### 42. PhysCoder: Monocular Video-to-Simulation via Agentic Algorithm Discovery (PhysCoder)
- **Metadata**: `2026-12-10` | `arXiv` | [Paper](https://arxiv.org/abs/2612.16566) | [Code/Page](https://github.com/davidfox-66/PhysCoder) | `Inverse Video->Code` · `Monocular Video-to-Simulation via Agentic Algorithm Code` | `ID: arxiv:2612.16566`
- **Pain Point**: Hand-crafted physics reconstruction pipelines are numerically accurate but brittle across scenes, whereas asking coding agents to directly guess scene coordinates, scales, and physical constants from video yields poor precision and relies on unreliable VLM visual inspection.
- **Core Method & Insight**: PhysCoder reformulates monocular video-to-simulation as agentic discovery and iterative improvement of reconstruction algorithms via two mechanisms: algorithm-space search, where the agent composes and refactors numerical fitting algorithms aligning scene/physics variables to depth maps, cameras, masks, and meshes; and numerical diagnostic feedback, reporting per-object framewise residuals between rendered simulation and low-level visual features to bypass VLM perceptual bottlenecks.
- **Key Results & Positioning**: Across 100 multi-collision rigid-body videos spanning CLEVRER, Physion++, and PhysInOne, PhysCoder cuts position error by 42% and scale error by 10% over the initial hand-crafted baseline, and outperforms direct parameter-guessing agents by 2.6x in position and 2.9x in scale accuracy.

<a id="CV-575"></a>
### 43. Film2World: Reconstructing Worlds from Edited Films through Semantic and Geometric Reasoning (Film2World)
- **Metadata**: `2026-12-10` | `arXiv` | [Paper](https://arxiv.org/abs/2612.16144) | `Inverse Video->Code` · `Edited Multi-Shot Film Video -> Coherent 3D World Reconstruction` | `ID: arxiv:2612.16144`
- **Pain Point**: Edited films interrupt continuous camera motion, visual overlap, and complete scene coverage across cuts, breaking conventional geometric 3D reconstruction pipelines.
- **Core Method & Insight**: Film2World couples semantic world modeling and geometric reconstruction to build a shared 3D world of geometry, human motion, and cameras across film cuts: a VLM initializes a programmable world via render-and-compare over per-shot camera trajectories and intrinsics, while an object-based path matches shared object identities across shots and a setting-based path binds structural directions to constrain camera orientations—restricting subsequent VLM refinement to unconstrained degrees of freedom alongside aligned point clouds and incremental video inpainting.
- **Key Results & Positioning**: Evaluated against both film footage and real-world filming locations, Film2World recovers coherent scene geometry and cross-shot spatial relationships across discontinuous edited cinema.

<a id="CV-412"></a>
### 44. Narcissus: Any-Video, Any-Robot Real-to-Sim for Sim-to-Real Agent Evolution (Narcissus)
- **Metadata**: `2026-12-16` | `arXiv` | [Paper](https://arxiv.org/abs/2612.26114) | [Code/Page](https://jin-cao-tma.github.io/narcissus/) | `Inverse Video->Code` · `Any-Video Real-to-Sim Digital Twin via Coding Agents` | `ID: arxiv:2612.26114`
- **Pain Point**: Photorealistic Real2Sim playback does not guarantee controller survival on real hardware unless the digital twin models hardware perturbations, rigid-deformable contact dynamics, and closed-loop real-world recalibration.
- **Core Method & Insight**: Narcissus open-sources an any-video, any-robot Real-to-Sim-to-Real evolution framework taking arbitrary robot video and known embodiment geometry (with optional joint/depth logs). It decouples fast physics simulation from offline path-traced camera optics, unifies rigid bodies, elastic plush, cables, and thin sheets inside a single weldless frictional solver, and bundles configurable hardware stress tests, autonomous recovery, and execution-log twin recalibration.
- **Key Results & Positioning**: Twin renders across tabletop, bimanual, mobile, and humanoid robots fool blind VLM evaluators near chance and support zero-shot unmodified pi0.5 execution; on a bimanual YAM station, failure-driven rule evolution solves full-board tiling without weight updates and transfers after single-tile real recalibration with zero safety stops or resets across 5 unseen layouts.

<a id="CV-415"></a>
### 45. Ego2Robot: Generating Object-Centric Robot Demonstrations from Egocentric Videos with Astra (Ego2Robot)
- **Metadata**: `2026-12-17` | `arXiv` | [Paper](https://arxiv.org/abs/2612.28251) | [Code/Page](https://github.com/spencerjlsun/ego2robot-sim) | `Inverse Video->Code` · `Executable Object Programs / MuJoCo (from Egocentric Video)` | `ID: arxiv:2612.28251`
- **Pain Point**: Retargeting monocular egocentric human hand videos to robots fails under camera shake, occlusion, and embodiment mismatch, while full-scene 3D reconstruction lacks millimeter contact tolerances on cluttered tabletops.
- **Core Method & Insight**: Built on GPT 6.3 Astra's spatial reasoning and program synthesis, Ego2Robot shifts to object-centric Real2Sim replay—recovering task outcomes, support surfaces, and contact constraints rather than imitating hand kinematics. Executable object programs pair with "selective MuJoCo simulation," running 960 Hz physics solely on active interacted objects while preserving static clutter in a camera-registered photographic layer (retaining 64.77% real pixels across 53 tabletop runs) to plan across fixed-arm, bimanual, and 16-DoF Allegro hand robots.
- **Key Results & Positioning**: Across 64 public human manipulation trajectories (3,005 visible frame pairs), median object-center error drops from 11.11% to 4.98% of image diagonal; Allegro opposition-frame fitting lifts pass rate from 13 to 45/128 (free-grasp 10/10), and initial-offset recentering lifts strict pass rate from 71 to 130/145 (+40.69 pp) at 31.13 s median local runtime and $13.97 total API cost.

<a id="CV-581"></a>
### 46. ExecWorld: Sim-Ready World Modeling from Embodied Videos via Task-Execution Feedback (ExecWorld)
- **Metadata**: `2026-12-18` | `arXiv` | [Paper](https://arxiv.org/abs/2612.31059) | [Code/Page](https://execworld.github.io/) | `Inverse Video->Code` · `Executable 3D Simulation World Code via Task-Execution Feedback` | `ID: arxiv:2612.31059`
- **Pain Point**: Existing multimodal LLM coding agents building simulation-ready worlds from embodied manipulation videos rely largely on visual checks, ungrounded self-assessments, or coarse execution signals, struggling to isolate coupled modeling errors.
- **Core Method & Insight**: ExecWorld closes the Real2Sim refinement loop through an iterative execute-feedback-refine cycle: by running both demonstrated and probing manipulation tasks inside the synthesized simulation, it extracts structured, quantified diagnostics across visual consistency, physical validity, and task constraints to pinpoint failure causes and apply targeted edits to both the world representation and its associated policies.
- **Key Results & Positioning**: On the Video2World benchmark, ExecWorld achieves a state-of-the-art V2WScore of 68.14, outperforming existing automated agentic baselines with pronounced gains in physical validity and complex manipulation success.
