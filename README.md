**简体中文 | [English](./README_en.md)**

<p align="center">
  <a href="https://ai4gc.org/">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./docs/assets/ai4gc-logo-dark.png">
      <source media="(prefers-color-scheme: light)" srcset="./docs/assets/ai4gc-logo.png">
      <img src="./docs/assets/ai4gc-logo.png" alt="AI4GC Lab" height="64">
    </picture>
  </a>
</p>

# Awesome Code-Video Papers：代码与视频交叉领域全量论文库（2016–2026）

<p align="center">
  <strong>作者：</strong><a href="https://github.com/xzhxjc"><strong>Zihan Xing</strong></a> ·
  <a href="https://ai4gc.org/"><strong>AI4GC Lab</strong></a> ·
  <a href="https://www.zju.edu.cn/english/"><strong>浙江大学（Zhejiang University）</strong></a>
</p>

> **系统梳理「可执行代码 / DSL / 物理与游戏引擎」与「动态视频 / 动画 / 影像世界」双向耦合的 610 篇全量核验论文（时间跨度 2016-05-27 至 2026-12-24，统计截止窗口 2026-12-28）。**
> 覆盖 **正向代码生视频（2D / 3D / 仿真 / 游戏）**、**混合代理与代码世界模型（Code → Proxy → Video）**、**程序化剪辑与特效（Video + Code → Edited Video）**、**逆向视频转代码与 Real2Sim（Video → Code）**、**双向视频推理、程序记忆与可执行世界自博弈（Video ↔ Code）**，以及 **全方向评测基准与综述**。

