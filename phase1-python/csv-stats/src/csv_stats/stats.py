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

def compute_stats(rows: list[dict[str, str]]) -> tuple[list[ColumnStats], list[str]]:
    """Computes statistics for each column in the CSV data."""
    if not rows:
        return []

    columns = rows[0].keys()
    stats_list = []

    for column in columns:
        values = [to_float(row[column]) for row in rows if to_float(row[column]) is not None]
        count = len(values)
        minimum = min(values) if values else None
        maximum = max(values) if values else None
        mean = statistics.mean(values) if values else None
        median = statistics.median(values) if values else None

        stats_list.append(ColumnStats(
            name=column,
            count=count,
            minimum=minimum,
            maximum=maximum,
            mean=mean,
            median=median
        ))

    return stats_list