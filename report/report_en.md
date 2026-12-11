> **Superseded.** The submitted report is `LowAlt-Route-Planning-Report-EN-v1.1.pdf` (2026-12-11). This Markdown preserves the v1.0 text and is kept for reference only.

# Distance for Exposure: A Reproducible 2D Route-Planning Prototype for Low-Altitude Cargo in Shenzhen

Yihao Yang  
College of Air Traffic Management, Civil Aviation University of China  
Application report v1.0 | 2026-11-30 | 7 pages

This report is a method demonstration and a reproducibility exercise. It is not an airworthiness assessment, not an operational system, and not a compliance judgment.

## Abstract

Low-altitude cargo routing is usually framed as a shortest-path problem, yet two routes of equal length can pass over very different ground populations. This report asks a narrow question: under fixed hard airspace constraints, how much extra distance buys how much reduction in a relative population-exposure proxy, and is that reduction a single effect or more than one mechanism? The study uses a 200 m grid over central-western Shenzhen (128 × 98 = 12,544 cells), WorldPop 2020 population, an official airport clearance corridor and two illustrative no-fly polygons. On the core origin–destination pair (Luohu–Futian, 7.014 km), a route 7.09% longer reduces cumulative exposure by 33.05%. The reduction separates into an equal-length re-selection (−17.4%) and a genuine detour (−19.0%); the two must not be added as if they were one physical effect. A 81-step λ sweep produces three distinct solutions, with an equal-length re-selection first appearing at λ = 0.025 and a genuine detour first appearing at λ = 0.825 (sampled interval [0.800, 0.825]). Batch, resolution, origin-shift, shelter, percentile, altitude and safety-area checks are reported. Two independent checks — an absolute-population objective and an iGRC band — and a second-city case in Guangzhou test the transferability of the result. The λ threshold does not transfer: it is 0.825 in Shenzhen and 1.10 for a comparable Guangzhou OD. The contribution is a reproducible way to expose the distance–exposure trade-off and its boundaries, not a recommendation for a particular route.

**Keywords:** low-altitude airspace; population exposure proxy; distance–exposure trade-off; reproducible prototype; Shenzhen

## 1. Introduction

Low-altitude cargo is often discussed as a question of speed: which route delivers a parcel soonest. Over a dense city, however, two routes of the same length can pass over very different numbers of people. A corridor above low-rise waterfront blocks and a corridor above high-rise housing estates may cost the same distance and the same flight time, yet expose very different ground populations. Once this difference is admitted, route choice is no longer a single-objective problem.

Ground-risk models in the unmanned aircraft literature usually combine population exposure, strike probability and lethality [3]. Shelter, crash-location uncertainty and the choice of a ground-risk buffer have all been treated as first-order assumptions [2,4]. Regulatory screening takes a different route: SORA maps the highest population density under the footprint to an iGRC class [1], which is useful for admission but coarse for comparing two nearby corridors. Urban routing studies have applied grid search and population layers to low-altitude logistics [6,7], but they often report a single chosen route rather than the distance–exposure exchange rate.

The unresolved question is therefore narrow. Under fixed hard airspace constraints, how much extra distance buys how much reduction in a relative population-exposure proxy? A second question follows: is that reduction a single effect, or does it contain more than one mechanism? Without an answer, a planner cannot tell whether a longer route is buying avoidance or merely selecting a different equal-length path.

This report addresses the question with a reproducible 2D prototype. It uses a 200 m grid over central-western Shenzhen, a public population raster, an official airport clearance corridor and two illustrative polygons. It compares a shortest route with an exposure-weighted route, sweeps the weight λ, and separates equal-length re-selection from genuine detour. It then repeats the comparison on a small batch of origin–destination pairs and on three robustness checks: a different objective, an iGRC band, and a second city.

The contribution is threefold. First, the pipeline runs end to end from one command and is covered by 69 tests. Second, the exposure reduction is decomposed into two stages, which prevents an equal-length re-selection from being read as a physical detour. Third, the report states where the result stops: the exposure proxy is relative, the λ threshold is case-specific, and the work is not an airworthiness assessment.