![Papers](https://img.shields.io/badge/Verified%20Papers-610-blue)
![Time Span](https://img.shields.io/badge/Time%20Span-2016--2026--12--24-brightgreen)
![arXiv Live Checked](https://img.shields.io/badge/arXiv%20Verified-560%20%2B%2050%20Non--arXiv-orange)
![Code Available](https://img.shields.io/badge/Code%20%2F%20Project%20Page-432%20(70.8%25)-purple)
![Taxonomy](https://img.shields.io/badge/Emergent%20Taxonomy-7%20Folders%20%C2%B7%2025%20Sub--Files-teal)
[![Interactive Pages](https://img.shields.io/badge/Interactive%20Site-GitHub%20Pages-indigo)](https://xzhxjc.github.io/Awesome-Code-Video-Papers/)
![License](https://img.shields.io/badge/License-CC--BY--4.0%20%2F%20MIT-lightgrey)

---

## 快速入口

- **在线交互主页（GitHub Pages · 中英双语 / 暗亮主题 / 610 篇全文检索与四段式精读）**：[https://xzhxjc.github.io/Awesome-Code-Video-Papers/](https://xzhxjc.github.io/Awesome-Code-Video-Papers/)（源码：[docs/index.html](./docs/index.html) ｜ 构建脚本：[scripts/build_site_data.py](./scripts/build_site_data.py) ｜ 自动部署：[.github/workflows/pages.yml](./.github/workflows/pages.yml)）
- **英文总览镜像（English Mirror）**：[README_en.md](./README_en.md)
- **全景分类逻辑、十年范式演进与三大跨轴全量索引表（English）**：[00_taxonomy_and_evolution.md](./00_taxonomy_and_evolution.md)
- **结构化主数据库与审计日志**：[papers_master.json](./data/papers_master.json) ｜ [papers_master.csv](./data/papers_master.csv) ｜ [taxonomy_proposal.json](./data/taxonomy_proposal.json) ｜ [excluded_borderline.json](./data/excluded_borderline.json) ｜ [gap_additions_v2.json](./data/gap_additions_v2.json) ｜ [audit_report.md](./data/audit_report.md)
- **四大跨轴专题直达**：
  - [后训练强化学习与执行验证蒸馏（Post-Training RL / GRPO / OPSD · 41 篇）](./00_taxonomy_and_evolution.md#cross-posttraining-rl)
  - [智能体 Harness、递归自改进（RSI）、技能库与帧缓存（61 篇）](./00_taxonomy_and_evolution.md#cross-harness-and-rsi)
  - [实时与流式代码驱动渲染与特效（Real-Time Streaming · 49 篇）](./00_taxonomy_and_evolution.md#cross-realtime-streaming)
  - [方法论文内嵌基准与数据集索引（Method-Embedded Benchmarks · 97 篇，与 95 篇独立基准/综述在 Folder 07 汇合）](./07_benchmarks_and_surveys/README.md)

---

## 语料核验统计总览

本论文库截至 **2026-12-28** 截止窗口经五路系统化检索与全量实况核验收敛：**Route A**（2026-12-18 至 12-28 全库 arXiv 多学科扫描，受 arXiv 年末假期冻结影响，实际观测最新提交截至 `2026-12-24`，净增 `33` 篇）、**Route B**（12 篇领域综述与主流开源 Awesome 列表交叉比对，净增 `111` 篇）、**Route C**（SIGGRAPH / CHI / UIST / VIS / ICLC / ICML / CVPR / EMNLP 等非 arXiv 与跨学科顶会盲区补全，净增 `9` 篇）、**Route D**（代码潜空间、视觉溯源、实时着色器等高潜前沿对抗补全，净增 `8` 篇），以及 **Route E**（全量元数据、代码链接 `97` 处回填、顶会录用 `44` 处更新、失效链接 `6` 处修复与 HTTP 存活验证）。全部条目均经 `export.arxiv.org` / Crossref / DBLP / ACL Anthology / OpenReview 官方数据源校验，严格剔除 **244 篇**边界外候选（完整审计见 [excluded_borderline.json](./data/excluded_borderline.json)），最终锁定 **610 篇 100% 核验论文**。

| 统计维度 | 核验数值 | 补充说明 |
|:---|:---|:---|
| **总收录核验论文数** | **610 篇** | 零重复单主归属（每篇仅在唯一主文件中深度展开）+ 跨轴相对路径交叉索引 |
| **收录时间跨度** | **2016-05-27 至 2026-12-24** | 覆盖 2016 动作文法/数据视频起点至 2026 年 12 月最新前沿（12-28 截止窗口，arXiv 假期冻结至 12-24） |
| **来源核验构成** | **arXiv 560 篇 + 非 arXiv 50 篇** | 全部 arXiv 与 DOI/出版商条目实时对齐官方标题/日期/作者，0 幻觉、0 撤稿 |
| **同行评审发表数** | **193 篇** | 涵盖 SIGGRAPH / CVPR / ICCV / ECCV / NeurIPS / ICML / ICLR / ACL / EMNLP / CHI / UIST / VIS / TVCG / ICLC 等 |
| **已核验代码 / 项目页** | **432 篇（70.8%）** | 经 Route E 回填与 HTTP 存活验证的真实 GitHub 或项目主页链接，缺失则如实省略 |
| **边界剔除审计日志** | **244 篇** | 纯静态生成、无代码像素工具包装、纯符号非视觉、离线仿真无耦合与撤稿条目透明记录 |
| **自下而上分类规模** | **7 大顶层目录 · 25 个子文件** | 每个子文件容纳 9–52 篇，兼顾检索颗粒度与阅读体验 |

### 年份分布与 2026 爆发态势

| 年份 | 2016 | 2017 | 2019 | 2020 | 2021 | 2022 | 2023 | 2024 | 2025 | 2026（截至 12-24） | 合计 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| **论文数** | 2 | 1 | 2 | 5 | 9 | 7 | 20 | 28 | 80 | **456** | **610** |
| **占比** | 0.3% | 0.2% | 0.3% | 0.8% | 1.5% | 1.1% | 3.3% | 4.6% | 13.1% | **74.8%** | **100%** |

> **2026 年逐月爆发曲线**：1月 `12` → 2月 `13` → 3月 `12` → 4月 `22` → 5月 `22` → 6月 `13` → 7月 `25` → 8月 `20` → 9月 `39` → 10月 `67` → 11月 `99` → 12月（截至 12-24）`112`。仅 2026 年 Q4 即涌现 **278 篇**（占十年总语料的 **45.6%**），核心驱动力来自 **Code World Models（CWM）**、**代理条件实时流式神经渲染器**、**编码智能体 Real2Sim** 与 **可执行世界自博弈** 四股浪潮合流。

---

## 自下而上涌现分类体系（Emergent Taxonomy）

本仓库未预设僵化空桶，而是对 610 篇核验论文开展自下而上开放编码，围绕 **「代码与视频的交互方向主轴」** 自然收敛出 7 个顶层目录与 25 个子专题（分类演化门控决策及详细边界参见 [00_taxonomy_and_evolution.md](./00_taxonomy_and_evolution.md)）：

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

## 全库目录导航（7 大目录 · 25 个子文件 + 总论、脚本与数据）

### 顶层总览、自动化工具与数据文件

| 路径 | 定位与核心内容 |
|:---|:---|
| [README.md](./README.md) | 中文顶层入口：全量核验统计、Mermaid 分类树、全目录导航、Top 15 里程碑与跨轴入口 |
| [README_en.md](./README_en.md) | 英文镜像入口（与中文总览统计实时同步） |
| [00_taxonomy_and_evolution.md](./00_taxonomy_and_evolution.md) | 英文全量分类方法论、门控决策、收录/排除边界（244 篇）、七阶段演进与三大跨轴索引表 |
| [CONTRIBUTING.md](./CONTRIBUTING.md) | 开源贡献指南：收录边界、JSON/CSV/Markdown 格式规范与 PR 提交流程 |
| [LICENSE](./LICENSE) | 双协议声明：文档与数据采用 `CC-BY-4.0`，脚本与 CI 工具采用 `MIT` |
| [scripts/audit_repo.py](./scripts/audit_repo.py) | 自动化仓库一致性与存活校验 CLI（支持离线 CI 检查、`--check-arxiv`、`--check-links`） |
| [scripts/build_site_data.py](./scripts/build_site_data.py) | GitHub Pages 静态主页数据构建器：从主库与 25 个子文件编译 `docs/data/site_data.json` 与下载包 |
| [docs/index.html](./docs/index.html) | 零依赖交互式 GitHub Pages 主页（实时爆发曲线、7×25 分类探索、全文检索、BibTeX/CSV 导出与 `#CV-xxx` 精读抽屉） |
| [data/papers_master.json](./data/papers_master.json) | 610 篇全量结构化元数据主库（含验证状态、摘要、代码链接、主归属与 `cross_refs`） |
| [data/papers_master.csv](./data/papers_master.csv) | UTF-8-SIG 编码电子表格版本，便于 Excel / Notion / Pandas 直接筛选分析 |
| [data/taxonomy_proposal.json](./data/taxonomy_proposal.json) | 7 目录 25 子文件涌现分类方案与精确计数契约 |
| [data/excluded_borderline.json](./data/excluded_borderline.json) | 244 篇边界剔除论文的透明审计日志（含分类原因） |
| [data/gap_additions.json](./data/gap_additions.json) | 早期盲区补全归档日志（历史 31 条记录） |
| [data/gap_additions_v2.json](./data/gap_additions_v2.json) | 2026-12-28 五路扩充日志（161 篇新增 + Route E 代码/会议/链接回填全记录） |
| [data/audit_report.md](./data/audit_report.md) | 公开方法论、自动化校验结果与全库质量审计报告 |

### 7 大主题目录与全部 25 个子专题文件

| 顶层目录与 README | 论文数 | 子专题文件（直达全量深度解读） | 子文件论文数 | 时间跨度 | 核心内容摘要 |
|:---|---:|:---|---:|:---:|:---|
| **[01. 正向 2D 程序化视频](./01_forward_2d_programmatic_video/README.md)** | **111** | [manim_and_stem_explainers.md](./01_forward_2d_programmatic_video/manim_and_stem_explainers.md) | 29 | 2023-2026 | Manim / Remotion / HyperFrames STEM 讲解视频、渲染验证 RL、几何检验与帧缓存编译器 |
|  |  | [data_videos_and_presentations.md](./01_forward_2d_programmatic_video/data_videos_and_presentations.md) | 37 | 2016-2026 | 声明式数据视频文法谱系（DataClips → Canis / Gemini / Animated Vega-Lite → DataMagic）与论文/文档转演示视频 |
|  |  | [vector_svg_lottie_and_motion_graphics.md](./01_forward_2d_programmatic_video/vector_svg_lottie_and_motion_graphics.md) | 35 | 2020-2026 | 参数化 SVG/Lottie 词元化、动态字体/Logo 合成、草图驱动与运动验证 DSL |
|  |  | [interactive_web_and_live_decks.md](./01_forward_2d_programmatic_video/interactive_web_and_live_decks.md) | 10 | 2019-2026 | p5.js / HTML / CSS / JS 交互创意编程与实时网页动画（Visor / Spellburst → WebWorld）、动态幻灯片与交互教具 |
| **[02. 正向 3D/4D 仿真、虚拟制片与游戏](./02_forward_3d_simulation_and_games/README.md)** | **79** | [procedural_4d_scenes_and_physics_code.md](./02_forward_3d_simulation_and_games/procedural_4d_scenes_and_physics_code.md) | 41 | 2016-2026 | Blender / Genesis / MuJoCo / PyChrono / Scenic 可执行 4D 动态场景与多物理仿真代码（含 2016 Motion Grammars 先驱） |
|  |  | [virtual_filmmaking_and_cinematography.md](./02_forward_3d_simulation_and_games/virtual_filmmaking_and_cinematography.md) | 21 | 2022-2026 | 多智能体虚拟剧组、3D 预演与过场动画、事件图活世界（GEST）与运镜 DSL |
|  |  | [playable_games_and_world_modding.md](./02_forward_3d_simulation_and_games/playable_games_and_world_modding.md) | 17 | 2024-2026 | 端到端可玩 2D/3D/Unreal/浏览器游戏构建、音画试玩闭环、RL 轨迹引擎与深度可控世界改装 |
| **[03. 混合 Code→Proxy→Video 与代码世界模型](./03_proxy_and_code_world_models/README.md)** | **155** | [code_world_models_and_stateful_engines.md](./03_proxy_and_code_world_models/code_world_models_and_stateful_engines.md) | 26 | 2025-2026 | 核心 Code World Models（CWM / CWM 2.0 / PWM / CoDeR / BoxWorld / JiT-World / FastCWM / AuraWorld 等） |
|  |  | [generative_renderers_and_appearance_memory.md](./03_proxy_and_code_world_models/generative_renderers_and_appearance_memory.md) | 52 | 2025-2026 | 实时流式代理神经渲染器（Matrix-Game 4.0 / Zing-1.0 / Vidu S3 / StreamRender-H3 / PixRenderer）与重访外观记忆 |
|  |  | [physics_and_previs_proxy_video.md](./03_proxy_and_code_world_models/physics_and_previs_proxy_video.md) | 49 | 2023-2026 | 物理仿真器与 3D 预演代理引导视频扩散（GPT4Motion / PhysGen / PhysAnimator / VideoCoCo / PhysOPSD / CodeV） |
|  |  | [embodied_driving_and_domain_cwms.md](./03_proxy_and_code_world_models/embodied_driving_and_domain_cwms.md) | 28 | 2024-2026 | 垂直领域 CWM：机器人操作与导航、自动驾驶（InfiniCube / DriveBlox / Seoul Drive Model）及移动 GUI（Code2World） |
| **[04. 程序化视频剪辑、后期与 VFX](./04_programmatic_video_editing_and_vfx/README.md)** | **42** | [agentic_nle_and_timeline_editing.md](./04_programmatic_video_editing_and_vfx/agentic_nle_and_timeline_editing.md) | 25 | 2023-2026 | 多智能体与 RL 剪辑时间线（LAVE / EditDuet / Crayotter / RefineCut / VIVID / VE-Coder）与可复用广告工程编译 |
|  |  | [procedural_vfx_and_shaders.md](./04_programmatic_video_editing_and_vfx/procedural_vfx_and_shaders.md) | 17 | 2019-2026 | 可编辑 VFX 工程（AE JSON / UE5 Niagara / 3AGameFactory-VFX）、实时声画编程（Hydra / Shader Park / SonoCraftAR）与 GLSL 着色器 |
| **[05. 逆向视频转代码与 Real2Sim](./05_inverse_video_to_code_and_real2sim/README.md)** | **70** | [video_to_code_and_program_recovery.md](./05_inverse_video_to_code_and_real2sim/video_to_code_and_program_recovery.md) | 9 | 2025-2026 | 从交互视频反推 HTML/JS、虚拟实验、Scratch、CadQuery CAD 及通用视觉代码 RL（Video2Code / CodingDINO / VidCADeau） |
|  |  | [video_to_4d_physics_and_real2sim.md](./05_inverse_video_to_code_and_real2sim/video_to_4d_physics_and_real2sim.md) | 46 | 2020-2026 | 从早期符号物理回归（Symbolic Pregression / VRDP）演进至单目/具身 Agentic Real2Sim（PhysTwin / Harness4D / PhysCoder / Ego2Robot） |
|  |  | [visual_game_rule_induction_and_play.md](./05_inverse_video_to_code_and_real2sim/visual_game_rule_induction_and_play.md) | 15 | 2017-2026 | 从视觉游戏轨迹归纳 Python / Pygame / VGDL 可执行世界规则与测试时数字孪生（Game Engine Learning / PoE-World / PlaySmith / GameRecon） |
| **[06. 双向代码视频推理、自博弈与新兴前沿](./06_code_driven_video_reasoning_and_self_play/README.md)** | **58** | [visual_programming_and_symbolic_video_qa.md](./06_code_driven_video_reasoning_and_self_play/visual_programming_and_symbolic_video_qa.md) | 21 | 2023-2026 | 视频视觉编程（ViperGPT / ProViQ / MoReVQA）、神经符号时序逻辑验证（NSVS / CAViAR / EviChain）与 3D 空间代码接地 |
|  |  | [coding_agents_memory_and_harness_evolution.md](./06_code_driven_video_reasoning_and_self_play/coding_agents_memory_and_harness_evolution.md) | 16 | 2026 | 沙盒/终端编码智能体解长视频、结构化程序记忆与视频 JSON 索引（PMM / VCC）及递归 Harness 自进化（VideoAHE / OneCritic） |
|  |  | [executable_world_self_play.md](./06_code_driven_video_reasoning_and_self_play/executable_world_self_play.md) | 12 | 2026 | 双向读写世界与可执行环境反事实自博弈（PhysMind / Asking the World / Tempo-Zero / PhysEvolve / VideoCoS / World2Code） |
|  |  | [emerging_and_cross_domain.md](./06_code_driven_video_reasoning_and_self_play/emerging_and_cross_domain.md) | 9 | 2025-2026 | 暂不足 3 篇的高潜新兴范式：可执行程序潜空间（Code-as-VAE）、统一多模态代码语法（OmniSyntax）、视觉溯源（Evidence Not in Pixels）等 |
| **[07. 跨轴评测基准与综述](./07_benchmarks_and_surveys/README.md)** | **95** | [forward_2d_and_web_benchmarks.md](./07_benchmarks_and_surveys/forward_2d_and_web_benchmarks.md) | 20 | 2025-2026 | 2D Manim/STEM、数据视频、动态图形、通用代码生视频与交互 Web 评测基准（MotionGraphicsBench / DynoGen / FrontierAnimation） |
|  |  | [3d_world_and_game_benchmarks.md](./07_benchmarks_and_surveys/3d_world_and_game_benchmarks.md) | 23 | 2026 | 可执行 3D/4D 世界、物理求解器、Three.js 体素与可玩游戏开发/复刻评测基准（GameAtlas / GameEvoBench / GRACE-Bench） |
|  |  | [proxy_and_video_editing_benchmarks.md](./07_benchmarks_and_surveys/proxy_and_video_editing_benchmarks.md) | 14 | 2026 | 代理与渲染解耦诊断基准（PROWBench / WorldDraft / ClayBench）与专业后期剪辑基准（AgenticVBench / AVCodeEdit / FrontierCutBench） |
|  |  | [inverse_video2code_and_real2sim_benchmarks.md](./07_benchmarks_and_surveys/inverse_video2code_and_real2sim_benchmarks.md) | 20 | 2025-2026 | 逆向视频转网页/代码、物理方程、Blender 4D 重建与机器人/驾驶 Real2Sim 评测基准（SceneWright / RIFT / 4DCodeArena / DriveMirror） |
|  |  | [surveys_and_position_papers.md](./07_benchmarks_and_surveys/surveys_and_position_papers.md) | 18 | 2025-2026 | Code-to-Video、Code World Models、生成式渲染器、3D 编码、矢量程序、Agent Harness 与 Visual Coding 全面综述 |

---

## 必读里程碑 Top 15 脉络速览（2016–2026）

以下 15 篇代表作横跨全部 7 大分支与十年演进周期，点击论文简称即可直达对应子文件的完整英文深度解读：

| # | 日期 | 里程碑论文 | 会议 / 期刊 | 所属分支 | 历史突破与范式意义 |
|---:|:---:|:---|:---:|:---|:---|
| 1 | 2016-08-10 | **[DataClips](./01_forward_2d_programmatic_video/data_videos_and_presentations.md#CV-001)** | IEEE InfoVis 2016 (TVCG) | 01 · 正向 2D | 模块化数据驱动动态图形片段语言，开启“声明式结构组装数据视频”的早期源流 |
| 2 | 2023-03-14 | **[ViperGPT](./06_code_driven_video_reasoning_and_self_play/visual_programming_and_symbolic_video_qa.md#CV-012)** | ICCV 2023 | 06 · 双向推理 | 率先以 LLM 生成并执行 Python 视觉程序解耦感知与推理，奠定视频视觉编程范式 |
| 3 | 2023-09-26 | **[Motion Vectorization](./04_programmatic_video_editing_and_vfx/agentic_nle_and_timeline_editing.md#CV-015)** | SIGGRAPH Asia 2023 (ACM TOG) | 04 · 程序化剪辑 | 将扁平像素动态图形视频反推为 SVG 运动程序并开放变换 API，连通逆向重建与代码编辑 |
| 4 | 2023-11-21 | **[GPT4Motion](./03_proxy_and_code_world_models/physics_and_previs_proxy_video.md#CV-020)** | CVPRW 2024 | 03 · 混合代理 | 首创“LLM 编写 Blender 物理脚本 → 渲染低成本代理 → 引导视频扩散”免训练混合路线 |
| 5 | 2024-09-27 | **[PhysGen](./03_proxy_and_code_world_models/physics_and_previs_proxy_video.md#CV-030)** | ECCV 2024 | 03 · 混合代理 | 将单图刚体物理仿真代理与图像到视频生成深度融合，证明显式力学建模可大幅提升物理一致性 |
| 6 | 2025-02-26 | **[TheoremExplainAgent](./01_forward_2d_programmatic_video/manim_and_stem_explainers.md#CV-039)** | ACL 2025 | 01 · 正向 2D | 多智能体自动编写并调试 Manim 代码生成长程 STEM 定理讲解视频，引爆教育代码视频浪潮 |
| 7 | 2025-10-01 | **[Code2Video](./01_forward_2d_programmatic_video/manim_and_stem_explainers.md#CV-066)** | ICML 2026 | 01 · 正向 2D | 系统确立“以可渲染代码环境为中心”的 Code2Video 生成范式与多智能体视觉反馈闭环 |
| 8 | 2026-02-12 | **[Code2Worlds](./02_forward_3d_simulation_and_games/procedural_4d_scenes_and_physics_code.md#CV-095)** | ICML 2026 | 02 · 正向 3D/4D | 面向物理接地 4D 动态世界代码合成，解决多尺度上下文纠缠与长程物理动力学编排难题 |
| 9 | 2026-06-16 | **[Video2Code](./05_inverse_video_to_code_and_real2sim/video_to_code_and_program_recovery.md#CV-149)** | EMNLP 2026 | 05 · 逆向转代码 | 通过动作感知回看精准捕捉状态-动作-状态跳变，从交互录屏视频恢复完整可交互网页代码 |
| 10 | 2026-08-26 | **[RefineCut](./04_programmatic_video_editing_and_vfx/agentic_nle_and_timeline_editing.md#CV-180)** | EMNLP 2026 | 04 · 程序化剪辑 | 用确定性约束账本验证器驱动补丁式时间线规划蒸馏与自进化，8B 开源规划器闭环媲美前沿教师 |
| 11 | 2026-08-26 | **[Code World Model (CWM)](./03_proxy_and_code_world_models/code_world_models_and_stateful_engines.md#CV-181)** | arXiv | 03 · 代码世界模型 | 正式提出“编码智能体即世界大脑”，以可执行程序维护持久世界规则与状态演化，神经模型专注观测渲染 |
| 12 | 2026-10-20 | **[Matrix-Game 4.0](./03_proxy_and_code_world_models/generative_renderers_and_appearance_memory.md#CV-242)** | arXiv | 03 · 实时渲染器 | 将轻量游戏引擎可执行底座与低时延因果视频模型分离耦合，迈向实时可玩持久世界系统 |
| 13 | 2026-11-26 | **[VideoCoS](./06_code_driven_video_reasoning_and_self_play/executable_world_self_play.md#CV-314)** | arXiv | 06 · 双向自博弈 | 提出统一读写世界状态公式：推理即状态查询、生成即状态编辑，系统界定可执行世界状态的增益边界 |
| 14 | 2026-11-30 | **[CodingDINO](./05_inverse_video_to_code_and_real2sim/video_to_code_and_program_recovery.md#CV-339)** | arXiv | 05 · 逆向转代码 | 以代理式强化学习将图像与视频通用表征为可检查、可编辑的可执行程序，打通视觉表征与代码空间 |
| 15 | 2026-12-01 | **[Code World Models Survey](./07_benchmarks_and_surveys/surveys_and_position_papers.md#CV-349)** | arXiv | 07 · 基准与综述 | 系统抽象代码在世界模型中的六大职责分工，成为 2026 年末代码世界模型浪潮的权威框架综述 |

---

## 跨轴横切专题速查

除按交互方向划分的 7 大主目录外，本库对四项横贯所有分支的核心技术共性建立了精确到单篇锚点的跨轴索引：

| 跨轴专题 | 覆盖规模 | 核心技术特征 | 直达索引表 |
|:---|---:|:---|:---|
| **后训练强化学习与执行验证蒸馏（`cross_posttraining_rl`）** | **41 篇** | 渲染感知 GRPO / RLOO / GRPB、特权代码自蒸馏（OPSD）、验证器回放蒸馏与代码表征 RL | [查看全量 41 篇索引表 →](./00_taxonomy_and_evolution.md#cross-posttraining-rl) |
| **Agent Harness、RSI 自进化、技能库与缓存（`cross_harness_and_rsi`）** | **61 篇** | 通用编码智能体视觉底座、结构化视频 JSON/语料编译、无标注视频自进化 Harness、技能沉淀与帧缓存 | [查看全量 61 篇索引表 →](./00_taxonomy_and_evolution.md#cross-harness-and-rsi) |
| **实时流式交互代码驱动渲染与特效（`cross_realtime_streaming`）** | **49 篇** | 少步因果蒸馏神经渲染器、多粒度代理适配、实时消费级 GPU 1080p 可玩世界与实时 AR/Live-Coding 着色器 | [查看全量 49 篇索引表 →](./00_taxonomy_and_evolution.md#cross-realtime-streaming) |
| **方法论文内嵌评测基准（`cross_benchmarks_in_method_papers`）** | **97 篇** | 主归属在 01–06 分支但同步发布高价值评测集的论文，与 Folder 07 的 95 篇独立基准/综述汇合检索 | [前往 07 分支总览查看 →](./07_benchmarks_and_surveys/README.md) |

---

## BibTeX 引用

如果本论文库对你的研究或工程有所帮助，欢迎引用：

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

## Star History 与开源双协议

- **社区共建**：欢迎通过 [CONTRIBUTING.md](./CONTRIBUTING.md) 提交新论文或代码链接补全，并在本地运行 `python3 scripts/audit_repo.py` 完成自动化校验。
- **开源双协议（Dual License）**：
  - 文档、分类体系、论文精读笔记与结构化数据（`*.md`, `data/*.json`, `data/*.csv`）采用 **[CC-BY-4.0](./LICENSE)** 协议发布；
  - 自动化校验脚本与 CI 工作流代码（`scripts/*`, `.github/*`）采用 **[MIT](./LICENSE)** 协议发布。
- **Star History**：如果本项目为你节省了检索与调研时间，欢迎点亮 Star 关注后续持续更新。

[![Star History Chart](https://api.star-history.com/svg?repos=xzhxjc/Awesome-Code-Video-Papers&type=Date)](https://star-history.com/#xzhxjc/Awesome-Code-Video-Papers&Date)
