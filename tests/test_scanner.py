from pathlib import Path
from organizer.scanner import scan_directory


def test_scan_directory_finds_files(tmp_path: Path):
    file1 = tmp_path / "a.txt"
    file2 = tmp_path / "b.py"

    file1.write_text("Hello")
    file2.write_text("World")

    files = scan_directory(tmp_path)

    assert file1 in files
    assert file2 in files

