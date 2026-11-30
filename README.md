# Distance for Exposure

**A reproducible 2D route-planning prototype for low-altitude cargo in Shenzhen**

[中文说明](README.zh.md) · v1.0 · 2026-11-30

> This is a method demonstration and a reproducibility exercise.
> It is **not** an airworthiness assessment, an operational system, or a compliance judgment.
> No output here approves or rejects any real flight.

## What this repository answers

Low-altitude cargo routing is usually framed as a shortest-path problem. Over a dense city, however, two routes of the same length can pass over very different numbers of people.

This repository asks one narrow, checkable question:

> Under fixed hard airspace constraints, how much extra distance buys how much reduction in a **relative population-exposure proxy** — and is that reduction one mechanism or several?

The answer is computed, not asserted: a 200 m grid over central-western Shenzhen, a real population raster, an official airport clearance corridor treated as a hard constraint, and a λ-sweep that separates **equal-length re-selection** from **genuine detour**.

## At a glance

| Item | Value | Where |
|---|---|---|
| Study area / grid | 25 × 19 km, 200 m, 12,544 cells (EPSG:32649) | `configs/aoi.yaml` |
| Population | WorldPop 2020, 100 m constrained, aggregated to 200 m | `data/raw/worldpop/` (not in repo) |
| Hard no-fly | Bao'an clearance corridor (10 km sides, 20 km ends) + 2 illustrative polygons; 4,982 cells (39.72%) | `src/mask.py` |
| Core OD | Luohu → Futian, 7.014 km, detour ratio 1.0508, 0 hard crossings | `results/baseline.csv` |
| λ = 1 route | 7.511 km (+7.09%), C 3,922.2 → 2,625.9 (−33.05%) | `results/compare.csv` |
| Mechanism split | equal-length re-selection −17.4%; genuine detour a further −19.0% (not additive) | `results/pareto_routes.csv` |
| λ sweep | 81 values, 3 distinct solutions, first re-selection at 0.025, first detour at 0.825 (interval [0.800, 0.825]) | `results/pareto_routes.csv` |
| Batch (5 corridor-outside ODs) | e.g. Longhua–Futian +8.51% / −35.38%; Futian–Luohu +7.09% / −28.05% | `results/od_summary.csv` |
| Verification | 69 tests; 12-step pipeline ≈ 124 s on the development machine | `tests/`, `logs/` |

`C` is a **proxy** in “proxy-metres”: the sum of edge length × mean exposure of its two end cells. It is a relative index, not a probability of harm and not a casualty estimate.

## Three robustness checks

1. **No p95 normalisation.** Minimising **absolute** population exposure `P` (people·metres) gives the same direction: the λ = 1 route reduces `P` by 34.5% at the same +7.09% length. The pure-P minimum (14.18 km, +102%) is reported as an extreme lower bound, not a recommendation. See `docs/independent_baseline.md`.
2. **iGRC is a screening tool, not a route metric.** Under SORA Table 2 for a ≤3 m / ≤35 m/s aircraft, every candidate route falls in the same class (iGRC = 8, highest cell ≈ 40,000 people/km²); forcing iGRC ≤ 7 is infeasible inside the core corridor. Continuous `C` separates routes that iGRC cannot. See `docs/igrc_band.md`.
3. **The λ threshold does not transfer.** A second city case (Guangzhou) reproduces the two-stage mechanism but switches at λ = 1.10 instead of 0.825; one 20.188 km OD shows no genuine detour up to λ = 2.0. The threshold is local to the OD, grid, and population contrast. See `docs/second_city.md`.

