# Bidirectional Read-Write Worlds & Executable-World Self-Play

[<- Back to Branch Overview](./README.md)

This topic curates **12 papers** (2026) establishing the closed-loop **"Video <-> Executable World" read-write and self-play flywheel**. Rather than treating code merely as a one-way renderer or read-only query language, these works compile observed videos (or agent policies) into executable worlds that can be queried, intervened upon, branched, extended with residual mechanisms, and re-rendered. Along the bidirectional modeling axis, PhysMind, AVA-Encoder, EMPIRIC, Asking the World (ATW), EgoVine, Ego2World, VideoCoS, Predictive Code Worlds, and World2Code span analytical continuous-time physics worlds, film knowledge graphs, residual code modules over physics engines, Warp multiphysics probing, egocentric branching & belief-state planners, read-write Blender worlds, and diffusion-coupled inverse world models. Along the self-play and recursive self-improvement (RSI) axis, Tempo-Zero, PhysEvolve, and Code2RSI close the loop without human labels—proposing or rewriting executable world rules, collecting zero-noise ground-truth rewards from simulation/execution, and driving GRPO or dual-loop Real-to-Sim skill evolution.

## Quick Comparison Index

| # | Date | Short Name | Core Code / Symbolic Medium | Key Mechanism & Highlight | Jump |
|---:|:---:|---|---|---|---|
| 1 | 2026-08-05 | **PhysMind** | Reusable Continuous-Time World | 6D tracking + analytical continuous-time dynamics fitting (+19.25 over GPT-5.5 counterfactual) | [Details](#CV-441) |
| 2 | 2026-08-12 | **AVA-Encoder** | Film KG + Orchestration Scripts | Reconstruction residuals distill text gradients for dual-loop RSI (+38.7% trajectory quality) | [Details](#CV-176) |
| 3 | 2026-09-28 | **EMPIRIC** | Residual Physics-Engine Code | Learns missing mechanism code + Bayesian state/parameter inference from experiments | [Details](#CV-543) |
| 4 | 2026-09-30 | **Asking the World (ATW)** | Warp Multiphysics (PolyWorld) | CEM system ID + question-driven counterfactual simulation probing (80.82% on CLEVRER) | [Details](#CV-208) |
| 5 | 2026-09-30 | **EgoVine** | Compiled Egocentric Symbolic Env | Decision-state rollback branching + failure recovery + Union training (81.8% with 1.5B) | [Details](#CV-210) |
| 6 | 2026-10-02 | **Ego2World** | Symbolic Cooking Belief World | Decouples world state from agent belief over 105 tasks (-90.27% visual queries) | [Details](#CV-216) |
| 7 | 2026-10-23 | **Tempo-Zero** | Executable-World Self-Play | Single policy plays Questioner/Solver with execution-GT GRPO & rule evolution across 12 benches | [Details](#CV-252) |
| 8 | 2026-10-26 | **PhysEvolve** | Counterfactual Physics Self-Play | VLM proposes physics worlds; engine simulates baseline vs. body-elided GRPO branches (+24.4 ContPhy) | [Details](#CV-253) |
| 9 | 2026-11-26 | **VideoCoS** | Read-Write Blender World Code | Unifies reasoning as read and generation as write across 7 task families; maps code-diffusion boundaries | [Details](#CV-314) |
| 10 | 2026-11-27 | **Predictive Code Worlds** | Predictive Task-World Code | Robot agent writes task world before policy, certifying subgoal predictions via fault injection | [Details](#CV-570) |
| 11 | 2026-11-30 | **Code2RSI** | Dual-Loop Real2Sim RSI Harness | Inner loop repairs world via 3 verifiers; outer loop distills reusable skills (Dynamic IoU 0.355->0.584) | [Details](#CV-338) |
| 12 | 2026-12-24 | **World2Code** | Diffusion <-> Inverse World Code | Bidirectional RSI loop linking video diffusion dynamics with persistent executable world recovery | [Details](#CV-607) |

---

## Detailed Paper Summaries (Chronological Order)

<a id="CV-441"></a>
### 1. PhysMind: From Video to Executable Worlds for Training-Free Physical Reasoning (PhysMind)
- **Metadata**: `2026-08-05` | `arXiv` | [Paper](https://arxiv.org/abs/2608.04575) | [Code/Page](https://physmind.github.io/) | `Bidirectional / Video<->Code Reasoning` · `Reusable Executable Physical World from Video for Counterfactual QA` | `ID: arxiv:2608.04575`
- **Pain Point**: Reliable physical video reasoning demands capturing object kinematics, collisions, and counterfactual outcomes under external interventions, where visual chain-of-thought over pixels remains unstable.
- **Core Method & Insight**: PhysMind introduces a completely training-free agentic framework that constructs a single query-agnostic, reusable executable physical world per video. After recovering temporally consistent 3D dynamic scenes via segmentation, mesh reconstruction, and 6D pose tracking, it bypasses costly step-by-step simulator rollouts by fitting analytical continuous-time dynamics and latent physical parameters; for any new question, an agent inspects, extrapolates, or edits the world state to read exact answers from simulated trajectories and events.
- **Key Results & Positioning**: Outperformed direct CoT on the same VLM by +38.23 points on CLEVRER and +8.08 on Physion++, and beat GPT-5.5 by 19.25 points on counterfactual questions.

<a id="CV-176"></a>
### 2. AVA-Encoder: Learning to Represent Videos via Reconstruction-Driven Agentic Self-Evolution (AVA-Encoder)
- **Metadata**: `2026-08-12` | `arXiv` | [Paper](https://arxiv.org/abs/2608.12313) | [Code/Page](https://github.com/HBDYW/AVA-Encoder) | `Bidirectional / Video<->Code Reasoning` · `Programmatic Slides / Animation Scripts` | `ID: arxiv:2608.12313`
- **Pain Point**: Agentic video production lacks cinematic-grade planning trajectories coordinating narrative, characters, visuals, and audio, because human films tightly entangle this compositional knowledge inside raw audiovisual pixels inaccessible to agents.
- **Core Method & Insight**: AVA-Encoder builds an "agentic video autoencoder" supervised purely by video reconstruction to invert unlabeled human films into agent-native representations. It encodes each film into a Film Knowledge Graph (Film KG) of structured text nodes, typed dependency edges, and multimodal assets rendered back via a fixed decoder, distilling reconstruction residuals into textual gradients that drive dual-loop self-evolution—an outer loop discovering general encoding strategies across films and an inner loop refining each film's KG at test time.
- **Key Results & Positioning**: Improved reconstruction fidelity by +20.9 points over the strongest baseline with 70% fewer prompt tokens than manual tuning, and released 500 Film KGs plus 27,000+ reverse-engineered creation trajectories that boosted four open-source generation frameworks and lifted agent fine-tuning quality by 38.7%.

<a id="CV-543"></a>
### 3. EMPIRIC: Experiment-Driven Learning of Residual World Models for Robot Planning (EMPIRIC)
- **Metadata**: `2026-09-28` | `arXiv` | [Paper](https://arxiv.org/abs/2609.35047) | [Code/Page](https://yichao-liang.github.io/empiric) | `Bidirectional / Video<->Code Reasoning` · `Physics Engine Extended with Learned Residual Code Modules` | `ID: arxiv:2609.35047`
- **Pain Point**: While physics engines supply strong priors over rigid-body motion and contact, they omit domain-specific mechanisms such as glue curing, water heating, or wind forces, preventing robots from planning accurately around unfamiliar objects without learning from scratch.
- **Core Method & Insight**: EMPIRIC learns a residual world model by extending a base physics simulator with synthesized code modules for missing physical mechanisms. The learned residual programs introduce new forces, constraints, and hidden state variables whose parameters and states are estimated via Bayesian inference from noisy observations, enabling the agent to predict action outcomes, select informative experiments, and revise hypotheses whenever predictions fail.
- **Key Results & Positioning**: Across five simulated domains, EMPIRIC learned interpretable, reusable code models solving more tasks with fewer environment interactions than all three baselines, and inferred wind forces and domino masses on a physical robot to solve a real manipulation task.

<a id="CV-208"></a>
### 4. Asking the World: Generalist Physical Reasoning through Agentic World Modeling and Probing (Asking the World (ATW))
- **Metadata**: `2026-09-30` | `arXiv` | [Paper](https://arxiv.org/abs/2609.39135) | [Code/Page](https://asking-the-world.github.io/) | `Bidirectional / Video<->Code Reasoning` · `Warp Multiphysics Simulator (PolyWorld Engine)` | `ID: arxiv:2609.39135`
- **Pain Point**: Physical video reasoning requires inferring latent material properties and dynamics, where direct VLM inference fails on complex causal chains while rigid domain-specific simulation pipelines fail to generalize across materials and tasks.
- **Core Method & Insight**: ATW (Asking the World) frames generalist physical reasoning as two-stage agentic interaction with an executable world: **World Modeling** calibrates task-relevant dynamics from video using CEM system identification inside PolyWorld, a lightweight programmable Warp multiphysics engine unifying rigid bodies, soft bodies, cloth, ropes, fluids, and coupled interactions; **World Probing** then treats the calibrated simulator as an active lab bench where the agent designs queries, forward rollouts, and counterfactual interventions tailored to each question.
- **Key Results & Positioning**: Powered by Gemini-3-Flash, ATW achieved 80.82% on CLEVRER (+46.50 over direct prompting, +13.58 over GPT-5.5), 70.56% on ContPhy (+28.10), and 71.67% on three real-world scenes (+28.33 over GPT-5.5).

<a id="CV-210"></a>
### 5. EgoVine: Post-Training with Branching Experience Compiled from Real-World Videos (EgoVine)
- **Metadata**: `2026-09-30` | `arXiv` | [Paper](https://arxiv.org/abs/2610.23907) | `Bidirectional / Video<->Code Reasoning` · `Executable Symbolic Environments Compiled from Egocentric Videos` | `ID: arxiv:2610.23907`
- **Pain Point**: Real-world egocentric household videos record only a single successful demonstration trace, lacking alternative decision branches and recovery experience from learner mistakes needed for long-horizon planner post-training.
- **Core Method & Insight**: EgoVine compiles fixed annotated real-world videos into partially observable executable symbolic environments, converting static footage into interactive branching experience. Agents roll back and fork at any decision state to test alternative actions and observe delayed physical/logical consequences, while a Union mechanism jointly trains action generation and outcome prediction inside one model—deriving corrective supervision from verified failure repairs and updating the policy from contrasting rollouts before collecting fresh experience.
- **Key Results & Positioning**: On a shared benchmark, the 1.5B-parameter EgoVine-1.5B achieved 81.8% success on primary planning tasks and 66.7% on longer compositional tasks, outperforming all evaluated Flash LLM baselines.

<a id="CV-216"></a>
### 6. Ego2World: Compiling Egocentric Cooking Videos into Executable Worlds for Belief-State Planning (Ego2World)
- **Metadata**: `2026-10-02` | `arXiv` | [Paper](https://arxiv.org/abs/2610.02715) | `Bidirectional / Video<->Code Reasoning` · `Executable Symbolic Planning World (from Video)` | `ID: arxiv:2610.02715`
- **Pain Point**: Egocentric activity videos offer rich real procedural traces, yet offline video alone cannot evaluate the true consequences of non-standard agent actions or isolate belief-memory reuse under partial observability.
- **Core Method & Insight**: Ego2World builds a video-to-planning-environment compiler that turns annotated cooking videos into partially observable executable symbolic worlds. By binding steps and objects to explicit symbolic action rules, persistent world states, and goal conditions, the environment executes arbitrary planner proposals and cleanly decouples objective world state from agent belief state, distinguishing mid-run errors, partial progress, and completed-yet-failed executions.
- **Key Results & Positioning**: Evaluating six planners across 105 tasks showed high action-validity rates often mask goal failures; in paired Qwen-Plus studies, persistent explicit belief states boosted valid-action rates by +4.15 points while cutting visual queries by 90.27%.

<a id="CV-252"></a>
### 7. Tempo-Zero: Recursive Self-Play in Executable Worlds for Video Reasoning (Tempo-Zero)
- **Metadata**: `2026-10-23` | `arXiv` | [Paper](https://arxiv.org/abs/2610.32433) | [Code/Page](https://alchemist-jo.github.io/tempo-zero/) | `Bidirectional / Video<->Code Reasoning` · `Executable-World Recursive Self-Play for Video Reasoning` | `ID: arxiv:2610.32433`
- **Pain Point**: Existing video self-play relies on fixed pre-recorded unlabeled videos—unable to scale event dynamics as models improve—and uses majority-vote consensus pseudo-labels that amplify systematic hallucinations.
- **Core Method & Insight**: Tempo-Zero closes the loop between executable environments, execution-verified self-play, and rule evolution: programs render videos alongside exact event traces and ground-truth intervals filtered via frame-sampling consistency and reverse/shuffle checks to remove spurious temporal shortcuts. A shared policy plays both Questioner (generating frontier-difficulty queries) and Solver (answering with timestamped evidence), jointly optimized via GRPO purely on execution ground truth while curriculum scheduling and self-selected environment rule rewrites escalate dynamic complexity across rounds.
- **Key Results & Positioning**: Without human SFT or external videos, self-play alone improved average scores across 4 backbones and 12 real-world video benchmarks over base models and recent video self-play baselines, with pronounced gains in temporal grounding.

<a id="CV-253"></a>
### 8. PhysEvolve: Verifier-grounded Self-evolution for Physical Reasoning with Executable Worlds (PhysEvolve)
- **Metadata**: `2026-10-26` | `arXiv` | [Paper](https://arxiv.org/abs/2610.34921) | [Code/Page](https://github.com/yelonhu/PhysEvolve) | `Bidirectional / Video<->Code Reasoning` · `Executable-World Counterfactual Self-Evolution for Physical Reasoning` | `ID: arxiv:2610.34921`
- **Pain Point**: Real-world videos record only a single factual trajectory, leaving counterfactual intervention data for physical causal reasoning scarce and making unsupervised self-evolution in physics dependent on an objective external verifier.
- **Core Method & Insight**: PhysEvolve presents a verifier-grounded self-evolution framework built on executable physical worlds: at each iteration, a shared VLM proposes executable physics world programs and evidence schemas; a deterministic simulator validates each world and executes paired "original baseline" and "body-elided counterfactual" branches to synthesize discrete visual reasoning queries with tightly bound ground-truth answers. Exact verifier rewards update the shared policy via GRPO and drive an adaptive curriculum keyed to physical intent.
- **Key Results & Positioning**: Starting from Qwen3-VL-8B-Instruct with zero human-curated data, PhysEvolve gained +8.8 points on PhysBench throwing tasks, +7.4 and +24.4 on ContPhy counterfactual removal and Goal-Pit, and transferred zero-shot to unseen cloth, fluid, soft-body, and real-world videos.

<a id="CV-314"></a>
### 9. VideoCoS: When Do Executable World States Help Video Reasoning and Generation? (VideoCoS)
- **Metadata**: `2026-11-26` | `arXiv` | [Paper](https://arxiv.org/abs/2611.35375) | [Code/Page](https://videocos.github.io/) | `Bidirectional / Video<->Code Reasoning` · `Read-Write Executable World-State Programs for Video` | `ID: arxiv:2611.35375`
- **Pain Point**: Prior video-to-code reconstruction work emphasized rendering fidelity without systematically mapping where explicit executable world-state programs genuinely outperform implicit video models across reasoning and generation tasks—and where they fail.
- **Core Method & Insight**: VideoCoS introduces a unified read-write framework casting video reasoning as read-only state querying (entities, geometry, viewpoints, history) and video generation as targeted state writes plus rendered simulation (novel views, goal planning, future rollout). An encoding agent combines depth, pose, mask, and mesh priors to build a persistent Blender scene program once, while reasoning agents read/write that program without seeing the original pixels to isolate the net effect of explicit state across queries.
- **Key Results & Positioning**: Across seven task families, code states excelled at 3D geometric transforms and rigid-body planning (+21.9 on viewpoint reasoning; 0.224–0.254 mIoU on 128-degree rotation; lifting MiniMax-H3 Physics-IQ from 38.6 to 51.9) while trailing on error-accumulating ordering and photorealism/hands/fluids—charting clear design boundaries for code-diffusion hybrids.

<a id="CV-570"></a>
### 10. Predictive Code Worlds: Write the World First, Then Predict It, for Robot Code Agents (Predictive Code Worlds)
- **Metadata**: `2026-11-27` | `arXiv` | [Paper](https://arxiv.org/abs/2611.36808) | `Bidirectional / Video<->Code Reasoning` · `Executable Task-World Code Models for Visual Robot Coding Agents` | `ID: arxiv:2611.36808`
- **Pain Point**: Code-as-policy robot agents built over perception and motion APIs receive raw masks, depth, and bounding boxes without an explicit model of the task world, forcing the underlying language model to infer state transitions and subgoal progress implicitly.
- **Core Method & Insight**: Predictive Code World (PCW) has the coding agent write an executable task-world model before authoring the policy, storing measured facts, predicting action effects, and evaluating goal progress. Once the skill operates, the code world also predicts the observable outcome of each subgoal; because world predictions originate from the same agent as the skill, PCW certifies their verdicts against faults injected during development so only certified predictions can trigger execution rollbacks.
- **Key Results & Positioning**: With a compact open-weight Qwen3.8-Flash model and self-improvement, PCW reached 89.4% success across 80 LIBERO-Pro tasks—outperforming ASPIRE with the same model, larger open-weight models, and Claude Opus 4.6—with gains transferring to Robosuite and BEHAVIOR-1K and catching silent failures under disturbances.

<a id="CV-338"></a>
### 11. Code2RSI: Towards Recursive Self-Improvement for Real-to-Sim Code World Models (Code2RSI)
- **Metadata**: `2026-11-30` | `arXiv` | [Paper](https://arxiv.org/abs/2611.40749) | [Code/Page](https://github.com/AIGeeksGroup/Code2RSI) | `Bidirectional / Video<->Code Reasoning` · `Real-to-Sim Code World Models via Recursive Self-Improvement` | `ID: arxiv:2611.40749`
- **Pain Point**: Interactive 3D worlds built by coding agents often look plausible or barely pass surface checks while failing to reproduce underlying physical contacts and true dynamics, leaving a sharp gap between visual plausibility and physical/task reliability.
- **Core Method & Insight**: Code2RSI embeds world coding inside a task-specific harness linked to three independent reliability verifiers—visual, task, and physical—forming a nested dual-loop recursive self-improvement architecture with frozen model weights. The inner loop repairs a single world program's geometry, dynamics, or control code using rendered frames, motion trajectories, and contact logs, while the outer loop distills cross-instance repair patterns into persistent modeling skills and harness checks only when validated to improve world construction.
- **Key Results & Positioning**: Markedly improved reliability on dynamic scene reconstruction (raising GPT-6-Astra Dynamic IoU from 0.355 to 0.584 and trajectory DTW from 0.734 to 0.901) and robotic manipulation, and generalized to text-to-scene generation and Minecraft task worlds.

<a id="CV-607"></a>
### 12. World2Code: Rethinking the Role of Video Diffusion in Code World Models (World2Code)
- **Metadata**: `2026-12-24` | `arXiv` | [Paper](https://arxiv.org/abs/2612.41084) | [Code/Page](https://kevinwang363.github.io/World2Code/) | `Bidirectional / Video<->Code Reasoning` · `Bidirectional Video Diffusion <-> Inverse Executable World Code (RSI)` | `ID: arxiv:2612.41084`
- **Pain Point**: Video diffusion world models struggle to preserve persistent world states and causal consistency, whereas Code World Models relying on detailed 3D geometric proxies make complex dynamics expensive to model and demote video models to passive pixel renderers.
- **Core Method & Insight**: World2Code couples coarse-conditioned or freely generated video diffusion with inverse code world modeling in a recursive self-improvement (RSI) feedback loop. Starting from real, coarse-conditioned, or freely generated video, World2Code recovers an executable world with editable physics, interaction rules, and autonomous agent policies via geometric reconstruction, semantic reasoning, and physics verification, while coarse-grained event proxies allow the video generator to synthesize complex motions, interactions, and secondary effects that are progressively assimilated back into explicit controllable world states.
- **Key Results & Positioning**: Qualitative evaluations across diverse scenes showed World2Code converts monocular videos into interactive 3D worlds supporting free exploration, causal interventions, and rich dynamic generation without modeling every low-level detail explicitly.
