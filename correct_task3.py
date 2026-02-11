from math import isfinite
from typing import Iterable, Any

def average_valid_measurements(values: Iterable[Any]) -> float:
    total = 0.0
    count = 0

    for v in values:
        if v is None:
            continue
        try:
            x = float(v)
        except (TypeError, ValueError):
            continue  # non-numeric -> invalid measurement

        if not isfinite(x):
            continue  # NaN/inf -> invalid measurement

        total += x
        count += 1

    return total / count if count else 0.0
