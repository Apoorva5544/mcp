from pathlib import Path


def word_count(path: str) -> int:
    """Count words in a text file."""
    text = Path(path).read_text(encoding="utf-8")
    return len(text.split())


def line_count(path: str) -> int:
    """Count lines in a file."""
    return len(Path(path).read_text(encoding="utf-8").splitlines())


def find_text(path: str, keyword: str) -> bool:
    """Check if a keyword exists inside a file."""
    return keyword in Path(path).read_text(encoding="utf-8")


def replace_text(path: str, old: str, new: str) -> str:
    """Replace text inside a file."""

    file = Path(path)

    content = file.read_text(encoding="utf-8")

    content = content.replace(old, new)

    file.write_text(content, encoding="utf-8")

    return "Replacement complete."