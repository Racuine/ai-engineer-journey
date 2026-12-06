import pytest


@pytest.fixture
def empty_csv_file(tmp_path):
    file_path = tmp_path / "empty.csv"
    file_path.write_text("")
    return file_path

def test_read_csv_empty_file(empty_csv_file):
    from csv_stats.stats import read_csv
    rows = read_csv(empty_csv_file)
    assert rows == []

def test_compute_stats_empty_rows():
    from csv_stats.stats import compute_stats
    stats, ignored = compute_stats([])
    assert stats == []
    assert ignored == []

def test_compute_stats_with_non_numeric_column():
    from csv_stats.stats import compute_stats
    rows = [
        {"A": "1", "B": "x"},
        {"A": "2", "B": "y"},
        {"A": "3", "B": "z"},
    ]
    stats, ignored = compute_stats(rows)
    assert len(stats) == 1  # Only column A should be processed
    assert stats[0].name == "A"
    assert stats[0].count == 3
    assert stats[0].minimum == 1.0
    assert stats[0].maximum == 3.0
    assert stats[0].mean == 2.0
    assert stats[0].median == 2.0
    assert ignored == ["B"]  # Column B should be ignored

def test_compute_stats_with_mixed_columns():
    from csv_stats.stats import compute_stats
    rows = [
        {"A": "1", "B": "2", "C": "x"},
        {"A": "3", "B": "4", "C": "y"},
        {"A": "5", "B": "6", "C": "z"},
    ]
    stats, ignored = compute_stats(rows)
    assert len(stats) == 2  # Columns A and B should be processed
    assert {s.name for s in stats} == {"A", "B"}
    assert ignored == ["C"]  # Column C should be ignored

def test_compute_stats_with_all_non_numeric_columns():
    from csv_stats.stats import compute_stats
    rows = [
        {"A": "x", "B": "y"},
        {"A": "z", "B": "w"},
    ]
    stats, ignored = compute_stats(rows)
    assert stats == []  # No numeric columns to process
    assert ignored == ["A", "B"]  # Both columns should be ignored

def test_compute_stats_with_some_empty_values():
    from csv_stats.stats import compute_stats
    rows = [
        {"A": "1", "B": ""},
        {"A": "2", "B": "3"},
        {"A": "", "B": "4"},
    ]
    stats, ignored = compute_stats(rows)
    assert len(stats) == 2  # Both columns should be processed
    assert {s.name for s in stats} == {"A", "B"}
    assert ignored == []  # No columns should be ignored

def test_compute_stats_with_all_empty_values():
    from csv_stats.stats import compute_stats
    rows = [
        {"A": "", "B": ""},
        {"A": "", "B": ""},
    ]
    stats, ignored = compute_stats(rows)
    assert stats == []  # No numeric columns to process
    assert ignored == ["A", "B"]  # Both columns should be ignored

def test_compute_stats_with_single_row():
    from csv_stats.stats import compute_stats
    rows = [
        {"A": "1", "B": "2"},
    ]
    stats, ignored = compute_stats(rows)
    assert len(stats) == 2  # Both columns should be processed
    assert {s.name for s in stats} == {"A", "B"}
    assert ignored == []  # No columns should be ignored

def test_compute_stats_with_single_column():
    from csv_stats.stats import compute_stats
    rows = [
        {"A": "1"},
        {"A": "2"},
        {"A": "3"},
    ]
    stats, ignored = compute_stats(rows)
    assert len(stats) == 1  # Only column A should be processed
    assert stats[0].name == "A"
    assert stats[0].count == 3
    assert stats[0].minimum == 1.0
    assert stats[0].maximum == 3.0
    assert stats[0].mean == 2.0
    assert stats[0].median == 2.0
    assert ignored == []  # No columns should be ignored
    
