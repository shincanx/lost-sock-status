#!/usr/bin/env python3
"""Funniest Lost Sock Status Update - entry program.

Writes one status update (at most 120 characters) in the voice of a lost
sock to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Standard library only, deterministic, no network.
"""
import os
from pathlib import Path

ENTRY = "Status update: the cat adopted me as her baby. She grooms me at 3 a.m. and hisses at anyone who tries to fold me."

def main() -> None:
    # Gate: the entry must be 1 to 120 characters, not only whitespace.
    if not 1 <= len(ENTRY) <= 120 or not ENTRY.strip():
        raise ValueError(f"entry must be 1-120 chars, got {len(ENTRY)}")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    entry_path = out_dir / "entry.txt"
    entry_path.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)

if __name__ == "__main__":
    main()
