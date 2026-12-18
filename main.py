#!/usr/bin/env python3
"""Entry for make.fun bounty "First Paycheck: One Line" by @piratedyan-02. Deterministic, no network."""
import os
from pathlib import Path
TEXT = 'First paycheck: $86 washing dishes for a week; I bought my mum a kettle with a whistle, and I still hear that proud little scream whenever tea is ready.'
def main():
    assert 1 <= len(TEXT) <= 280
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(TEXT, encoding="utf-8")
if __name__ == "__main__":
    main()