## 2. Related work and positioning

Three strands of work meet here. The first is ground-risk modelling. Washington et al. review how population exposure, strike probability and lethality are combined [3]. Primatesta et al. and la Cour-Harbo examine how shelter and crash-location uncertainty change the resulting ground-risk map [2,4]. These models answer a different question from ours: they estimate consequence, while this report compares routes under a fixed, stated exposure proxy.

The second strand is regulatory screening. SORA assigns an iGRC from the highest population density under the operation [1]. That rule is deliberately conservative and is designed for admission. Because the class is set by the single densest cell, two routes with very different exposure profiles can share the same class. This is why iGRC is used here as a cross-check rather than as the route objective.

The third strand is urban low-altitude routing. Li et al. and Feng et al. apply grid search and population layers to logistics and capacity questions [6,7]. Their results show that population matters for route choice, but they rarely report the exchange rate between distance and exposure, or separate the mechanisms that produce it.

This report does not propose a new risk model. It examines how a stated exposure proxy interacts with distance under hard constraints, and it reports the exchange rate with its boundary.

## 3. Study area and data

The study area covered 113.85–114.10°E and 22.48–22.65°N, about 25 × 19 km in central-western Shenzhen. It was projected to EPSG:32649 and discretised into 200 m cells, giving 128 × 98 = 12,544 cells. The main experiment used the 60 m layer. The 90 m and 120 m cases were scenario multipliers on exposure, not separate search layers.

Population came from WorldPop 2020, the 100 m constrained individual-countries product [9], aggregated to the 200 m grid. The licence is CC BY 4.0. WorldPop is a modelled estimate, not a census, so the absolute counts carry uncertainty. The report uses the data for relative comparison within one city and one grid.

Airspace constraints came from two sources. The first was the official Shenzhen Bao'an clearance corridor, defined by the municipal notice as 10 km each side of the runway centreline and 20 km beyond each runway end [10]. The notice prohibits drone operations inside this area, so the corridor was treated as a hard constraint. The other two zones were hand-drawn boxes, one near Wutongshan and one near the Shenzhen Reservoir. They are illustrative only and do not represent official no-fly boundaries.

Five corridor-outside origin–destination pairs were used. One was the core OD, Luohu–Futian, chosen for a short urban crossing. The other four were a reverse trip, two feeder trips from northern districts, and one community-medical trip. A further four airport-bound pairs had endpoints inside the hard corridor and were reported as unreachable under the model rules. That outcome is a property of the mask and the 300 m snapping rule, not a statement about real airspace policy.

%% 表格题注 Table 1. Inputs, constraints and their status.

| Item | Value | Status |
|---|---|---|
| Study area | 113.85–114.10°E, 22.48–22.65°N, ~25 × 19 km | Shenzhen central-west |
| Grid | 200 m, 128 × 98 = 12,544 cells, EPSG:32649 | measurement grid |
| Altitude | 60 m main; 90 / 120 m as multipliers | 2D search only |
| Population | WorldPop 2020, 100 m constrained, aggregated | modelled estimate, CC BY 4.0 |
| Hard constraints | Bao'an clearance corridor (10 km sides / 20 km ends) + two illustrative polygons | official corridor; illustrative polygons |
| Blocked cells | 4,982 of 12,544 (39.72%) | model mask |
| ODs | 5 corridor-outside; 1 core (Luohu–Futian); 4 airport-bound | 4 unreachable under model rules |

![](../figures/report_en/fig1_airspace.png){width=13.5cm}

%% 图片题注 Figure 1. Airspace constraints and the core OD. The orange corridor is the official Bao'an clearance area, treated as a hard constraint; the two grey boxes are illustrative polygons; the green line is the λ = 1 route.

## 4. Method

### 4.1 Exposure proxy

Population is normalised by the 95th percentile of non-zero cells and clipped to [0, 1]. The cell exposure is then multiplied by three factors: severity, shelter and altitude. The cumulative exposure C sums the edge length multiplied by the mean exposure of its two end cells. The result is a relative index in proxy·metres; it is not a fatality probability and cannot be converted into casualties.

