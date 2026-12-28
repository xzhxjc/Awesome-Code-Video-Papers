#!/usr/bin/env python3
"""Build static JSON data bundle and downloadable datasets for the GitHub Pages site.

Reads:
  - data/papers_master.json
  - data/taxonomy_proposal.json
  - data/excluded_borderline.json
  - All 25 thematic Markdown subfiles (extracting 4-part deep-dive reviews)

Writes:
  - docs/data/site_data.json
  - docs/downloads/papers_master.json
  - docs/downloads/papers_master.csv
  - docs/downloads/excluded_borderline.json
  - docs/.nojekyll
"""

from __future__ import annotations

import json
import re
import shutil
import sys
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

REPO_ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = REPO_ROOT / "data"
DOCS_DIR = REPO_ROOT / "docs"

NON_PEER_REVIEWED_VENUES = {
    "arXiv",
    "Technical Report",
    "Preprint (Survey)",
    "arXiv Preprint",
}

TOP_15_MILESTONES = [
    ("CV-001", "Modular data-driven motion-clip grammar launching the declarative data-video lineage."),
    ("CV-012", "Pioneered LLM-synthesized Python visual programs decoupling perception from reasoning."),
    ("CV-015", "Inverted pixel motion graphics into SVG motion programs with programmatic transform APIs."),
    ("CV-020", "First training-free LLM-to-Blender physics proxy pipeline guiding video diffusion."),
    ("CV-030", "Coupled single-image rigid-body simulation proxies with I2V diffusion for physical plausibility."),
    ("CV-039", "Multi-agent Manim synthesis and self-debugging for long-horizon STEM theorem videos."),
    ("CV-066", "Formalized the code-centric Code2Video paradigm with multi-agent visual feedback loops."),
    ("CV-095", "Physics-grounded 4D dynamic world code synthesis tackling long-horizon dynamics."),
    ("CV-149", "Action-aware lookback capturing state-action-state transitions to recover web code from video."),
    ("CV-180", "Deterministic constraint-ledger verification for patch-based timeline planning & open-weight RL."),
    ("CV-181", "Defined Coding Agent as World Brain: persistent executable state/rules paired with neural rendering."),
    ("CV-242", "Decoupled lightweight game-engine state core from low-latency causal video rendering."),
    ("CV-314", "Unified read/write world-state formulation where reasoning queries and generation edits state."),
    ("CV-339", "Agentic RL representing both images and videos as inspectable, editable executable programs."),
    ("CV-349", "Synthesized six functional roles of code in world models across the late-2026 CWM wave."),
]

FOLDER_META = {
    "01_forward_2d_programmatic_video": {
        "short_en": "01. Forward 2D",
        "name_en": "Forward 2D Programmatic Video",
        "name_zh": "01. 正向 2D 程序化视频",
        "axis_badge": "Code → 2D Video",
        "color": "#2563EB",
        "desc_en": "Manim STEM explainers, declarative data-video grammars, parametric SVG/Lottie motion graphics, and interactive web animations.",
        "desc_zh": "Manim 科教讲解、声明式数据视频文法、参数化 SVG/Lottie 矢量动效与交互式网页动画。",
    },
    "02_forward_3d_simulation_and_games": {
        "short_en": "02. Forward 3D/4D",
        "name_en": "Forward 3D/4D Simulation & Games",
        "name_zh": "02. 正向 3D/4D 仿真、制片与游戏",
        "axis_badge": "Code → 3D/4D Engine",
        "color": "#7C3AED",
        "desc_en": "Executable Blender/Genesis/MuJoCo 4D physics scenes, multi-agent virtual cinematography, and end-to-end playable game synthesis.",
        "desc_zh": "Blender/Genesis/MuJoCo 可执行 4D 物理场景、多智能体虚拟制片与端到端可玩游戏构建。",
    },
    "03_proxy_and_code_world_models": {
        "short_en": "03. Hybrid CWMs",
        "name_en": "Hybrid Code-Proxy-Video & CWMs",
        "name_zh": "03. 混合代理与代码世界模型 (CWM)",
        "axis_badge": "Code → Proxy → Video",
        "color": "#0891B2",
        "desc_en": "Code World Models decoupling executable world brains from streaming generative renderers, revisit appearance memory, and domain CWMs.",
        "desc_zh": "以可执行代码充当世界大脑、视频模型充当实时生成式渲染器的混合代理与重访外观记忆体系。",
    },
    "04_programmatic_video_editing_and_vfx": {
        "short_en": "04. Editing & VFX",
        "name_en": "Programmatic Video Editing & VFX",
        "name_zh": "04. 程序化视频剪辑与 VFX",
        "axis_badge": "Video + Code → Edit",
        "color": "#D97706",
        "desc_en": "Agentic NLE timeline editing, RL patch planners, reusable ad project compilers, procedural VFX trees, and live-coded shaders.",
        "desc_zh": "多智能体与 RL 非线性剪辑时间线、可复用工程编译、跨引擎特效树与实时着色器编程。",
    },
    "05_inverse_video_to_code_and_real2sim": {
        "short_en": "05. Inverse & Real2Sim",
        "name_en": "Inverse Video-to-Code & Real2Sim",
        "name_zh": "05. 逆向视频转代码与 Real2Sim",
        "axis_badge": "Video → Code / Sim",
        "color": "#059669",
        "desc_en": "De-rendering interaction videos into web/CAD/visual programs, agentic 4D physical Real2Sim, and visual game rule induction.",
        "desc_zh": "从交互录屏反推网页/CAD/视觉程序、单目与具身 Agentic Real2Sim 及视觉游戏规则归纳。",
    },
    "06_code_driven_video_reasoning_and_self_play": {
        "short_en": "06. Reasoning & Self-Play",
        "name_en": "Bidirectional Reasoning, Self-Play & Emerging",
        "name_zh": "06. 双向视频推理、自博弈与前沿",
        "axis_badge": "Video ↔ Code",
        "color": "#DB2777",
        "desc_en": "Visual programming VideoQA, terminal coding agents & harness RSI, executable-world counterfactual self-play, and emerging paradigms.",
        "desc_zh": "视频视觉编程、终端编码智能体与 Harness RSI、可执行世界反事实自博弈及新兴蓝海范式。",
    },
    "07_benchmarks_and_surveys": {
        "short_en": "07. Benchmarks & Surveys",
        "name_en": "Cross-Cutting Benchmarks & Surveys",
        "name_zh": "07. 跨轴评测基准与综述",
        "axis_badge": "Eval & Taxonomy",
        "color": "#475569",
        "desc_en": "Diagnostic benchmarks across 2D/3D/proxy/editing/inverse axes, verifiable runtime evaluators, and authoritative field surveys.",
        "desc_zh": "覆盖 2D/3D/代理/剪辑/逆向全维度的解耦诊断基准、运行时状态断言评测器与权威领域综述。",
    },
}

