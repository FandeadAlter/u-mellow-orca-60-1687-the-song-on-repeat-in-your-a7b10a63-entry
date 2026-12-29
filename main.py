"""When the Clocks Stop — a make.fun entry.

Writes a single-line reflection on a song kept on repeat to
``entry.txt`` inside the directory named by the ``OUTPUT_DIR``
environment variable (default: ``/output``).
"""

import os
from pathlib import Path

# Defaults and limits, named so the intent is clear at a glance.
DEFAULT_OUTPUT_DIR = "/output"
MAX_ENTRY_LENGTH = 200
ENTRY_FILE_MODE = 0o644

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
    if len(text) > MAX_ENTRY_LENGTH:
        raise ValueError(
            f"Entry text is {len(text)} characters; "
            f"the limit is {MAX_ENTRY_LENGTH}."
        )


def main() -> None:
    """Write the validated entry text to ``$OUTPUT_DIR/entry.txt``."""
    validate(ENTRY_TEXT)

    # Resolve the output directory, creating parents as needed.
    # An empty OUTPUT_DIR counts as unset, not as the current directory.
    output_dir = Path(os.environ.get("OUTPUT_DIR") or DEFAULT_OUTPUT_DIR)
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"

    # Write the exact text with no trailing newline.
    entry_path.write_text(ENTRY_TEXT, encoding="utf-8")

    # Ensure the file is world-readable (mode 0644) for the grader.
    os.chmod(entry_path, ENTRY_FILE_MODE)


if __name__ == "__main__":
    main()
