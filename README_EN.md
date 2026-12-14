# Prism · PRISM-HYPERION v2.5 — Semantic Spec-Driven 4-Language Native Desktop Cockpit

[中文](README.md) · Child Repo: [ForTe13X/prism-datagen](https://github.com/ForTe13X/prism-datagen) (Upgraded in tandem to HYPERION v2.5 · 533× Sweep)

Prism turns a declarative semantic spec into a complete domain cockpit (`UI = f(spec)`). While preserving 100% of the original **Python FastAPI + Vite/React (`backend/` + `frontend/`)** stack, this repository now ships **`PRISM-HYPERION v2.5`** under `prism_hyperion/`: a **4-language polyglot native multi-platform desktop client** (`Rust eframe/egui` + hand-written dual-ABI x86-64 `AVX-512F`/`AVX2`/`FMA`/`SHA-NI` Assembly + Homoiconic `PRISM-LISP` macro/bytecode VM + real GCC Fortran 2018 `ISO_C_BINDING`), featuring a full **Optical-Refraction Precision Instrument redesign** and a live integrated [prism-datagen](https://github.com/ForTe13X/prism-datagen) lab.

---

## PRISM-HYPERION v2.5 Highlights (205× Pipeline · 533× Datagen · 5-Critic 10.00/10)

![PRISM-HYPERION v2.5 Tour: SHA-NI Timeline Scrub, Zero-Code PRISM-LISP Theme Refraction, Ontology Graph, Lisp Policy IDE + Fortran Fan Chart, Nexus Dual-Galaxy BH-FDR, Axiom-Gain, Integrated prism-datagen Lab & 5-Critic Audit](docs/media/prism-hyperion-showcase.gif)

| Dimension / Live Benchmark | Upstream Python `prism` (`v1`) | `PRISM-HYPERION v2.5` (4-Lang Native) | Verified Gain / Parity |
|---|---:|---:|---|
| **Runtime Architecture** | FastAPI + Vite/React + Browser | **Single Native Desktop (`eframe`/`egui`, `~6.3 MB`)** | Windows / macOS / Linux · Zero Python/Node runtime |
| **Total Comparable Core Pipeline** | `5,453.02 ms` | **`26.57 ms`** | **`205.2×` faster** (Synth48 `2.96 ms`, Split40 `7.58 ms`, Nexus+FDR `15.97 ms`) |
| **Integrated `prism-datagen` 1,000-Pkg Sweep** | `3,916.39 ms` (`255 pkgs/s`) | **`7.35 ms`** (**`135,984 pkgs/s`**) | **`532.6×` faster** · `7/7` bit-exact parity (`mean=0.6632`) |
| **Pure Kernel: `524k × 64D` L2 Distances** | Python loops | Scalar `8.09` · AVX2 `3.46` · **AVX-512F `1.97 ms`** | **`4.01–4.64×` ASM win** (`max err 2.98e-14`) |
| **Pure Solver: `K=1,024` Policy Rollout** | `6.73 ms` (`K=1`) | **Fortran `3.57`** < Lisp VM `4.00` < Rust `4.34` < Lisp Tree `9.53 ms` | **Fortran 2018 #1 fastest** (`max err 0.00e0`) |
| **Scientific Parity** | Split `0.6201→0.9462` · Oracle `1.000` | **Split `0.6201→0.9462` · `corr=-0.0102` · FDR `Cross=0.00` · `Rewire=4.75`** | Transparent note: `Cross Old=6.75 vs 7.00` (11/12 seeds exact, 1 tie cutoff) |
| **5-Critic Recursive QA (`v2.0 → v2.5`)** | 4 pytest checks | **Auto `C1–C4 = 10.00/10` · Visual UX `9.7/10`** | Honesty `5/5` · ABI Fuzz `13/13` · Lisp Sandbox `8/8` · Zero compiler warnings |

### Visual Proof & Native Desktop Gallery

![PRISM-HYPERION v2.5 6-View Native Desktop Client Gallery (Pure-CPU Lossless Capture, 0% GPU)](docs/media/prism_sheet_02_desktop_client_showcase.png)

![PRISM-HYPERION 4-Language Polyglot Leverage Matrix, 5-Round Honest Recursive Critic Progression & Defect Ledger](docs/media/prism_sheet_01_polyglot_recursive_qa.png)

| `UI = f(infra_monitoring.json)` Sapphire Optical Cockpit | `UI = f(energy_grid.lisp)` Zero-Code PRISM-LISP Emerald Refraction |
|---|---|
| ![Cockpit JSON](docs/media/desktop_01_cockpit_infra.png) | ![Cockpit PRISM-LISP](docs/media/desktop_04_polyglot_qa_lisp_spec.png) |
| Integrated `prism-datagen` Lab (533× Sweep + Fortran F90 Anomaly Dip) | Live 4-Language Benchmark & 5-Critic Red-Team Audit (10.00/10) |
| ![Datagen Lab](docs/media/desktop_08_datagen_lab.png) | ![Polyglot QA](docs/media/desktop_05_polyglot_qa.png) |

### Native Desktop Client Quick Start

```bash
cd prism_hyperion

# 1. Launch interactive native multi-platform desktop cockpit (7 integrated workspaces)
cargo run --release

# 2. Run live 4-language polyglot benchmark + 5-critic red-team audit + 1,000-pkg datagen sweep
cargo run --release -- --bench --tag v2.5_verify

# 3. Capture all 9 native desktop views headlessly on CPU (0% GPU usage)
cargo run --release -- --render-screens ./screens_out
```

> When `gfortran` is installed on `PATH`, `build.rs` automatically builds the zero-dependency Fortran 2018 shared library with `-O3 -march=native -Wall -Wextra -Werror`; otherwise a bit-identical pure-Rust fallback executes seamlessly.

---

## Original Web Showcase & Core Idea (Python + React Fully Preserved)

A spec describes entities, attributes, semantic types, views, relations, and temporal behavior. The same runtime renders different domains from different specs.

![19-second tour: timeline replay, zero-code domain switch, galaxy alignment replay, axiom-gain trend](docs/media/demo-highlights.gif)

![Decision story: one entity walked through past → future → compare → relations, with a breadcrumb](docs/media/decision-trilogy.gif)

![Independent-channel triangulation: agreement lifts precision from 0.62 to 0.95](docs/media/convergence.gif)

Related repository: [prism-datagen](https://github.com/ForTe13X/prism-datagen), the standalone deterministic cross-source data-package generator (now also upgraded to HYPERION v2.5 native desktop + 533× engine).

```text
Semantic spec (JSON / PRISM-LISP)     Domain-agnostic runtime              Result
─────────────────────────────────     ─────────────────────────            ─────────────────
entities + attributes           ->    read semantic_type             ->    Native Desktop / Web API
views + relations                     render views & theme refraction      generated cockpit
temporal behavior                     widget resolver selects controls     UI = f(spec)
```

Three built-in contrasting domains:
- `backend/specs/infra_monitoring.json`: industrial infrastructure monitoring (Sapphire).
- `backend/specs/library_catalog.json`: library collection and branch activity (Amber).
- `prism_hyperion/specs/energy_grid.lisp`: microgrid energy storage cockpit (Homoiconic `PRISM-LISP`, Emerald).

## Research Labs

| Area | Current finding | Where to inspect |
|---|---|---|
| Axiom layer vs raw RAG | ~61% structural input token reduction while keeping proxy quality non-decreasing | `GET /api/axiomgain/logistics_demo/protocol`, [docs/RESEARCH_axiom_gain.md](docs/RESEARCH_axiom_gain.md) |
| Cross-source coreference | Raw retrieval scores near zero without shared keys; deterministic resolver makes the synthetic task solvable | `GET /api/split/ablation`, [docs/DESIGN_data_package.md](docs/DESIGN_data_package.md) |
| Independent-channel triangulation | Second measured-independent channel (`corr ≈ 0`) lifts cross-domain coreference precision **0.62→0.95** (recall cost reported) | `GET /api/split/convergence`, [docs/REPORT_split_convergence.md](docs/REPORT_split_convergence.md) |
| Model-capability trend | Quality delta shrinks as model capability rises while token reduction remains structural | [docs/PREREG_axiom_gain_frontier.md](docs/PREREG_axiom_gain_frontier.md), [docs/RESEARCH_axiom_gain.md](docs/RESEARCH_axiom_gain.md) |
| Negative result | Learned alias dictionary adds ~0 held-out F1, so build cost never amortizes (`N* = ∞`) | [docs/RESEARCH_axiom_gain.md](docs/RESEARCH_axiom_gain.md) |
| Visualization fix | Galaxy links use absolute significance thresholds with BH-FDR correction instead of relative top-decile highlighting | `GET /api/nexus_xdom/fdr_check`, [docs/METRIC_nexus_reality.md](docs/METRIC_nexus_reality.md) |

## Original Web Version Run Locally

```bash
# backend, example port 8200
cd prism
python -m venv .venv
source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r backend/requirements.txt
python -m uvicorn backend.app.main:app --port 8200

# frontend, in another terminal
cd prism/frontend
npm install
npm run dev
```

## Reproducibility And Scope

- Determinism comes from SHA-256 derived seeds (hardware `SHA-NI` bit-exact with FIPS 180-4 software), zero wall-clock inputs, and frozen LLM benchmark fixtures.
- Synthetic values are explicitly labeled as synthetic; simulations are decision-support examples, not measured plant behavior.
- Clean-room scope: contains only this project's own code.
