# RUNBOOK PROJEKTOWY: Język Python w analizie danych

**Tytuł projektu (na listę):** *Analiza czynników kształtujących wynagrodzenia i tryb pracy w branży IT (2023–2026)*
**Repozytorium GitHub:** `Embedded-Embodied-Intelligence/analiza_rynku_IT`
**Opis repozytorium GitHub:** `End-to-end data analysis & ML study of the European IT job market (2023–2026) based on Stack Overflow Developer Surveys. Covers post-pandemic remote work shifts, AI adoption impact, FP-Growth tech stack rules, and salary prediction (Regression & Classification).`
**Tagi (About):** `python`, `data-analysis`, `machine-learning`, `scikit-learn`, `pandas`, `association-rules`, `fp-growth`, `stackoverflow-survey`, `eda`, `statistical-analysis`
**Źródło danych:** Stack Overflow Annual Developer Survey – edycje 2023, 2024, 2025, 2026 (pliki `results.csv` / `survey_results_public.csv` oraz `schema.csv`).
**Środowisko docelowe:** macOS (Apple Silicon M1, 8 GB RAM / 512 GB SSD) – lokalny Jupyter Notebook w Cursorze / VS Code (rozszerzenie Jupyter) lub JupyterLab.

---

## 1. Wymagania zaliczeniowe i zasady projektu

Zgodnie z wytycznymi prowadzącego projekt musi spełniać następujące kryteria:

1. **Własny zbiór danych (Kaggle / oficjalne repozytorium SO):** praca na realnych, wieloletnich danych ankietowych z lat 2023–2026.
2. **Spójna opowieść (Data Storytelling – „historia ma się kleić”):** notatnik nie może być zbiorem przypadkowych wykresów. Każdy kolejny rozdział wynika z poprzedniego:
   - *Akt I:* zdefiniowanie rynku i oczyszczenie surowych danych z 4 lat,
   - *Akt II:* weryfikacja statystyczna trendów post-pandemicznych (praca zdalna vs. hybrydowa) oraz związku adopcji AI z płacami,
   - *Akt III:* odkrycie powiązań w ekosystemach technologicznych za pomocą reguł asocjacyjnych (ewolucja koszyka 2023 vs. 2026),
   - *Akt IV:* wycena rynkowa specjalisty IT za pomocą modeli regresji,
   - *Akt V:* klasyfikacja specjalistów zarabiających powyżej mediany krajowej (`HighEarner`).
3. **Obowiązkowe punkty techniczne:**
   - filtrowanie i czyszczenie danych (`pandas`),
   - analiza eksploracyjna (EDA) i testy statystyczne (`scipy.stats`),
   - reguły asocjacyjne (`mlxtend` – algorytm FP-Growth),
   - regresja (`scikit-learn` – model liniowy vs. model drzewiasty),
   - klasyfikacja (`scikit-learn` – klasyfikator binarny z oceną ROC-AUC i macierzą pomyłek),
   - pisemna interpretacja wyników pod każdym krokiem analitycznym.
4. **Warunki organizacyjne:**
   - minimum **1 konsultacja** z częściowo wykonanym projektem przed finalnym oddaniem („Trzeba przyjść min. 1 z czymś już”),
   - zaliczenie polega na **pokazaniu notatnika i opowiedzeniu historii na żywo** (brak prezentacji w PDF/PPTX).

---

## 2. Dane, struktura katalogów i środowisko

### 2.1. Co pobrać

