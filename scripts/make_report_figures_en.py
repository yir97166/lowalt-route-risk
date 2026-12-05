"""生成报告专用图：按最终印刷宽度（6.5 in，约 16.5 cm）设计，300 dpi。

与 figures/ 下的归档图不同，这里字号按 9–10 pt 设计；插入 Word 时按 16.4 cm
宽放置，缩放比≈1.0，字号不会被压小。
"""
from __future__ import annotations

import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
os.environ.setdefault("MPLCONFIGDIR", str(ROOT / ".cache" / "matplotlib"))
sys.path.insert(0, str(ROOT))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
import numpy as np  # noqa: E402
import pandas as pd  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402
from matplotlib.patches import Polygon as MplPolygon, Rectangle  # noqa: E402
from pyproj import Transformer  # noqa: E402
from shapely.geometry import box as sbox  # noqa: E402

plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["Microsoft YaHei", "SimHei", "Arial", "DejaVu Sans"],
    "axes.unicode_minus": False,
    "font.size": 7.5,
    "axes.titlesize": 8,
    "axes.labelsize": 7.5,
    "xtick.labelsize": 7,
    "ytick.labelsize": 7,
    "legend.fontsize": 7,
    "legend.frameon": False,
    "axes.spines.right": False,
    "axes.spines.top": False,
    "axes.linewidth": 0.7,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "figure.dpi": 150,
    "savefig.dpi": 600,
    "pdf.fonttype": 42,
    "svg.fonttype": "none",
})

from src.config import load_config  # noqa: E402
from src.data import load_grid_arrays  # noqa: E402
from src.graph import build_graph  # noqa: E402
from src.grid import build_grid  # noqa: E402
from src.mask import blocked_mask, feasible_od, zone_geometries  # noqa: E402
from src.router import plan_route, plan_route_weighted, route_exposure_m  # noqa: E402

OUT = ROOT / "figures" / "report_en"
OUT.mkdir(parents=True, exist_ok=True)

NAVY = "#1F3864"
BLUE = "#0072B2"
CYAN = "#009E73"
MAGENTA = "#CC79A7"
RED = "#D55E00"
GREY = "#7F7F7F"
BASE = "#4D4D4D"


def _mesh_edges(grid, cfg):
    t = Transformer.from_crs(cfg.crs_metric, cfg.crs_input, always_xy=True)
    xe, ye = np.meshgrid(grid.x_edges, grid.y_edges)
    lon, lat = t.transform(xe, ye)
    return lon, lat


