# EU Tech Compensation Trends 2023–2026

**End-to-end data analysis & ML study of the European IT job market (2023–2026) based on Stack Overflow Developer Surveys.**
Covers post-pandemic remote work shifts, AI adoption impact, FP-Growth tech stack rules, and salary prediction (regression & classification).

> 🇵🇱 Projekt zaliczeniowy z przedmiotu *Język Python w analizie danych* (Politechnika Rzeszowska, Inżynieria i Analiza Danych).
> Temat: **„Analiza czynników kształtujących wynagrodzenia i tryb pracy w branży IT (2023–2026)”**. Notatnik jest napisany po polsku.

![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-2.x%20%7C%203.x-150458?logo=pandas)
![scikit-learn](https://img.shields.io/badge/scikit--learn-1.4%2B-F7931E?logo=scikitlearn&logoColor=white)
![License: MIT](https://img.shields.io/badge/License-MIT-green)

---

## Research questions

| # | Question | Method |
|---|---|---|
| H1 | Did the remote / hybrid / in-person mix change after the pandemic? | χ² test of independence + Cramér's V |
| H2 | How did salaries change over time – and how much of it is just the USD exchange rate? | Kruskal-Wallis + ε², medians in USD vs. EUR |
| H3 | Do developers who use AI tools earn more? | Mann-Whitney U + rank-biserial r, control for experience |
| H4 | Which technologies form ecosystems and how did they evolve? | FP-Growth association rules (support, confidence, lift) |
| H5 | How well does a survey profile explain pay? Who earns above their country's median? | Ridge vs. HistGradientBoosting; LogisticRegression vs. RandomForest |

## Pipeline

```mermaid
flowchart LR
    A[("Raw SO surveys<br/>2023–2026")] --> B["Schema audit<br/>canonical variables + aliases<br/>WorkExp proxy validation"]
    B --> C["Filtering<br/>19 European countries,<br/>professionals, full-time / B2B"]
    C --> D["Cleaning<br/>FX gap repair (2024),<br/>2–98% percentiles per country & year"]
    D --> E["Act II · Statistics<br/>χ², Kruskal-Wallis,<br/>Mann-Whitney + effect sizes"]
    D --> F["Act III · FP-Growth<br/>tech-stack rules<br/>first vs. last year"]
    D --> G["Acts IV–V · ML<br/>salary regression,<br/>HighEarner classification"]
```

## Highlights (reference run)

Numbers from the reference execution of the notebook on the full survey files. Every number in the notebook itself is computed live, so re-running it may give slightly different values.

| | |
|---|---|
| Data funnel | **234,715** raw responses → **59,574** European professionals → **41,714** clean rows |
| Data quality fix | Stack Overflow stopped converting local salaries to USD after `ResponseId` 41,188 in the 2024 file → **3,634** salaries (**30.2%** of the 2024 cohort) recovered with empirical exchange rates |
| Experience harmonisation | `YearsCodePro` was dropped in newer editions; `WorkExp` validated as a proxy: **r = 0.942** (n = 25,463) |
| Salaries over time | median **+12.7% in USD** but only **+4.8% in EUR** – most of the "growth" is a weaker dollar (EUR/USD 1.071 → ~1.14–1.16) |
| Regression | Ridge **R² ≈ 0.41** vs. HistGradientBoosting **R² ≈ 0.49** – realistic for self-reported pay, no data leakage |
| Classification | `HighEarner` (above country-year median): **ROC-AUC ≈ 0.80** |

## Repository structure

```text
eu-tech-compensation-trends-2023-2026/
├── analiza_rynku_it_2023_2026.ipynb   # main notebook (Polish) – the presentation itself
├── data/
│   └── README.md                      # how to download results_2023.csv … results_2026.csv
├── figures/                           # charts saved by the notebook (generated on run)
├── scripts/
│   └── check_data.py                  # verifies data files (size, Git LFS pointers, columns)
├── runbook.md                         # project plan, requirements and defence script (Polish)
├── requirements.txt
├── Makefile
└── LICENSE
```

## How to run

```bash
git clone https://github.com/KanadischeMaus/eu-tech-compensation-trends-2023-2026.git
cd eu-tech-compensation-trends-2023-2026

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 1. download the four survey files into data/ (see data/README.md)
python scripts/check_data.py

# 2. run the whole notebook top to bottom (charts land in figures/)
make run          # = jupyter nbconvert --to notebook --execute --inplace analiza_rynku_it_2023_2026.ipynb
```

Runs comfortably on an 8 GB laptop (MacBook Pro M1): only ~20 columns are loaded per file (`usecols`), and memory is released after concatenation.

## Methodological notes

- **Repeated cross-sections, not a panel.** `ResponseId` restarts every year; we compare populations, not individuals.
- **Unknown ≠ dropped.** Optional questions get an explicit `Unknown` category, so rows with valid salaries stay in the analysis; tests on remote work or AI exclude `Unknown`.
- **No leakage.** `CompTotal`, `Currency` and derived columns are never used as model features.
- **Exact technology matching.** Tech flags use exact list membership (substring matching would count *JavaScript* as *Java*).

## Data & license

Data: [Stack Overflow Annual Developer Survey](https://survey.stackoverflow.co/), licensed under the [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/). Raw CSV files are **not** included in this repository.
Code: MIT License – see [LICENSE](LICENSE).

**Author:** Kamil Piejko · [GitHub @KanadischeMaus](https://github.com/KanadischeMaus) · ORCID [0009-0009-6785-8232](https://orcid.org/0009-0009-6785-8232)