## Quick start

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m src.cli all
.\.venv\Scripts\python.exe -m src.cli check      # pytest -q
```

`src.cli all` runs the whole pipeline: data → grid → mask → graph → baseline → weighted route → λ sweep → resolution → scenarios → wide airspace figure.

### Data

The WorldPop GeoTIFF is **not** in this repository (625,678,258 bytes). Download the 2020 constrained 100 m product for China and point `configs/aoi.yaml` → `data.population_tif` at it.

Default mode is `real`: if the raster is missing, the pipeline **fails loudly** rather than silently switching to synthetic data.

For a pipeline demo without the real raster:

```powershell
$env:LOWALT_DATA_MODE="synthetic"
.\.venv\Scripts\python.exe scripts\make_synthetic_data.py
.\.venv\Scripts\python.exe -m src.cli all
```

Synthetic mode writes into the same `results/` directory and overwrites real-data outputs; use a temporary clone.

## What is computed

- **Grid and constraints.** 200 m cells in EPSG:32649; a cell is blocked if it overlaps any hard no-fly polygon (conservative). Diagonal moves require both orthogonal neighbours to be free, so a path cannot cut a no-fly corner.
- **Exposure proxy.** Cell population is normalised by the 95th percentile of non-zero cells and clipped to [0, 1]; the edge exposure is the mean of its two end cells. Cumulative exposure `C` sums edge length × edge exposure.
- **Routes.** 8-neighbour Dijkstra. Edge weight is `length × (1 + λ × exposure)`; λ = 0 is the shortest path. Endpoints snap to the nearest free cell; an offset > 300 m is treated as unreachable (a model convention, not a regulatory threshold).
- **Sweep and de-duplication.** λ ∈ [0, 2] with step 0.025 on the core OD (81 values) and 0.05 on the other four (41 values each). Solutions are de-duplicated by the objective pair (length, C), so a route that recurs over a range of λ is reported once with its interval.
- **Sensitivity.** Grid resolution (100/200/400 m), origin shift (±0.5 cell), shelter coefficient (0.2/0.3/0.4), altitude multiplier (60/90/120 m), safety-area size (×0.5/×1.0/×1.5), plus the p95 percentile and two independent checks above.

## Scope and boundaries

**What this is.** A transparent, reproducible comparison of a shortest route and an exposure-weighted route under fixed constraints, with the exchange rate between distance and exposure made explicit.

**What this is not.**

- Not a 3D or 4D planner: the main experiment is a single 60 m layer. 90 m and 120 m are exposure multipliers, not separate searches, and no vertical cost is modelled.
- Not a risk model: the exposure proxy contains no failure probability, crash trajectory, impact energy, or shelter measurement. `C` cannot be converted into casualties.
- Not a city-wide ranking: one core OD carries the argument; the other four are illustrative, and four airport-bound ODs are unreachable only under the model mask and the 300 m snap rule.
- Not a regulatory finding: the Bao'an corridor follows the official notice (10 km each side, 20 km beyond each runway end); the other two polygons are hand-drawn and illustrative. Primary/secondary zone subdivision is not modelled.
- Not a dynamic-airspace study: weather, communication, electromagnetic interference, and multi-UAV traffic are out of scope.

## Repository layout

```
configs/                 aoi.yaml (Shenzhen), aoi_guangzhou.yaml, od pairs, thresholds
src/                     config, grid, data, mask, graph, router, metrics, viz, cli, runlog
scripts/                 one-shot pipeline steps, report builders, manifests
tests/                   risk, grid, mask, router, metrics, graph, cli, data (69 tests)
data/raw/                external inputs (WorldPop, AIP charts, notices) — not redistributed
results/                 CSV tables referenced by the report
figures/                 Chinese-label archive figures + figures/report_en (English)
report/                  Chinese report, English report, summary sheet, storyboard, formats
docs/                    specification, assumptions, decisions, reviews, guides
logs/                    run logs with provenance (commit, data path, bytes, SHA256)
```

## Documentation index

| Document | Content |
|---|---|
| `docs/spec.md` | Full specification: scope, model, experiments, acceptance |
| `docs/indicator_definition.md` | Exact definition of `e`, `C`, `E`, and their limits |
| `docs/pareto_reading.md` | How to read the λ sweep and the Pareto table |
| `docs/assumptions.md` | Assumptions and non-applicability |
| `docs/decisions.md` | Decision log (20+ entries, each with rationale) |
| `docs/review_response.md` | Response to the first expert review (18 items) |
| `docs/review_fixes.md` | Ledger of review comments and what was changed / not changed |
| `docs/independent_baseline.md` | Absolute-exposure baseline (no p95 normalisation) |
| `docs/igrc_band.md` | SORA Table 2 cross-check and why iGRC cannot rank routes here |
| `docs/second_city.md` | Guangzhou case: mechanism repeats, threshold does not transfer |
| `docs/data_availability.md` | Data sources, licences, what is not redistributed |
| `docs/statistics_statement.md` | Why no inferential statistics are reported |
| `docs/ownership_and_use.md` | What the project can and cannot be used for |
| `docs/literature.md` | Annotated references (11 entries) |
| `docs/daily_checklist.md` | Day-by-day checklist and evidence log |
| `report/LowAlt-Route-Planning-Report-EN-v1.0.pdf` | 7-page English application report |
| `report/LowAlt-Summary-Sheet-EN-v1.0.pdf` | One-page A4 summary |

## Reproducibility and provenance

- Every pipeline run writes `logs/run_all_<stamp>.json` with the git commit, data mode, population raster path, byte size, SHA256, Python version, and per-step timings.
- `pytest` output is kept as `logs/pytest_<stamp>.txt`.
- `scripts/make_manifest.py <dir>` produces a `SHA256SUMS.txt` for a submission folder, including source zip, logs, and documents.
- The source archive used for review is produced with `git archive --format=zip --add-file=COMMIT.txt`; `COMMIT.txt` inside the zip records the exact commit.

## Limitations

1. Population is a modelled estimate (WorldPop), not a census; all absolute numbers are uncertain.
2. Exposure is a relative proxy; `C` is not a probability and cannot be converted to casualties.
3. The main experiment is one 60 m layer; altitude effects are scenario multipliers only.
4. One core OD carries the argument; the batch is illustrative.
5. The two hand-drawn polygons are illustrative; only the Bao'an corridor is official.
6. Dynamic airspace, weather, communication, and multi-UAV traffic are not modelled.
7. Grid anisotropy affects equal-length alternatives, so the size of the re-selection effect depends on connectivity and corner rules.
8. The 300 m endpoint rule is a model convention; airport-bound examples are model outcomes, not regulatory findings.

## Citation

If you use this prototype or its figures, please cite the repository:

```bibtex
@misc{yang2026distance,
  author = {Yang, Yihao},
  title  = {Distance for Exposure: A Reproducible 2D Route-Planning Prototype for Low-Altitude Cargo in Shenzhen},
  year   = {2026},
  note   = {Method demonstration; not an airworthiness assessment},
  url    = {https://github.com/yir97166/lowalt-route-risk}
}
```

## Licence

Code: MIT (see `LICENSE`). Third-party data and airspace documents are **not** redistributed; see `docs/data_availability.md` for sources and terms.