%% 普通 pop_norm = min(pop / p95, 1)                                  (1)

%% 普通 e = pop_norm × severity × (1 − shelter) × alt_factor            (2)

%% 普通 C = Σ_e l_e × (e_a + e_b) / 2                                   (3)

%% 普通 E = C / L                                                       (4)

Here l_e is the edge length, e_a and e_b are the exposures of its two end cells, L is the route length and E is the mean exposure per metre.

### 4.2 Grid, constraints and endpoint handling

Movement uses eight-neighbour connectivity. A diagonal move is allowed only if both orthogonal neighbours are free, which prevents a diagonal edge from cutting a no-fly corner. A cell is blocked if it overlaps any hard polygon; blocked nodes are removed from the graph. Origin and destination are snapped to the nearest free cell and the offset is recorded. An offset above 300 m is treated as unreachable. The 300 m rule is a model convention, not a regulatory threshold.

### 4.3 Routing and λ sweep

The baseline route minimises length. The weighted route minimises a combined cost in which exposure enters through a dimensionless weight λ:

%% 普通 w_e = l_e × (1 + λ × e_edge)                                    (5)

At λ = 0 the cost reduces to length. The sweep covers λ = 0 to 2.0 in steps of 0.025 for the core OD (81 values) and steps of 0.05 for the other four ODs. Solutions are de-duplicated by the objective pair (length, C), so a path that recurs over a range of λ is reported once with its λ interval. This avoids counting the same route several times.

## 5. Results

### 5.1 Three solutions for the core OD

The 81-step sweep produced three distinct solutions (Table 2, Figure 2). The shortest route is 7.014 km with C = 3,922. Between λ = 0.025 and 0.80 the length stays at 7.014 km while C falls to 3,242 (−17.4%): the route changes to a different equal-length path with lower exposure. From λ = 0.825 the route lengthens to 7.511 km (+7.09%) and C falls to 2,626, a further −19.0% relative to the previous solution and −33.05% relative to λ = 0. The two stages are mechanistically different and are not additive in any physical sense.

![](../figures/report_en/fig3_routes.png){width=12.5cm}

%% 图片题注 Figure 2. Core OD zoomed: shortest (grey), equal-length re-selection (green dashed), genuine detour (magenta). The inset locates the zoom extent within the AOI.

%% 表格题注 Table 2. The three solutions for the core OD.

| λ interval | Length (km) | C (proxy·m) | E = C/L | Note |
|---|---|---|---|---|
| 0 | 7.014 | 3,922.2 | 0.559 | shortest |
| 0.025–0.80 | 7.014 | 3,241.5 | 0.462 | equal-length re-selection (−17.4%) |
| 0.825–2.0 | 7.511 | 2,625.9 | 0.350 | genuine detour (+7.09%; −19.0% vs previous; −33.05% vs λ=0) |

![](../figures/report_en/fig4_pareto.png){width=12.0cm}

%% 图片题注 Figure 3. The three solutions in the length–exposure plane. The vertical step is equal-length re-selection; the rightward move is a genuine detour.

%% 正文 Applied to the other four corridor-outside ODs, the method reproduced the mechanism but not the magnitude. Longhua–Futian showed a genuine detour of +8.51% length and −35.38% C; Futian–Luohu, the reverse of the core, showed +7.09% and −28.05%. North Station–Futian and Buji–Luohu changed only by equal-length re-selection (0% length, −1.63% and −20.25% C). The distance–exposure coupling is therefore not an artefact of the core OD; the detour size depends on the local population contrast.

%% 表格题注 Table 3. Sensitivity checks on the core OD (60 m layer).

