"""Sell Sunscreen to a Vampire — make.fun one-line entry.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output). Python 3.13 standard library only, no network.
Deterministic: two runs produce byte-identical output.
"""

import os
from pathlib import Path

ENTRY = "Sunlight is just a subscription you can't cancel \u2014 our SPF 100 is the ad-blocker."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    path = output_dir / "entry.txt"
    data = (ENTRY + "\n").encode("utf-8")
    path.write_bytes(data)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
