# Contributing to Awesome Code-Video Papers

Thank you for helping keep **Awesome Code-Video Papers** accurate, comprehensive, and strictly verified. You can contribute either by opening a **Paper Submission Issue** using [our submission template](./.github/ISSUE_TEMPLATE/submit_paper.md) or by submitting a **Pull Request (PR)**.

---

## 1. Inclusion & Exclusion Criteria

### Inclusion Criteria
Every paper in this repository must satisfy **all three** requirements:

1. **Explicit Executable Representation**: The method must generate, compile, execute, repair, or invert explicit programs, scripts, DSLs, declarative animation specs (e.g., Manim, HTML/CSS/JS, SVG/Lottie JSON, p5.js, GLSL/HLSL shaders, Blender/Unity/Unreal/Godot/Three.js, MuJoCo/Genesis/CARLA-Scenic, FFmpeg/After Effects timelines), formal temporal logic/automata, or explicit symbolic dynamics equations.
2. **Dynamic Video / Temporal Visual Coupling**: The executable representation must directly drive dynamic video/animation rendering, serve as a runtime proxy conditioning a video/neural renderer (`Code -> Proxy -> Video`), perform programmatic video editing/VFX, reconstruct executable code/simulation from dynamic video (`Video -> Code / Real2Sim`), or serve as an executable reasoning/self-play engine over video.
3. **Verifiable Official Provenance**: Metadata (title, date, authors, abstract, venue, URL) must match an official primary source (`export.arxiv.org`, Crossref DOI, DBLP, ACL Anthology, OpenReview, or official publisher pages). Withdrawn or retracted papers are excluded.

### Exclusion Criteria
Borderline papers that do not meet the boundary are documented in [`data/excluded_borderline.json`](./data/excluded_borderline.json):
- **Static-only visual code generation**: Static images, static SVG icons, static UI dashboards, or static 3D asset reconstruction without temporal evolution or animation.
- **Non-visual symbolic world models**: Gridworld, PDDL, or purely numeric trajectory models without visual rendering or video coupling.
- **Tool-only pixel APIs without code execution**: Multi-agent or prompt-rewriting pipelines that only invoke black-box pixel diffusion APIs or frame samplers without generating or executing code/DSL/simulation proxies.
- **Offline simulation training with zero runtime coupling**: Diffusion models trained on offline simulation data where inference uses no code or simulator proxy.
- **Duplicate short demos**: Short demo papers already superseded by a full peer-reviewed paper for the same system.

---

## 2. Taxonomy & Single Primary Assignment

The corpus is organized into **7 top-level folders** (`01_*`–`07_*`) and **25 topic subfiles**:
- **Single Primary Assignment**: Every paper receives exactly one `(primary_folder, primary_file)` where its full 4-bullet entry appears once.
- **Cross-References**: Secondary folder relationships and cross-cutting axes (`cross_posttraining_rl`, `cross_harness_and_rsi`, `cross_realtime_streaming`, `cross_benchmarks_in_method_papers`) are recorded in `cross_refs` and linked via relative `#CV-XXX` anchors.
- **Immutability**: Existing `CV-XXX` IDs, primary file assignments, and `<a id="CV-XXX"></a>` anchors must never be changed or renumbered. New papers receive sequential IDs sorted ascending by `(date, canonical_id)`.
- **Chronological Ordering**: `data/papers_master.json`, `data/papers_master.csv`, every subfile, every folder `README.md` table, and `00_taxonomy_and_evolution.md` cross-cutting tables must remain sorted strictly ascending by `(date, paper_id)`.

---

## 3. Formatting Rules

### 3.1 `data/papers_master.json` & `data/papers_master.csv`
Each record in `data/papers_master.json["papers"]` must include all 18 fields:
- `paper_id`: `"CV-NNN"` (contiguous, unique)
- `canonical_id`: `"arxiv:YYMM.NNNNN"`, `"doi:..."`, or `"slug:..."` (unique)
- `arxiv_id`: `"YYMM.NNNNN"` (base ID without `vN` suffix) or `null`
- `url`: live `https://...` paper URL (never `null`)
- `code_or_project_url`: live `https://...` / `http://...` URL or `null`
- `title`: exact official title
- `short_name`: concise display name
- `date`: `"YYYY-MM-DD"`
- `authors`: list of author strings
- `venue`: `"arXiv"` or exact venue + year (e.g., `"ICLR 2027"`, `"EMNLP 2026"`)
- `interaction_direction`: one of the 7 valid enum values:
  - `Forward Code->Video (2D)`
  - `Forward Code->Video (3D/Sim/Game)`
  - `Hybrid Code->Proxy->Video`
  - `Programmatic Video Editing & VFX`
  - `Inverse Video->Code`
  - `Bidirectional / Video<->Code Reasoning`
  - `Cross-Cutting (Survey / Benchmark)`
