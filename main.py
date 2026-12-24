#!/usr/bin/env python3
"""Eight Feet — socks for octopuses.

Copies the shopfront portrait (art.png, 600x800) to /output/entry.png,
honouring MAKEFUN_OUTPUT_DIR when the harness sets it.
"""
import os
import shutil
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    source = here / "art.png"
    if not source.is_file():
        raise SystemExit(f"missing shopfront image: {source}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    shutil.copyfile(source, target)
    print(f"wrote {target} ({target.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
