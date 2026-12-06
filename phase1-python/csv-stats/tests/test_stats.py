import pytest

def empty_csv_file(tmp_path):
    file_path = tmp_path / "empty.csv"
    file_path.write_text("")
    return file_path