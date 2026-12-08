# Dane wejściowe / Input data

Surowe pliki CSV **nie są** wersjonowane w repozytorium (łącznie ~600 MB, `.gitignore` je pomija).
Notatnik oczekuje w tym folderze plików:

```text
data/
├── results_2023.csv
├── results_2024.csv
├── results_2025.csv
├── results_2026.csv
└── schema_2026.csv      # słownik pytań (treść pytania dla każdej kolumny)
```

## Najprościej: skrypt

```bash
python scripts/download_data.py     # albo: make data
```

Skrypt pobiera pliki z oficjalnego archiwum [StackExchange/Survey](https://github.com/StackExchange/Survey/tree/main/packages/archive) (Git LFS) i sprawdza ich sumy SHA-256. Pliki już pobrane i poprawne są pomijane.

## Ręcznie

| Rocznik | Plik w archiwum `packages/archive/` | Nazwa w `data/` | Rozmiar |
|---|---|---|---|
| 2023 | `2023/results.csv` | `results_2023.csv` | 151 MB |
| 2024 | `2024/results.csv` | `results_2024.csv` | 152 MB |
| 2025 | `2025/results.csv` | `results_2025.csv` | 134 MB |
| 2026 | `2026/survey_results_public.csv` | `results_2026.csv` | 117 MB |
| 2026 | `2026/survey_results_schema.csv` | `schema_2026.csv` | 0,1 MB |

Bezpośredni link do pliku: `https://media.githubusercontent.com/media/StackExchange/Survey/main/packages/archive/<rok>/<plik>`.
Alternatywnie: portal <https://survey.stackoverflow.co/> → *Download Full Data Set (CSV)* (w ZIP plik nazywa się `survey_results_public.csv`).

Plik ważący ~1 KB to wskaźnik Git LFS, a nie dane. Kontrola: `python scripts/check_data.py` (albo `make check`).

## Zmiany schematu między edycjami

Edycja 2026 ma przebudowany kwestionariusz – notatnik mapuje nowe nazwy kolumn automatycznie (rozdział 2.2):
`CodeMain` → `MainBranch`, `WorkSetting` → `RemoteWork`, `Education` → `EdLevel`, `Role` → `DevType`, `Compensation` → `CompTotal`,
`LanguagesHaveWorkedWith`, `DatabasesHaveWorkedWith`, `CloudPlatHaveWorkedWith` → nazwy z lat 2023–2025, `AISentiment` → `AISent`.
Od 2025 r. brak `YearsCodePro` – używany jest zwalidowany zamiennik `WorkExp`.

Licencja danych: Open Database License (ODbL) – © Stack Overflow.
