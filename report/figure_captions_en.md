# Figure captions and one-line takeaways (English)

All figures are 300 dpi and live in `figures/report_en/`.

## Figure 1 — Airspace constraints and the core OD

**File:** `fig1_airspace.png`
**Axes:** Easting (km), Northing (km), EPSG:32649.
**Caption:** Airspace constraints and the core OD. The orange corridor is the official Bao'an clearance area, treated as a hard constraint; the two grey boxes are illustrative no-fly polygons; the green line is the λ = 1 route.
**Takeaway:** Hard constraints remove 4,982 of 12,544 cells (39.72%); the core OD (Luohu–Futian) stays outside the corridor.

## Figure 2 — Three solutions for the core OD

**File:** `fig3_routes.png`
**Axes:** Longitude (°E), Latitude (°N); inset shows the AOI and the zoom extent.
**Caption:** Core OD zoomed: the shortest route (grey), the equal-length re-selection (green dashed) and the genuine detour (magenta). The inset locates the zoom extent within the AOI.
**Takeaway:** At λ = 0.5 the route changes without changing length (C −17.4%); at λ = 1.2 it adds 7.09% length and reduces C by 33.05% relative to λ = 0.

## Figure 3 — The length–exposure plane

**File:** `fig4_pareto.png`
**Axes:** Route length (km), cumulative exposure C (proxy·m).
**Caption:** The three solutions in the length–exposure plane. The vertical step is equal-length re-selection; the rightward move is a genuine detour.
**Takeaway:** The 81-point λ sweep yields only three distinct solutions: the reduction contains two mechanisms, not one continuous trade-off.

## Rules used in all captions

- Say "proxy" and "relative index", never "risk", "probability" or "casualties".
- State the λ value for every number.
- Keep the boundary sentence in the main text, not in the caption.
