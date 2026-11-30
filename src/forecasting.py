"""Prognoza krocząca aktualizowana po zaobserwowaniu dziennego popytu."""

from collections import deque
from statistics import mean, stdev


class Forecast:
    def __init__(self, first_day, history, weeks, error_window):
        self.history_mean = mean(history)
        self.history_sd = stdev(history)
        self._weekdays = [deque(maxlen=weeks) for _ in range(7)]
        self._errors = deque(maxlen=error_window)
        for day, demand in enumerate(history, start=first_day):
            values = self._weekdays[day % 7]
            if len(values) == weeks:
                self._errors.append(demand - mean(values))
            values.append(demand)

    def predict(self, day):
        return mean(self._weekdays[day % 7])

    def observe(self, day, demand):
        self._errors.append(demand - self.predict(day))
        self._weekdays[day % 7].append(demand)

    @property
    def error_sd(self):
        return stdev(self._errors)
