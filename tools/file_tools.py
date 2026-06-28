from pathlib import Path


def list_files(path: str = ".") -> list[str]:
    """List all files and directories in the given path."""
    return [item.name for item in Path(path).iterdir()]


def read_file(path: str) -> str:
    """Read and return the contents of a file."""
    return Path(path).read_text(encoding="utf-8")


def write_file(path: str, content: str) -> str:
    """Write content to a file."""
    Path(path).write_text(content, encoding="utf-8")
    return f"Successfully wrote to {path}"


def append_file(path: str, content: str) -> str:
    """Append content to a file."""
    with open(path, "a", encoding="utf-8") as file:
        file.write(content)
    return f"Successfully appended to {path}"


def create_directory(path: str) -> str:
    """Create a new directory."""
    Path(path).mkdir(parents=True, exist_ok=True)
    return f"Directory '{path}' created."


def delete_file(path: str) -> str:
    """Delete a file."""
    file = Path(path)

    if not file.exists():
        return "File does not exist."

    file.unlink()
    return f"{path} deleted successfully."


def rename_file(old_path: str, new_path: str) -> str:
    """Rename a file."""
    Path(old_path).rename(new_path)
    return f"Renamed '{old_path}' to '{new_path}'."