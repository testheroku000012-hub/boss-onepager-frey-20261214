"""Write the unsent one-pager line to /output/entry.txt."""

from pathlib import Path

UNSENT_LINE = (
    "You asked for a one-pager, then commented 'can we expand page "
    "three?' — there is no page three; that was the point."
)


def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(UNSENT_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