def fig_airspace(cfg, grid):
    zones = zone_geometries(cfg)
    fig, ax = plt.subplots(figsize=(6.5, 4.9))
    aoi = [v / 1000.0 for v in grid.bounds_metric()]
    aoi_poly = sbox(*grid.bounds_metric())

    for name, geom in zones:
        xs, ys = geom.exterior.xy
        if name == "szx_airport_protection_zone":
            ax.add_patch(MplPolygon(list(zip([v / 1000 for v in xs], [v / 1000 for v in ys])),
                                    closed=True, facecolor=RED, alpha=0.16,
                                    edgecolor=RED, lw=1.0, ls="--", zorder=1))
            inter = geom.intersection(aoi_poly)
            for poly in getattr(inter, "geoms", [inter]):
                if poly.is_empty:
                    continue
                x2, y2 = poly.exterior.xy
                ax.add_patch(MplPolygon(list(zip([v / 1000 for v in x2], [v / 1000 for v in y2])),
                                        closed=True, facecolor=RED, alpha=0.30,
                                        edgecolor="none", zorder=2))
        else:
            ax.add_patch(MplPolygon(list(zip([v / 1000 for v in xs], [v / 1000 for v in ys])),
                                    closed=True, facecolor="#9CA3AF", alpha=0.55,
                                    edgecolor="#6B7280", lw=0.8, zorder=2))

    ax.add_patch(Rectangle((aoi[0], aoi[1]), aoi[2] - aoi[0], aoi[3] - aoi[1],
                           fill=False, edgecolor=NAVY, lw=1.3, zorder=3))

    core = next(od for od in cfg.od_pairs if od.role == "core")
    blocked = blocked_mask(cfg, grid)
    origin, dest, _ = feasible_od(cfg, grid, blocked, core)
    exposure = load_grid_arrays(cfg, grid)[1]
    route = plan_route_weighted(build_graph(grid, blocked), grid,
                                (origin.row, origin.col), (dest.row, dest.col),
                                exposure, 1.0)
    xs = [grid.xs[c] / 1000 for _, c in route.cells]
    ys = [grid.ys[r] / 1000 for r, _ in route.cells]
    ax.plot(xs, ys, color=CYAN, lw=2.4, zorder=5)
    ax.scatter([grid.xs[origin.col] / 1000], [grid.ys[origin.row] / 1000],
               marker="^", s=60, c="#2E7D32", edgecolors="white", zorder=6)
    ax.scatter([grid.xs[dest.col] / 1000], [grid.ys[dest.row] / 1000],
               marker="v", s=60, c=BLUE, edgecolors="white", zorder=6)
    ax.annotate("Luohu", (grid.xs[origin.col] / 1000, grid.ys[origin.row] / 1000),
                xytext=(-6, 9), ha="right", textcoords="offset points", fontsize=8)
    ax.annotate("Futian", (grid.xs[dest.col] / 1000, grid.ys[dest.row] / 1000),
                xytext=(6, -12), textcoords="offset points", fontsize=8)

    ax.set_xlim(aoi[0] - 2, aoi[2] + 2)
    ax.set_ylim(aoi[1] - 2, aoi[3] + 2)
    ax.set_aspect("equal")
    ax.set_xlabel("Easting (km)")
    ax.set_ylabel("Northing (km)")
    ax.grid(alpha=0.15, lw=0.4)
    handles = [
        Line2D([], [], color=CYAN, lw=2.2, label="Core OD route (λ=1)"),
        Rectangle((0, 0), 1, 1, facecolor=RED, alpha=0.25, edgecolor=RED,
                  ls="--", label="Airport clearance corridor (hard)"),
        Rectangle((0, 0), 1, 1, facecolor="#9CA3AF", alpha=0.6,
                  edgecolor=GREY, label="Illustrative no-fly polygon"),
        Line2D([], [], color=NAVY, lw=1.3, label="AOI boundary"),
    ]
    ax.legend(handles=handles, loc="upper center", bbox_to_anchor=(0.5, -0.14),
              ncol=2, frameon=False, fontsize=7.2, handlelength=1.8,
              columnspacing=1.4, handletextpad=0.6)
    bx, by = aoi[2] - 11.0, aoi[1] + 2.2
    ax.plot([bx, bx + 5.0], [by, by], color="#333333", lw=1.6,
            solid_capstyle="butt", zorder=8)
    ax.plot([bx, bx], [by - 0.35, by + 0.35], color="#333333", lw=1.0, zorder=8)
    ax.plot([bx + 5.0, bx + 5.0], [by - 0.35, by + 0.35], color="#333333", lw=1.0, zorder=8)
    ax.text(bx + 2.5, by + 0.6, "5 km", ha="center", va="bottom", fontsize=7, zorder=8)
    fig.tight_layout()
    fig.savefig(OUT / "fig1_airspace.png", bbox_inches="tight")
    fig.savefig(OUT / "fig1_airspace.pdf", bbox_inches="tight")
    plt.close(fig)


def fig_population(cfg, grid):
    pop, _ = load_grid_arrays(cfg, grid)
    lon, lat = _mesh_edges(grid, cfg)
    fig, ax = plt.subplots(figsize=(6.5, 4.5))
    cmap = plt.get_cmap("viridis").copy()
    cmap.set_bad("#D9D9D9")
    shown = np.where(pop > 0, np.log10(pop + 1), np.nan)
    mesh = ax.imshow(shown, cmap=cmap, origin="upper",
                     extent=[lon.min(), lon.max(), lat.min(), lat.max()],
                     aspect="auto", interpolation="nearest")
    cb = fig.colorbar(mesh, ax=ax, pad=0.02)
    cb.set_label("Population (people per 200 m cell)", fontsize=8)
    cb.set_ticks([0, 1, 2, 3])
    cb.set_ticklabels(["1", "10", "100", "1,000"])
    cb.ax.tick_params(labelsize=7)
    ax.set_xlabel("Longitude (°E)")
    ax.set_ylabel("Latitude (°N)")
    ax.set_title("WorldPop 2020 population aggregated to 200 m grid", fontsize=9)
    ax.grid(alpha=0.10, lw=0.3)
    fig.tight_layout()
    fig.savefig(OUT / "fig2_population.png", bbox_inches="tight")
    fig.savefig(OUT / "fig2_population.pdf", bbox_inches="tight")
    plt.close(fig)