Najprościej: `make data` (= `python scripts/download_data.py`) – skrypt pobiera z oficjalnego archiwum [StackExchange/Survey](https://github.com/StackExchange/Survey/tree/main/packages/archive) pełne pliki z lat 2023–2026 (w 2023–2025 `results.csv`, w 2026 `survey_results_public.csv`) oraz słownik `survey_results_schema.csv` z 2026 r., zapisuje je jako `data/results_YYYY.csv` i `data/schema_2026.csv` i sprawdza sumy SHA-256. Szczegóły: [`data/README.md`](data/README.md).

- Każdy plik `results_YYYY.csv` waży ok. 115–155 MB; plik ~1 KB to wskaźnik Git LFS, a nie dane.
- Nie pobieraj `json/`, `site/` ani `survey.pdf`.
- Kontrola: `make check` (= `python scripts/check_data.py`).

**Dlaczego okno 2023–2026, a nie starsze lata?** Edycja 2023 jako pierwsza zawiera blok pytań o AI (`AISelect`, `AISent`), a od 2023 r. schemat kolumn jest niemal bliźniaczy. Starsze edycje (≤ 2022) nie mają pytań o AI i używają innych nazw kolumn (np. `ConvertedComp`, `LanguageWorkedWith`).

### 2.2. Struktura repozytorium

```text
analiza_rynku_IT/
├── data/
│   ├── README.md
│   ├── results_2023.csv … results_2026.csv   <-- ignorowane przez Git
│   └── schema_2026.csv                        <-- ignorowane przez Git
├── figures/                                   <-- wykresy zapisywane przez notatnik
├── scripts/download_data.py                 <-- pobranie danych + kontrola SHA-256
├── scripts/check_data.py                    <-- kontrola plików i kolumn
├── analiza_rynku_it_2023_2026.ipynb           <-- główny notatnik (prezentacja na obronie)
├── README.md                                  <-- strona projektu (portfolio)
├── runbook.md                                 <-- ten dokument
├── requirements.txt
├── Makefile
├── LICENSE
└── .gitignore                                 <-- pomija data/*.csv i .venv/
```

### 2.3. Inicjalizacja środowiska (macOS / Zsh)

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install --upgrade pip
pip install -r requirements.txt
```

**Dlaczego lokalny Jupyter, a nie Colab?** ~600 MB danych wczytuje się z SSD w kilka sekund (Colab wymaga montowania Dysku), obrona nie zależy od uczelnianego Wi-Fi, panel *Outline* w Cursorze/VS Code pozwala przeskakiwać między rozdziałami, a pamięć RAM jest pod pełną kontrolą (`usecols`, `del` + `gc.collect()` – całość mieści się w kilkuset MB).

---

## 3. Standardy formatowania, czcionek i estetyki notatnika

Na obronie pokazujesz bezpośrednio ekran z notatnikiem, więc musi wyglądać jak profesjonalny raport.

1. **Hierarchia nagłówków:** `#` tylko raz (tytuł), `##` rozdziały (generują nawigację w panelu bocznym), `###` podrozdziały. Rozdziały mają kotwice `<a id="N"></a>`, więc spis treści jest klikalny.
2. **Zasada „Kanapki”:**
   - **Markdown (wprowadzenie):** nagłówek + 1–2 zdania o celu obliczeń lub hipoteza,
   - **Code:** czysty, skomentowany kod; żadnych wydruków na setki wierszy (`.head()`, tabele `Styler`),
   - **Markdown (interpretacja):** zawsze blok cytatu `> **Interpretacja wyników:** …`.
   Dodatkowo komórki kodu kończą się blokiem `> 📊 **Wynik obliczeń:** …` generowanym z kodu – liczby w narracji są zawsze aktualne po *Run All*.
3. **Wyróżnienia i notacja:** pogrubienia dla kluczowych liczb, blok `> **Wniosek kluczowy (Akt …):**` na końcu każdego aktu, wzory w LaTeX ($R^2$, $\alpha = 0{,}05$, $\chi^2$).
4. **Czcionki:** nie zmieniaj ich tagami HTML – zostaw natywny styl środowiska (tekst bezszeryfowy, kod w czcionce stałoszerokościowej). Na wykresach: `Helvetica Neue` → `Arial` → `DejaVu Sans`.
5. **Stała paleta dla roczników** (+ osobne kształty znaczników `o`, `s`, `^`, `D` – czytelne na słabym projektorze i dla osób z zaburzeniami widzenia barw):
   - `2023`: `#4C72B0` (stalowy błękit – początek rewolucji AI),
   - `2024`: `#DD8452` (bursztynowy pomarańcz – faza ekspansji),
   - `2025`: `#55A868` (szmaragdowa zieleń – stabilizacja rynku),
   - `2026`: `#C44E52` (karmazynowa czerwień – najnowszy stan rynku).
6. **Złote zasady wykresu:** tytuł, opis osi X i Y po polsku, `plt.tight_layout()` + `plt.show()` na końcu komórki, jedna spójna paleta w całym projekcie, wykres zapisany do `figures/`.

Komórka konfiguracyjna (rozdział 0 notatnika) ustawia `warnings.filterwarnings('ignore')`, opcje wyświetlania `pandas`, motyw `seaborn` (`whitegrid`), `figure.dpi = 130`, rozmiary czcionek oraz funkcje pomocnicze `save_fig()`, `wynik()` i formatowanie liczb po polsku (`fmt_num`, `fmt_p`).

---

## 4. Spis treści notatnika

0. Konfiguracja środowiska
1. Wstęp, kontekst rynkowy i hipotezy badawcze
2. Pozyskanie i harmonizacja danych czterolecia (2023–2026)
   - 2.1. Kontrola plików wejściowych
   - 2.2. Audyt schematu i mapowanie aliasów kolumn
   - 2.3. Selektywne wczytanie i złączenie roczników
3. Filtrowanie i czyszczenie danych
   - 3.1. Filtrowanie populacji docelowej (Europa, profesjonaliści, etat / B2B)
   - 3.2. Czyszczenie stażu (walidacja proxy `WorkExp`), trybu pracy, AI, wielkości firmy i wykształcenia
   - 3.3. Diagnoza luki walutowej 2024, rekonstrukcja płac i filtracja anomalii (percentyle 2–98%)
   - 3.4. Bilans czyszczenia danych
4. EDA i testy statystyczne
   - 4.1. Post-pandemiczny powrót do biur? – $\chi^2$
   - 4.2. Dynamika płac (USD vs. EUR), staż i kraje – Kruskal-Wallis
   - 4.3. Adopcja AI a wynagrodzenia – U Manna-Whitneya
5. Reguły asocjacyjne: ewolucja ekosystemów technologicznych (FP-Growth, Lift)
6. Regresja: `Ridge` vs. `HistGradientBoostingRegressor` (MAE, RMSE, $R^2$, permutation importance)
7. Klasyfikacja `HighEarner`: `LogisticRegression` vs. `RandomForestClassifier` (F1, ROC-AUC, macierz pomyłek)
8. Podsumowanie i wnioski końcowe

---

## 5. Implementacja – kluczowe decyzje w każdym rozdziale

Źródłem prawdy jest notatnik `analiza_rynku_it_2023_2026.ipynb`; poniżej to, co trzeba umieć uzasadnić na obronie.

### Rozdział 2 – wczytanie i harmonizacja
- Słownik `CANONICAL`: zmienna kanoniczna → lista możliwych nazw w kolejnych edycjach. Ankieta 2026 jest przebudowana: `CodeMain`, `WorkSetting`, `Education`, `Role`, `Compensation`, `LanguagesHaveWorkedWith`, `DatabasesHaveWorkedWith`, `CloudPlatHaveWorkedWith`, `AISentiment` – razem 9 mapowań przez alias. Mapa audytu (Styler): czerwone tło = alias, szare = brak kolumny.
- Asercje: wszystkie zmienne wymagane obecne w każdym roczniku; staż dostępny w każdym roku (`YearsCodePro` albo `WorkExp`).
- `pd.read_csv(..., usecols=…)` + znacznik `Year` + `pd.concat` + `del` / `gc.collect()`.

### Rozdział 3 – filtrowanie i czyszczenie
- **Filtry:** profesjonaliści = **dokładnie** „I am a developer by profession” (2023–2025, `MainBranch`) albo „I create code as a primary part of my job” (2026, nowe pytanie `CodeMain`) – dopasowanie po fragmencie łapałoby też „…but am not a developer by profession”; `Employment` = pełny etat / kontrakt / freelance (także samo „Employed” z nowszych edycji, bez części etatu); 19 krajów Europy (Polska, Niemcy, UK, Francja, Holandia, Hiszpania, Włochy, Szwecja, Szwajcaria, Austria, Belgia, Dania, Finlandia, Irlandia, Norwegia, Portugalia, Czechy, Rumunia, Ukraina). Nazwy krajów ujednolicone (`United Kingdom of Great Britain and Northern Ireland` → `United Kingdom`, `Czechia` → `Czech Republic`); asercja obecności każdego kraju w każdym roku.
- **Staż:** „Less than 1 year” → 0,5, „More than 50 years” → 51, wartości > 51 → brak. W nowszych edycjach brak `YearsCodePro` → **zamiennik `WorkExp` zwalidowany korelacją Pearsona** na osobach, które odpowiedziały na oba pytania (wykres hexbin).
- **Kategorie:** `RemoteCategory` (Remote / Hybrid / In-person; „Your choice – very flexible” = Hybrid), `AI_Status` (Uses AI / Plans to use AI / No AI; w 2026 `AISelect` to pytanie wielokrotnego wyboru o narzędzia AI – dowolne narzędzie = Uses AI, „I don’t use AI tools” = No AI), `OrgSizeCat` („Less than 20 employees” = 2–19), `EdCat`. Braki = jawna kategoria `Unknown` (nie usuwamy wierszy).
- **Luka walutowa 2024:** wykres % pensji bez przeliczenia na USD wg decyla `ResponseId` → od pewnego `ResponseId` Stack Overflow przestał przeliczać pensje. Naprawa: **empiryczny kurs** = mediana `ConvertedCompYearly / CompTotal` dla pary (rok, waluta); kontrola wiarygodności przez porównanie median w EUR.
- **Anomalie:** twarde granice 6 000 – 500 000 USD + obcięcie 2% / 98% osobno dla każdej pary (kraj, rok). Bilans „przed / po” z retencją w każdym roczniku.

### Rozdział 4 – statystyka ($\alpha = 0{,}05$, zawsze z siłą efektu)
- $\chi^2$ niezależności `Year × RemoteCategory` + V Craméra; skumulowany wykres udziałów.
- Test normalności D'Agostino-Pearsona → rozkład skośny → **Kruskal-Wallis** + $\varepsilon^2$. Mediany w **USD i EUR** (kurs EUR/USD z danych) – rozdzielenie realnej zmiany płac od efektu kursowego.
- Krzywa doświadczenia (Spearman ρ) i mediany wg kraju (pierwszy vs. ostatni rok, wyróżniona Polska).
- **U Manna-Whitneya** Uses AI vs. No AI + korelacja rangowo-dwuseryjna; tabela median w przedziałach stażu (czy luka AI to nie efekt doświadczenia).

### Rozdział 5 – reguły asocjacyjne
- Koszyk = języki + bazy danych + platformy chmurowe, `str.get_dummies(sep=';')`, technologie ze wsparciem ≥ 5%. **Wspólny słownik**: tylko technologie obecne w obu porównywanych rocznikach (w 2026 pytanie o platformy obejmuje też npm, pip, NuGet, Cargo, Docker…).
- FP-Growth (`min_support = 0,06`), reguły z `confidence ≥ 0,6`, sortowanie po Lift. Porównanie 2023 vs. 2026: reguły wspólne / nowe / zanikłe, wykres zmiany Lift.
- Interpretacja miar: **support** – odsetek osób z daną kombinacją, **confidence** – $P(B \mid A)$, **lift** – ile razy częściej niż przy niezależności (Lift > 1 = dodatnie powiązanie, > 2,5 = bardzo silny ekosystem).

### Rozdział 6 – regresja
- Cechy: `YearsCodePro`, `Year`, flagi kluczowych technologii (**dokładne dopasowanie elementu listy** – „Java” ≠ „JavaScript”), `Country`, `EdCat`, `RemoteCategory`, `AI_Status`, `OrgSizeCat`. **Bez** `CompTotal` / `Currency` (wyciek danych).
- `ColumnTransformer` (`StandardScaler` + `OneHotEncoder`) w `Pipeline`, osobna kopia preprocesora dla każdego modelu (`clone`).
- `Ridge(alpha=10)` vs. `HistGradientBoostingRegressor(max_iter=300)`; MAE, RMSE, $R^2$; wykres „rzeczywiste vs. przewidywane” z linią $y = x$; *permutation importance*.

### Rozdział 7 – klasyfikacja
- `HighEarner = 1`, gdy pensja > mediana dla (kraj, rok) – klasy ~50/50.
- `LogisticRegression` vs. `RandomForestClassifier`; Accuracy, Precision, Recall, F1, ROC-AUC; krzywe ROC; macierz pomyłek i *permutation importance* najlepszego modelu.

### Rozdział 8 – podsumowanie
- Tabela weryfikacji hipotez H1–H5 (liczby wyliczane automatycznie), wnioski, ograniczenia (dane deklaratywne, *self-selection bias*, powtarzane przekroje zamiast panelu, kursy walut), możliwe rozszerzenia.

### Wyniki (wykonanie notatnika na pełnych danych, 8.12.2026)
- Lejek: **234 715 → 61 559 → 41 963** wierszy; retencja w rocznikach 66,47–73,09%.
- Audyt schematu: 20 zmiennych kanonicznych, **9 aliasów** (głównie ankieta 2026).
- Proxy stażu: **r = 0,942** (n = 25 679).
- Luka walutowa 2024: po `ResponseId` **41 188** brak przeliczeń → odzyskano **3 957** pensji (**29,38%** pensji z 2024 r.); EUR/USD z danych: 1,071 (2023), 1,074 (2024), 1,160 (2025), 1,137 (2026).
- `Unknown`: 11,9% dla trybu pracy w 2025 r., 16,7% dla statusu AI w 2026 r.
- Tryb pracy: Remote 36,3% → 29,5%, Hybrid 52,7% → 61,0%, In-person ~9–13%; χ² = 401, V Craméra = 0,070.
- Mediana płac: **+12,7% w USD**, ale **+6,2% w EUR** (Kruskal-Wallis H = 536, ε² = 0,013).
- AI: udział „Uses AI” 41,3% → 87,9%; różnica median +2,5%, r = 0,018 (efekt znikomy).
- Reguły: najsilniejsza 2023 – C#, HTML/CSS, Azure ⇒ JavaScript, SQL Server (lift 4,22); 2026 – HTML/CSS, MariaDB, SQL ⇒ JavaScript, PHP (lift 4,34).
- Regresja: Ridge $R^2 = 0{,}412$, HistGradientBoosting $R^2 = 0{,}494$ (MAE ≈ 19 400 USD); ważność: kraj > staż > wielkość firmy.
- Klasyfikacja: RandomForest ROC-AUC = **0,796** (LogisticRegression 0,764); kluczowa cecha: staż.

---

## 6. Prompt startowy dla agenta kodującego

Sam ping `@runbook.md` sprawi, że agent przeklei szablon i zostawi ogólniki w interpretacjach. Lepiej:

```text
@runbook.md Zrealizuj ten projekt od A do Z zgodnie z wytycznymi w pliku.

Zanim zmienisz notatnik `.ipynb`, wykonaj obowiązkowo te 4 kroki:
1. Sprawdź rzeczywiste nagłówki plików `data/results_2023.csv` .. `results_2026.csv` oraz `schema_2026.csv`,
   aby upewnić się, że wszystkie nazwy kolumn i aliasy w kodzie pasują w 100% do danych.
2. Upewnij się, że istnieją `.gitignore`, `requirements.txt`, `README.md` i skonfigurowane `.venv`.
3. Zbuduj/uzupełnij notatnik `analiza_rynku_it_2023_2026.ipynb` zgodnie z zasadą "Kanapki"
   (Markdown -> Kod -> Interpretacja) i WYKONAJ wszystkie komórki
   (`jupyter nbconvert --to notebook --execute --inplace`), aby wykresy i tabele były zapisane w pliku.
4. Po wykonaniu odczytaj wyniki i uzupełnij każdą komórkę `> **Interpretacja wyników:**` o prawdziwe liczby
   (liczebności, statystyki testowe, p-value, reguły FP-Growth, MAE, RMSE, R2, ROC-AUC). Historia ma tworzyć jedną całość.
```

---

## 7. Checklista przed konsultacją i obroną

### Na 1. obowiązkową konsultację („przyjść min. 1 z czymś już”)
- [ ] Pliki `results_2023.csv` – `results_2026.csv` w `data/`, `python scripts/check_data.py` bez błędów.
- [ ] Działające rozdziały 1–4 (audyt schematu, lejek filtracji, bilans czyszczenia, wykresy z testem $\chi^2$ i Kruskala-Wallisa).
- [ ] Pytanie do prowadzącego: *„Mam oczyszczone i połączone 4 lata ankiet Stack Overflow dla Europy oraz policzone testy dla pracy zdalnej i AI. W drugiej części mam reguły FP-Growth dla koszyków technologicznych oraz regresję i klasyfikację zarobków – czy ten układ wyczerpuje wymagania?”*
- [ ] Zostaw margines na sugestię prowadzącego (np. dodatkowy wykres albo inny próg reguł) – dopiszesz to w kilka minut.

### Na obronę końcową
- [ ] *Restart Kernel and Run All* (`make run`) – numeracja komórek po kolei `[1], [2], [3]…`, żadnych komórek z błędem.
- [ ] Wykresy wyrenderowane i zapisane w `.ipynb` oraz w `figures/`.
- [ ] Pod każdym wykresem i wynikiem modelu blok `> **Interpretacja wyników:**` zgodny z liczbami z bloku `📊 Wynik obliczeń`.
- [ ] Commit i push: notatnik, `README.md`, `figures/`, `requirements.txt`, `runbook.md` – **bez** plików CSV.

---

## 8. Scenariusz obrony (5 minut z notatnikiem na ekranie)

Nie czytaj kodu linijka po linijce – prowadzący widzi go na ekranie. Opowiadaj historię, przewijając notatnik.

1. **Minuta 1 – cel i dane:** spis treści i lejek. *„Połączyłem cztery edycje ankiety Stack Overflow (ok. 235 tys. odpowiedzi), odfiltrowałem pełnoetatowych profesjonalistów z 19 krajów Europy (ok. 62 tys.) i wyczyściłem anomalie płacowe – zostało ok. 42 tys. obserwacji.”* Wspomnij, że to **powtarzane przekroje, a nie dane panelowe**.
2. **Minuta 2 – jakość danych:** audyt schematu, przebudowana ankieta 2026 (9 aliasów kolumn), proxy `WorkExp` (r ≈ 0,94) i **naprawa luki walutowej 2024** (prawie 4 tys. odzyskanych pensji). To najmocniejszy punkt pokazujący warsztat.
3. **Minuta 3 – statystyka:** wykres trybu pracy ($\chi^2$ + V Craméra), płace w USD vs. EUR (*„wzrost w dolarach to w dużej mierze słabszy dolar”*), AI a płace (słaby efekt, korelacja ≠ przyczynowość).
4. **Minuta 4 – reguły i modele:** 2 konkretne reguły o wysokim Lift; Ridge vs. HistGradientBoosting (*„R² ≈ 0,49 to realistyczny wynik dla ankiet – brak danych o pracodawcy, mieście i negocjacjach; R² ≈ 1 oznaczałoby wyciek danych”*); klasyfikator `HighEarner` z ROC-AUC ≈ 0,8.
5. **Minuta 5 – wnioski:** tabela weryfikacji hipotez w rozdziale 8 i 4–6 wypunktowanych wniosków zamykających klamrą pytania ze wstępu.
