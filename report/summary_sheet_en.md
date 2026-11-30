# One-page summary sheet (A4)

%% 文档标题 Distance for Exposure — a reproducible 2D route-planning prototype for low-altitude cargo in Shenzhen

%% 作者 Yihao Yang · College of Air Traffic Management, Civil Aviation University of China · v1.0 · 2026-11-30

## The question

Under fixed no-fly constraints, how much extra distance buys how much less population exposure — and is the reduction one mechanism or several?

## What was built

- 200 m grid, 128 × 98 = 12,544 cells over 25 × 19 km of central-western Shenzhen (EPSG:32649).
- WorldPop 2020 population, normalised to a relative exposure index e ∈ [0, 1]; cumulative exposure C in proxy·m.
- Official Bao'an clearance corridor as a hard constraint (10 km each side, 20 km beyond each runway end); two illustrative no-fly polygons.
- 8-neighbour Dijkstra; λ sweep 0–2.0; snap offset recorded; 300 m endpoint rule stated as a model convention.

## Three numbers

| Result | Value |
|---|---|
| Core OD, shortest | 7.014 km, C = 3,922 proxy·m |
| λ = 1 | 7.511 km (+7.09%), C = 2,626 (−33.05%) |
| Mechanism split | equal-length −17.4%, genuine detour −19.0% (not additive) |

## Three checks

1. **No p95 normalisation:** minimising absolute population P gives the same direction; λ = 1 reduces P by 34.5% at the same +7.09% length.
2. **iGRC (SORA Table 2, ≤3 m/≤35 m/s):** every candidate route falls in class 8; forcing ≤7 is infeasible in the core corridor. iGRC is an admission screen, not a route-ranking metric.
3. **Second city (Guangzhou):** the two-stage pattern repeats, but the switching λ moves from 0.825 to 1.10. The threshold is local.

## Three boundaries

- Exposure is a **relative index**, not a probability of harm, and cannot be converted into casualties.
- The argument rests on **one core OD**; the batch of five is illustrative, not a city-wide ranking.
- This is a **method demonstration**, not an airworthiness assessment, operational approval, or compliance judgment.

## Where to look

- Report: `report/LowAlt-Route-Planning-Report-EN-v1.0.pdf` (7 pages)
- Code: GitHub `yir97166/lowalt-route-risk`, tag v1.0, 69 tests, `python -m src.cli all` (12 steps, ~124 s)
- Figures: `figures/report_en/` (300 dpi)
- Audit trail: `docs/review_fixes.md`, `logs/run_all_*.json` (commit, data path, SHA256)