CROSS_TAG_META = {
    "cross_posttraining_rl": {
        "label_en": "Post-Training RL & Distillation",
        "label_zh": "后训练 RL 与执行验证蒸馏",
        "short_en": "Post-Training RL",
        "desc_en": "Render-aware GRPO / RLOO / GRPB, privileged-code self-distillation (OPSD), and verifier-grounded RL.",
        "desc_zh": "渲染感知 GRPO / RLOO / GRPB、特权代码自蒸馏（OPSD）与验证器回放强化学习。",
    },
    "cross_harness_and_rsi": {
        "label_en": "Agent Harness, RSI & Caching",
        "label_zh": "Agent Harness、RSI 与缓存",
        "short_en": "Harness & RSI",
        "desc_en": "Visual coding harnesses, recursive self-improvement (RSI), skill distillation, and frame-reuse compilers.",
        "desc_zh": "通用编码智能体视觉底座、递归自进化（RSI）、技能沉淀与精确帧复用编译器。",
    },
    "cross_realtime_streaming": {
        "label_en": "Real-Time Streaming Renderers",
        "label_zh": "实时流式代码渲染与特效",
        "short_en": "Real-Time Streaming",
        "desc_en": "Few-step causal streaming neural renderers, persistent revisit memory, and live-coded shaders.",
        "desc_zh": "少步因果流式神经渲染器、持久重访外观记忆与实时 AR/Live-Coding 着色器。",
    },
    "cross_benchmarks_in_method_papers": {
        "label_en": "Method-Embedded Benchmarks",
        "label_zh": "方法论文内嵌评测基准",
        "short_en": "Embedded Benchmarks",
        "desc_en": "Method papers in Folders 01-06 releasing reusable benchmarks and structured datasets.",
        "desc_zh": "主归属在 01–06 分支但同步发布高价值评测基准与大规模数据集的方法论文。",
    },
}


def parse_subfile_entries(md_path: Path) -> dict[str, dict[str, str]]:
    """Extract Pain Point, Core Method & Insight, and Key Results for each CV-xxx anchor."""
    text = md_path.read_text(encoding="utf-8")
    anchor_re = re.compile(r'<a\s+id="(CV-\d+)"\s*>\s*</a>')
    matches = list(anchor_re.finditer(text))
    entries: dict[str, dict[str, str]] = {}

    for idx, m in enumerate(matches):
        pid = m.group(1)
        start = m.end()
        end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
        block = text[start:end]

        pain = ""
        method = ""
        results = ""
        for line in block.splitlines():
            s = line.strip()
            if s.startswith("- **Pain Point**:"):
                pain = s.split(":", 1)[1].strip()
            elif s.startswith("- **Core Method & Insight**:"):
                method = s.split(":", 1)[1].strip()
            elif s.startswith("- **Key Results & Positioning**:"):
                results = s.split(":", 1)[1].strip()

        entries[pid] = {
            "pain_point": pain,
            "core_method": method,
            "key_results": results,
        }
    return entries


