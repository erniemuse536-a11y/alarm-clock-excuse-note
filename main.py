#!/usr/bin/env python3
"""Tulis catatan alasan satu baris dari sudut pandang jam alarm."""

import os
import stat
from pathlib import Path

ENTRY = (
    "Please excuse him — I'm his alarm clock, and I chose silence this "
    "morning to set a healthy boundary; for years, every time I spoke up, "
    "he hit me until I stopped."
)
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not 1 <= len(ENTRY) <= 200:
        raise ValueError(f"Entry harus 1-200 karakter, sekarang {len(ENTRY)}.")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("Entry harus tepat satu baris.")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in ENTRY):
        raise ValueError("Entry tidak boleh mengandung karakter kontrol.")
    if ENTRY != ENTRY.strip():
        raise ValueError("Entry tidak boleh punya whitespace di tepi.")

    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)

    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != ENTRY + "\n":
        raise RuntimeError("Verifikasi baca-balik gagal: isi file tidak cocok.")
    if stat.S_IMODE(OUTPUT_PATH.stat().st_mode) != 0o644:
        raise RuntimeError("Verifikasi mode file gagal: harus 0644.")

    print(ENTRY)


if __name__ == "__main__":
    main()
