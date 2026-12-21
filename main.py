import os
import sys
from pathlib import Path

TEXT = "A teaspoon is not a measure here; grams are. For 100g, weigh 80g perfumer's alcohol, 3g almond, 4g coffee, 2g tuberose, 2g jasmine sambac, 4g tonka bean, 2g cacao, 3g vanilla. Stir, cover; macerate 14 days dark, shake daily. Patch-test one drop 24h; stop if irritated."


def output_dir() -> str:
    return os.environ.get("MAKEFUN_OUTPUT_DIR", os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    destination = Path(output_dir())
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_bytes(TEXT.encode("utf-8"))
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
