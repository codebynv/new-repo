"""Safe UTF-8 text file reading, writing, appending, and line inspection.

Level: Beginner
Author: Nirav Vala

Sample Output:
    Wrote 3 lines to notes.txt
    Line count: 4, Word count: 12
"""

from pathlib import Path
import tempfile


def write_lines(path: Path, lines: list[str]) -> int:
    """Write lines to a UTF-8 file and return number of lines written."""
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as handle:
        for line in lines:
            handle.write(line.rstrip("\n") + "\n")
    return len(lines)


def append_line(path: Path, line: str) -> None:
    """Append a single line to a UTF-8 text file."""
    with path.open("a", encoding="utf-8") as handle:
        handle.write(line.rstrip("\n") + "\n")


def summarize_text_file(path: Path) -> dict[str, int]:
    """Count lines, words, and characters in a text file."""
    if not path.is_file():
        raise FileNotFoundError(f"File not found: {path}")

    line_count = 0
    word_count = 0
    char_count = 0

    with path.open("r", encoding="utf-8") as handle:
        for line in handle:
            line_count += 1
            word_count += len(line.split())
            char_count += len(line)

    return {"lines": line_count, "words": word_count, "chars": char_count}


def main() -> None:
    """Demonstrate text file operations inside an isolated temp directory."""
    with tempfile.TemporaryDirectory() as tmp_dir:
        notes_path = Path(tmp_dir) / "notes.txt"
        written = write_lines(
            notes_path,
            ["Python File I/O", "Always use UTF-8", "Context managers close files"],
        )
        append_line(notes_path, "Even when errors happen")

        stats = summarize_text_file(notes_path)
        assert written == 3
        assert stats["lines"] == 4
        assert stats["words"] == 14

        print(f"Wrote {written} initial lines, appended 1 line")
        print("Text file summary:", stats)


if __name__ == "__main__":
    main()
