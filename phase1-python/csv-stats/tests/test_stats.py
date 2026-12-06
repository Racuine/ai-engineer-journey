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

