"""Entry for the One Percent: One Last Line competition."""

from pathlib import Path

LINE = "I'm at 1%. Tell my charger I loved him, and tell the group chat I died before seeing those photos."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    """Write the entry line with a trailing newline to /output/entry.txt."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(f"{LINE}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
