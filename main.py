"""One line, one trick: Mum's telur balado.

Writes the entry line to /output/entry.txt, falling back to
./entry.txt when /output is not writable. Deterministic, offline,
standard library only.
"""

from pathlib import Path

ENTRY = (
    "Mum's telur balado: fry boiled eggs till their skins blister and "
    "crackle, then roll them in glossy red chilli paste — Dad counts "
    "all eight before dinner, so none can vanish quietly."
)


def emit() -> None:
    payload = ENTRY + "\n"
    primary = Path("/output/entry.txt")
    try:
        primary.parent.mkdir(parents=True, exist_ok=True)
        primary.write_text(payload, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(payload, encoding="utf-8")


if __name__ == "__main__":
    emit()
