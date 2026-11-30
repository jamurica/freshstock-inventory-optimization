"""Zestawienie wrażliwości z wyników wspólnego runnera A."""

import pandas as pd

from analysis.statistics import METRICS, SCOPE, paired_summary, summarize


def sensitivity_tables(base, variants):
    base = base[base.scenario_id.isin(["S0", "S4"])]
    combined = pd.concat([base, variants], ignore_index=True)
    groups = ["condition_id", "scenario_id"] + SCOPE
    return summarize(combined, groups, METRICS), paired_summary(combined, [("S0", "S4")])

