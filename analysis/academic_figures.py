"""Wykresy z analiz akademickich w formacie wektorowym i do podglądu."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def make_figures(output, summary, changes, valuation, daily):
    plt.rcParams.update({"font.size": 10, "pdf.fonttype": 42, "axes.spines.top": False,
                         "axes.spines.right": False, "axes.grid": True, "grid.alpha": 0.22})
    blue, orange, green = "#176987", "#a54824", "#137b68"

    def save(name, fig):
        for extension in ("pdf", "png"):
            fig.savefig(output / f"academic_{name}.{extension}", dpi=180,
                        metadata={"CreationDate": None} if extension == "pdf" else None)
        plt.close(fig)

    base = summary.query("condition_id == 'BASE' and scope == 'portfolio'")
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.2), sharey=True, layout="constrained")
    for ax, metric, title in zip(axes, ("total_cost", "fill_rate_pct"),
                                 ("Roczny koszt [PLN]", "Fill Rate [%]")):
        tab = base[base.metric.eq(metric)]
        mean = tab["mean"]
        ax.errorbar(mean, tab.scenario_id, xerr=[mean-tab.ci_low, tab.ci_high-mean],
                    fmt="o", color=blue, capsize=3)
        ax.set_xlabel(title)
        ax.grid(axis="y", visible=False)
        ax.ticklabel_format(axis="x", style="plain", useOffset=False)
    axes[0].invert_yaxis()
    save("cost_service", fig)

    costs = {"holding_cost": "Utrzymanie", "waste_cost": "Przeterminowanie",
             "ordering_cost": "Zamawianie", "shortage_cost": "Braki"}
    tab = base[base.metric.isin(costs)].pivot(index="scenario_id", columns="metric", values="mean")
    fig, ax = plt.subplots(figsize=(8, 3.6), layout="constrained")
    tab[list(costs)].rename(columns=costs).plot.bar(stacked=True, ax=ax, rot=0,
                                                    color=[blue, "#bc8831", green, orange])
    handles, labels = ax.get_legend_handles_labels()
    ax.legend(handles, labels, ncols=2, loc="upper left", bbox_to_anchor=(1, 1), frameon=False)
    ax.set(xlabel="Scenariusz", ylabel="Roczny koszt [PLN]")
    save("components", fig)

    fig, ax = plt.subplots(figsize=(8, 3.15), layout="constrained")
    demo = daily.query("seed == 0 and sku == 'P01' and day < 60")
    s0, s4 = (demo[demo.scenario_id.eq(s)] for s in ("S0", "S4"))
    ax.plot(s0.day, s0.demand, color="#555555", label="Popyt (ten sam dla S0 i S4)")
    ax.plot(s0.day, s0.forecast_1d, color=blue, label="Prognoza S0")
    ax.plot(s4.day, s4.forecast_1d, color=orange, label="Prognoza S4")
    ax.legend(ncols=3, frameon=False, loc="lower center", bbox_to_anchor=(0.5, 1))
    ax.set(xlabel="Dzień pomiaru", ylabel="P01 [szt./dzień]")
    save("demand", fig)

    fig, ax = plt.subplots(figsize=(8, 3.1), layout="constrained")
    inventory = daily.groupby(["scenario_id", "seed", "day"]).closing_inventory.sum()
    trend = inventory.groupby(["scenario_id", "day"]).mean().unstack(0)
    for variant, color in [("S0", blue), ("S4", orange)]:
        ax.plot(trend.index, trend[variant].rolling(7, min_periods=1).mean(),
                color=color, label=variant)
    ax.legend(frameon=False)
    ax.set(xlabel="Dzień pomiaru", ylabel="Zapas końcowy portfela [szt.]")
    save("inventory", fig)

    compared = changes.query("before == 'S0' and after == 'S4' and scope == 'portfolio'")
    fig, axes = plt.subplots(3, 1, figsize=(8, 6.2), sharex=True, layout="constrained")
    conditions = ["BASE", "A1", "A2", "A3", "A4", "A5"]
    for ax, metric, label in zip(axes, ["total_cost", "fill_rate_pct", "waste_rate_pct"],
                                  ["Koszt [tys. PLN]", "Fill Rate [p.p.]", "WR [p.p.]"]):
        tab = compared[compared.metric.eq(metric)].set_index("condition_id").loc[conditions]
        scale = 1000 if metric == "total_cost" else 1
        means = tab["mean"]
        ax.errorbar(np.arange(len(tab)), means/scale,
                    yerr=[(means-tab.ci_low)/scale, (tab.ci_high-means)/scale],
                    fmt="o", capsize=3, color=blue)
        ax.axhline(0, color="#444444", linestyle="--", linewidth=0.9)
        ax.set_ylabel(label)
    axes[-1].set_xticks(range(len(conditions)), conditions)
    save("scenarios", fig)

    fig, axes = plt.subplots(2, 2, figsize=(8, 5.7), layout="constrained")
    labels = ["Opłata za pozycję SKU [PLN]", "Opłata za dokument dostawca–dzień [PLN]",
              "Utrzymanie [PLN/szt./dzień]", "Współczynnik kosztu braków"]
    for ax, parameter, label in zip(axes.flat,
                                    ("ordering_sku", "ordering_supplier_day", "holding", "shortage"), labels):
        tab = valuation[valuation.parameter.eq(parameter) & valuation.metric.eq("delta")]
        ax.fill_between(tab.rate, tab.ci_low / 1000, tab.ci_high / 1000, alpha=0.18, color=blue)
        ax.plot(tab.rate, tab["mean"] / 1000, marker="o", ms=3, color=blue)
        ax.axhline(0, color="#444444", linestyle="--", linewidth=0.9)
        ax.set(xlabel=label, ylabel="S4 − S0 [tys. PLN]")
    save("cost_grid", fig)
