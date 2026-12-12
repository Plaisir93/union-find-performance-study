"""Make the plots and a summary table from results/geometric.csv.
Run:  python -m experiments.plots      (after python -m experiments.benchmark)
Outputs go to results/.
"""
import csv
import statistics
from collections import defaultdict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SERIES = [  # key, label, color, marker
    ("none", "No tricks", "#257de0", "o"),
    ("rank", "Rank only", "#f47230", "s"),
    ("compress", "Compression only", "#00b894", "^"),
    ("both", "Rank + compression", "#f2a600", "D"),
]
PRIM = ("prim", "Prim (binary heap)", "#ee7fac", "v")
TEXT, MUTED = "#191919", "#666666"


def load(path):
    by_n = defaultdict(list)
    with open(path) as f:
        for row in csv.DictReader(f):
            by_n[int(row["n"])].append(row)
    return dict(sorted(by_n.items()))


def avg(rows, key):
    return statistics.mean(float(r[key]) for r in rows)


def style(ax, title, ylabel):
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_title(title, loc="left", color=TEXT, fontsize=13, pad=12)
    ax.set_xlabel("Number of vertices n (log scale)", color=MUTED)
    ax.set_ylabel(ylabel, color=MUTED)
    ax.grid(True, which="major", color="#e6e6e6", linewidth=0.8)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#cccccc")
    ax.tick_params(colors=MUTED)


def line(ax, ns, ys, label, color, marker, end_label=True, dy=0):
    ax.plot(ns, ys, color=color, linewidth=2, marker=marker, markersize=7,
            markeredgecolor="white", markeredgewidth=1.5, label=label)
    if end_label:
        ax.annotate(label, (ns[-1], ys[-1]), xytext=(8, dy), textcoords="offset points",
                    va="center", color=TEXT, fontsize=9)


def main():
    data = load("results/geometric.csv")
    ns = list(data)

    # 1. Average find path length
    fig, ax = plt.subplots(figsize=(8, 5))
    for key, label, color, marker in SERIES:
        line(ax, ns, [avg(data[n], f"path_{key}") for n in ns], label, color, marker)
    style(ax, "Average find path length vs. graph size", "Parent steps per find (log scale)")
    ax.legend(frameon=False, loc="upper left")
    ax.set_xlim(right=ns[-1] * 3)
    fig.tight_layout()
    fig.savefig("results/find_path.png", dpi=200)

    # 2. Full Kruskal time (4 versions) + Prim
    fig, ax = plt.subplots(figsize=(8, 5))
    for key, label, color, marker in SERIES:
        line(ax, ns, [avg(data[n], f"kruskal_{key}") for n in ns], label, color, marker,
             end_label=(key == "none"))
    key, label, color, marker = PRIM
    ys = [avg(data[n], "prim") for n in ns]
    line(ax, ns, ys, label, color, marker, end_label=False)
    ax.annotate("Other 3 Kruskal\nversions + Prim\n(overlap)", (ns[-1], ys[-1]),
                xytext=(8, 0), textcoords="offset points", va="center", color=TEXT, fontsize=9)
    style(ax, "MST running time vs. graph size", "Seconds, median of 5 runs (log scale)")
    ax.legend(frameon=False, loc="upper left")
    ax.set_xlim(right=ns[-1] * 3)
    fig.tight_layout()
    fig.savefig("results/runtime.png", dpi=200)

    # 3. Union-Find part only (edges pre-sorted, so sorting time is excluded)
    fig, ax = plt.subplots(figsize=(8, 5))
    for key, label, color, marker in SERIES:
        line(ax, ns, [avg(data[n], f"uf_{key}") for n in ns], label, color, marker,
             dy={"rank": 9, "compress": -3, "both": -12}.get(key, 0))
    style(ax, "Union-Find time only (edges pre-sorted)", "Seconds, median of 5 runs (log scale)")
    ax.legend(frameon=False, loc="upper left")
    ax.set_xlim(right=ns[-1] * 3)
    fig.tight_layout()
    fig.savefig("results/uf_only.png", dpi=200)

    # 4. Summary table (markdown) for slides / report
    out = ["| n | m (avg) | Kruskal none (s) | rank | compress | both | Prim (s) "
           "| UF-only none (s) | UF-only both (s) | speed-up none/both | path none | path both |",
           "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for n in ns:
        r = data[n]
        out.append(
            f"| {n:,} | {avg(r, 'm'):,.0f} | {avg(r, 'kruskal_none'):.4f} | "
            f"{avg(r, 'kruskal_rank'):.4f} | {avg(r, 'kruskal_compress'):.4f} | "
            f"{avg(r, 'kruskal_both'):.4f} | {avg(r, 'prim'):.4f} | "
            f"{avg(r, 'uf_none'):.4f} | {avg(r, 'uf_both'):.4f} | "
            f"{avg(r, 'kruskal_none') / avg(r, 'kruskal_both'):.1f}x | "
            f"{avg(r, 'path_none'):.1f} | {avg(r, 'path_both'):.2f} |")
    with open("results/summary.md", "w") as f:
        f.write("\n".join(out) + "\n")
    print("\n".join(out))
    print("wrote results/find_path.png, results/runtime.png, results/uf_only.png, results/summary.md")


if __name__ == "__main__":
    main()