| Check | Setting | Result |
|---|---|---|
| Grid resolution | 100 / 200 / 400 m | length 7.114 / 7.014 / 6.731 km; along-route density −40.8 / −38.8 / −12.6% |
| Origin shift | ±0.5 cell, 9 positions | max \|ΔC\| 1.56 / 3.57 / 20.83% at 100 / 200 / 400 m |
| Shelter | 0.2 / 0.3 / 0.4 | detour threshold λ ≈ 0.725 / 0.825 / 0.950 |
| Normalisation | p90 / p95 / p99 | threshold 0.950 / 0.825 / 0.750; three solutions |
| Altitude | 90 / 120 m | threshold 0.950 / 1.175; route geometry unchanged |
| Safety area | ×0.5 / ×1.0 / ×1.5 | blocked 9.3 / 39.7 / 60.7%; airport-bound reachable 1 / 0 / 0 |

%% 正文 The resolution check matters for interpretation. At 400 m the λ = 1 route keeps the shortest length and C falls by only 13.8%, so the trade-off is largely flattened by the coarser grid. The 400 m case is therefore a robustness check, not the main result. The altitude and safety-area rows are multipliers on exposure and mask size, respectively; they shift thresholds or feasibility, but they do not change the route geometry at the same λ.

### 5.2 Two independent checks

To test whether the result depends on the p95 normalisation, the same OD was solved with an absolute population objective P (people·metres, no normalisation). The pure P-minimising route is 14.18 km (+102%) with P = 2.62 × 10⁶, which is an extreme lower bound rather than a practical route. A hard constraint that avoids the densest 5% of cells gives 7.511 km (+7.09%), P −31.3% and C −29.6%. The λ = 1 route reduces P by 34.5% at the same +7.09% length. The exposure conclusion therefore does not depend on the normalisation.

The iGRC cross-check uses SORA Table 2 for a ≤3 m / ≤35 m/s aircraft, with the class set by the densest cell on the route [1]. Both the shortest and the λ = 1 route fall in iGRC 8 (peak density about 40,000 people/km²). Forcing iGRC ≤ 7 is infeasible inside the core corridor: every connected path crosses cells above 25,000 people/km². iGRC is an admission screen, not a route-ranking metric.

### 5.3 Second city

A Guangzhou case (two ODs, 200 m grid, no hard no-fly constraint, EPSG:32648) repeated the mechanism but not the threshold. For the 7.574 km OD, equal-length re-selection appears at λ = 0.025 and genuine detours begin at λ = 1.100; for the 20.188 km OD, no genuine detour appears up to λ = 2.0. The two-stage pattern is reproducible, but the λ threshold is a property of the OD, the grid and the local population contrast. It must be re-derived for a new case.

## 6. Discussion

The main finding is not the number 33.05%. It is that the reduction contains two mechanisms with different meanings. An equal-length re-selection changes which corridor is used without changing distance, while a genuine detour pays distance for avoidance. Reporting only the total would make the first mechanism invisible, and a reader could mistake a grid artefact for an operational trade-off. Separating the two stages makes the claim narrower and more useful.

The iGRC comparison clarifies a second boundary. iGRC answers whether an operation falls into an acceptable class, not which of two nearby corridors is preferable. Because the class is set by the densest cell, both routes can share a class even when their exposure profiles differ by a factor of two. Continuous C and class-based screening therefore answer different questions and should not be substituted for each other.

The second-city result limits transferability. The two-stage pattern appeared again, but the threshold moved from 0.825 to 1.10, and a 20 km OD showed no detour at all up to λ = 2. A practitioner should therefore take the method, not the number. The threshold is a property of the OD, the grid and the local population contrast, and it has to be re-derived for a new case.

These interpretations hold for this OD, this grid, this exposure proxy and this constraint set. They do not extend to a claim about operational safety, and they do not establish that exposure weighting is preferable in practice.

## 7. Limitations

1. The exposure proxy carries no fatality probability, crash trajectory or impact energy; C cannot be converted into casualties.
2. The main experiment is a single 60 m layer; 90 m and 120 m are multipliers, and there is no vertical cost or 3D search.
3. One core OD carries the argument; the batch set is small and does not support a city-wide ranking.
4. The two hand-drawn polygons are illustrative; only the Bao'an corridor has an official basis.
5. Dynamic airspace, weather, communication and multi-UAV traffic are not modelled.
6. Grid anisotropy affects the equal-length alternatives, so the size of the re-selection effect depends on the connectivity and corner rules.
7. The 300 m endpoint rule is a model convention, and the airport-bound examples should be read as model outcomes rather than regulatory findings.

