# Domain-Specialized Code World Models (Robotics, Driving, GUI & Real-World)

[<- Back to Branch Overview](./README.md) | [<- Back to Repository Overview](../README_en.md)

Between 2024 and late 2026, Code World Models and simulator-to-video pipelines expanded rapidly from general demos into real-world vertical domains (2024.06-2026.12, **28** papers). In autonomous driving and urban simulation, simulator-conditioned cascades and G-buffer/body-layer translators (`SimGen`, `InfiniCube`, `Cosmos-Transfer1`, `Coarse-to-Real`, `DriveCtrl`, `BodyBridge`, `NeuralSRender`) evolved into closed-loop programmable traffic worlds (`CodeWAM`, `DriveBlox`, `Seoul Drive Model`). In mobile GUIs, `gWorld`, `Code2World`, and `AppDeltaWorld` replaced blurry pixel generation with renderable HTML code and Render-Aware RL. Across healthcare, disaster response, and architecture, neuro-symbolic decoupling powered surgical simulation (`SWoMo`), wildfire reporting (`Sim-Grounded Wildfire VLM`), and floor-plan walkthroughs (`Design2Real`). Most explosively, embodied robotics embraced executable Sim-to-Real twins and neural practice worlds (`VPTwin`, `RoboRender`, `AW-0`, `DeXplicit`, `BWM-Forge`, `SimPWM`, `DemoFoundry`, `NavCWM`, `EleNav`, `ST-CWM`, `CoSiT`, `MoRA-World`) with verifiable state auditing and real-robot transfer.

---

## Quick Index (Chronological Order, 28 Papers)

