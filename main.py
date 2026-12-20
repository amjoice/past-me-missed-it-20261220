import os
from pathlib import Path

LINE = "I set three reminders, bought your card early, and hid it so well that me, past me, and the card all missed your birthday together."


def output_file() -> Path:
    """Resolve the entry path, honoring the grader's output override."""
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    directory.mkdir(parents=True, exist_ok=True)
    return directory / "entry.txt"


def render() -> str:
    """Return the excuse as a single newline-terminated line."""
    excuse = " ".join(LINE.split())
    if not excuse or "\n" in excuse:
        raise ValueError("the excuse must be one non-empty line")
    return excuse + "\n"


def main() -> None:
    target = output_file()
    target.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