def fig_routes(cfg, grid):
    pop, exposure = load_grid_arrays(cfg, grid)
    lon, lat = _mesh_edges(grid, cfg)
    blocked = blocked_mask(cfg, grid)
    graph = build_graph(grid, blocked)
    core = next(od for od in cfg.od_pairs if od.role == "core")
    origin, dest, _ = feasible_od(cfg, grid, blocked, core)
    s, g = (origin.row, origin.col), (dest.row, dest.col)
    base = plan_route(graph, grid, s, g)
    mid = plan_route_weighted(graph, grid, s, g, exposure, 0.5)
    det = plan_route_weighted(graph, grid, s, g, exposure, 1.2)
    trafo = Transformer.from_crs(cfg.crs_metric, cfg.crs_input, always_xy=True)

    def _c(route):
        return route_exposure_m(graph, route.cells, exposure)

    fig, ax = plt.subplots(figsize=(6.5, 4.0))
    ax.imshow(np.log10(pop + 1), cmap="Greys", origin="upper",
              extent=[lon.min(), lon.max(), lat.min(), lat.max()],
              aspect="auto", alpha=0.55, interpolation="nearest")
    for route, color, ls, label in (
        (base, BASE, "-", f"λ=0 baseline {base.length_m/1000:.3f} km, C={_c(base):.0f}"),
        (mid, "#009E73", (0, (5, 2)), f"λ=0.5 equal-length re-selection {mid.length_m/1000:.3f} km, C={_c(mid):.0f}"),
        (det, "#CC79A7", "-", f"λ=1.2 genuine detour {det.length_m/1000:.3f} km, C={_c(det):.0f}"),
    ):
        xs, ys = zip(*[(grid.xs[c], grid.ys[r]) for r, c in route.cells])
        lons, lats = trafo.transform(xs, ys)
        ax.plot(lons, lats, color=color, lw=2.2, ls=ls, label=label, solid_capstyle="round")
    ax.scatter([origin.lon], [origin.lat], marker="^", s=70, c="#2E7D32",
               edgecolors="white", zorder=5)
    ax.scatter([dest.lon], [dest.lat], marker="v", s=70, c="#0072B2",
               edgecolors="white", zorder=5)
    ax.annotate("Origin (Luohu)", (origin.lon, origin.lat), xytext=(-8, 12), ha="right",
                textcoords="offset points", fontsize=11.5)
    ax.annotate("Destination (Futian)", (dest.lon, dest.lat), xytext=(8, -14), ha="left",
                textcoords="offset points", fontsize=11.5)

    x0, x1 = 113.925, 114.103
    y0, y1 = 22.515, 22.578
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0, y1)
    ax.set_xlabel("Longitude (°E)", fontsize=12)
    ax.set_ylabel("Latitude (°N)", fontsize=12)
    ax.tick_params(labelsize=11)
    ax.set_title("Core OD, zoomed: three solutions inside the corridor", fontsize=13.5)

    inset = ax.inset_axes([0.02, 0.66, 0.30, 0.30])
    inset.imshow(np.log10(pop + 1), cmap="Greys", origin="upper",
                 extent=[lon.min(), lon.max(), lat.min(), lat.max()],
                 aspect="auto", alpha=0.55, interpolation="nearest")
    for route, color, ls in ((base, BASE, "-"), (mid, "#009E73", (0, (4, 2))), (det, "#CC79A7", "-")):
        xs, ys = zip(*[(grid.xs[c], grid.ys[r]) for r, c in route.cells])
        lons, lats = trafo.transform(xs, ys)
        inset.plot(lons, lats, color=color, lw=0.7, ls=ls)
    inset.add_patch(Rectangle((x0, y0), x1 - x0, y1 - y0, fill=False,
                              edgecolor="#D55E00", lw=1.1))
    inset.set_xticks([])
    inset.set_yticks([])
    inset.set_title("AOI overview (box = zoom extent)", fontsize=9, pad=2)

    ax.legend(loc="lower right", fontsize=10, frameon=True, framealpha=0.95,
              edgecolor="#BDBDBD", borderpad=0.5, handlelength=2.2)
    sx, sy = x0 + 0.006, y0 + 0.004
    ax.plot([sx, sx + 0.0195], [sy, sy], color="#333333", lw=1.6, zorder=8)
    ax.plot([sx, sx], [sy - 0.0008, sy + 0.0008], color="#333333", lw=1.0, zorder=8)
    ax.plot([sx + 0.0195, sx + 0.0195], [sy - 0.0008, sy + 0.0008], color="#333333", lw=1.0, zorder=8)
    ax.text(sx + 0.0098, sy + 0.0011, "2 km", ha="center", va="bottom", fontsize=7, zorder=8)
    fig.tight_layout()
    fig.savefig(OUT / "fig3_routes.png", bbox_inches="tight")
    fig.savefig(OUT / "fig3_routes.pdf", bbox_inches="tight")
    plt.close(fig)


