# Emits the bounty line. Nothing clever happens at runtime:
# the joke is fixed, the file write is the whole program.
from pathlib import Path

LINE = "Ship it Friday: Monday-me is paid the same as Friday-me, and he has had all weekend to become the kind of person who fixes this."


def emit(destination: Path) -> bool:
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        return False
    return True


if __name__ == "__main__":
    if not emit(Path("/output/entry.txt")):
        emit(Path("output") / "entry.txt")
