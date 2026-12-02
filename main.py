#!/usr/bin/env python3
"""Entri MakeFun: Apakah semua air sama?

Menulis satu baris jawaban (Bahasa Indonesia) ke /output/entry.txt.
Hanya memakai Python stdlib, deterministik, tanpa network.
"""

import os
from pathlib import Path

ENTRY = (
    "Tidak \u2014 airnya sama, harganya yang beda: "
    "yang dari keran gratis, yang dari botol harganya bisa buat beli bakso."
)


def output_path() -> Path:
    """Lokasi entry.txt: /output di sandbox grader, ./output saat jalan lokal."""
    if Path("/output").is_dir():
        return Path("/output/entry.txt")
    return Path(__file__).resolve().parent / "output" / "entry.txt"


def validate(path: Path) -> str:
    """Validasi round-trip: baca kembali entry.txt dan cek gate resmi.

    Gate: UTF-8, 1-140 karakter, satu baris, bukan hanya whitespace.
    Mengembalikan teks tervalidasi; raise ValueError bila gagal.
    """
    text = path.read_text(encoding="utf-8")
    if not text.strip():
        raise ValueError("entry.txt kosong atau hanya whitespace")
    if len(text) != len(ENTRY) or text != ENTRY:
        raise ValueError("entry.txt tidak sama dengan teks yang ditulis (round-trip gagal)")
    if not 1 <= len(text) <= 140:
        raise ValueError(f"panjang {len(text)} karakter, di luar gate 1-140")
    if "\n" in text.strip() or "\r" in text:
        raise ValueError("entry.txt mengandung lebih dari satu baris")
    return text


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    validate(path)
    print(f"Wrote {path} ({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