| # | ID | Date | Short Name | Venue | Core Code / Proxy Medium | Key Highlight | Links |
|---:|:---:|:---:|---|---|---|---|---|
| 1 | [CV-472](#CV-472) | `2024-06-13` | **SimGen** | `arXiv` | 3D Simulator Layout/Depth -> Driving Scene Generation | Cascade diffusion mixing MetaDrive simulator layouts and 147.5h DIVA real driving video | [Paper](https://arxiv.org/abs/2406.09386) |
| 2 | [CV-480](#CV-480) | `2024-12-05` | **InfiniCube** | `ICCV 2025` | HD Maps + 3D Boxes + Sparse Voxel Buffers -> Dynamic 3D/Video | HD-map sparse-voxel 3D world model + pixel-aligned guidance buffers lifted to dynamic 3D Gaussians | [Paper](https://arxiv.org/abs/2412.03934) · [Code/Page](https://research.nvidia.com/labs/toronto-ai/infinicube/) |
| 3 | [CV-489](#CV-489) | `2025-03-18` | **Cosmos-Transfer1** | `arXiv` | Simulator Segmentation/Depth/Edge Streams -> Sim2Real World Video | Spatially adaptive multimodal control (seg/depth/edge) for Physical AI robotics & AV Sim2Real | [Paper](https://arxiv.org/abs/2503.14492) · [Code/Page](https://github.com/nvidia-cosmos/cosmos-transfer1) |
| 4 | [CV-507](#CV-507) | `2026-01-29` | **Coarse-to-Real** | `arXiv` | Minimal 3D Dynamic Proxies -> Populated Urban Scene Video | Two-stage synthetic-real domain hedging turning coarse 3D crowd simulations into urban videos | [Paper](https://arxiv.org/abs/2601.22301) · [Code/Page](https://gonzalognogales.github.io/coarse2real/) |
| 5 | [CV-090](#CV-090) | `2026-02-02` | **gWorld** | `ICML 2026` | Renderable HTML/UI Code World Model | First open-weight renderable HTML/UI code GUI world model outperforming 50x larger baselines | [Paper](https://arxiv.org/abs/2602.01576) · [Code/Page](https://github.com/trillion-labs/gWorld) |
| 6 | [CV-092](#CV-092) | `2026-02-10` | **Code2World** | `NeurIPS 2026` | Executable Code World Model + Video Renderer | 80K AndroidCode corpus + Render-Aware RL boosting AndroidWorld navigation by +9.5% | [Paper](https://arxiv.org/abs/2602.09856) · [Code/Page](https://github.com/AMAP-ML/Code2World) |
| 7 | [CV-518](#CV-518) | `2026-05-14` | **DriveCtrl** | `arXiv` | Driving Simulator Outputs -> Structure-Preserving Sim2Real Video | Structure-aware depth adapter preserving frame annotations for driving Sim2Real (+DVRS metric) | [Paper](https://arxiv.org/abs/2605.15116) |
| 8 | [CV-135](#CV-135) | `2026-05-15` | **SWoMo** | `MICCAI 2026` | Rule-Based Surgical Simulator + Video Diffusion | Rule-based surgical simulator + inverse pairing decoupling tool kinematics from tissue appearance | [Paper](https://arxiv.org/abs/2605.16530) · [Code/Page](https://ssharvienkumar.github.io/SWoMo/) |
| 9 | [CV-174](#CV-174) | `2026-08-06` | **AppDeltaWorld** | `arXiv` | Delta Code World Model for Mobile GUIs | Transition-grounded incremental Level-2 HTML updates with asset slots and test-time RL | [Paper](https://arxiv.org/abs/2608.05891) |
| 10 | [CV-196](#CV-196) | `2026-09-27` | **VPTwin** | `arXiv` | Real Demo Video -> Executable Isaac Sim Twin + Video Pred | Randomized-physics Isaac Sim digital twins anchoring long-horizon real-world robot video prediction | [Paper](https://arxiv.org/abs/2609.33104) |
| 11 | [CV-214](#CV-214) | `2026-10-01` | **Sim-Grounded Wildfire VLM** | `arXiv` | Blender 3D Simulation Proxies + Video Gen | 2D wildfire physics -> Blender low-poly proxies -> labeled synthetic video memory for VLM reporting | [Paper](https://arxiv.org/abs/2610.02451) |
| 12 | [CV-552](#CV-552) | `2026-10-07` | **RoboRender** | `arXiv` | Robotics Simulator Renderings -> Generative Sim-to-Real Video | Depth + robot-mask conditioned generative Sim2Real video achieving 71% real-robot success (7.1x over sim) | [Paper](https://arxiv.org/abs/2610.09254) · [Code/Page](https://robo-render.github.io/) |
| 13 | [CV-553](#CV-553) | `2026-10-17` | **BodyBridge** | `WACV 2027` | Articulated Sim-to-Real VRU Body Layers -> Driving Video Diffusion | Grounded Body Layers with canonical per-pixel body correspondence for articulated driving VRU Sim2Real | [Paper](https://arxiv.org/abs/2610.24436) |
| 14 | [CV-247](#CV-247) | `2026-10-21` | **Agentic World Action Models (AW-0)** | `arXiv` | Unified Code + Video + Action Streams | Unified Mixture-of-Transformers jointly generating coupled code, future video, and robot action streams | [Paper](https://arxiv.org/abs/2610.30136) · [Code/Page](https://agentic-wam.github.io/) |
| 15 | [CV-554](#CV-554) | `2026-10-21` | **NeuralSRender** | `arXiv` | Driving Simulator G-Buffers -> Sim-to-Real Video Diffusion | Two-stage LoRA G-buffer projector for 24 GB GPU driving Sim2Real (+GenReal dataset) | [Paper](https://arxiv.org/abs/2610.29200) · [Code/Page](https://github.com/WHU-USI3DV/NeuralSRender) |
| 16 | [CV-555](#CV-555) | `2026-10-22` | **DeXplicit** | `arXiv` | Metric 3D Object/Hand Dynamics Proxy -> Causal Video Renderer | Metric 3D object/hand dynamics proxy + 2-step 4-frame causal distillation (57x speedup) | [Paper](https://arxiv.org/abs/2610.30781) · [Code/Page](https://dexplicit.github.io) |
| 17 | [CV-280](#CV-280) | `2026-11-12` | **BWM-Forge** | `arXiv` | Blender / Editable Robot World Programs | Multi-agent editable Blender robot world programming with cross-scene experience reuse | [Paper](https://arxiv.org/abs/2611.16221) · [Code/Page](https://github.com/Lcixs/BWM-Forge) |
| 18 | [CV-304](#CV-304) | `2026-11-24` | **CodeWAM** | `arXiv` | Executable Ego-Dynamics Code + Visual World Model | Executable ego-dynamics code coupled with visual world consequences (93.6 PDMS on NAVSIM v1) | [Paper](https://arxiv.org/abs/2611.32483) · [Code/Page](https://github.com/Zhisheng-researcher/CodeWAM) |
| 19 | [CV-305](#CV-305) | `2026-11-24` | **SimPWM** | `arXiv` | Executable Code World Model + Video Renderer | Training-free parametric 3D rule simulator + counterfactual object-freeze probe exposing hallucinated grasps | [Paper](https://arxiv.org/abs/2611.32786) · [Code/Page](https://tingtingliao.github.io/SimPWM) |
| 20 | [CV-311](#CV-311) | `2026-11-25` | **DemoFoundry** | `arXiv` | Executable Physics Simulation Programs -> Generative Video Renderer | Coding agents authoring paired proxy-real data and synthesizing robot manipulation data with zero human demos | [Paper](https://arxiv.org/abs/2611.34671) · [Code/Page](https://robbinw.github.io/DemoFoundry-Web) |
| 21 | [CV-344](#CV-344) | `2026-11-30` | **NavCWM** | `arXiv` | Programmatic Scene Navigation Code + Visual Rendering | First training-free navigation CWM with visual/collision dual-layer 3D code driving video or 3DGS | [Paper](https://arxiv.org/abs/2611.41729) · [Code/Page](https://chenhongjin811.github.io/NavCWM/) |
| 22 | [CV-359](#CV-359) | `2026-12-02` | **DriveBlox** | `arXiv` | Code-Defined 3D Blocks World -> Driving Video Diffusion | Code-defined 3D blocks world + instance-level KV cache for reappearing driving vehicles | [Paper](https://arxiv.org/abs/2612.04169) · [Code/Page](https://minseop-kwak.github.io/DriveBlox/) |
| 23 | [CV-372](#CV-372) | `2026-12-04` | **EleNav** | `arXiv` | Code World Model for Dynamic Crowd Navigation | Elevator crowd-navigation CWM for sim training and online safety shielding (93.3% real-robot success) | [Paper](https://arxiv.org/abs/2612.07016) · [Code/Page](https://li-yitong.github.io/EleNav/) |
| 24 | [CV-376](#CV-376) | `2026-12-07` | **ST-CWM** | `arXiv` | Bounded Spatiotemporal Task Rules / Simulator -> Video Diffusion | Bounded spatiotemporal task rules clamping unoccluded latent surfaces to prevent event timing drift | [Paper](https://arxiv.org/abs/2612.10326) · [Code/Page](https://github.com/AricLau07/ST-CWM-A-Spatiotemporal-Code-World-Mode) |
| 25 | [CV-381](#CV-381) | `2026-12-07` | **Seoul Drive Model** | `arXiv` | City-Scale Traffic Simulation Code + Video Diffusion | City-scale Seoul traffic simulation via server/client LLM agents + consensus-cached multi-view rendering | [Paper](https://arxiv.org/abs/2612.11222) · [Code/Page](https://github.com/naver-ai/seoul-drive-model) |
| 26 | [CV-407](#CV-407) | `2026-12-15` | **Design2Real** | `arXiv` | Verified 3D Box Programs / DUVF Proxy + Walkthrough Video | Floor-plan 3D box programs / DUVF proxies + region-routed LoRA + 3D-ID revisit memory | [Paper](https://arxiv.org/abs/2612.24569) · [Code/Page](https://chenxi-song.github.io/design2real/) |
| 27 | [CV-588](#CV-588) | `2026-12-21` | **CoSiT** | `arXiv` | Agent-Written 3D Scene/Physics Code -> Autoregressive Video Diffusion Renderer | VLM 3D scene/physics coding + autoregressive proxy-to-real diffusion cutting real-robot segments by 62.0% | [Paper](https://arxiv.org/abs/2612.34071) · [Code/Page](https://cyw-3d.github.io/projects/CoSiT/) |
| 28 | [CV-605](#CV-605) | `2026-12-24` | **MoRA-World** | `arXiv` | Physics-Engine 3D Guidance & Agent Task Programs -> 24fps Neural Renderer | 5,000h cross-embodiment neural simulator at 24 fps VR + One-to-Many coding-agent policy synthesis | [Paper](https://arxiv.org/abs/2612.40964) · [Code/Page](https://github.com/morphi-ai/MoRA-World) |

---

## Detailed Paper Entries (28 Papers)

<a id="CV-472"></a>
### 1. SimGen: Simulator-conditioned Driving Scene Generation (SimGen)
- **Metadata**: `2024-06-13` | `arXiv` | [Paper](https://arxiv.org/abs/2406.09386) | `Hybrid Code->Proxy->Video` · `3D Simulator Layout/Depth -> Driving Scene Generation` | `ID: arxiv:2406.09386`
- **Pain Point**: Layout-conditioned driving generators trained on small datasets such as nuScenes lack appearance and layout diversity and overfit to validation layouts, limiting synthetic data utility.
- **Core Method & Insight**: SimGen introduces a simulator-conditioned driving scene generation framework built on a cascade diffusion pipeline that mixes real-world footage with MetaDrive simulator data to bridge sim-to-real gaps and resolve multi-condition conflicts. The authors curate DIVA, combining over 147.5 hours of real driving video across 73 global locations with simulated driving layouts for controllable generation.
- **Key Results & Positioning**: Outperforms prior generators in visual quality and diversity while preserving text and simulator-layout controllability, boosting downstream BEV detection, segmentation, and safety-critical scenario generation.

<a id="CV-480"></a>
### 2. InfiniCube: Unbounded and Controllable Dynamic 3D Driving Scene Generation with World-Guided Video Models (InfiniCube)
- **Metadata**: `2024-12-05` | `ICCV 2025` | [Paper](https://arxiv.org/abs/2412.03934) | [Code/Page](https://research.nvidia.com/labs/toronto-ai/infinicube/) | `Hybrid Code->Proxy->Video` · `HD Maps + 3D Boxes + Sparse Voxel Buffers -> Dynamic 3D/Video` | `ID: arxiv:2412.03934`
- **Pain Point**: Prior dynamic 3D driving scene generators struggle with bounded spatial scale or fail to maintain geometric and appearance consistency across extended trajectories.
- **Core Method & Insight**: InfiniCube generates unbounded dynamic 3D driving scenes controlled by HD maps, 3D vehicle bounding boxes, and text prompts. It first synthesizes an unbounded sparse-voxel 3D world conditioned on maps, repurposes a video model grounded on pixel-aligned voxel guidance buffers for coherent appearance synthesis, and finally lifts dynamic videos into controllable dynamic 3D Gaussians via a fast feed-forward dual-branch architecture.
- **Key Results & Positioning**: Demonstrates scalable, unbounded, geometrically and appearance-consistent dynamic 3D driving scene generation with flexible map, box, and text control.

<a id="CV-489"></a>
### 3. Cosmos-Transfer1: Conditional World Generation with Adaptive Multimodal Control (Cosmos-Transfer1)
- **Metadata**: `2025-03-18` | `arXiv` | [Paper](https://arxiv.org/abs/2503.14492) | [Code/Page](https://github.com/nvidia-cosmos/cosmos-transfer1) | `Hybrid Code->Proxy->Video` · `Simulator Segmentation/Depth/Edge Streams -> Sim2Real World Video` | `ID: arxiv:2503.14492`
- **Pain Point**: Conventional conditional world generators apply uniform conditioning across modalities and regions, failing to handle Sim2Real transfer where simulator segmentation, depth, and edge streams vary in reliability.
- **Core Method & Insight**: Cosmos-Transfer1 presents a conditional world generation model with an adaptive, customizable spatial conditioning scheme that assigns distinct spatial weights across control modalities (segmentation, depth, and edge). This enables fine-grained Sim2Real world-to-world transfer for Physical AI alongside an inference scaling strategy for real-time execution on an NVIDIA GB200 NVL72 rack.
- **Key Results & Positioning**: Validates substantial gains in robotics Sim2Real transfer and autonomous vehicle data enrichment, with open-sourced weights and code.

<a id="CV-507"></a>
### 4. Coarse-to-Real: Generative Rendering for Populated Dynamic Scenes (Coarse-to-Real)
- **Metadata**: `2026-01-29` | `arXiv` | [Paper](https://arxiv.org/abs/2601.22301) | [Code/Page](https://gonzalognogales.github.io/coarse2real/) | `Hybrid Code->Proxy->Video` · `Minimal 3D Dynamic Proxies -> Populated Urban Scene Video` | `ID: arxiv:2601.22301`
- **Pain Point**: Traditional CG pipelines for populated dynamic urban scenes require expensive artist assets and lighting, while paired coarse-simulation-to-real-video training data is scarce.
- **Core Method & Insight**: Coarse-to-Real (C2R) synthesizes photorealistic urban crowd videos from minimal 3D simulations specifying scene layout, camera paths, and human trajectories. Using a two-stage synthetic-real domain-hedging strategy, C2R first learns strong visual priors from large-scale real footage and then anchors shared implicit spatiotemporal features using a small set of paired synthetic coarse-to-fine clips.
- **Key Results & Positioning**: Produces temporally consistent, controllable urban crowd videos across diverse CG and game inputs from minimal 3D proxy geometry.

<a id="CV-090"></a>
### 5. Generative Visual Code Mobile World Models (gWorld)
- **Metadata**: `2026-02-02` | `ICML 2026` | [Paper](https://arxiv.org/abs/2602.01576) | [Code/Page](https://github.com/trillion-labs/gWorld) | `Hybrid Code->Proxy->Video` · `Renderable HTML/UI Code World Model` | `ID: arxiv:2602.01576`
- **Pain Point**: Mobile GUI world models face a sharp trade-off: text-only world models sacrifice visual fidelity, while pixel world models render illegible interface text and rely on slow multi-model chains.
- **Core Method & Insight**: gWorld introduces a renderable-code visual world modeling paradigm in which a single VLM predicts the next GUI state directly as executable web code rendered into pixels. This preserves the VLM's exact text priors and web-code layout precision without brittle image-synthesis pipelines, backed by an automated code-data synthesis framework and open-sourced 8B and 32B models.
- **Key Results & Positioning**: Sets a new accuracy-to-parameter Pareto frontier across 4 in-distribution and 2 out-of-distribution benchmarks, outperforming 8 frontier open-weight models over 50.25x larger.

<a id="CV-092"></a>
### 6. Code2World: A GUI World Model via Renderable Code Generation (Code2World)
- **Metadata**: `2026-02-10` | `NeurIPS 2026` | [Paper](https://arxiv.org/abs/2602.09856) | [Code/Page](https://github.com/AMAP-ML/Code2World) | `Hybrid Code->Proxy->Video` · `Executable Code World Model + Video Renderer` | `ID: arxiv:2602.09856`
- **Pain Point**: Textual and pixel-level GUI world models struggle to balance crisp visual fidelity with fine structural control, and lack large-scale action-aligned UI code transition corpora.
- **Core Method & Insight**: Code2World trains a VLM coder to simulate next GUI states as renderable HTML code. The authors translate real GUI trajectories into HTML via iterative visual-feedback revision to build the 80K+ screen-action AndroidCode dataset, followed by SFT cold-start and Render-Aware Reinforcement Learning that uses rendered visual fidelity and action-causal consistency as joint reward signals.
- **Key Results & Positioning**: Code2World-8B matches GPT-5 and Gemini-3-Pro-Image on next-UI prediction and boosts downstream Gemini-2.5-Flash navigation success on AndroidWorld by +9.5%.

<a id="CV-518"></a>
### 7. DriveCtrl: Controllable Sim-to-Real Driving Video Generation (DriveCtrl)
- **Metadata**: `2026-05-14` | `arXiv` | [Paper](https://arxiv.org/abs/2605.15116) | `Hybrid Code->Proxy->Video` · `Driving Simulator Outputs -> Structure-Preserving Sim2Real Video` | `ID: arxiv:2605.15116`
- **Pain Point**: Video diffusion Sim2Real translators frequently distort source scene geometry and object motion, invalidating ground-truth simulator perception labels.
- **Core Method & Insight**: DriveCtrl introduces a structure-aware adapter and random reference-image conditioning to translate simulator outputs into photorealistic driving videos matching target real-world styles while preserving depth-guided layout and object dynamics. The authors also propose the Driving Video Realism Score (DVRS) measuring realism gaps across four world-knowledge dimensions.
- **Key Results & Positioning**: Consistently outperforms base and competing Sim2Real translators in both DVRS realism and downstream driving perception performance.

<a id="CV-135"></a>
### 8. SWoMo: Neuro-Symbolic World Model for Cataract Surgery Simulation (SWoMo)
- **Metadata**: `2026-05-15` | `MICCAI 2026` | [Paper](https://arxiv.org/abs/2605.16530) | [Code/Page](https://ssharvienkumar.github.io/SWoMo/) | `Hybrid Code->Proxy->Video` · `Rule-Based Surgical Simulator + Video Diffusion` | `ID: arxiv:2605.16530`
- **Pain Point**: Clinical surgical simulation world models must simultaneously satisfy photorealism, physically accurate tool-tissue interactions, and out-of-distribution geometric generalization.
- **Core Method & Insight**: SWoMo proposes a neuro-symbolic world model for cataract surgery that separates motion dynamics from visual appearance. A symbolic rule-based surgical simulator and scene-graph engine govern instrument kinematics and tissue interactions, while video diffusion synthesizes realistic tissue textures via an inverse pairing strategy that reconstructs real surgical videos in simulation to create aligned Sim-to-Real training pairs.
- **Key Results & Positioning**: Outperforms existing baselines quantitatively and qualitatively, generalizes to unseen interaction geometries, improves surgical phase recognition, and supports unsupervised style transfer.

<a id="CV-174"></a>
### 9. AppDeltaWorld: Transition-Grounded Delta Code World Model for Mobile GUI Agents (AppDeltaWorld)
- **Metadata**: `2026-08-06` | `arXiv` | [Paper](https://arxiv.org/abs/2608.05891) | `Hybrid Code->Proxy->Video` · `Delta Code World Model for Mobile GUIs` | `ID: arxiv:2608.05891`
- **Pain Point**: Real trajectories on privacy-sensitive mobile apps are scarce, manual simulators are costly to scale, and existing GUI world models suffer from layout instability and inconsistent action transitions.
- **Core Method & Insight**: AppDeltaWorld models the next mobile GUI state as a transition-grounded incremental code update rather than unconstrained pixel synthesis or full-page rewrites. It retrieves an app-specific Level-1 HTML structural reference under action-transition constraints, generates executable Level-2 delta HTML from current screen/action/predicted text, and populates image slots for browser rendering, enabling closed-loop filtered SFT and test-time RL policy adaptation.
- **Key Results & Positioning**: Achieves highest fidelity on CMGUIBench-500, sets SOTA on AndroidLens with AppDeltaAgent, and delivers consistent gains on MobileGym and MobileWorld.

<a id="CV-196"></a>
### 10. VPTwin: Real-Sim-Real Video Prediction for Robotic Manipulation Planning (VPTwin)
- **Metadata**: `2026-09-27` | `arXiv` | [Paper](https://arxiv.org/abs/2609.33104) | `Hybrid Code->Proxy->Video` · `Real Demo Video -> Executable Isaac Sim Twin + Video Pred` | `ID: arxiv:2609.33104`
- **Pain Point**: Data-driven action-conditioned video predictors accumulate drift and hallucinate physically implausible contacts over long robotic manipulation rollouts.
- **Core Method & Insight**: VPTwin introduces a Real-Sim-Real dual-domain video prediction framework. Given a real demonstration, a VLM builds an executable Isaac Sim digital twin; to handle unobservable physical parameters such as mass and friction, VPTwin runs multiple forward rollouts under randomized physics parameters and feeds those simulation videos as context to the video predictor, anchoring physical plausibility while retaining real contact details.
- **Key Results & Positioning**: Significantly curbs physical hallucinations in long-horizon robotic video prediction and substantially raises real-world robot manipulation planning success rates.

<a id="CV-214"></a>
### 11. A Simulation-Grounded Agentic VLM Framework for Wildfire Monitoring and Reporting (Sim-Grounded Wildfire VLM)
- **Metadata**: `2026-10-01` | `arXiv` | [Paper](https://arxiv.org/abs/2610.02451) | `Hybrid Code->Proxy->Video` · `Blender 3D Simulation Proxies + Video Gen` | `ID: arxiv:2610.02451`
- **Pain Point**: Wildfire monitoring requires linking visual cues to physical fire dynamics, yet real wildfire footage with synchronized physical annotations is scarce and high-detail 3D fire rendering is prohibitively costly.
- **Core Method & Insight**: This training-free agentic VLM framework converts 2D wildfire simulations via fixed Blender mappings of terrain, fuel, fire, and wind into low-detail 3D proxies rendered into realistic videos by controllable video models. The generated videos and ground-truth simulation labels populate a multimodal memory bank queried by a multi-agent VLM to produce structured wildfire reports.
- **Key Results & Positioning**: Reaches 51.5% exact four-label match via video memory (vs 22.6% direct VLM and 16-17% text memory) and 77.3% accuracy across six report fields, validated across generators and three real UAV datasets.

<a id="CV-552"></a>
### 12. RoboRender: Robot-Oriented Video Generation for Visual Sim-to-Real Transfer (RoboRender)
- **Metadata**: `2026-10-07` | `arXiv` | [Paper](https://arxiv.org/abs/2610.09254) | [Code/Page](https://robo-render.github.io/) | `Hybrid Code->Proxy->Video` · `Robotics Simulator Renderings -> Generative Sim-to-Real Video` | `ID: arxiv:2610.09254`
- **Pain Point**: Policies trained on simulator renderings suffer severe visual Sim2Real drops, while intermediate abstractions discard rich semantics or require extra perception modules at deployment.
- **Core Method & Insight**: RoboRender converts simulated manipulation trajectories into photorealistic RGB videos paired with simulator states and actions for zero-shot policy transfer. Conditioned on simulated depth videos, language instructions, and robot RGB masks, the video model preserves geometry, robot kinematics, and action labels while synthesizing realistic textures, backgrounds, and distractors.
- **Key Results & Positioning**: Policies trained on RoboRender data achieve 71% average real-world success across pick-and-place, articulated, and mobile manipulation (~7.1x over raw simulation and ~3.6x over domain randomization), with opening-task success rising by +65 percentage points as generated trajectories scale.

<a id="CV-553"></a>
### 13. BodyBridge: Grounded Body Layers for Sim-to-Real Translation of Vulnerable Road Users (BodyBridge)
- **Metadata**: `2026-10-17` | `WACV 2027` | [Paper](https://arxiv.org/abs/2610.24436) | `Hybrid Code->Proxy->Video` · `Articulated Sim-to-Real VRU Body Layers -> Driving Video Diffusion` | `ID: arxiv:2610.24436`
- **Pain Point**: Sim-to-real driving video diffusion treats pedestrians and cyclists as generic boxes or depth silhouettes, losing safety-critical articulated pose and facing direction.
- **Core Method & Insight**: BodyBridge introduces Grounded Body Layers (GBL), a simulator-derived pixel-aligned representation combining scene geometry, canonical per-pixel body correspondence, and exact vulnerable road user (VRU) masks. GBL injects explicit articulation during control-branch post-training, supports additive inference composition with scene geometry, and enables per-joint evaluation.
- **Key Results & Positioning**: On CARLA-to-real translation, improves near-range PCK@0.5 by 22% over depth-conditioned baselines; canonical correspondence cuts body flips by 18%, and composition cuts near-range facing flips by 27%.

<a id="CV-247"></a>
### 14. Agentic World Action Models (Agentic World Action Models (AW-0))
- **Metadata**: `2026-10-21` | `arXiv` | [Paper](https://arxiv.org/abs/2610.30136) | [Code/Page](https://agentic-wam.github.io/) | `Hybrid Code->Proxy->Video` · `Unified Code + Video + Action Streams` | `ID: arxiv:2610.30136`
- **Pain Point**: World action models (WAMs) offer visual lookahead without composable skill reuse, whereas code-based robot planners offer modularity without predictive grounding in physical dynamics.
- **Core Method & Insight**: AW-0 models code, future video, and low-level motor actions as three tightly coupled streams inside a unified Mixture-of-Transformers architecture. Code experts generate parameterized skill routines, video experts predict visual futures, and action experts output motor commands, supported by an automated pipeline aligning robot/human manipulation trajectories with distilled reusable skill libraries.
- **Key Results & Positioning**: Outperforms VLA and traditional WAM baselines on RoboTwin 2.0 and physical bimanual manipulation tasks with marked gains in instruction following, semantic reasoning, and generalization.

<a id="CV-554"></a>
### 15. NeuralSRender: G-Buffer Guided Video Diffusion for Sim-to-Real Rendering (NeuralSRender)
- **Metadata**: `2026-10-21` | `arXiv` | [Paper](https://arxiv.org/abs/2610.29200) | [Code/Page](https://github.com/WHU-USI3DV/NeuralSRender) | `Hybrid Code->Proxy->Video` · `Driving Simulator G-Buffers -> Sim-to-Real Video Diffusion` | `ID: arxiv:2610.29200`
- **Pain Point**: Synthesizing photorealistic driving data from simulator G-buffers must preserve geometry for downstream perception while surviving noise in estimated real-world G-buffers during domain adaptation.
- **Core Method & Insight**: NeuralSRender adapts a pretrained video DiT using a lightweight G-buffer projector and two-stage LoRA training (1.45% parameter overhead, trainable on 24 GB GPUs): stage one learns accurate G-buffer conditioning on synthetic data, and stage two freezes the projector and first LoRA while training an auxiliary LoRA on real videos with estimated G-buffers, backed by the GenReal synthetic/real G-buffer driving dataset.
- **Key Results & Positioning**: Improves downstream perception over raw simulator renders, raising nuImages detection AP50 from 35.1 to 40.6 and Cityscapes segmentation mIoU from 32.4 to 40.8.

<a id="CV-555"></a>
### 16. DeXplicit: Making Physical State Explicit in Dexterous Manipulation World Models (DeXplicit)
- **Metadata**: `2026-10-22` | `arXiv` | [Paper](https://arxiv.org/abs/2610.30781) | [Code/Page](https://dexplicit.github.io) | `Hybrid Code->Proxy->Video` · `Metric 3D Object/Hand Dynamics Proxy -> Causal Video Renderer` | `ID: arxiv:2610.30781`
- **Pain Point**: Dexterous manipulation world models either entangle action dynamics, camera motion, and pixels in video diffusion or model point tracks without explicit object structure.
- **Core Method & Insight**: DeXplicit explicitly predicts metric 3D object-centric motion and deformation from an initial scene and future hand trajectory using a lightweight 3D dynamics network, projecting transferred geometry, hand cues, and appearance into a generative renderer. A two-stage causal adaptation and on-policy conditional-critic distillation yields a 4-frame, 2-step autoregressive variant.
- **Key Results & Positioning**: Reduces moved-point error by 27-40% over PointWorld across HOT3D, OakInk2, and PhysTwin and boosts HOT3D object IoU+ by 47%; Causal-DeXplicit retains 0.490 IoU+ at 57x faster synthesis than a 14B bidirectional baseline.

<a id="CV-280"></a>
### 17. BWM-Forge: Agentic World Programming for Embodied Intelligence (BWM-Forge)
- **Metadata**: `2026-11-12` | `arXiv` | [Paper](https://arxiv.org/abs/2611.16221) | [Code/Page](https://github.com/Lcixs/BWM-Forge) | `Hybrid Code->Proxy->Video` · `Blender / Editable Robot World Programs` | `ID: arxiv:2611.16221`
- **Pain Point**: Generating diverse robotic manipulation videos requires exact control over geometry, arm kinematics, and multi-view framing, which end-to-end video generators lack.
- **Core Method & Insight**: BWM-Forge accepts single images, image+motion, or human demonstration videos alongside robot assets and task descriptions, orchestrating coding agents to author editable Blender world programs that emit structural motion proxies for generative appearance synthesis, backed by a multi-agent review loop and reusable experience library.
- **Key Results & Positioning**: Surpasses LingBot-World Base Cam across 15 tasks spanning 5 robot platforms in visual quality, consistency, smoothness, and RoboJudge-9B physics/instruction alignment.

<a id="CV-304"></a>
### 18. CodeWAM: A Code World Action Model for End-to-End Autonomous Driving (CodeWAM)
- **Metadata**: `2026-11-24` | `arXiv` | [Paper](https://arxiv.org/abs/2611.32483) | [Code/Page](https://github.com/Zhisheng-researcher/CodeWAM) | `Hybrid Code->Proxy->Video` · `Executable Ego-Dynamics Code + Visual World Model` | `ID: arxiv:2611.32483`
- **Pain Point**: End-to-end autonomous driving world models must roll out both surrounding traffic reactions and exact ego-vehicle kinematics, which pure latent visual prediction struggles to keep dynamically consistent.
- **Core Method & Insight**: CodeWAM divides ego and environment modeling: executable code computes exact ego-dynamics evolution for candidate plans and validates against history, while a learned visual world model predicts scene-dependent traffic consequences. Code rollouts and visual futures jointly represent candidate outcomes and feed back into subsequent planning context.
- **Key Results & Positioning**: Achieves 93.6 PDMS on NAVSIM v1 navtest, 92.1 EPDMS on v2 navtest, and 50.6 EPDMS on NAVHARD, providing training-free gains to both Hydra-MDP and DrivoR.

<a id="CV-305"></a>
### 19. Simulator-as-Proxy World Model for Robot Manipulation (SimPWM)
- **Metadata**: `2026-11-24` | `arXiv` | [Paper](https://arxiv.org/abs/2611.32786) | [Code/Page](https://tingtingliao.github.io/SimPWM) | `Hybrid Code->Proxy->Video` · `Executable Code World Model + Video Renderer` | `ID: arxiv:2611.32786`
- **Pain Point**: Proxy-conditioned robot world models assume video renderers faithfully reflect simulator state, yet lack perturbable tests to diagnose when diffusion ignores simulation constraints.
- **Core Method & Insight**: SimPWM builds a training-free parametric 3D rule simulator from the first calibrated frame (3D arm mesh + 3D object point sets), rendering action rollouts via video diffusion while returning explicit state. The authors introduce a counterfactual freeze probe—moving the arm while freezing simulated objects—to test whether the video model hallucinates grasps.
- **Key Results & Positioning**: On unseen DROID scenes, arm IoU reaches 0.75-0.78 (vs <=0.69 end-to-end) and object proxies cut missed grasps from 54% to 38%; freezing rigid objects drops MiniMax-H3 lift hallucinations from 42% to 10%, while LTX-2.3 only drops 57%->49%.

<a id="CV-311"></a>
### 20. DemoFoundry: Toward Scalable Photorealistic Robot Data with Coding Agents and Generative Rendering (DemoFoundry)
- **Metadata**: `2026-11-25` | `arXiv` | [Paper](https://arxiv.org/abs/2611.34671) | [Code/Page](https://robbinw.github.io/DemoFoundry-Web) | `Hybrid Code->Proxy->Video` · `Executable Physics Simulation Programs -> Generative Video Renderer` | `ID: arxiv:2611.34671`
- **Pain Point**: Robot policy learning requires photorealistic visuals with exact action labels, whereas pure simulators suffer Sim2Real gaps and pure video models lack physical consistency and aligned action supervision.
- **Core Method & Insight**: DemoFoundry assigns coding agents a dual role: constructing aligned real-proxy pairs from existing demonstrations to train a generative renderer, and reconstructing new task geometry from a single reference image and instruction to synthesize verified executable physics rollouts and photorealistic robot observations without target human demonstrations.
- **Key Results & Positioning**: Improves synthetic video quality and action-video alignment; policies trained on DemoFoundry rollouts substantially outperform raw simulation and approach equal-scale real demonstration performance.

<a id="CV-344"></a>
### 21. Navigation Code World Model: Decoupling Semantic Path Planning from Visual Rendering (NavCWM)
- **Metadata**: `2026-11-30` | `arXiv` | [Paper](https://arxiv.org/abs/2611.41729) | [Code/Page](https://chenhongjin811.github.io/NavCWM/) | `Hybrid Code->Proxy->Video` · `Programmatic Scene Navigation Code + Visual Rendering` | `ID: arxiv:2611.41729`
- **Pain Point**: Pixel- and latent-space navigation world models suffer mode collapse and poor cross-domain generalization, failing to predict reliable egocentric lookahead for semantic path planning.
- **Core Method & Insight**: NavCWM synthesizes dual-layer (visual + collision) 3D scene code from local egocentric observations, iteratively verified in a closed loop against visual, geometric, semantic, and reachability checks. The verified program acts as executable spatial memory driving both proxy-conditioned video generation and 3D Gaussian Splatting backends without training.
- **Key Results & Positioning**: Boosts frozen video generator trajectory score on Target-Bench from 0.277 to 0.503 (surpassing fine-tuned baselines), transfers zero-shot across two other renderers, and improves real 3DGS navigation with fewer tokens.

<a id="CV-359"></a>
### 22. DriveBlox: Driving Video Generation from Code-Defined Blocks World with Instance-Level Memory (DriveBlox)
- **Metadata**: `2026-12-02` | `arXiv` | [Paper](https://arxiv.org/abs/2612.04169) | [Code/Page](https://minseop-kwak.github.io/DriveBlox/) | `Hybrid Code->Proxy->Video` · `Code-Defined 3D Blocks World -> Driving Video Diffusion` | `ID: arxiv:2612.04169`
- **Pain Point**: Driving video generators condition primarily on traffic agents and road layouts, leaving static scenery and ego motion under-constrained while frame-level memory grows unbounded without instance identity.
- **Core Method & Insight**: DriveBlox uses a closed-loop coding agent to convert single images or videos into controllable 3D blocks world code densely specifying static/dynamic entities and ego paths. Leveraging block correspondence, an instance-level KV cache stores each entity's best-observed visual tokens and re-injects them accurately upon reappearance.
- **Key Results & Positioning**: Delivers top instance localization and ego trajectory control among driving generators, faithfully renders unseen maneuvers such as drifting, and markedly boosts reappearing vehicle identity consistency.

<a id="CV-372"></a>
### 23. EleNav: Sim-to-Real Social Navigation in Dynamic Elevator Scenes with a Code World Model (EleNav)
- **Metadata**: `2026-12-04` | `arXiv` | [Paper](https://arxiv.org/abs/2612.07016) | [Code/Page](https://li-yitong.github.io/EleNav/) | `Hybrid Code->Proxy->Video` · `Code World Model for Dynamic Crowd Navigation` | `ID: arxiv:2612.07016`
- **Pain Point**: Autonomous robots entering and exiting crowded elevators face tight door timing and narrow doorways where collecting real-world multi-human conflict data is costly and unsafe.
- **Core Method & Insight**: EleNav uses a Code World Model to procedurally generate diverse dynamic elevator crowd worlds for training a camera+LiDAR interaction-aware action-chunk policy in simulation, and deploys the same CWM online on the real robot to forecast pedestrian trajectories and intercept unsafe actions prior to execution.
- **Key Results & Positioning**: Achieves 94.6+-1.0% success and 94.7+-0.8% social compliance across 480 simulated worlds, 91.7% on 480 real-trajectory replays (vs 77.1%-85.4%), and 56/60 (93.3%) real-world trials on a Unitree A2-W robot.

<a id="CV-376"></a>
### 24. From Editable Task Rules to Robot Videos: A Spatiotemporal Code World Model (ST-CWM)
- **Metadata**: `2026-12-07` | `arXiv` | [Paper](https://arxiv.org/abs/2612.10326) | [Code/Page](https://github.com/AricLau07/ST-CWM-A-Spatiotemporal-Code-World-Mode) | `Hybrid Code->Proxy->Video` · `Bounded Spatiotemporal Task Rules / Simulator -> Video Diffusion` | `ID: arxiv:2612.10326`
- **Pain Point**: Even when simulated robot arm trajectories are physically valid, diffusion rendering can corrupt environment state events (e.g., stove indicator timing), producing misleading training videos.
- **Core Method & Insight**: ST-CWM binds logical predicates to scene entities under a single bounded spatiotemporal task specification that drives control synthesis, video conditioning, and output auditing. During generation, unoccluded visible surfaces are hard-clamped in the spatiotemporal latent grid of a frozen video model so visual state events stay synchronized with action clocks.
- **Key Results & Positioning**: Satisfies all 5 history signals in 23/24 navigation trials (vs 13/24 baseline); in kitchen tasks, surface clamping raises joint signal-response fidelity from 10/24 to 19/24 and on-time cooling from 19/24 to 24/24 (1.33-frame MAE on 1s shifts).

<a id="CV-381"></a>
### 25. Seoul Drive Model: Turning Real-World Streets into Programmable Driving Worlds (Seoul Drive Model)
- **Metadata**: `2026-12-07` | `arXiv` | [Paper](https://arxiv.org/abs/2612.11222) | [Code/Page](https://github.com/naver-ai/seoul-drive-model) | `Hybrid Code->Proxy->Video` · `City-Scale Traffic Simulation Code + Video Diffusion` | `ID: arxiv:2612.11222`
- **Pain Point**: Street-view urban world models capture static city geometry yet lack traffic signal phases, macroscopic flows, and interactive driver behaviors needed for city-scale counterfactual analysis.
- **Core Method & Insight**: Seoul Drive Model grounds city simulation in lane-level road networks, signal timings, and real traffic counts: server-side LLM agents compile natural-language 'what-if' queries into executable programs with simulation feedback repair, while client-side LLM agents drive surrounding vehicles from local observations; video diffusion renders arbitrary views using a Consensus Cache for multi-view appearance consistency.
- **Key Results & Positioning**: Integrates real Seoul street imagery with interactive multi-agent traffic under a unified programmable world model for counterfactual queries such as yielding to ambulances.

<a id="CV-407"></a>
### 26. Design2Real: Programmable Indoor Walkthrough Video Generation from Floor Plans (Design2Real)
- **Metadata**: `2026-12-15` | `arXiv` | [Paper](https://arxiv.org/abs/2612.24569) | [Code/Page](https://chenxi-song.github.io/design2real/) | `Hybrid Code->Proxy->Video` · `Verified 3D Box Programs / DUVF Proxy + Walkthrough Video` | `ID: arxiv:2612.24569`
- **Pain Point**: Generating indoor walkthrough videos from 2D floor plans and furniture references suffers 3D layout drift under large camera motions, cross-reference interference, and furniture forgetting across clips.
- **Core Method & Insight**: Design2Real compiles floor plans into verified 3D box programs rendered as depth/semantic/front-facing DUVF proxy videos for camera control and local edits, uses region-routed LoRA conditioning to map each object's text and image reference strictly to its 2D projection zone, and stores persistent 3D-ID furniture memory without training.
- **Key Results & Positioning**: Cuts camera pose error by 42%-46% across real indoor scenes and 36 floor plans, doubles 3D layout mIoU over LIFT (0.400 vs 0.199), and raises floor-plan layout mIoU by up to 48%.

<a id="CV-588"></a>
### 27. CoSiT: Construct, Simulate, and Transfer for Real-to-Sim-to-Real Robot Manipulation (CoSiT)
- **Metadata**: `2026-12-21` | `arXiv` | [Paper](https://arxiv.org/abs/2612.34071) | [Code/Page](https://cyw-3d.github.io/projects/CoSiT/) | `Hybrid Code->Proxy->Video` · `Agent-Written 3D Scene/Physics Code -> Autoregressive Video Diffusion Renderer` | `ID: arxiv:2612.34071`
- **Pain Point**: Real-world trial-and-error policy refinement is expensive and slow, yet pure physics simulations lack photorealistic visuals needed to transfer trial experience back to real robots.
- **Core Method & Insight**: CoSiT proposes a real-to-sim-to-real framework in which a VLM writes code to construct an executable 3D scene from real visual observations, a physics engine simulates robot-object interactions as simplified physical proxy videos, and an autoregressive video diffusion renderer trained on 3,944 paired real/simulated episodes converts those rollouts into photorealistic experience.
- **Key Results & Positioning**: Outperforms all four baselines across all six metrics on 191 test rollout episodes (including robot-object interactions cuts LPIPS by 10.4%); transferring simulation trial records reduces real-robot action segments by 62.0% and active execution time by 39.7% across four tasks.

<a id="CV-605"></a>
### 28. MoRA-World: A World Robots Can Practice In (MoRA-World)
- **Metadata**: `2026-12-24` | `arXiv` | [Paper](https://arxiv.org/abs/2612.40964) | [Code/Page](https://github.com/morphi-ai/MoRA-World) | `Hybrid Code->Proxy->Video` · `Physics-Engine 3D Guidance & Agent Task Programs -> 24fps Neural Renderer` | `ID: arxiv:2612.40964`
- **Pain Point**: Real-robot data collection and repeated physical resets limit scalable policy learning, while pure simulators cannot render realistic contact-rich manipulation scenes for closed-loop evaluation and VR teleoperation.
- **Core Method & Insight**: MoRA-World builds a hybrid neural simulator atop MiniMax H3 conditioned on 3D guidance (from projected gripper paths to full simulated scenes) and 3D viewpoint revisit memory, pretrained on 5,000+ hours across 7 robot platforms and distilled to 4-step causal chunks for 24 fps VR teleoperation. Its One->Many->Photorealistic (OMP) pipeline uses a coding agent to convert one demo into a task program generating diverse simulation-verified, neurally rendered training rollouts.
- **Key Results & Positioning**: Boosts mean real-robot policy success across three tabletop and two mobile tasks from 18% to 66% using OMP-generated photorealistic rollouts.
