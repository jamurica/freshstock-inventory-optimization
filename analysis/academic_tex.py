"""Tabele raportu wyprowadzone bezpośrednio z agregatów."""

import math


def number(value, digits=2):
    if not math.isfinite(value):
        return "—"
    if round(value, digits) == 0:
        value = 0
    value = f"{value:,.{digits}f}".replace(",", r"\,").replace(".", ",")
    return value.replace("-", "−")


def interval(row, digits):
    return f"[{number(row.ci_low, digits)}; {number(row.ci_high, digits)}]"


def table(name, header, rows):
    body = [r"\toprule", " & ".join(header) + r"\\", r"\midrule"]
    body.extend(" & ".join(row) + r"\\" for row in rows)
    return "\\newcommand{\\" + name + "}{%\n" + "\n".join(body) + "\n\\bottomrule\n}\n"


def make_tables(path, outputs):
    """Wstawiaj w LaTeX tabelę wraz z nagłówkiem; caption i układ należą do raportu."""
    result = []
    summary = outputs["summary"].query("scope == 'portfolio'").set_index(
        ["condition_id", "scenario_id", "metric"])
    paired = outputs["paired"].query("scope == 'portfolio'").set_index(
        ["condition_id", "before", "after", "metric"])
    grid = outputs["cost_grid"].set_index(["parameter", "rate", "metric"])
    metric_labels = {"total_cost": "Koszt [PLN]", "fill_rate_pct": "FR [p.p.]",
                     "waste_rate_pct": "WR [p.p.]", "expired_units": "Wycofania [szt.]"}

    def mean(condition, scenario, metric, digits=2):
        return number(summary.loc[condition, scenario, metric]["mean"], digits)

    result.append(table("BaseResults", ["Wariant", "Koszt [PLN]", r"FR [\%]", "Wycofania [szt.]",
                                        "Zapas [szt.]", r"WAPE [\%]"], [
        [f"S{i}"] + [mean("BASE", f"S{i}", metric, digits) for metric, digits in [
            ("total_cost", 2), ("fill_rate_pct", 3), ("expired_units", 1),
            ("average_inventory", 1), ("wape_pct", 3)]]
        for i in range(5)]))
    result.append(table("CostComponents", ["Wariant", "Utrzymanie", "Wycofania", "Zamawianie", "Braki"], [
        [f"S{i}"] + [mean("BASE", f"S{i}", metric) for metric in
                     ("holding_cost", "waste_cost", "ordering_cost", "shortage_cost")]
        for i in range(5)]))
    rows = []
    for before, after in [("S0", "S1"), ("S0", "S2"), ("S1", "S3"), ("S2", "S3"), ("S3", "S4"), ("S0", "S4")]:
        cost, fr = (paired.loc["BASE", before, after, metric] for metric in ("total_cost", "fill_rate_pct"))
        rows.append([f"{before} → {after}", number(cost["mean"]), interval(cost, 2),
                     number(fr["mean"], 4), interval(fr, 4)])
    result.append(table("BasePairs", ["Para", "Koszt [PLN]", "95\\% CI kosztu", "FR [p.p.]", "95\\% CI FR"], rows))

    result.append(table("VariantResults", ["Warunek", r"FR S0 [\%]", r"FR S4 [\%]",
                                            "Koszt S0 [PLN]", "Koszt S4 [PLN]", "S4 $-$ S0 [PLN]"], [
        [cond, mean(cond, "S0", "fill_rate_pct"), mean(cond, "S4", "fill_rate_pct"),
         mean(cond, "S0", "total_cost", 0), mean(cond, "S4", "total_cost", 0),
         number(paired.loc[cond, "S0", "S4", "total_cost"]["mean"], 0)]
        for cond in ("BASE", "A1", "A2", "A3", "A4", "A5")]))

    stress_rows = []
    for scenario in ("S0", "S3", "S4"):
        for metric, label in metric_labels.items():
            label = label.replace("[p.p.]", r"[\%]")
            line = summary.loc["A6", scenario, metric]
            digits = 3 if metric.endswith("_pct") else 1
            stress_rows.append([scenario, label, number(line["mean"], digits),
                                number(line.sd, digits), interval(line, digits)])
    result.append(table("StressResults", ["Wariant", "Miara", "Średnia", "SD", r"95\% CI"], stress_rows))
    rows = []
    for cond, before in [("BASE", "S3"), ("A6", "S0"), ("A6", "S3")]:
        for metric, label in metric_labels.items():
            line = paired.loc[cond, before, "S4", metric]
            precision = 4 if metric.endswith("_pct") else 2
            rows.append([cond, f"{before} → S4", label, number(line["mean"], precision),
                         interval(line, precision)])
    result.append(table("StressPairs", ["Warunek", "Para", "Miara", "Zmiana", r"95\% CI"], rows))
    trace_columns = ["decisions", "cap_binding", "projection_expiry", "alert_snapshots",
                     "alert_batch_snapshots", "alert_unit_snapshots", "alert_value_snapshots"]
    traced = outputs["policy_c_trace"].groupby("condition_id")[trace_columns].sum()
    result.append(table("TraceResults", ["Warunek", "Decyzje", "Limit", "Projekcja", "Dodatnie migawki",
                                         "Partie", "Sztuki", "PLN"], [
        [cond] + [number(traced.loc[cond, column], 1 if column.endswith(("unit_snapshots", "value_snapshots")) else 0)
                  for column in trace_columns] for cond in ("BASE", "A5", "A6")]))

    labels = {"ordering_sku": "Pozycja SKU", "ordering_supplier_day": "Dostawca–dzień",
              "holding": "Utrzymanie", "shortage": "Braki"}
    choices = [("ordering_sku", 0), ("ordering_sku", 0.5), ("ordering_sku", 10),
               ("ordering_supplier_day", 10), ("ordering_supplier_day", 15),
               ("holding", 0.04), ("holding", 0.06), ("shortage", 0.10), ("shortage", 1.0)]
    rows = []
    for key, rate in choices:
        means = [number(grid.loc[key, rate, metric]["mean"]) for metric in ("S0", "S4", "delta")]
        rows.append([labels[key], number(rate)] + means + [interval(grid.loc[key, rate, "delta"], 2)])
    result.append(table("CostGrid", ["Zmienna", "Stawka", "S0 [PLN]", "S4 [PLN]", "S4 $-$ S0", r"95\% CI [PLN]"], rows))
    rows = [[str(row.cycles), str(row.hourly_rate), number(row.released_hours),
             number(row.gross), number(row.annual_net), number(row.year_one), number(row.payback_years)]
            for row in outputs["p1_value"].itertuples()]
    result.append(table("WorkValue", ["Cykle/rok", "PLN/h", "Godziny", "Brutto [PLN]",
                                      "Netto [PLN]", "Rok 1 [PLN]", "Zwrot [lata]"], rows))
    path.write_text("".join(result), encoding="utf-8")