## 8. Reproducibility and data/code availability

Code and processed tables are available in the GitHub repository at tag v1.0 under the MIT licence. The full pipeline runs with `python -m src.cli all`: 12 steps, about 124 s on the development machine. The test suite contains 69 checks, and each run writes a log with the commit, population path, byte size and SHA256. WorldPop is not redistributed; the download link and licence are recorded in `data/raw/README.md`. The third-party airspace documents are not redistributed either.

## 9. Conclusion

This report asked how much distance buys how much reduction in a relative population exposure proxy under hard airspace constraints. On the core OD, a 7.09% longer route reduced cumulative exposure by 33.05%. The reduction came in two stages: an equal-length re-selection (−17.4%) followed by a genuine detour (−19.0%). The two-stage pattern reappeared in a second city, but the λ threshold did not transfer. The result supports a method for exposing the trade-off, not a recommendation for a particular route, and it remains a method demonstration rather than an airworthiness assessment.

## References

[1] JARUS. Guidelines on Specific Operations Risk Assessment (SORA), Edition 2.5, main body draft, for external consultation. Joint Authorities for Rulemaking on Unmanned Systems, 2024.

[2] Primatesta, S., Rizzo, A., la Cour-Harbo, A. Ground Risk Map for Unmanned Aircraft in Urban Environments. Journal of Intelligent & Robotic Systems, 2019, 97(3–4): 489–509. DOI: 10.1007/s10846-019-01015-z.

[3] Washington, A., Clothier, R. A., Silva, J. A review of unmanned aircraft system ground risk models. Progress in Aerospace Sciences, 2017, 95: 24–44. DOI: 10.1016/j.paerosci.2017.10.001.

[4] la Cour-Harbo, A. Quantifying Risk of Ground Impact Fatalities for Small Unmanned Aircraft. Journal of Intelligent & Robotic Systems, 2018, 93(1–2): 367–384. DOI: 10.1007/s10846-018-0853-1.

[5] Bertrand, S., Lala, M., Raballand, N. Handling Uncertainties in Ground Risk Buffer Computation for Risk Assessment and Preparation of UAV Operations. 2023 International Conference on Unmanned Aircraft Systems (ICUAS), 2023: 191–198. DOI: 10.1109/icuas57906.2023.10156086.

[6] Li, S., Zhang, H., Li, Z., Liu, H. An Air Route Network Planning Model of Logistics UAV Terminal Distribution in Urban Low Altitude Airspace. Sustainability, 2021, 13(23): 13079. DOI: 10.3390/su132313079.

[7] Feng, O., Zhang, H., Tang, W., Wang, F., Feng, D., Zhong, G. Digital Low-Altitude Airspace UAV Path Planning and Operational Capacity Assessment in Urban Risk Environments. Drones, 2025, 9(5): 320. DOI: 10.3390/drones9050320.

[8] Ford, A., McEntee, K. Assessment of the Risk to Ground Population Due to an Unmanned Aircraft In-Flight Failure. 10th AIAA Aviation Technology, Integration, and Operations (ATIO) Conference, 2010. DOI: 10.2514/6.2010-9056.

[9] Tatem, A. J. WorldPop, open data for spatial demography. Scientific Data, 2017, 4: 170004. DOI: 10.1038/sdata.2017.4.

[10] Shenzhen Municipal Public Security Bureau. Notice on strengthening safety protection of the Shenzhen Bao'an International Airport clearance area (Shen Gong Gui [2017] No. 3), 2017-03-14.

[11] State Council of China; Central Military Commission. Interim Regulations on the Flight Management of Unmanned Aircraft (Decree No. 761), 2023; effective 2024-01-01.
