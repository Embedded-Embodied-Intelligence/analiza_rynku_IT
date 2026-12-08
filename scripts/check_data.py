"""Sprawdza pliki data/results_YYYY.csv przed uruchomieniem notatnika.

Użycie:  python scripts/check_data.py
"""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
YEARS = [2023, 2024, 2025, 2026]

# Kolumny wymagane (dowolna z nazw alternatywnych) – zgodne z notatnikiem
REQUIRED = {
    "MainBranch": ["MainBranch", "CodeMain"],
    "Employment": ["Employment"],
    "RemoteWork": ["RemoteWork", "WorkSetting", "Remote", "WorkRemote"],
    "EdLevel": ["EdLevel", "Education", "EducationLevel"],
    "DevType": ["DevType", "Role"],
    "OrgSize": ["OrgSize", "CompanySize"],
    "Country": ["Country"],
    "Currency": ["Currency"],
    "CompTotal": ["CompTotal", "Compensation"],
    "ConvertedCompYearly": ["ConvertedCompYearly", "ConvertedComp"],
    "LanguageHaveWorkedWith": ["LanguageHaveWorkedWith", "LanguagesHaveWorkedWith", "LanguageWorkedWith"],
    "DatabaseHaveWorkedWith": ["DatabaseHaveWorkedWith", "DatabasesHaveWorkedWith", "DatabaseWorkedWith"],
    "AISelect": ["AISelect", "AIUse", "AISelectUse"],
    "Staż (YearsCodePro lub WorkExp)": ["YearsCodePro", "WorkExp", "YearsWorkExp"],
}


def main() -> int:
    ok = True
    for year in YEARS:
        path = DATA / f"results_{year}.csv"
        if not path.exists():
            print(f"❌ {path.name}: brak pliku (instrukcja: data/README.md)")
            ok = False
            continue
        size_mb = path.stat().st_size / 1024**2
        if size_mb < 1 and path.read_text(errors="ignore").startswith("version https://git-lfs"):
            print(f"❌ {path.name}: to wskaźnik Git LFS ({size_mb * 1024:.0f} KB), a nie dane")
            ok = False
            continue
        header = {c.lower() for c in pd.read_csv(path, nrows=0).columns}
        missing = [name for name, cands in REQUIRED.items() if not any(c.lower() in header for c in cands)]
        if missing:
            print(f"❌ {path.name}: {size_mb:,.0f} MB, brak kolumn: {', '.join(missing)}")
            ok = False
        else:
            warn = "  ⚠️ podejrzanie mały plik" if size_mb < 20 else ""
            print(f"✅ {path.name}: {size_mb:,.0f} MB, {len(header)} kolumn{warn}")
    print("\nWszystko gotowe – można uruchomić notatnik." if ok else "\nPopraw pliki powyżej przed uruchomieniem notatnika.")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
