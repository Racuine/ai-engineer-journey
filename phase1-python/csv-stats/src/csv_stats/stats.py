import csv
from csv_stats.models import ColumnStats
import statistics

def read_csv(file_path) -> list[dict[str, str]]:
    """Reads a CSV file and returns its contents as a list of dictionaries."""
    with open(file_path, mode='r', newline='') as csvfile:
        reader = csv.DictReader(csvfile)
        return [row for row in reader]

def to_float(value: str) -> float | None:
    """Converts a string to a float, returning None for empty strings or not numbers."""
    if not value:
        return None
    try:
        return float(value)
    except ValueError:
        return None

def compute_stats(
    rows: list[dict[str, str]],
) -> tuple[list[ColumnStats], list[str]]:
    """Compute stats for numeric columns; return them plus ignored column names."""
    if not rows:
        return [], []

    stats_list: list[ColumnStats] = []
    ignored: list[str] = []

    for column in rows[0]:
        converted = (to_float(row[column]) for row in rows)
        values = [v for v in converted if v is not None]

        if not values:
            ignored.append(column)
            continue

        stats_list.append(
            ColumnStats(
                name=column,
                count=len(values),
                minimum=min(values),
                maximum=max(values),
                mean=statistics.mean(values),
                median=statistics.median(values),
            )
        )

    return stats_list, ignored