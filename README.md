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
    A[("Raw SO surveys<br/>2023–2026<br/>234,715 rows")] --> B["Schema audit<br/>20 canonical variables, 9 aliases<br/>WorkExp proxy r = 0.94"]
    B --> C["Filtering<br/>19 European countries,<br/>professionals, full-time / B2B<br/>61,559 rows"]
    C --> D["Cleaning<br/>2024 FX gap repair (+3,957 salaries),<br/>2–98% percentiles per country & year<br/>41,963 rows"]
    D --> E["Act II · Statistics<br/>χ², Kruskal-Wallis,<br/>Mann-Whitney + effect sizes"]
    D --> F["Act III · FP-Growth<br/>tech-stack rules<br/>2023 vs. 2026"]
    D --> G["Acts IV–V · ML<br/>regression R² = 0.49,<br/>classification ROC-AUC = 0.80"]
```

## Key findings

| | |
|---|---|
| **Data funnel** | **234,715** raw responses → **61,559** European professionals → **41,963** clean rows (66–73% retention in every year) |
| **Schema drift** | The 2026 questionnaire was redesigned (`CodeMain`, `WorkSetting`, `Education`, `Role`, `Compensation`, …) – handled by an alias map (9 mappings). `YearsCodePro` was dropped in 2025+, `WorkExp` validated as a proxy: **r = 0.942** (n = 25,679) |
| **Data-quality bug found** | In the 2024 file Stack Overflow stopped converting local salaries to USD after `ResponseId` **41,188** → **3,957** salaries (**29.4%** of 2024 salaries) recovered with empirical exchange rates |
| **Remote work (H1)** | No mass return to the office – a shift from **remote (36% → 30%)** to **hybrid (53% → 61%)**; in-person stays at ~10%. Significant but weak (Cramér's V = 0.07) |
| **Salaries (H2)** | Median **+12.7% in USD** but only **+6.2% in EUR** – about half of the "growth" is a weaker dollar (EUR/USD 1.07 → 1.14–1.16) |
| **AI (H3)** | Adoption **41% → 88%**, but the pay gap is negligible (median +2.5%, r = 0.02) |
| **Tech ecosystems (H4)** | Microsoft stack (C#, SQL Server, PowerShell, Azure) and PHP/MariaDB web stack with lift ≈ 4; PHP stack strengthens in 2026 |
| **Regression (H5)** | Ridge **R² = 0.41** vs. HistGradientBoosting **R² = 0.49** (MAE ≈ 19.4k USD); country and experience dominate |
| **Classification (H5)** | `HighEarner` (above country-year median): RandomForest **ROC-AUC = 0.80**; experience is the key driver |

<p align="center">
  <img src="figures/4_1_tryb_pracy_chi2.png" width="49%" alt="Remote work mix 2023–2026">
  <img src="figures/4_2_place_w_czasie.png" width="49%" alt="Salaries over time, USD vs EUR">
</p>
<p align="center">
  <img src="figures/3_3_luka_walutowa_decyle.png" width="49%" alt="2024 currency conversion gap">
  <img src="figures/6_3_waznosc_cech_regresja.png" width="49%" alt="Permutation importance">
</p>

## Repository structure

```text
analiza_rynku_IT/
├── analiza_rynku_it_2023_2026.ipynb   # main notebook (Polish), executed – the presentation itself
├── data/
│   └── README.md                      # data sources, file names, schema changes
├── figures/                           # charts saved by the notebook
├── scripts/
│   ├── download_data.py               # downloads the 4 survey files + SHA-256 check
│   └── check_data.py                  # verifies data files (size, Git LFS pointers, columns)
├── runbook.md                         # project plan, requirements and defence script (Polish)
├── requirements.txt
├── Makefile
└── LICENSE
```

## How to run

```bash
git clone https://github.com/Embedded-Embodied-Intelligence/analiza_rynku_IT.git
cd analiza_rynku_IT

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

make all      # = download data (~600 MB) → check files → execute the notebook (~1 min)
```

Runs comfortably on an 8 GB laptop (MacBook Pro M1): only ~20 columns are loaded per file (`usecols`), the merged frame takes ~240 MB.

## Methodological notes

- **Repeated cross-sections, not a panel.** `ResponseId` restarts every year; we compare populations, not individuals.
- **Exact matching of categories.** "Developer by profession" is matched exactly (the substring also appears in *"…but am **not** a developer by profession"*); technology flags use exact list membership (*Java* ≠ *JavaScript*).
- **Common technology vocabulary.** In 2026 the platform question also covers package managers and build tools (npm, NuGet, Cargo…), so rules are mined on technologies present in both compared years.
- **Unknown ≠ dropped.** Optional questions get an explicit `Unknown` category, so rows with valid salaries stay in the analysis; tests on remote work or AI exclude `Unknown`.
- **No leakage.** `CompTotal`, `Currency` and derived columns are never used as model features.

## Data & license

Data: [Stack Overflow Annual Developer Survey](https://survey.stackoverflow.co/) ([archive](https://github.com/StackExchange/Survey/tree/main/packages/archive)), licensed under the [Open Database License (ODbL)](https://opendatacommons.org/licenses/odbl/1-0/). Raw CSV files are **not** included in this repository.
Code: MIT License – see [LICENSE](LICENSE).

**Author:** Kamil Piejko · ORCID [0009-0009-6785-8232](https://orcid.org/0009-0009-6785-8232)
