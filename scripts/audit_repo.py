#!/usr/bin/env python3
"""Automated repository integrity, schema, link, and arXiv verification CLI
for Awesome_Code_Video_Papers.

Default mode (no network flags) runs offline Checks 1-7 for CI:
  1. JSON <-> CSV parity, uniqueness, borderline disjointness, taxonomy & gap parity
  2. Immutability & (date, paper_id) ascending sort invariants (plus --baseline-json)
  3. Markdown <-> Master bijection, 4-bullet format & ordering across 25 subfiles
  4. Folder READMEs, 00_taxonomy_and_evolution.md & Folder 07 Parts 1-3 coverage
  5. Zero broken relative links & HTML/heading anchors; zero escaping paths
  6. Mermaid syntax guard (valid header, zero HTML tags, quoted node parens)
  7. Quality, language policy, context-aware stale-count, LF & privacy hygiene

Optional network flags:
  --check-arxiv   Batch-verify all arXiv IDs via export.arxiv.org/api/query
  --check-links   Verify HTTP liveness of all url and code_or_project_url entries
"""

from __future__ import annotations

import argparse
import concurrent.futures
import csv
import glob
import json
import os
import re
import ssl
import sys
import time
import unicodedata
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any

try:
    import certifi  # type: ignore
except ImportError:  # pragma: no cover
    certifi = None


VALID_INTERACTION_DIRECTIONS = {
    "Forward Code->Video (2D)",
    "Forward Code->Video (3D/Sim/Game)",
    "Hybrid Code->Proxy->Video",
    "Programmatic Video Editing & VFX",
    "Inverse Video->Code",
    "Bidirectional / Video<->Code Reasoning",
    "Cross-Cutting (Survey / Benchmark)",
}

VALID_FOLDERS = {
    "01_forward_2d_programmatic_video",
    "02_forward_3d_simulation_and_games",
    "03_proxy_and_code_world_models",
    "04_programmatic_video_editing_and_vfx",
    "05_inverse_video_to_code_and_real2sim",
    "06_code_driven_video_reasoning_and_self_play",
    "07_benchmarks_and_surveys",
}

VALID_CROSS_TAGS = {
    "cross_posttraining_rl",
    "cross_harness_and_rsi",
    "cross_realtime_streaming",
    "cross_benchmarks_in_method_papers",
}

EXPECTED_CSV_COLUMNS = [
    "paper_id",
    "canonical_id",
    "arxiv_id",
    "date",
    "short_name",
    "title",
    "authors",
    "venue",
    "interaction_direction",
    "code_medium",
    "primary_folder",
    "primary_file",
    "cross_refs",
    "url",
    "code_or_project_url",
    "verified",
    "sources",
    "abstract",
]

NON_PEER_REVIEWED_VENUES = {
    "arXiv",
    "Technical Report",
    "Preprint (Survey)",
    "arXiv Preprint",
}

MERMAID_KEYWORDS = {
    "flowchart",
    "graph",
    "sequenceDiagram",
    "classDiagram",
    "stateDiagram",
    "stateDiagram-v2",
    "erDiagram",
    "journey",
    "gantt",
    "pie",
    "quadrantChart",
    "requirementDiagram",
    "gitGraph",
    "mindmap",
    "timeline",
    "zenuml",
    "sankey-beta",
    "xychart-beta",
    "block-beta",
}

HISTORICAL_STALE_CANDIDATES = (449, 418, 424, 242)

BROWSER_USER_AGENT = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36"
)


def make_ssl_context() -> ssl.SSLContext:
    if certifi is not None:
        return ssl.create_default_context(cafile=certifi.where())
    return ssl.create_default_context()


def normalize_title(title: str) -> str:
    """Normalize paper titles for deduplication and API comparison."""
    s = unicodedata.normalize("NFKC", title or "")
    for dash in ("\u2010", "\u2011", "\u2012", "\u2013", "\u2014", "\u2015", "\u2212"):
        s = s.replace(dash, "-")
    s = s.replace("\u2018", "'").replace("\u2019", "'")
    s = s.replace("\u201c", '"').replace("\u201d", '"')
    # Strip common LaTeX wrappers and math delimiters
    s = re.sub(r"\\(?:emph|textbf|textit|textrm|text|mathrm|mathbf)\{([^{}]*)\}", r"\1", s)
    s = re.sub(r"\\[`'^\"~=.uvHtcdb]\{?([A-Za-z])\}?", r"\1", s)
    s = s.replace("$", "")
    s = s.replace("{", "").replace("}", "")
    s = re.sub(r"\s+", " ", s).strip().lower()
    return s


def paper_id_num(paper_id: str) -> int:
    m = re.fullmatch(r"CV-(\d+)", paper_id or "")
    if not m:
        return -1
    return int(m.group(1))


def is_cjk_char(ch: str) -> bool:
    code = ord(ch)
    return (
        0x4E00 <= code <= 0x9FFF
        or 0x3400 <= code <= 0x4DBF
        or 0x20000 <= code <= 0x2A6DF
        or 0xF900 <= code <= 0xFAFF
    )


def find_cjk_or_fullwidth(text: str) -> list[str]:
    hits: list[str] = []
    fullwidth_punct = set("，。、；：（）【】《》「」『』！？“”‘’")
    for ch in text:
        if is_cjk_char(ch) or ch in fullwidth_punct:
            hits.append(ch)
    return hits


def strip_fenced_and_inline_code(md_text: str) -> str:
    """Replace fenced code blocks and inline code spans with spaces while keeping line count."""
    lines = md_text.splitlines()
    out_lines: list[str] = []
    in_fence = False
    fence_char = ""
    fence_len = 0
    for line in lines:
        stripped = line.lstrip()
        m = re.match(r"^(`{3,}|~{3,})", stripped)
        if m:
            tok = m.group(1)
            if not in_fence:
                in_fence = True
                fence_char = tok[0]
                fence_len = len(tok)
                out_lines.append("")
                continue
            elif tok[0] == fence_char and len(tok) >= fence_len and stripped[len(tok):].strip() == "":
                in_fence = False
                out_lines.append("")
                continue
        if in_fence:
            out_lines.append("")
        else:
            # Strip inline code spans `...`
            cleaned = re.sub(r"`[^`]*`", "", line)
            out_lines.append(cleaned)
    return "\n".join(out_lines)


def github_heading_slug(raw_heading: str) -> str:
    """Compute GitHub-style heading anchor slug."""
    s = raw_heading.strip()
    # Remove trailing closing hashes
    s = re.sub(r"\s+#+\s*$", "", s)
    # Replace markdown links [label](url) -> label
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    # Remove emphasis/code markers
    s = s.replace("`", "").replace("*", "").replace("_", "")
    # Remove HTML tags
    s = re.sub(r"<[^>]+>", "", s)
    s = s.strip().lower()
    # GitHub strips punctuation except hyphen, space, and word chars (including Unicode letters/digits)
    buf: list[str] = []
    for ch in s:
        if ch == " ":
            buf.append("-")
        elif ch == "-" or ch == "_":
            buf.append(ch)
        elif ch.isalnum() or is_cjk_char(ch):
            buf.append(ch)
    return "".join(buf)


