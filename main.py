"""Writes one loading-screen tip for surviving everyday adult life."""

import os

TIP = (
    "Tip: The laundry chair is not furniture, it is a save point — "
    "clear it before the boss fight called guests."
)


def main() -> None:
    line = TIP.strip()
    assert len(line.split()) <= 25, len(line.split())
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