def fig_pareto():
    df = pd.read_csv(ROOT / "results" / "pareto_routes.csv")
    df = df[df["od"] == "luohu_to_futian"].reset_index(drop=True)
    fig, ax = plt.subplots(figsize=(6.5, 3.4))

    colors = [BASE, "#009E73", "#CC79A7"]
    names = ["λ=0: pure distance", "λ=0.025–0.80: equal-length, low exposure", "λ=0.825–2.0: genuine detour"]
    labels = [
        "λ=0 baseline\n7.014 km, C=3,922",
        "λ=0.025–0.80 equal-length\n7.014 km, C=3,242 (−17.4%)",
        "λ=0.825–2.0 genuine detour\n7.511 km, C=2,626 (−33.1%)",
    ]
    for i, (_, r) in enumerate(df.iterrows()):
        ax.scatter(r["length_km"], r["c_proxy_m"], s=95, color=colors[i],
                   edgecolors="white", linewidths=1.0, zorder=3, label=names[i])
    
    text_pos = [(7.045, 3960), (7.045, 3390), (7.18, 2610)]
    for i, ((_, r), lab, pos) in enumerate(zip(df.iterrows(), labels, text_pos)):
        ax.annotate(lab, xy=(r["length_km"], r["c_proxy_m"]), xytext=pos,
                    fontsize=10.2, va="top", ha="left", color=colors[i],
                    arrowprops=dict(arrowstyle="-", color=colors[i], lw=0.8,
                                    shrinkA=2, shrinkB=5))

    ax.annotate("", xy=(7.49, 2650), xytext=(7.035, 3230),
                arrowprops=dict(arrowstyle="->", color="#8C8C8C", lw=1.0,
                                linestyle=(0, (4, 3)), shrinkA=4, shrinkB=6))
    ax.text(7.055, 2765, "Same route family: +7.09% distance\nand a further −19.0% C", fontsize=9.6, color="#666666")

    ax.set_xlabel("Route length (km)", fontsize=11)
    ax.set_ylabel("Cumulative exposure C (proxy·m)", fontsize=11)
    ax.set_title("Three solutions for the core OD: equal-length tie-break and genuine detour", fontsize=12)
    ax.set_xlim(6.98, 7.62)
    ax.set_ylim(2450, 4080)
    ax.grid(alpha=0.15, lw=0.4)
    ax.tick_params(labelsize=11)
    fig.tight_layout()
    fig.savefig(OUT / "fig4_pareto.png", bbox_inches="tight")
    fig.savefig(OUT / "fig4_pareto.pdf", bbox_inches="tight")
    plt.close(fig)


def main() -> None:
    cfg = load_config()
    grid = build_grid(cfg)
    fig_airspace(cfg, grid)
    fig_population(cfg, grid)
    fig_routes(cfg, grid)
    fig_pareto()
    for p in sorted(OUT.glob("*.png")):
        print(f"图：{p}")


if __name__ == "__main__":
    main()
