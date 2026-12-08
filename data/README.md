# Dane wejściowe / Input data

Surowe pliki CSV **nie są** wersjonowane w repozytorium (łącznie ~600 MB, `.gitignore` je pomija).
Notatnik oczekuje w tym folderze czterech plików:

```text
data/
├── results_2023.csv
├── results_2024.csv
├── results_2025.csv
├── results_2026.csv
└── schema_2026.csv      # opcjonalnie – słownik pytań (treść pytania dla każdej kolumny)
```

## Skąd pobrać

**Oficjalny portal:** <https://survey.stackoverflow.co/> → dla każdego rocznika (2023, 2024, 2025, 2026) przycisk *Download Full Data Set (CSV)*.
W pobranym archiwum ZIP główny plik nazywa się `survey_results_public.csv` (a słownik `survey_results_schema.csv`).

**Archiwum w repozytorium GitHub z paczkami ankiety:** w katalogach poszczególnych lat pliki nazywają się `results.csv` i `schema.csv` – pobierz je przyciskiem *Download raw file*.

Po pobraniu zmień nazwy:

| Rocznik | Plik źródłowy | Nazwa w `data/` |
|---|---|---|
| 2023 | `survey_results_public.csv` / `results.csv` | `results_2023.csv` |
| 2024 | `survey_results_public.csv` / `results.csv` | `results_2024.csv` |
| 2025 | `survey_results_public.csv` / `results.csv` | `results_2025.csv` |
| 2026 | `survey_results_public.csv` / `results.csv` | `results_2026.csv` |
| 2026 | `survey_results_schema.csv` / `schema.csv` | `schema_2026.csv` |

Nie pobieraj folderów `json/`, `site/` ani `survey.pdf` – nie są potrzebne.

## Kontrola po pobraniu

```bash
python scripts/check_data.py
```

Każdy plik `results_YYYY.csv` powinien ważyć ok. **80–200 MB**. Plik ważący ~1 KB to wskaźnik Git LFS, a nie dane – pobierz go ponownie przez *View raw / Download raw file*.
Unikaj okrojonych wersji z Kaggle (< 20 MB): zwykle nie mają kolumn wielokrotnego wyboru (z średnikami), które są potrzebne do reguł asocjacyjnych.

Licencja danych: Open Database License (ODbL) – © Stack Overflow.
