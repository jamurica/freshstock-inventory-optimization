"""Tabele i wykresy FreshStock bez uruchamiania symulacji."""

import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns
import yaml

from analysis.sensitivity import sensitivity_tables
from analysis.statistics import METRICS, ROOT, SCOPE, load_run, paired_summary, summarize

COSTS = {
    "holding_cost": "Utrzymanie",
    "waste_cost": "Przeterminowanie",
    "ordering_cost": "Zamawianie",
    "shortage_cost": "Braki",
}


def save(fig, directory, name):
    fig.tight_layout()
    fig.savefig(directory / f"{name}.png", dpi=180)
    plt.close(fig)


def generate_plots(full_dir, sensitivity_dir, output_dir):
    """Czytaj kompletne wyniki i zapisz tables/ oraz figures/ pod output_dir."""
    base, daily, _ = load_run(full_dir, "full")
    variants, _, _ = load_run(sensitivity_dir, "sensitivity")
    summary = summarize(base, ["condition_id", "scenario_id"] + SCOPE, METRICS)
    paired = paired_summary(base)
    sensitivity, sensitivity_pairs = sensitivity_tables(base, variants)
    output_dir = Path(output_dir)
    figures, tables = output_dir / "figures", output_dir / "tables"
    figures.mkdir(parents=True, exist_ok=True)
    tables.mkdir(parents=True, exist_ok=True)
    for name, frame in {
        "baseline_summary": summary, "baseline_paired": paired,
        "sensitivity_summary": sensitivity, "sensitivity_paired": sensitivity_pairs,
    }.items():
        frame.to_csv(tables / f"{name}.csv", index=False)

    with (ROOT / "config/simulation.yaml").open(encoding="utf-8") as stream:
        target = yaml.safe_load(stream)["fill_rate_target_pct"]
    sns.set_theme(style="whitegrid", palette="colorblind")
    portfolio = base[base.scope == "portfolio"]
    means = portfolio.groupby("scenario_id")[METRICS].mean()
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.scatter(means.total_cost, means.fill_rate_pct)
    offsets = {"S0": (-28, 8), "S1": (-28, 8), "S2": (8, 8),
               "S3": (8, 8), "S4": (8, -14)}
    for scenario, row in means.iterrows():
        ax.annotate(scenario, (row.total_cost, row.fill_rate_pct),
                    xytext=offsets[scenario], textcoords="offset points")
    ax.margins(x=0.12, y=0.15)
    ax.axhline(target, color="0.35", linestyle="--", label=f"Cel {target}%")
    ax.set(xlabel="Średni roczny koszt portfela [PLN]", ylabel="Średni Fill Rate [%]")
    ax.legend()
    save(fig, figures, "cost_fill_rate")

    example = daily[(daily.seed == 0) & daily.sku.eq("P01") & daily.day.lt(60)]
    fig, ax = plt.subplots(figsize=(9, 4))
    ax.plot(example[example.scenario_id == "S0"].day,
            example[example.scenario_id == "S0"].demand, color="0.3", label="Popyt wspólny")
    for scenario in ("S0", "S4"):
        rows = example[example.scenario_id == scenario]
        ax.plot(rows.day, rows.forecast_1d, label=f"Prognoza {scenario}")
    ax.set(xlabel="Dzień pomiaru", ylabel="P01, seed 0 [szt./dzień]")
    ax.legend()
    save(fig, figures, "demand_forecast")

    inventory = daily.groupby(["scenario_id", "seed", "day"]).closing_inventory.sum()
    trend = inventory.groupby(["scenario_id", "day"]).mean().unstack(0)
    fig, ax = plt.subplots(figsize=(9, 4))
    trend.rolling(7, min_periods=1).mean().plot(ax=ax)
    ax.set(xlabel="Dzień pomiaru", ylabel="Zapas portfela [szt.]")
    ax.legend(title="Średnia po seedach i do 7 dni")
    save(fig, figures, "inventory")

    fig, ax = plt.subplots(figsize=(7, 4))
    means[list(COSTS)].rename(columns=COSTS).plot.bar(stacked=True, ax=ax, rot=0)
    ax.set(xlabel="Scenariusz", ylabel="Średni roczny koszt [PLN]")
    save(fig, figures, "cost_components")

    fig, ax = plt.subplots(figsize=(7, 4))
    means.expired_units.plot.bar(ax=ax, rot=0)
    ax.set(xlabel="Scenariusz", ylabel="Średnia roczna liczba wycofanych sztuk")
    save(fig, figures, "waste")

    fig, ax = plt.subplots(figsize=(7, 4))
    sns.boxplot(portfolio, x="scenario_id", y="total_cost", order=means.index.tolist(), ax=ax)
    ax.set(xlabel="Scenariusz", ylabel="Roczny koszt portfela [PLN]")
    save(fig, figures, "cost_boxplot")

    matrix = base[base.scope == "sku"].pivot_table(
        index="sku", columns="scenario_id", values="fill_rate_pct")
    fig, ax = plt.subplots(figsize=(7, 6))
    sns.heatmap(matrix, annot=True, fmt=".1f", cmap="RdBu", center=target,
                cbar_kws={"label": "Fill Rate [%]"}, ax=ax)
    ax.set(xlabel="Scenariusz", ylabel="SKU")
    save(fig, figures, "sku_fill_rate")

    pairs = sensitivity_pairs[sensitivity_pairs.scope == "portfolio"]
    fig, axes = plt.subplots(1, 3, figsize=(12, 4))
    labels = {"total_cost": "Oszczędność S0−S4 [PLN]",
              "fill_rate_pct": "Zmiana FR S4−S0 [p.p.]",
              "waste_rate_pct": "Spadek WR S0−S4 [p.p.]"}
    for ax, (metric, label) in zip(axes, labels.items()):
        rows = pairs[pairs.metric == metric].set_index("condition_id").loc[
            ["BASE", "A1", "A2", "A3", "A4", "A5"]]
        ax.errorbar(rows.index, rows["mean"],
                    yerr=np.abs([rows["mean"] - rows.ci_low, rows.ci_high - rows["mean"]]),
                    fmt="o", capsize=3)
        ax.axhline(0, color="0.4", linestyle="--")
        ax.set(ylabel=label)
    save(fig, figures, "sensitivity")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--full-dir", type=Path, default=ROOT / "results/runs/full")
    parser.add_argument("--sensitivity-dir", type=Path, default=ROOT / "results/runs/sensitivity")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "results")
    args = parser.parse_args()
    try:
        generate_plots(args.full_dir, args.sensitivity_dir, args.output_dir)
    except (OSError, ValueError) as error:
        parser.exit(1, f"{error}\n")

