import dataclasses

@dataclasses.dataclass
class ColumnStats(frozen=True):
    """A dataclass to hold statistics about a CSV file."""
    name: str
    count: int
    minimum: float | None
    maximum: float | None
    mean: float | None
    median: float | None