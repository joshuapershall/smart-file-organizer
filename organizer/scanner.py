from pathlib import Path


def scan_directory(root: Path) -> list[Path]:
    """
    Recursively scan a directory and return all files.
    """
    if not root.exists():
        raise FileNotFoundError(f"{root} does not exist")

    if not root.is_dir():
        raise NotADirectoryError(f"{root} is not a directory")

    files: list[Path] = []

    for path in root.rglob("*"):
        if path.is_file():
            files.append(path)

    return files