"""Rysuj wektory do prezentacji ze zweryfikowanych agregatów FreshStock."""

import csv
from pathlib import Path

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, MaxNLocator

OUTPUT = Path(__file__).resolve().parent
TABLES = OUTPUT.parents[1] / "results" / "tables"
INK = "#13313d"
MUTED = "#3e5a65"
TEAL = "#10796e"
BASELINE = "#536d79"
GRID = "#cfdce1"
AMBER = "#9c4a26"


def rows(filename):
    with (TABLES / filename).open(encoding="utf-8", newline="") as stream:
        return list(csv.DictReader(stream))


def polish(value, digits):
    return f"{value:,.{digits}f}".replace(",", " ").replace(".", ",")


def save(figure, name):
    figure.savefig(OUTPUT / f"{name}.pdf", metadata={"CreationDate": None})
    plt.close(figure)


def outcome_plot(summary, condition, scenarios, output):
    """Trzy miary obok siebie, z tym samym porządkiem wariantów."""
    panels = [
        ("total_cost", "Roczny koszt [tys. PLN]", 1000, 2),
        ("fill_rate_pct", "Realizacja popytu [%]", 1, 3),
        ("expired_units", "Wycofania [szt./rok]", 1, 1),
    ]
    figure, axes = plt.subplots(1, 3, figsize=(10.8, 3.05), sharey=True)
    colors = [TEAL if scenario == "S4" else BASELINE for scenario in scenarios]
    for axis, (metric, title, scale, digits) in zip(axes, panels):
        values = [summary[condition, scenario, metric] / scale for scenario in scenarios]
        axis.set_title(title, fontsize=14.5, loc="left", fontweight="bold", pad=10)
        axis.grid(axis="x", color=GRID, linewidth=0.75)
        axis.set_axisbelow(True)
        axis.set_yticks(range(len(scenarios)), scenarios, fontweight="bold")
        axis.tick_params(axis="y", length=0, pad=7)
        if metric == "fill_rate_pct":
            axis.axvline(95, color=AMBER, linestyle="--", linewidth=1.3)
            axis.scatter(values, range(len(scenarios)), c=colors, s=36, zorder=3)
            axis.set_xlim(94.6, 100)
            axis.set_xticks([95, 96, 98, 100])
            offset = -0.13
            alignment = "right"
        else:
            axis.barh(range(len(scenarios)), values, color=colors, height=0.53)
            maximum = max(values)
            axis.set_xlim(0, 1.35 * maximum)
            axis.xaxis.set_major_locator(MaxNLocator(nbins=4, integer=True))
            axis.xaxis.set_major_formatter(FuncFormatter(lambda value, _: polish(value, 0)))
            offset = 0.035 * maximum
            alignment = "left"
        for index, value in enumerate(values):
            axis.text(value + offset, index, polish(value, digits), va="center",
                      ha=alignment, fontsize=13.3, color=INK)
    axes[0].invert_yaxis()
    figure.subplots_adjust(left=0.07, right=0.976, top=0.83, bottom=0.16, wspace=0.26)
    save(figure, output)


def ordering_plot(grid, thresholds):
    """Dwie jednostki kosztu zamawiania przy bazowych pozostałych stawkach."""
    figure, axes = plt.subplots(1, 2, figsize=(10.8, 3.75), layout="constrained")
    panels = [
        ("ordering_sku", "Opłata za pozycję SKU", "PLN / pozycję"),
        ("ordering_supplier_day", "Opłata za dokument dostawca–dzień", "PLN / dokument"),
    ]
    for axis, (parameter, title, unit) in zip(axes, panels):
        series = sorted((row for row in grid if row["parameter"] == parameter and row["metric"] == "delta"),
                        key=lambda row: float(row["rate"]))
        rates = [float(row["rate"]) for row in series]
        means = [float(row["mean"]) / 1000 for row in series]
        lower = [float(row["ci_low"]) / 1000 for row in series]
        upper = [float(row["ci_high"]) / 1000 for row in series]
        axis.set_title(title, fontsize=14.3, loc="left", fontweight="bold", pad=10)
        axis.set_ylabel("S4 − S0 [tys. PLN/rok]", fontsize=12.4)
        axis.set_xlabel(unit, fontsize=12.4)
        axis.fill_between(rates, lower, upper, color=TEAL, alpha=0.19)
        axis.plot(rates, means, marker="o", markersize=4, linewidth=1.8, color=TEAL)
        axis.axhline(0, color=MUTED, linestyle="--", linewidth=1.0)
        axis.scatter(thresholds[parameter], 0, c=AMBER, s=40, zorder=5)
        axis.set_xticks([0, 5, 10, 15])
        axis.yaxis.set_major_formatter(FuncFormatter(lambda value, _: f"{value:g}".replace(".", ",")))
        axis.grid(color=GRID, alpha=0.8, linewidth=0.7)
        axis.set_axisbelow(True)
    save(figure, "ordering_cost")


def main():
    plt.rcParams.update({
        "font.family": "DejaVu Sans",
        "font.size": 12,
        "text.color": INK,
        "axes.labelcolor": INK,
        "axes.edgecolor": GRID,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.spines.left": False,
        "xtick.color": MUTED,
        "ytick.color": INK,
        "pdf.fonttype": 42,
    })
    summary = {
        (row["condition_id"], row["scenario_id"], row["metric"]): float(row["mean"])
        for row in rows("academic_summary.csv") if row["scope"] == "portfolio"
    }
    thresholds = {row["parameter"]: float(row["threshold"])
                  for row in rows("academic_cost_thresholds.csv")}
    outcome_plot(summary, "BASE", ["S0", "S1", "S2", "S3", "S4"], "outcomes_base")
    outcome_plot(summary, "A6", ["S0", "S3", "S4"], "outcomes_a6")
    ordering_plot(rows("academic_cost_grid.csv"), thresholds)


if __name__ == "__main__":
    main()
