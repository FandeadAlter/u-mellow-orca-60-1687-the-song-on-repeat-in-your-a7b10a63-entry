"""When the Clocks Stop — a make.fun entry.

Writes a single-line reflection on a song kept on repeat to
``entry.txt`` inside the directory named by the ``OUTPUT_DIR``
environment variable (default: ``/output``).
"""

import os
import stat
from pathlib import Path

# The exact entry text: one line, no trailing newline when written.
ENTRY_TEXT = (
    "Time by Pink Floyd: I looped it through one whole rainy winter, "
    "waiting out all those ticking clocks for the sudden silence and "
    "the bass line that slips in after it."
)


def validate(text: str) -> None:
    """Validate that the entry is a single line of at most 200 characters."""
    if "\n" in text or "\r" in text:
        raise ValueError("Entry text must be a single line.")
    if not text:
        raise ValueError("Entry text must not be empty.")
    if len(text) > 200:
        raise ValueError(
            f"Entry text is {len(text)} characters; the limit is 200."
        )


def main() -> None:
    """Write the validated entry text to ``$OUTPUT_DIR/entry.txt``."""
    validate(ENTRY_TEXT)

    # Resolve the output directory, creating parents as needed.
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"

    # Write the exact text with no trailing newline.
    entry_path.write_text(ENTRY_TEXT, encoding="utf-8")

    # Ensure the file is world-readable (mode 0644) for the grader.
    os.chmod(entry_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
