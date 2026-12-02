import re
from pathlib import Path

NOTES_DIR = (Path(__file__).parents[1] / "notes").resolve()


def list_files(pattern: str = "*.md") -> list[str]:
    """List markdown files in the notes directory matching a glob pattern."""
    return sorted(str(p.relative_to(NOTES_DIR)) for p in NOTES_DIR.glob(pattern))


def grep(pattern: str, max_results: int = 30) -> list[str]:
    """
    Search all markdown files in the notes directory for lines matching `pattern`
    (case-insensitive regex). Returns lines as 'file:lineno: text'.
    """
    rx = re.compile(pattern, re.IGNORECASE)
    hits: list[str] = []
    for f in sorted(NOTES_DIR.rglob("*.md")):
        for i, line in enumerate(f.read_text().splitlines(), start=1):
            if rx.search(line):
                rel = f.relative_to(NOTES_DIR)
                hits.append(f"{rel}:{i}: {line.strip()}")
                if len(hits) >= max_results:
                    return hits
    return hits


def read_file(path: str) -> str:
    """Read a markdown file by relative path. Refuses paths outside the notes directory."""
    target = (NOTES_DIR / path).resolve()
    if not target.is_relative_to(NOTES_DIR):
        raise ValueError(f"Path {path} is outside the notes directory")
    return target.read_text()