def collect_md_anchors(md_path: Path) -> set[str]:
    text = md_path.read_text(encoding="utf-8")
    anchors: set[str] = set()
    # Explicit HTML anchors
    for m in re.finditer(r"""<a\s+(?:[^>]*?\s)?(?:id|name)=["']([^"']+)["']""", text, re.IGNORECASE):
        anchors.add(m.group(1))
    # GitHub heading anchors
    slug_counts: dict[str, int] = {}
    in_fence = False
    for line in text.splitlines():
        s = line.lstrip()
        if s.startswith("```") or s.startswith("~~~"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        hm = re.match(r"^#{1,6}\s+(.+)$", line)
        if hm:
            slug = github_heading_slug(hm.group(1))
            if slug:
                cnt = slug_counts.get(slug, 0)
                if cnt == 0:
                    anchors.add(slug)
                else:
                    anchors.add(f"{slug}-{cnt}")
                slug_counts[slug] = cnt + 1
    return anchors


class AuditRunner:
    def __init__(self, repo_root: Path) -> None:
        self.repo_root = repo_root.resolve()
        self.data_dir = self.repo_root / "data"
        self.results: dict[str, dict[str, Any]] = {}
        self.papers_master: dict[str, Any] = {}
        self.papers: list[dict[str, Any]] = []
        self.papers_by_id: dict[str, dict[str, Any]] = {}
        self.excluded_data: dict[str, Any] = {}
        self.taxonomy_data: dict[str, Any] = {}

    def record(self, check_name: str, errors: list[str], warnings: list[str] | None = None, details: dict[str, Any] | None = None) -> None:
        warnings = warnings or []
        status = "PASS" if not errors else "FAIL"
        self.results[check_name] = {
            "status": status,
            "error_count": len(errors),
            "warning_count": len(warnings),
            "errors": errors,
            "warnings": warnings,
            "details": details or {},
        }

    def load_core_json(self) -> list[str]:
        load_errors: list[str] = []
        pm_path = self.data_dir / "papers_master.json"
        eb_path = self.data_dir / "excluded_borderline.json"
        tp_path = self.data_dir / "taxonomy_proposal.json"

        if not pm_path.exists():
            load_errors.append("Missing data/papers_master.json")
            return load_errors
        self.papers_master = json.loads(pm_path.read_text(encoding="utf-8"))
        self.papers = self.papers_master.get("papers", [])
        self.papers_by_id = {p.get("paper_id", ""): p for p in self.papers}

        if not eb_path.exists():
            load_errors.append("Missing data/excluded_borderline.json")
        else:
            self.excluded_data = json.loads(eb_path.read_text(encoding="utf-8"))

        if not tp_path.exists():
            load_errors.append("Missing data/taxonomy_proposal.json")
        else:
            self.taxonomy_data = json.loads(tp_path.read_text(encoding="utf-8"))
        return load_errors

    # ------------------------------------------------------------------
    # Check 1: JSON <-> CSV Parity & Uniqueness
    # ------------------------------------------------------------------
    def check_1_parity_and_uniqueness(self) -> None:
        errors: list[str] = []
        warnings: list[str] = []

        # Shard files must be absent
        shard_files = sorted(self.data_dir.glob("shard_*.json"))
        if shard_files:
            errors.append(
                "Stale data/shard_*.json files must be removed: "
                + ", ".join(p.name for p in shard_files)
            )

        if not self.papers_master:
            self.record("check_1_parity_uniqueness", ["Cannot run Check 1: papers_master.json not loaded"])
            return

        total_papers = self.papers_master.get("total_papers")
        if total_papers != len(self.papers):
            errors.append(f"papers_master.json total_papers={total_papers} != len(papers)={len(self.papers)}")

        excluded_list = self.excluded_data.get("excluded_papers", []) if self.excluded_data else []
        if self.excluded_data and self.papers_master.get("total_excluded_borderline") != len(excluded_list):
            errors.append(
                f"papers_master.json total_excluded_borderline={self.papers_master.get('total_excluded_borderline')} "
                f"!= len(excluded_papers)={len(excluded_list)}"
            )

        required_keys = set(EXPECTED_CSV_COLUMNS)
        seen_ids: set[str] = set()
        seen_canonical: set[str] = set()
        seen_arxiv: set[str] = set()
        seen_titles: dict[str, str] = {}

        for idx, p in enumerate(self.papers):
            missing_k = required_keys - set(p.keys())
            if missing_k:
                errors.append(f"Paper index {idx} ({p.get('paper_id')}) missing keys: {sorted(missing_k)}")
                continue

            pid = p["paper_id"]
            cid = p["canonical_id"]
            aid = p["arxiv_id"]
            norm_t = normalize_title(p["title"])

            if pid in seen_ids:
                errors.append(f"Duplicate paper_id: {pid}")
            seen_ids.add(pid)

            if cid in seen_canonical:
                errors.append(f"Duplicate canonical_id: {cid} ({pid})")
            seen_canonical.add(cid)

            if aid is not None:
                if re.search(r"v\d+$", aid):
                    errors.append(f"{pid} arxiv_id has version suffix: {aid}")
                if aid in seen_arxiv:
                    errors.append(f"Duplicate arxiv_id: {aid} ({pid})")
                seen_arxiv.add(aid)

            if norm_t in seen_titles:
                errors.append(f"Duplicate normalized title: {pid} vs {seen_titles[norm_t]} ({p['title']})")
            else:
                seen_titles[norm_t] = pid

            if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", p["date"] or ""):
                errors.append(f"{pid} invalid date format: {p['date']!r}")

            if p["interaction_direction"] not in VALID_INTERACTION_DIRECTIONS:
                errors.append(f"{pid} invalid interaction_direction: {p['interaction_direction']!r}")

            if p["primary_folder"] not in VALID_FOLDERS:
                errors.append(f"{pid} invalid primary_folder: {p['primary_folder']!r}")

            if not p["url"] or not str(p["url"]).startswith(("http://", "https://")):
                errors.append(f"{pid} invalid url: {p['url']!r}")

            if p["code_or_project_url"] is not None and not str(p["code_or_project_url"]).startswith(("http://", "https://")):
                errors.append(f"{pid} invalid code_or_project_url: {p['code_or_project_url']!r}")

            if p["verified"] is not True:
                errors.append(f"{pid} verified is not True: {p['verified']!r}")

            for xref in p["cross_refs"]:
                if xref == p["primary_folder"]:
                    errors.append(f"{pid} cross_refs includes its own primary_folder {xref}")
                elif xref not in VALID_FOLDERS and xref not in VALID_CROSS_TAGS:
                    errors.append(f"{pid} invalid cross_ref token: {xref!r}")

        # CSV parity
        csv_path = self.data_dir / "papers_master.csv"
        if not csv_path.exists():
            errors.append("Missing data/papers_master.csv")
        else:
            raw_bytes = csv_path.read_bytes()
            if not raw_bytes.startswith(b"\xef\xbb\xbf"):
                errors.append("data/papers_master.csv does not have UTF-8 BOM (utf-8-sig)")
            with csv_path.open("r", encoding="utf-8-sig", newline="") as f:
                reader = csv.reader(f)
                try:
                    header = next(reader)
                except StopIteration:
                    header = []
                if header != EXPECTED_CSV_COLUMNS:
                    errors.append(f"CSV header mismatch: got {header}, expected {EXPECTED_CSV_COLUMNS}")
                rows = list(reader)
            if len(rows) != len(self.papers):
                errors.append(f"CSV row count {len(rows)} != JSON paper count {len(self.papers)}")
            elif header == EXPECTED_CSV_COLUMNS:
                for p, row in zip(self.papers, rows):
                    row_dict = dict(zip(header, row))
                    expected_row = {
                        "paper_id": p["paper_id"],
                        "canonical_id": p["canonical_id"],
                        "arxiv_id": p["arxiv_id"] or "",
                        "date": p["date"],
                        "short_name": p["short_name"],
                        "title": p["title"],
                        "authors": "; ".join(p["authors"]),
                        "venue": p["venue"],
                        "interaction_direction": p["interaction_direction"],
                        "code_medium": p["code_medium"],
                        "primary_folder": p["primary_folder"],
                        "primary_file": p["primary_file"],
                        "cross_refs": "; ".join(p["cross_refs"]),
                        "url": p["url"],
                        "code_or_project_url": p["code_or_project_url"] or "",
                        "verified": str(p["verified"]),
                        "sources": "; ".join(p["sources"]),
                        "abstract": p["abstract"],
                    }
                    for col in EXPECTED_CSV_COLUMNS:
                        if row_dict[col] != expected_row[col]:
                            errors.append(
                                f"CSV parity mismatch at {p['paper_id']} col={col}: "
                                f"csv={row_dict[col][:80]!r} vs json={expected_row[col][:80]!r}"
                            )
                            break

        # excluded_borderline.json disjointness & counts
        if self.excluded_data:
            total_exc = self.excluded_data.get("total_excluded")
            if total_exc != len(excluded_list):
                errors.append(f"excluded_borderline total_excluded={total_exc} != len={len(excluded_list)}")
            cat_counts = self.excluded_data.get("category_counts", {})
            if sum(cat_counts.values()) != len(excluded_list):
                errors.append(
                    f"excluded_borderline sum(category_counts)={sum(cat_counts.values())} != len={len(excluded_list)}"
                )
            actual_cat = Counter(e.get("exclusion_category") for e in excluded_list)
            if dict(actual_cat) != cat_counts:
                errors.append(f"excluded_borderline category_counts mismatch: {dict(actual_cat)} vs {cat_counts}")

            for e in excluded_list:
                ecid = e.get("canonical_id")
                eaid = e.get("arxiv_id")
                et = normalize_title(e.get("title", ""))
                if ecid and ecid in seen_canonical:
                    errors.append(f"Borderline overlap on canonical_id: {ecid}")
                if eaid and eaid in seen_arxiv:
                    errors.append(f"Borderline overlap on arxiv_id: {eaid}")
                if et and et in seen_titles:
                    errors.append(f"Borderline overlap on normalized title: {e.get('title')} (matches {seen_titles[et]})")

        # taxonomy_proposal.json parity
        if self.taxonomy_data:
            stats = self.taxonomy_data.get("stats", {})
            exp_arxiv = sum(1 for p in self.papers if p.get("arxiv_id"))
            exp_non_arxiv = len(self.papers) - exp_arxiv
            exp_peer = sum(1 for p in self.papers if p.get("venue") not in NON_PEER_REVIEWED_VENUES)
            exp_code = sum(1 for p in self.papers if p.get("code_or_project_url"))
            exp_years = dict(sorted(Counter(p["date"][:4] for p in self.papers).items()))
            exp_dirs = dict(Counter(p["interaction_direction"] for p in self.papers))

            stat_checks = [
                ("total_verified_included", len(self.papers)),
                ("total_excluded_borderline", len(excluded_list)),
                ("arxiv_verified_count", exp_arxiv),
                ("non_arxiv_verified_count", exp_non_arxiv),
                ("peer_reviewed_venue_count", exp_peer),
                ("code_or_project_url_count", exp_code),
            ]
            for k, exp_v in stat_checks:
                if stats.get(k) != exp_v:
                    errors.append(f"taxonomy_proposal stats.{k}={stats.get(k)} != expected {exp_v}")

            if stats.get("year_distribution") != exp_years:
                errors.append(
                    f"taxonomy_proposal stats.year_distribution={stats.get('year_distribution')} != {exp_years}"
                )
            if stats.get("interaction_direction_distribution") != exp_dirs:
                errors.append(
                    f"taxonomy_proposal stats.interaction_direction_distribution={stats.get('interaction_direction_distribution')} != {exp_dirs}"
                )

            folders = self.taxonomy_data.get("folders", [])
            if stats.get("num_top_level_folders") != len(folders):
                errors.append(f"taxonomy_proposal num_top_level_folders={stats.get('num_top_level_folders')} != {len(folders)}")
            total_sf = sum(len(f.get("sub_files", [])) for f in folders)
            if stats.get("num_sub_files") != total_sf:
                errors.append(f"taxonomy_proposal num_sub_files={stats.get('num_sub_files')} != {total_sf}")

            for fld in folders:
                fname = fld.get("folder")
                fpapers = [p for p in self.papers if p["primary_folder"] == fname]
                if fld.get("paper_count") != len(fpapers):
                    errors.append(f"taxonomy_proposal folder {fname} paper_count={fld.get('paper_count')} != {len(fpapers)}")
                subfiles = fld.get("sub_files", [])
                if fld.get("sub_file_count") != len(subfiles):
                    errors.append(f"taxonomy_proposal folder {fname} sub_file_count={fld.get('sub_file_count')} != {len(subfiles)}")
                for sf in subfiles:
                    sf_name = sf.get("file")
                    sf_papers = [p for p in fpapers if p["primary_file"] == sf_name]
                    if sf.get("paper_count") != len(sf_papers):
                        errors.append(
                            f"taxonomy_proposal subfile {fname}/{sf_name} paper_count={sf.get('paper_count')} != {len(sf_papers)}"
                        )
                    if sf_papers:
                        yrs = sorted(p["date"][:4] for p in sf_papers)
                        min_y, max_y = yrs[0], yrs[-1]
                        valid_ranges = {f"{min_y}-{max_y}"}
                        if min_y == max_y:
                            valid_ranges.add(min_y)
                        if sf.get("year_range") not in valid_ranges:
                            errors.append(
                                f"taxonomy_proposal subfile {fname}/{sf_name} year_range={sf.get('year_range')!r} "
                                f"not in {sorted(valid_ranges)}"
                            )

            ccs = self.taxonomy_data.get("cross_cutting_summaries", {})
            for tag in VALID_CROSS_TAGS:
                actual_cnt = sum(1 for p in self.papers if tag in p["cross_refs"])
                recorded = ccs.get(tag, {}).get("paper_count")
                if recorded != actual_cnt:
                    errors.append(f"taxonomy_proposal cross_cutting_summaries.{tag}.paper_count={recorded} != {actual_cnt}")
            fxl = ccs.get("folder_cross_links", {})
            for fld_name in VALID_FOLDERS:
                actual_cnt = sum(1 for p in self.papers if fld_name in p["cross_refs"])
                if fxl.get(fld_name) != actual_cnt:
                    errors.append(f"taxonomy_proposal folder_cross_links.{fld_name}={fxl.get(fld_name)} != {actual_cnt}")

        # gap_additions.json & gap_additions_v2.json parity
        ga_path = self.data_dir / "gap_additions.json"
        if ga_path.exists():
            ga = json.loads(ga_path.read_text(encoding="utf-8"))
            ga_adds = ga.get("additions", [])
            if ga.get("total_verified_additions") != len(ga_adds):
                errors.append(f"gap_additions.json total_verified_additions={ga.get('total_verified_additions')} != {len(ga_adds)}")

        ga2_path = self.data_dir / "gap_additions_v2.json"
        if ga2_path.exists():
            ga2 = json.loads(ga2_path.read_text(encoding="utf-8"))
            adds2 = ga2.get("additions", [])
            if "gap_additions_v2_merged" in self.papers_master:
                if self.papers_master["gap_additions_v2_merged"] != len(adds2):
                    errors.append(
                        f"papers_master.gap_additions_v2_merged={self.papers_master['gap_additions_v2_merged']} "
                        f"!= len(gap_additions_v2.additions)={len(adds2)}"
                    )
            for item in adds2:
                pid = item.get("paper_id")
                cid = item.get("canonical_id")
                if pid not in self.papers_by_id:
                    errors.append(f"gap_additions_v2 paper_id {pid} missing from papers_master.json")
                elif cid and self.papers_by_id[pid]["canonical_id"] != cid:
                    errors.append(
                        f"gap_additions_v2 canonical_id mismatch for {pid}: {cid} vs {self.papers_by_id[pid]['canonical_id']}"
                    )
            if "by_route" in ga2 and isinstance(ga2["by_route"], dict):
                route_counts = Counter(item.get("route") for item in adds2 if item.get("route"))
                for r_k, r_v in ga2["by_route"].items():
                    if r_k in route_counts and route_counts[r_k] != r_v:
                        errors.append(f"gap_additions_v2 by_route[{r_k}]={r_v} != actual {route_counts[r_k]}")
                if sum(ga2["by_route"].values()) != len(adds2):
                    errors.append(
                        f"gap_additions_v2 sum(by_route)={sum(ga2['by_route'].values())} != len(additions)={len(adds2)}"
                    )
            if "by_target_file" in ga2 and isinstance(ga2["by_target_file"], dict):
                if sum(ga2["by_target_file"].values()) != len(adds2):
                    errors.append(
                        f"gap_additions_v2 sum(by_target_file)={sum(ga2['by_target_file'].values())} != len(additions)={len(adds2)}"
                    )
        elif "gap_additions_v2_merged" in self.papers_master:
            errors.append("papers_master.json declares gap_additions_v2_merged but data/gap_additions_v2.json is missing")

        self.record(
            "check_1_parity_uniqueness",
            errors,
            warnings,
            {"total_papers": len(self.papers), "total_excluded": len(excluded_list)},
        )

    # ------------------------------------------------------------------
    # Check 2: Immutability & Sort Invariant
    # ------------------------------------------------------------------
    def check_2_immutability_and_sort(self, baseline_json: Path | None) -> None:
        errors: list[str] = []
        warnings: list[str] = []

        if not self.papers:
            self.record("check_2_immutability_sort", ["No papers loaded"])
            return

        # Contiguous CV-001 .. CV-NNN
        expected_ids = {f"CV-{i:03d}" for i in range(1, len(self.papers) + 1)}
        actual_ids = {p["paper_id"] for p in self.papers}
        missing_ids = sorted(expected_ids - actual_ids)
        extra_ids = sorted(actual_ids - expected_ids)
        if missing_ids:
            errors.append(f"Non-contiguous paper_ids (missing): {missing_ids[:10]}")
        if extra_ids:
            errors.append(f"Unexpected paper_ids outside CV-001..CV-{len(self.papers):03d}: {extra_ids[:10]}")

        # Strict ascending (date, paper_id) in papers_master.json
        sort_keys = [(p["date"], p["paper_id"]) for p in self.papers]
        for i in range(len(sort_keys) - 1):
            if sort_keys[i] >= sort_keys[i + 1]:
                errors.append(
                    f"papers_master.json not strictly sorted ascending by (date, paper_id) at index {i}: "
                    f"{sort_keys[i]} vs {sort_keys[i + 1]}"
                )
                break

        # Monotonic CV-450+ chronological ordering by ID
        new_papers = sorted(
            [p for p in self.papers if paper_id_num(p["paper_id"]) >= 450],
            key=lambda p: paper_id_num(p["paper_id"]),
        )
        for i in range(len(new_papers) - 1):
            k1 = (new_papers[i]["date"], new_papers[i]["canonical_id"])
            k2 = (new_papers[i + 1]["date"], new_papers[i + 1]["canonical_id"])
            if k1 > k2:
                errors.append(
                    f"CV-450+ IDs not monotonically ordered by (date, canonical_id): "
                    f"{new_papers[i]['paper_id']} {k1} > {new_papers[i+1]['paper_id']} {k2}"
                )
                break

        # Optional baseline JSON immutability verification
        baseline_checked = 0
        if baseline_json is not None:
            if not baseline_json.exists():
                errors.append(f"--baseline-json path does not exist: {baseline_json}")
            else:
                base_data = json.loads(baseline_json.read_text(encoding="utf-8"))
                for bp in base_data.get("papers", []):
                    pid = bp["paper_id"]
                    baseline_checked += 1
                    cur = self.papers_by_id.get(pid)
                    if cur is None:
                        errors.append(f"Baseline paper {pid} missing from current papers_master.json")
                        continue
                    if cur["primary_folder"] != bp["primary_folder"] or cur["primary_file"] != bp["primary_file"]:
                        errors.append(
                            f"Immutability violation on {pid}: "
                            f"({cur['primary_folder']}, {cur['primary_file']}) != "
                            f"baseline ({bp['primary_folder']}, {bp['primary_file']})"
                        )
                    subfile_path = self.repo_root / bp["primary_folder"] / bp["primary_file"]
                    if subfile_path.exists():
                        sf_text = subfile_path.read_text(encoding="utf-8")
                        if f'<a id="{pid}"></a>' not in sf_text:
                            errors.append(f"Baseline anchor <a id=\"{pid}\"></a> missing in {bp['primary_folder']}/{bp['primary_file']}")

        self.record(
            "check_2_immutability_sort",
            errors,
            warnings,
            {"new_papers_450_plus": len(new_papers), "baseline_checked": baseline_checked},
        )

    # ------------------------------------------------------------------
    # Check 3: Markdown <-> Master Bijection & Ordering
    # ------------------------------------------------------------------
    def check_3_markdown_bijection(self) -> None:
        errors: list[str] = []
        warnings: list[str] = []

        if not self.papers:
            self.record("check_3_markdown_bijection", ["No papers loaded"])
            return

        expected_by_sf: dict[tuple[str, str], list[dict[str, Any]]] = defaultdict(list)
        for p in self.papers:
            expected_by_sf[(p["primary_folder"], p["primary_file"])].append(p)

        # Also include subfiles declared in taxonomy_proposal.json if any
        all_sf_keys = set(expected_by_sf.keys())
        if self.taxonomy_data:
            for fld in self.taxonomy_data.get("folders", []):
                for sf in fld.get("sub_files", []):
                    all_sf_keys.add((fld["folder"], sf["file"]))

        global_anchor_locations: dict[str, list[str]] = defaultdict(list)

        for folder, fname in sorted(all_sf_keys):
            rel = f"{folder}/{fname}"
            fpath = self.repo_root / folder / fname
            if not fpath.exists():
                errors.append(f"Missing subfile: {rel}")
                continue
            text = fpath.read_text(encoding="utf-8")

            # Find all <a id="CV-xxx"></a> anchors
            anchor_matches = list(re.finditer(r'<a id="(CV-\d+)"></a>', text))
            found_ids = [m.group(1) for m in anchor_matches]
            for pid in found_ids:
                global_anchor_locations[pid].append(rel)

            dup_in_file = [pid for pid, cnt in Counter(found_ids).items() if cnt > 1]
            if dup_in_file:
                errors.append(f"{rel}: duplicate anchors {dup_in_file}")

            exp_papers = expected_by_sf.get((folder, fname), [])
            exp_ids = [p["paper_id"] for p in exp_papers]
            missing = sorted(set(exp_ids) - set(found_ids))
            extra = sorted(set(found_ids) - set(exp_ids))
            if missing:
                errors.append(f"{rel}: missing anchors {missing[:10]} (total {len(missing)})")
            if extra:
                errors.append(f"{rel}: unexpected extra anchors {extra[:10]} (total {len(extra)})")

            # Check strict (date, paper_id) ascending order in subfile
            present_valid = [pid for pid in found_ids if pid in self.papers_by_id]
            sort_keys = [(self.papers_by_id[pid]["date"], pid) for pid in present_valid]
            for i in range(len(sort_keys) - 1):
                if sort_keys[i] >= sort_keys[i + 1]:
                    errors.append(
                        f"{rel}: entries not sorted ascending by (date, paper_id) at {present_valid[i]} -> {present_valid[i+1]}"
                    )
                    break

            # Validate 4-part entry structure on each anchor block
            for idx, m in enumerate(anchor_matches):
                pid = m.group(1)
                start = m.end()
                end = anchor_matches[idx + 1].start() if idx + 1 < len(anchor_matches) else len(text)
                block = text[start:end]

                if not re.search(r"^\s*###\s+\d+\.\s+\S", block, re.MULTILINE):
                    errors.append(f"{rel} ({pid}): missing '### N. Title' heading after anchor")

                required_bullets = [
                    "- **Metadata**:",
                    "- **Pain Point**:",
                    "- **Core Method & Insight**:",
                    "- **Key Results & Positioning**:",
                ]
                for bullet in required_bullets:
                    if bullet not in block:
                        errors.append(f"{rel} ({pid}): missing English 4-part bullet '{bullet}'")

                if pid in self.papers_by_id:
                    p = self.papers_by_id[pid]
                    meta_line_m = re.search(r"^- \*\*Metadata\*\*:.*$", block, re.MULTILINE)
                    if meta_line_m:
                        mline = meta_line_m.group(0)
                        if p["date"] not in mline:
                            errors.append(f"{rel} ({pid}): Metadata line missing date {p['date']}")
                        if p["canonical_id"] not in mline:
                            errors.append(f"{rel} ({pid}): Metadata line missing canonical_id {p['canonical_id']}")

        for pid, locs in sorted(global_anchor_locations.items()):
            if len(locs) > 1:
                errors.append(f"Anchor {pid} appears in multiple locations: {locs}")

        self.record(
            "check_3_markdown_bijection",
            errors,
            warnings,
            {"subfiles_checked": len(all_sf_keys), "anchors_found": len(global_anchor_locations)},
        )

    # ------------------------------------------------------------------
    # Check 4: Folder README & Cross-Cutting Coverage
    # ------------------------------------------------------------------
    def check_4_coverage(self) -> None:
        errors: list[str] = []
        warnings: list[str] = []

        if not self.papers:
            self.record("check_4_coverage", ["No papers loaded"])
            return

        # 7 Folder READMEs
        for folder in sorted(VALID_FOLDERS):
            readme_path = self.repo_root / folder / "README.md"
            if not readme_path.exists():
                errors.append(f"Missing folder README: {folder}/README.md")
                continue
            text = readme_path.read_text(encoding="utf-8")

            primary_papers = [p for p in self.papers if p["primary_folder"] == folder]
            for p in primary_papers:
                pid = p["paper_id"]
                expected_target = f"./{p['primary_file']}#{pid}"
                alt_target = f"{p['primary_file']}#{pid}"
                if expected_target not in text and alt_target not in text:
                    errors.append(f"{folder}/README.md missing primary link {expected_target}")

            if folder != "07_benchmarks_and_surveys":
                xref_papers = [p for p in self.papers if folder in p["cross_refs"]]
                for p in xref_papers:
                    pid = p["paper_id"]
                    expected_target = f"../{p['primary_folder']}/{p['primary_file']}#{pid}"
                    if expected_target not in text:
                        errors.append(f"{folder}/README.md missing cross-ref link {expected_target}")
            else:
                # Folder 07 Parts 1-3 union coverage
                p1_ids = {p["paper_id"] for p in primary_papers}
                cb_ids = {p["paper_id"] for p in self.papers if "cross_benchmarks_in_method_papers" in p["cross_refs"]}
                f07_xref_ids = {p["paper_id"] for p in self.papers if "07_benchmarks_and_surveys" in p["cross_refs"]}
                p3_ids = f07_xref_ids - cb_ids
                union_xref_ids = cb_ids | f07_xref_ids

                # Locate sections if anchors/headings exist
                p2_anchor = text.find('id="cross-benchmarks-in-method-papers"')
                p3_anchor = text.find('id="evaluation-methodology-and-evaluators"')
                if p2_anchor != -1 and p3_anchor != -1 and p2_anchor < p3_anchor:
                    part1_text = text[:p2_anchor]
                    part2_text = text[p2_anchor:p3_anchor]
                    part3_text = text[p3_anchor:]

                    for pid in sorted(p1_ids):
                        p = self.papers_by_id[pid]
                        tgt = f"./{p['primary_file']}#{pid}"
                        if tgt not in part1_text and f"{p['primary_file']}#{pid}" not in part1_text:
                            errors.append(f"07_benchmarks_and_surveys/README.md Part 1 missing {tgt}")
                    for pid in sorted(cb_ids):
                        p = self.papers_by_id[pid]
                        tgt = f"../{p['primary_folder']}/{p['primary_file']}#{pid}"
                        if tgt not in part2_text:
                            errors.append(f"07_benchmarks_and_surveys/README.md Part 2 missing {tgt}")
                    for pid in sorted(p3_ids):
                        p = self.papers_by_id[pid]
                        tgt = f"../{p['primary_folder']}/{p['primary_file']}#{pid}"
                        if tgt not in part3_text:
                            errors.append(f"07_benchmarks_and_surveys/README.md Part 3 missing {tgt}")
                else:
                    for pid in sorted(union_xref_ids):
                        p = self.papers_by_id[pid]
                        tgt = f"../{p['primary_folder']}/{p['primary_file']}#{pid}"
                        if tgt not in text:
                            errors.append(f"07_benchmarks_and_surveys/README.md missing cross-ref/benchmark {tgt}")

        # 00_taxonomy_and_evolution.md 3 cross-cutting tables
        tax_md = self.repo_root / "00_taxonomy_and_evolution.md"
        if not tax_md.exists():
            errors.append("Missing 00_taxonomy_and_evolution.md")
        else:
            ttext = tax_md.read_text(encoding="utf-8")
            section_defs = [
                ("cross_posttraining_rl", 'id="cross-posttraining-rl"'),
                ("cross_harness_and_rsi", 'id="cross-harness-and-rsi"'),
                ("cross_realtime_streaming", 'id="cross-realtime-streaming"'),
            ]
            positions = []
            for tag, marker in section_defs:
                pos = ttext.find(marker)
                if pos == -1:
                    errors.append(f"00_taxonomy_and_evolution.md missing section marker {marker}")
                positions.append((tag, pos))

            valid_pos = [(t, p) for t, p in positions if p != -1]
            valid_pos.sort(key=lambda x: x[1])
            for idx, (tag, start_pos) in enumerate(valid_pos):
                end_pos = valid_pos[idx + 1][1] if idx + 1 < len(valid_pos) else len(ttext)
                sec_text = ttext[start_pos:end_pos]
                exp_papers = [p for p in self.papers if tag in p["cross_refs"]]
                exp_ids = {p["paper_id"] for p in exp_papers}

                # Extract table row links in this section
                found_links = re.findall(r"\(\./[^)]+#(CV-\d+)\)", sec_text)
                found_set = set(found_links)
                missing = sorted(exp_ids - found_set)
                extra = sorted(found_set - exp_ids)
                if missing:
                    errors.append(f"00_taxonomy_and_evolution.md {tag}: missing {missing[:10]} (total {len(missing)})")
                if extra:
                    errors.append(f"00_taxonomy_and_evolution.md {tag}: extra {extra[:10]} (total {len(extra)})")
                if len(found_links) != len(found_set):
                    errors.append(f"00_taxonomy_and_evolution.md {tag}: duplicate links in table")

                # Check ascending (date, paper_id) order
                ordered_valid = [pid for pid in found_links if pid in self.papers_by_id]
                skeys = [(self.papers_by_id[pid]["date"], pid) for pid in ordered_valid]
                for i in range(len(skeys) - 1):
                    if skeys[i] >= skeys[i + 1]:
                        errors.append(
                            f"00_taxonomy_and_evolution.md {tag}: table not sorted ascending at {ordered_valid[i]} -> {ordered_valid[i+1]}"
                        )
                        break

        self.record("check_4_coverage", errors, warnings)

    # ------------------------------------------------------------------
    # Check 5: Zero Broken Relative Links & Anchors
    # ------------------------------------------------------------------
    def _all_markdown_files(self) -> list[Path]:
        files = sorted(self.repo_root.rglob("*.md"))
        # Exclude .git if present
        return [f for f in files if ".git" not in f.parts]

    def check_5_relative_links(self) -> None:
        errors: list[str] = []
        warnings: list[str] = []
        anchor_cache: dict[Path, set[str]] = {}
        md_files = self._all_markdown_files()
        total_links = 0

        link_re = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")

        for md_path in md_files:
            rel_src = md_path.relative_to(self.repo_root).as_posix()
            raw = md_path.read_text(encoding="utf-8")
            cleaned = strip_fenced_and_inline_code(raw)

            for m in link_re.finditer(cleaned):
                target = m.group(1).strip()
                if not target:
                    continue
                # Strip optional title "..." or '...'
                if target.startswith("<") and ">" in target:
                    target = target[1:target.index(">")].strip()
                else:
                    target = target.split()[0]

                if target.startswith(("http://", "https://", "mailto:", "tel:", "javascript:")):
                    continue

                total_links += 1
                if "../../tools/" in target or "tools/swarm_final_audit" in target:
                    errors.append(f"{rel_src}: forbidden internal relative link '{target}'")
                    continue

                if "#" in target:
                    path_part, anchor_part = target.split("#", 1)
                else:
                    path_part, anchor_part = target, ""

                if path_part == "":
                    resolved_target = md_path.resolve()
                else:
                    resolved_target = (md_path.parent / path_part).resolve()

                try:
                    resolved_target.relative_to(self.repo_root)
                except ValueError:
                    errors.append(f"{rel_src}: relative link escapes repo root: '{target}'")
                    continue

                if not resolved_target.exists():
                    errors.append(f"{rel_src}: broken relative link target '{target}'")
                    continue

                if anchor_part and resolved_target.suffix.lower() == ".md":
                    if resolved_target not in anchor_cache:
                        anchor_cache[resolved_target] = collect_md_anchors(resolved_target)
                    valid_anchors = anchor_cache[resolved_target]
                    decoded_anchor = urllib.parse.unquote(anchor_part)
                    if anchor_part not in valid_anchors and decoded_anchor not in valid_anchors:
                        errors.append(f"{rel_src}: broken anchor '#{anchor_part}' in '{target}'")

        self.record(
            "check_5_relative_links",
            errors,
            warnings,
            {"markdown_files": len(md_files), "relative_links_checked": total_links},
        )

    # ------------------------------------------------------------------
    # Check 6: Mermaid Syntax Guard
    # ------------------------------------------------------------------
    def check_6_mermaid_guard(self) -> None:
        errors: list[str] = []
        warnings: list[str] = []
        blocks_checked = 0

        mermaid_block_re = re.compile(r"```mermaid[ \t]*\n(.*?)```", re.DOTALL)
        html_tag_re = re.compile(r"<[a-zA-Z/][^>]*>")

        for md_path in self._all_markdown_files():
            rel_src = md_path.relative_to(self.repo_root).as_posix()
            text = md_path.read_text(encoding="utf-8")
            for b_idx, m in enumerate(mermaid_block_re.finditer(text), start=1):
                blocks_checked += 1
                block = m.group(1)
                lines = block.splitlines()

                # First non-empty, non-comment line must be a valid Mermaid keyword
                header_found = False
                is_flowchart = False
                for line in lines:
                    s = line.strip()
                    if not s or s.startswith("%%"):
                        continue
                    first_tok = s.split()[0]
                    if first_tok not in MERMAID_KEYWORDS:
                        errors.append(
                            f"{rel_src} (mermaid #{b_idx}): invalid header keyword {first_tok!r}"
                        )
                    else:
                        is_flowchart = first_tok in {"flowchart", "graph"}
                    header_found = True
                    break
                if not header_found:
                    errors.append(f"{rel_src} (mermaid #{b_idx}): empty mermaid block")
                    continue

                # Zero HTML tags (<[a-zA-Z/][^>]*>)
                for l_idx, line in enumerate(lines, start=1):
                    s = line.strip()
                    if s.startswith("%%"):
                        continue
                    for hm in html_tag_re.finditer(line):
                        errors.append(
                            f"{rel_src} (mermaid #{b_idx} line {l_idx}): forbidden HTML tag {hm.group(0)!r}"
                        )

                # Flowchart/graph node definition checks
                if is_flowchart:
                    skip_prefixes = (
                        "flowchart",
                        "graph",
                        "subgraph",
                        "end",
                        "classDef",
                        "style",
                        "linkStyle",
                        "click",
                        "class",
                        "direction",
                    )
                    for l_idx, line in enumerate(lines, start=1):
                        s = line.strip()
                        if not s or s.startswith("%%"):
                            continue
                        first_tok = s.split()[0]
                        if first_tok in skip_prefixes:
                            continue

                        # Mask double-quoted strings "..." (handling escaped \")
                        masked = re.sub(r'"(?:\\.|[^"\\])*"', '""', s)
                        # Check balanced delimiters and unquoted parens inside node brackets
                        self._check_mermaid_line_nodes(masked, rel_src, b_idx, l_idx, errors)

        self.record("check_6_mermaid_guard", errors, warnings, {"mermaid_blocks": blocks_checked})

    def _check_mermaid_line_nodes(
        self,
        masked_line: str,
        rel_src: str,
        b_idx: int,
        l_idx: int,
        errors: list[str],
    ) -> None:
        pairs = {"[": "]", "(": ")", "{": "}"}
        closers = {"]": "[", ")": "(", "}": "{"}
        i = 0
        n = len(masked_line)
        while i < n:
            ch = masked_line[i]
            if ch in pairs:
                # Find matching closing bracket using stack
                stack = [ch]
                j = i + 1
                inner_has_paren = False
                while j < n and stack:
                    cj = masked_line[j]
                    if cj in pairs:
                        stack.append(cj)
                        if cj == "(":
                            inner_has_paren = True
                    elif cj in closers:
                        if stack[-1] == closers[cj]:
                            stack.pop()
                            if cj == ")" and stack:
                                inner_has_paren = True
                        else:
                            errors.append(
                                f"{rel_src} (mermaid #{b_idx} line {l_idx}): mismatched delimiter {cj!r} in {masked_line!r}"
                            )
                            return
                    j += 1
                if stack:
                    errors.append(
                        f"{rel_src} (mermaid #{b_idx} line {l_idx}): unclosed {stack[-1]!r} in {masked_line!r}"
                    )
                    return
                segment = masked_line[i:j]
                # Allow legitimate compound double delimiters like ([""]), (("")), [[""]], {{""}}
                stripped_seg = segment
                for dbl_open, dbl_close in (("([", "])"), ("((", "))"), ("[[", "]]"), ("{{", "}}"), ("[", "]"), ("(", ")"), ("{", "}")):
                    if stripped_seg.startswith(dbl_open) and stripped_seg.endswith(dbl_close):
                        inner = stripped_seg[len(dbl_open): len(stripped_seg) - len(dbl_close)]
                        if "(" in inner or ")" in inner:
                            errors.append(
                                f"{rel_src} (mermaid #{b_idx} line {l_idx}): unquoted parentheses in node label {segment!r}; wrap label in double quotes"
                            )
                        break
                else:
                    if inner_has_paren:
                        errors.append(
                            f"{rel_src} (mermaid #{b_idx} line {l_idx}): unquoted parentheses in node label {segment!r}"
                        )
                i = j
            elif ch in closers:
                errors.append(
                    f"{rel_src} (mermaid #{b_idx} line {l_idx}): unmatched closing {ch!r} in {masked_line!r}"
                )
                return
            else:
                i += 1

    # ------------------------------------------------------------------
    # Check 7: Quality, Language, Stale Counts, LF & Privacy Hygiene
    # ------------------------------------------------------------------
    def check_7_hygiene(self) -> None:
        errors: list[str] = []
        warnings: list[str] = []

        # Avoid self-matching inside audit_repo.py by splitting token strings
        placeholder_re = re.compile(
            r"\b(" + "TO" + "DO|" + "TB" + "D|" + "FIX" + "ME)\b|\\[" + "place" + "holder\\]"
        )
        abs_path_re = re.compile(
            r"""(?:^|[\s"'`(\[])(/data/|/hdd_gfs/|/home/|/Users/|[A-Za-z]:\\)"""
        )
        trace_re = re.compile(
            r"(swarm_final_audit|gap-auditor|writer-0[1-7][a-z]?|stage3_parallel_writer_plan|affected writer integration|受影响 Writers)"
        )
        curator_re = re.compile(r"\bcurator\b", re.IGNORECASE)

        # Live counts for context-aware stale count checks
        live_total = len(self.papers)
        live_arxiv = sum(1 for p in self.papers if p.get("arxiv_id"))
        live_code = sum(1 for p in self.papers if p.get("code_or_project_url"))
        stale_nums = {
            n
            for n in HISTORICAL_STALE_CANDIDATES
            if n not in {live_total, live_arxiv, live_code}
        }

        stale_pattern = None
        if stale_nums:
            alts = "|".join(str(n) for n in sorted(stale_nums))
            stale_pattern = re.compile(
                rf"(?:img\.shields\.io/badge/[^\s)]*(?:-|%20)(?:{alts})(?:-|%20|\))"
                rf"|(?:^#{{1,6}}\s+[^\n]*\b(?:{alts})\b)"
                rf"|(?:(?:Verified\s+Papers|Total\s+Papers|Total\s+Verified|Code\s*/\s*Project\s*Page|arXiv\s+Verified|Verified\s+Corpus|收录规模|总收录|全库收录|全量核验)[^\n]{{0,45}}\b(?:{alts})\b)"
                rf"|(?:\b(?:{alts})\s+(?:verified\s+papers|papers\s+in\s+total|papers\s+total|arXiv\s+papers|papers\s+with\s+code|篇核验论文|篇论文|篇全量)))",
                re.IGNORECASE,
            )

        historical_exempt_re = re.compile(
            r"(baseline|historical|stage-1|stage\s*1|stage-4|stage\s*4|2026-12-17|2026-12-18|snapshot|prior|previous|CV-001\s*[–-]\s*CV-449|CV-419\s*[–-]\s*CV-449|418\s*[→-]+\s*449)",
            re.IGNORECASE,
        )

        # Root README.md & README_en.md checks
        readme_zh = self.repo_root / "README.md"
        readme_en = self.repo_root / "README_en.md"

        if not readme_zh.exists():
            errors.append("Missing root README.md")
        else:
            zh_text = readme_zh.read_text(encoding="utf-8")
            if not any(is_cjk_char(ch) for ch in zh_text):
                errors.append("Root README.md must contain Chinese (CJK) overview prose")
            if "README_en.md" not in zh_text:
                errors.append("Root README.md must link to ./README_en.md")

        if not readme_en.exists():
            errors.append("Missing root README_en.md")
        else:
            en_text = readme_en.read_text(encoding="utf-8")
            if "README.md" not in en_text:
                errors.append("Root README_en.md must link to ./README.md")

        # Scan all Markdown, JSON, CSV, and workflow YAML files
        scan_files: list[Path] = []
        scan_files.extend(self._all_markdown_files())
        scan_files.extend(sorted(self.data_dir.glob("*.json")))
        scan_files.extend(sorted(self.data_dir.glob("*.csv")))
        wf_dir = self.repo_root / ".github"
        if wf_dir.exists():
            scan_files.extend(sorted(wf_dir.rglob("*.yml")))
            scan_files.extend(sorted(wf_dir.rglob("*.yaml")))

        for fpath in scan_files:
            rel = fpath.relative_to(self.repo_root).as_posix()
            raw_bytes = fpath.read_bytes()
            if b"\r\n" in raw_bytes:
                errors.append(f"{rel}: contains CRLF (\\r\\n) line endings; LF (\\n) required")

            text = raw_bytes.decode("utf-8-sig" if fpath.suffix == ".csv" else "utf-8")

            # Placeholders, absolute paths, internal traces
            for l_idx, line in enumerate(text.splitlines(), start=1):
                if placeholder_re.search(line):
                    errors.append(f"{rel}:{l_idx}: forbidden placeholder token")
                if abs_path_re.search(line):
                    errors.append(f"{rel}:{l_idx}: forbidden local absolute path in {line.strip()[:100]!r}")
                if trace_re.search(line):
                    errors.append(f"{rel}:{l_idx}: forbidden internal swarm trace token in {line.strip()[:100]!r}")
                if fpath.suffix == ".md" and curator_re.search(line):
                    errors.append(f"{rel}:{l_idx}: forbidden internal 'curator' token")

            if fpath.name in {"gap_additions.json", "gap_additions_v2.json", "taxonomy_proposal.json", "excluded_borderline.json"}:
                if curator_re.search(text):
                    errors.append(f"{rel}: contains internal 'curator' token")
            elif fpath.name == "papers_master.json":
                for p in self.papers:
                    if any(curator_re.search(str(s)) for s in p.get("sources", [])):
                        errors.append(f"{rel} ({p['paper_id']}): sources contains 'curator'")

            # Language policy & context-aware stale count checks for Markdown files
            if fpath.suffix.lower() == ".md":
                if rel == "README.md":
                    pass  # Chinese allowed
                elif rel == "README_en.md":
                    for l_idx, line in enumerate(text.splitlines(), start=1):
                        # Exempt top language-switch banner containing README.md & 简体中文
                        if l_idx <= 10 and "README.md" in line and "简体中文" in line:
                            stripped_banner = line.replace("简体中文", "")
                            bad = find_cjk_or_fullwidth(stripped_banner)
                            if bad:
                                errors.append(f"{rel}:{l_idx}: unexpected CJK/fullwidth chars in banner: {''.join(bad[:10])!r}")
                        else:
                            bad = find_cjk_or_fullwidth(line)
                            if bad:
                                errors.append(f"{rel}:{l_idx}: CJK/fullwidth chars outside banner: {''.join(bad[:10])!r}")
                else:
                    for l_idx, line in enumerate(text.splitlines(), start=1):
                        bad = find_cjk_or_fullwidth(line)
                        if bad:
                            errors.append(f"{rel}:{l_idx}: untranslated CJK/fullwidth chars: {''.join(bad[:10])!r}")

                # Context-aware stale count check
                if stale_pattern is not None:
                    is_audit_report = rel == "data/audit_report.md"
                    for l_idx, line in enumerate(text.splitlines(), start=1):
                        # Exempt paper entry body bullets (benchmark/dataset metrics)
                        if line.lstrip().startswith(("- **Pain Point**:", "- **Core Method & Insight**:", "- **Key Results & Positioning**:")):
                            continue
                        if stale_pattern.search(line):
                            if is_audit_report and historical_exempt_re.search(line):
                                continue
                            errors.append(f"{rel}:{l_idx}: potential stale corpus count in {line.strip()[:120]!r}")

        self.record("check_7_hygiene", errors, warnings, {"files_scanned": len(scan_files)})

    # ------------------------------------------------------------------
    # Network Check A: --check-arxiv
    # ------------------------------------------------------------------
    def check_arxiv_api(self) -> None:
        errors: list[str] = []
        warnings: list[str] = []
        arxiv_papers = [p for p in self.papers if p.get("arxiv_id")]
        if not arxiv_papers:
            self.record("check_arxiv_api", ["No arXiv papers found in papers_master.json"])
            return

        ssl_ctx = make_ssl_context()
        batch_size = 50
        fetched: dict[str, dict[str, str]] = {}
        retraction_re = re.compile(
            r"(?:this\s+(?:paper|article|preprint|submission|manuscript)\s+has\s+been\s+(?:withdrawn|retracted)"
            r"|withdrawn\s+by\s+(?:the\s+)?authors?|removed\s+by\s+arxiv)",
            re.IGNORECASE,
        )
        title_comment_re = re.compile(r"\b(?:withdrawn|retracted)\b|removed by arXiv", re.IGNORECASE)

        ns = {
            "atom": "http://www.w3.org/2005/Atom",
            "arxiv": "http://arxiv.org/schemas/atom",
        }

        batches = [arxiv_papers[i: i + batch_size] for i in range(0, len(arxiv_papers), batch_size)]
        for b_idx, batch in enumerate(batches):
            if b_idx > 0:
                time.sleep(3.1)
            id_list = ",".join(p["arxiv_id"] for p in batch)
            url = f"https://export.arxiv.org/api/query?id_list={urllib.parse.quote(id_list)}&max_results={len(batch)}"

            xml_bytes = None
            for attempt in range(4):
                try:
                    req = urllib.request.Request(url, headers={"User-Agent": BROWSER_USER_AGENT})
                    with urllib.request.urlopen(req, timeout=30, context=ssl_ctx) as resp:
                        xml_bytes = resp.read()
                    break
                except urllib.error.HTTPError as e:
                    if e.code in (429, 503) and attempt < 3:
                        time.sleep(5.0 * (2 ** attempt))
                        continue
                    errors.append(f"arXiv API HTTP {e.code} on batch {b_idx + 1}")
                    break
                except Exception as e:
                    if attempt < 3:
                        time.sleep(5.0 * (2 ** attempt))
                        continue
                    errors.append(f"arXiv API error on batch {b_idx + 1}: {e}")
                    break

            if not xml_bytes:
                continue

            root = ET.fromstring(xml_bytes)
            for entry in root.findall("atom:entry", ns):
                raw_id = (entry.findtext("atom:id", "", ns) or "").strip()
                m = re.search(r"arxiv\.org/abs/([^v/]+?)(?:v\d+)?$", raw_id)
                if not m:
                    continue
                base_id = m.group(1)
                api_title = re.sub(r"\s+", " ", (entry.findtext("atom:title", "", ns) or "")).strip()
                api_summary = (entry.findtext("atom:summary", "", ns) or "").strip()
                api_comment = (entry.findtext("arxiv:comment", "", ns) or "").strip()
                fetched[base_id] = {
                    "title": api_title,
                    "summary": api_summary,
                    "comment": api_comment,
                }

        for p in arxiv_papers:
            aid = p["arxiv_id"]
            pid = p["paper_id"]
            rec = fetched.get(aid)
            if rec is None:
                errors.append(f"{pid} ({aid}): missing from arXiv API response")
                continue
            if normalize_title(rec["title"]) != normalize_title(p["title"]):
                errors.append(
                    f"{pid} ({aid}): title mismatch! local={p['title']!r} vs api={rec['title']!r}"
                )
            if (
                title_comment_re.search(rec["title"])
                or title_comment_re.search(rec["comment"])
                or retraction_re.search(rec["summary"])
            ):
                errors.append(f"{pid} ({aid}): retraction/withdrawal notice detected")

        self.record(
            "check_arxiv_api",
            errors,
            warnings,
            {"queried": len(arxiv_papers), "fetched": len(fetched)},
        )

    # ------------------------------------------------------------------
    # Network Check B: --check-links
    # ------------------------------------------------------------------
    def _extract_doi(self, url: str) -> str | None:
        m = re.match(r"^https?://(?:dx\.)?doi\.org/(.+)$", url.strip(), re.IGNORECASE)
        if not m:
            return None
        return urllib.parse.unquote(m.group(1)).strip()

    def _verify_doi_via_apis(self, doi: str, ssl_ctx: ssl.SSLContext) -> tuple[bool, str]:
        handle_url = f"https://doi.org/api/handles/{urllib.parse.quote(doi, safe='/')}"
        try:
            req = urllib.request.Request(handle_url, headers={"User-Agent": BROWSER_USER_AGENT})
            with urllib.request.urlopen(req, timeout=15, context=ssl_ctx) as resp:
                data = json.loads(resp.read().decode("utf-8"))
                if data.get("responseCode") == 1:
                    return True, "DOI Handle API verified (responseCode=1)"
        except Exception:
            pass

        crossref_url = f"https://api.crossref.org/works/{urllib.parse.quote(doi, safe='/')}"
        try:
            req = urllib.request.Request(crossref_url, headers={"User-Agent": BROWSER_USER_AGENT})
            with urllib.request.urlopen(req, timeout=15, context=ssl_ctx) as resp:
                if resp.status == 200:
                    return True, "Crossref API verified (200)"
        except Exception:
            pass

        return False, "DOI Handle and Crossref verification failed"

    def _check_single_url(self, url: str, ssl_ctx: ssl.SSLContext) -> tuple[str, str]:
        """Return (status_tag, detail) where status_tag in {'PASS', 'WARN', 'FAIL'}."""
        doi = self._extract_doi(url)
        last_err = ""

        for attempt in range(2):
            for method in ("HEAD", "GET"):
                try:
                    req = urllib.request.Request(
                        url,
                        method=method,
                        headers={
                            "User-Agent": BROWSER_USER_AGENT,
                            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
                            "Accept-Language": "en-US,en;q=0.9",
                        },
                    )
                    with urllib.request.urlopen(req, timeout=15, context=ssl_ctx) as resp:
                        code = getattr(resp, "status", 200)
                        if 200 <= code < 400:
                            return "PASS", f"{method} {code}"
                except urllib.error.HTTPError as e:
                    code = e.code
                    if method == "HEAD" and code in (400, 403, 405, 501):
                        continue  # retry with GET
                    if code in (403, 429):
                        if doi:
                            ok, msg = self._verify_doi_via_apis(doi, ssl_ctx)
                            if ok:
                                return "WARN", f"HTTP {code} soft-blocked; {msg}"
                            return "FAIL", f"HTTP {code} on doi.org and {msg}"
                        return "WARN", f"HTTP {code} soft anti-bot block"
                    if code == 405 and doi:
                        ok, msg = self._verify_doi_via_apis(doi, ssl_ctx)
                        if ok:
                            return "WARN", f"HTTP {code}; {msg}"
                        return "FAIL", f"HTTP {code} on doi.org and {msg}"
                    if code in (404, 410):
                        return "FAIL", f"HTTP {code}"
                    last_err = f"HTTP {code}"
                except Exception as e:
                    last_err = str(e)
                    if method == "HEAD":
                        continue
            if attempt == 0:
                time.sleep(1.0)

        if doi:
            ok, msg = self._verify_doi_via_apis(doi, ssl_ctx)
            if ok:
                return "WARN", f"Direct fetch failed ({last_err}); {msg}"

        return "FAIL", last_err or "Connection failed"

    def check_links_live(self) -> None:
        errors: list[str] = []
        warnings: list[str] = []
        ssl_ctx = make_ssl_context()

        url_owners: dict[str, list[str]] = defaultdict(list)
        for p in self.papers:
            pid = p["paper_id"]
            if p.get("url"):
                url_owners[p["url"]].append(f"{pid}:url")
            if p.get("code_or_project_url"):
                url_owners[p["code_or_project_url"]].append(f"{pid}:code")

        unique_urls = sorted(url_owners.keys())
        pass_cnt = 0
        warn_cnt = 0
        fail_cnt = 0

        with concurrent.futures.ThreadPoolExecutor(max_workers=12) as pool:
            future_map = {
                pool.submit(self._check_single_url, u, ssl_ctx): u for u in unique_urls
            }
            for fut in concurrent.futures.as_completed(future_map):
                u = future_map[fut]
                owners = ", ".join(url_owners[u][:5])
                try:
                    tag, detail = fut.result()
                except Exception as e:
                    tag, detail = "FAIL", str(e)
                if tag == "PASS":
                    pass_cnt += 1
                elif tag == "WARN":
                    warn_cnt += 1
                    warnings.append(f"[{owners}] {u} -> {detail}")
                else:
                    fail_cnt += 1
                    errors.append(f"[{owners}] {u} -> {detail}")

        self.record(
            "check_links_live",
            errors,
            warnings,
            {"unique_urls": len(unique_urls), "pass": pass_cnt, "warn": warn_cnt, "fail": fail_cnt},
        )


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Audit Awesome_Code_Video_Papers consistency, formatting, links, and arXiv metadata."
    )
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="Path to repository root (defaults to parent of scripts/).",
    )
    parser.add_argument(
        "--baseline-json",
        type=Path,
        default=None,
        help="Optional baseline papers_master.json to verify CV-001..CV-449 immutability.",
    )
    parser.add_argument(
        "--check-arxiv",
        action="store_true",
        help="Verify all arXiv entries against export.arxiv.org/api/query.",
    )
    parser.add_argument(
        "--check-links",
        action="store_true",
        help="Verify HTTP liveness of all url and code_or_project_url fields.",
    )
    parser.add_argument(
        "--json-report",
        type=Path,
        default=None,
        help="Optional path to write machine-readable JSON audit report.",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    runner = AuditRunner(args.repo_root)
    load_errs = runner.load_core_json()
    if load_errs:
        for e in load_errs:
            print(f"[FATAL] {e}", file=sys.stderr)
        return 1

    runner.check_1_parity_and_uniqueness()
    runner.check_2_immutability_and_sort(args.baseline_json)
    runner.check_3_markdown_bijection()
    runner.check_4_coverage()
    runner.check_5_relative_links()
    runner.check_6_mermaid_guard()
    runner.check_7_hygiene()

    if args.check_arxiv:
        runner.check_arxiv_api()
    if args.check_links:
        runner.check_links_live()

    overall_fail = any(r["status"] == "FAIL" for r in runner.results.values())

    print("=== Awesome_Code_Video_Papers Audit Summary ===")
    for name, res in runner.results.items():
        print(
            f"  [{res['status']}] {name} "
            f"(errors={res['error_count']}, warnings={res['warning_count']}, details={res['details']})"
        )
        for w in res["warnings"][:10]:
            print(f"    WARN: {w}")
        if len(res["warnings"]) > 10:
            print(f"    ... ({len(res['warnings']) - 10} more warnings)")
        for e in res["errors"][:15]:
            print(f"    ERROR: {e}")
        if len(res["errors"]) > 15:
            print(f"    ... ({len(res['errors']) - 15} more errors)")

    if args.json_report is not None:
        args.json_report.parent.mkdir(parents=True, exist_ok=True)
        payload = {
            "repo_root": str(runner.repo_root),
            "overall_status": "FAIL" if overall_fail else "PASS",
            "checks": runner.results,
        }
        args.json_report.write_text(json.dumps(payload, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote JSON report to {args.json_report}")

    return 1 if overall_fail else 0


if __name__ == "__main__":
    sys.exit(main())
