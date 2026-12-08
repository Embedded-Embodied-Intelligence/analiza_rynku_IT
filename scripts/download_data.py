"""Pobiera surowe dane ankiety Stack Overflow 2023–2026 do data/ i weryfikuje sumy SHA-256.

Źródło: oficjalne archiwum StackExchange/Survey (pliki Git LFS, ~600 MB łącznie).
Użycie:  python scripts/download_data.py      (pliki już pobrane i poprawne są pomijane)
"""
from __future__ import annotations

import hashlib
import shutil
import sys
import urllib.request
from pathlib import Path

BASE = "https://media.githubusercontent.com/media/StackExchange/Survey/main/packages/archive"
DATA = Path(__file__).resolve().parents[1] / "data"

# plik docelowy -> (ścieżka w archiwum, SHA-256 z wskaźnika Git LFS)
FILES = {
    "results_2023.csv": ("2023/results.csv", "828874a3cf0fa1bbb4c3da6a87e5822b8563bbc04b21f9869479480dbcff410c"),
    "results_2024.csv": ("2024/results.csv", "7f2c2dbf6989d00b80a7351de4bb3af4b52b21cc52d5c947891bbc4f4e5cbe49"),
    "results_2025.csv": ("2025/results.csv", "2d1f65308877282edfb4470520eabbc08cb499118432a3dcec6a66c086aa2baa"),
    "results_2026.csv": ("2026/survey_results_public.csv", "ad520b4d5d71f240141e63f0d6f81a3b1898cbdc69efe9ea985496533b15fc2c"),
    "schema_2026.csv": ("2026/survey_results_schema.csv", None),
}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def main() -> int:
    DATA.mkdir(exist_ok=True)
    ok = True
    for name, (src, expected) in FILES.items():
        target = DATA / name
        if target.exists() and (expected is None or sha256(target) == expected):
            print(f"✔ {name}: już pobrany")
            continue
        print(f"↓ {name} …", end=" ", flush=True)
        tmp = target.with_suffix(".part")
        with urllib.request.urlopen(f"{BASE}/{src}") as resp, tmp.open("wb") as out:
            shutil.copyfileobj(resp, out, length=1 << 20)
        if expected and sha256(tmp) != expected:
            print("❌ niezgodna suma SHA-256")
            tmp.unlink()
            ok = False
            continue
        tmp.replace(target)
        print(f"✅ {target.stat().st_size / 1024**2:,.0f} MB")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