- `code_medium`: concise representation/engine tag
- `primary_folder` & `primary_file`: valid folder and subfile
- `cross_refs`: list of other folder IDs and/or cross-cutting tags
- `abstract`: English official abstract
- `verified`: `true`
- `sources`: list of provenance tags

`data/papers_master.csv` must match `data/papers_master.json` row-for-row and field-for-field, encoded as **`utf-8-sig`**, with list fields joined by `"; "` and `null` serialized as `""`. Keep [`data/taxonomy_proposal.json`](./data/taxonomy_proposal.json) counts synchronized with `data/papers_master.json`.

### 3.2 Markdown Entry Format (All 25 Subfiles — 100% English)
Each paper entry in a subfile must follow this exact 4-bullet template:

```markdown
<a id="CV-XXX"></a>
### N. Full Official Paper Title (Short Name)
- **Metadata**: `YYYY-MM-DD` | `Venue` | [Paper](https://...) | [Code/Page](https://...) | `Interaction Direction` · `Code Medium` | `ID: canonical_id`
- **Pain Point**: Concise technical limitation addressed by this work (1-2 sentences).
- **Core Method & Insight**: Concrete mechanisms, DSL/architecture/pipeline, verification loop, or training objective (2-4 sentences).
- **Key Results & Positioning**: Quantitative results, datasets/benchmarks, and paradigm positioning (1-2 sentences).
```

Omit `| [Code/Page](...)` cleanly when `code_or_project_url` is `null`.

### 3.3 Language, Mermaid, and File Hygiene
- **Language Policy**: Only root [`README.md`](./README.md) is in Chinese (paired with [`README_en.md`](./README_en.md)). All other Markdown files (`00_taxonomy_and_evolution.md`, all folder `README.md` files, all 25 subfiles, `CONTRIBUTING.md`, and `data/audit_report.md`) must be written in fluent English.
- **Mermaid Diagrams**: Every ```` ```mermaid ```` block must begin with a valid diagram header (e.g., `flowchart TD`), contain zero HTML tags (`<br>`, `<b>`, etc.), and double-quote any node label containing parentheses (`A["Label (Detail)"]`).
- **Line Endings**: All `.md`, `.json`, `.csv`, `.yml`, and `.py` files must use Unix LF (`\n`) line endings.

---

## 4. Pull Request Workflow & Local Verification

1. **Fork and branch** from `main`.
2. **Update structured data**: Add the verified entry to `data/papers_master.json`, regenerate `data/papers_master.csv` (`utf-8-sig`), and update `data/taxonomy_proposal.json` stats and counts.
3. **Update Markdown files**:
   - Insert the 4-part entry into the target subfile in ascending `(date, paper_id)` order, and add its row to the subfile quick-index table.
   - Add its row to the folder `README.md` main table and any referenced folders' cross-reference tables (including [`07_benchmarks_and_surveys/README.md`](./07_benchmarks_and_surveys/README.md) Parts 2-3 if applicable).
   - Update [`00_taxonomy_and_evolution.md`](./00_taxonomy_and_evolution.md) cross-cutting tables and [`README.md`](./README.md) / [`README_en.md`](./README_en.md) live counts if applicable.
4. **Run the automated audit script locally** before opening your PR:

```bash
# Offline structural, parity, bijection, link, Mermaid, and hygiene checks (required by CI)
python3 scripts/audit_repo.py

# Optional live API verification for arXiv titles/retractions and URL liveness
python3 scripts/audit_repo.py --check-arxiv --check-links
```

5. **Open your Pull Request** once `python3 scripts/audit_repo.py` exits with status `0` (`PASS` across all 7 checks).