def is_peer_reviewed(venue: str) -> bool:
    v = (venue or "").strip()
    if not v or v in NON_PEER_REVIEWED_VENUES:
        return False
    return True


def build_site_data() -> None:
    master = json.loads((DATA_DIR / "papers_master.json").read_text(encoding="utf-8"))
    taxonomy = json.loads((DATA_DIR / "taxonomy_proposal.json").read_text(encoding="utf-8"))
    excluded = json.loads((DATA_DIR / "excluded_borderline.json").read_text(encoding="utf-8"))

    papers_raw: list[dict[str, Any]] = master["papers"]

    # Extract 4-part deep dives from all 25 subfiles
    deep_dives: dict[str, dict[str, str]] = {}
    subfile_titles: dict[str, str] = {}
    for folder_obj in taxonomy["folders"]:
        folder_name = folder_obj["folder"]
        for sf in folder_obj["sub_files"]:
            sf_file = sf["file"]
            subfile_titles[f"{folder_name}/{sf_file}"] = sf["title"]
            md_path = REPO_ROOT / folder_name / sf_file
            if not md_path.exists():
                raise FileNotFoundError(f"Missing subfile: {md_path}")
            parsed = parse_subfile_entries(md_path)
            for pid, info in parsed.items():
                deep_dives[pid] = info

    missing_dd = [p["paper_id"] for p in papers_raw if p["paper_id"] not in deep_dives]
    if missing_dd:
        raise RuntimeError(f"Missing deep-dive entries for {len(missing_dd)} papers: {missing_dd[:10]}")

    empty_dd = [
        pid
        for pid, info in deep_dives.items()
        if not info["pain_point"] or not info["core_method"] or not info["key_results"]
    ]
    if empty_dd:
        raise RuntimeError(f"Incomplete deep-dive bullets for {len(empty_dd)} papers: {empty_dd[:10]}")

    # Build compact paper records & live statistics
    year_counts: Counter[str] = Counter()
    monthly_2026: Counter[str] = Counter()
    folder_counts: Counter[str] = Counter()
    subfile_counts: Counter[str] = Counter()
    cross_counts: Counter[str] = Counter()

    papers_out: list[dict[str, Any]] = []
    peer_count = 0
    code_count = 0
    arxiv_count = 0
    q4_2026_count = 0

    for p in papers_raw:
        pid = p["paper_id"]
        date_str = str(p.get("date", ""))
        year = date_str[:4] if len(date_str) >= 4 else ""
        if year:
            year_counts[year] += 1
        if date_str.startswith("2026-") and len(date_str) >= 7:
            monthly_2026[date_str[:7]] += 1
            if date_str >= "2026-10-01":
                q4_2026_count += 1

        folder = p["primary_folder"]
        subfile = p["primary_file"]
        folder_counts[folder] += 1
        subfile_counts[f"{folder}/{subfile}"] += 1

        pr = is_peer_reviewed(p.get("venue", ""))
        if pr:
            peer_count += 1
        has_code = bool(p.get("code_or_project_url"))
        if has_code:
            code_count += 1
        if p.get("arxiv_id"):
            arxiv_count += 1

        cross_tags = [c for c in (p.get("cross_refs") or []) if c in CROSS_TAG_META]
        for ct in cross_tags:
            cross_counts[ct] += 1

        dd = deep_dives[pid]
        papers_out.append(
            {
                "id": pid,
                "title": p["title"],
                "short": p.get("short_name", p["title"]),
                "date": date_str,
                "year": int(year) if year.isdigit() else 0,
                "authors": p.get("authors") or [],
                "venue": p.get("venue") or "arXiv",
                "peer_reviewed": pr,
                "arxiv_id": p.get("arxiv_id") or "",
                "canonical_id": p.get("canonical_id") or "",
                "url": p.get("url") or "",
                "code": p.get("code_or_project_url") or "",
                "medium": p.get("code_medium") or "",
                "direction": p.get("interaction_direction") or "",
                "folder": folder,
                "subfile": subfile,
                "subfile_title": subfile_titles.get(f"{folder}/{subfile}", subfile),
                "cross_tags": cross_tags,
                "pain": dd["pain_point"],
                "method": dd["core_method"],
                "results": dd["key_results"],
                "abstract": (p.get("abstract") or "").strip(),
            }
        )

    # Sort default newest first by (date desc, numeric CV id desc)
    def id_num(s: str) -> int:
        m = re.search(r"(\d+)$", s)
        return int(m.group(1)) if m else 0

    papers_out.sort(key=lambda x: (x["date"], id_num(x["id"])), reverse=True)

    # Folders structure for taxonomy cards
    folders_out: list[dict[str, Any]] = []
    for folder_obj in taxonomy["folders"]:
        fname = folder_obj["folder"]
        fmeta = FOLDER_META[fname]
        sfs = []
        for sf in folder_obj["sub_files"]:
            skey = f"{fname}/{sf['file']}"
            sfs.append(
                {
                    "file": sf["file"],
                    "title": sf["title"],
                    "count": subfile_counts[skey],
                    "year_range": sf.get("year_range", ""),
                    "rationale": sf.get("rationale", ""),
                }
            )
        folders_out.append(
            {
                "id": fname,
                "short_en": fmeta["short_en"],
                "name_en": fmeta["name_en"],
                "name_zh": fmeta["name_zh"],
                "axis_badge": fmeta["axis_badge"],
                "color": fmeta["color"],
                "desc_en": fmeta["desc_en"],
                "desc_zh": fmeta["desc_zh"],
                "count": folder_counts[fname],
                "subfiles": sfs,
            }
        )

    # Cross-cutting hubs
    cross_out = []
    for tag, meta in CROSS_TAG_META.items():
        cross_out.append(
            {
                "id": tag,
                "count": cross_counts[tag],
                **meta,
            }
        )

    # Years sorted ascending
    years_sorted = sorted(year_counts.keys())
    year_series = [{"year": y, "count": year_counts[y]} for y in years_sorted]

    # Monthly 2026 series Jan..Dec
    month_names = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    monthly_series = []
    for m_idx in range(1, 13):
        key = f"2026-{m_idx:02d}"
        monthly_series.append(
            {
                "month": key,
                "label": month_names[m_idx - 1],
                "count": monthly_2026.get(key, 0),
                "is_q4": m_idx >= 10,
            }
        )

    # Milestones
    by_id = {p["id"]: p for p in papers_out}
    milestones_out = []
    for rank, (pid, summary) in enumerate(TOP_15_MILESTONES, start=1):
        p = by_id[pid]
        milestones_out.append(
            {
                "rank": rank,
                "id": pid,
                "short": p["short"],
                "title": p["title"],
                "date": p["date"],
                "venue": p["venue"],
                "folder": p["folder"],
                "summary": summary,
            }
        )

    all_dates = [p["date"] for p in papers_out if p["date"]]
    site_data = {
        "generated_cutoff": master.get("generated_date", "2026-12-28"),
        "date_min": min(all_dates),
        "date_max": max(all_dates),
        "stats": {
            "total_papers": len(papers_out),
            "arxiv_papers": arxiv_count,
            "non_arxiv_papers": len(papers_out) - arxiv_count,
            "peer_reviewed": peer_count,
            "with_code": code_count,
            "code_pct": round(100.0 * code_count / len(papers_out), 1),
            "excluded_borderline": excluded.get("total_excluded", len(excluded.get("excluded_papers", []))),
            "folders": len(folders_out),
            "subfiles": sum(len(f["subfiles"]) for f in folders_out),
            "q4_2026": q4_2026_count,
            "q4_2026_pct": round(100.0 * q4_2026_count / len(papers_out), 1),
            "papers_2026": year_counts.get("2026", 0),
            "papers_2026_pct": round(100.0 * year_counts.get("2026", 0) / len(papers_out), 1),
        },
        "year_series": year_series,
        "monthly_2026": monthly_series,
        "folders": folders_out,
        "cross_tags": cross_out,
        "milestones": milestones_out,
        "papers": papers_out,
    }

    (DOCS_DIR / "data").mkdir(parents=True, exist_ok=True)
    (DOCS_DIR / "downloads").mkdir(parents=True, exist_ok=True)
    (DOCS_DIR / ".nojekyll").write_text("", encoding="utf-8")

    out_json = DOCS_DIR / "data" / "site_data.json"
    out_json.write_text(
        json.dumps(site_data, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )

    # Copy downloadable raw datasets into docs/downloads/
    for fname in ("papers_master.json", "papers_master.csv", "excluded_borderline.json"):
        shutil.copy2(DATA_DIR / fname, DOCS_DIR / "downloads" / fname)

    size_kb = out_json.stat().st_size / 1024.0
    print(
        f"[OK] Built {out_json.relative_to(REPO_ROOT)} ({size_kb:.1f} KB) | "
        f"papers={len(papers_out)} | deep_dives={len(deep_dives)} | "
        f"code={code_count} ({site_data['stats']['code_pct']}%) | "
        f"peer_reviewed={peer_count} | excluded={site_data['stats']['excluded_borderline']}"
    )


if __name__ == "__main__":
    try:
        build_site_data()
    except Exception as exc:
        print(f"[ERROR] {exc}", file=sys.stderr)
        sys.exit(1)
