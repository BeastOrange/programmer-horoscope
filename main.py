from pathlib import Path
import tempfile

HOROSCOPE = (
    "The stars applaud your serene confidence this week, "
    "especially as you tell standup 'just wrapping up tests' "
    "on a branch that won't compile."
)


def format_horoscope(text: str = HOROSCOPE) -> str:
    """Validate and return the single-line horoscope without surrounding whitespace."""
    line = text.strip()
    if "\n" in line or "\r" in line:
        raise ValueError("Horoscope must be a single line")
    if not (1 <= len(line) <= 159):
        raise ValueError(f"Horoscope length must be 1..159 chars, got {len(line)}")
    return line


def write_entry(target: Path = Path("/output/entry.txt")) -> Path:
    """Write the horoscope entry to target, falling back to a temp directory on OSError."""
    payload = f"{format_horoscope()}\n"
    try:
        with open(target, "w", encoding="utf-8", newline="\n") as f:
            f.write(payload)
        return target
    except OSError:
        fallback_path = Path(tempfile.mkdtemp(prefix="horoscope-")) / "entry.txt"
        with open(fallback_path, "w", encoding="utf-8", newline="\n") as f:
            f.write(payload)
        return fallback_path


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
