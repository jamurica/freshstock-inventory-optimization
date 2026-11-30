# Agent A

## Etap 8 — test stresowy A6

**STATUS: COMPLETED** (2026-11-30). Bazą prac był `0b495fd`. Zakres obejmuje izolowany A6 (O2) oraz dwa techniczne ustalenia LOW dotyczące daty manifestu i testu okna błędów.

- Runner `src.stress_a6` stosuje zatwierdzoną regułę `max(1, floor(0.4 × ważność bazowa))` od początku rozgrzewki. Uruchamia S0, S3 i S4 dla seedów 0–29, korzystając z istniejącego `run_experiments`. Snapshot jest publikowany razem z wynikami w nowym katalogu.
- Kompletność wcześniejszych `full` i `sensitivity` potwierdził `analysis.statistics.load_run`. Skrót ich bazowej konfiguracji to `700d7e5f024fb94c2bb466914eae6c7d17b01b668d5e33b8521d311141f4de49`. Porównanie SHA-256 wszystkich 16 plików z obu katalogów przed i po A6 potwierdziło ich tożsamość.
- Nowe manifesty v1 zapisują opcjonalne `started_at_utc` w ISO 8601. Manifesty archiwalne nadal przechodzą walidację BASE i A1–A5. Test prognozy bezpośrednio sprawdza SD próbki z ostatnich 28 niejednorodnych błędów podczas 29 kolejnych aktualizacji.

### Wykonanie i walidacja

```powershell
.\.venv\Scripts\python.exe -B -m src.stress_a6 --output-dir results/runs/a6
.\.venv\Scripts\python.exe -B -m pytest -v -p no:cacheprovider
.\.venv\Scripts\python.exe -B -c "from runpy import run_path; run_path('results/runs/a6/validate_run.py')"
```

- Pełny A6 ukończył **90 przebiegów** w **58,82 s** według manifestu. Python 3.13.14. Początek UTC `2026-11-30T17:41:19+00:00`. SHA-256 czterech plików snapshotu to `3e74265567221fe75f3bc91ecd03a5fe4bd0740c29684a211b0cb68dc923e0df`. Manifest ma `completed=true`.
- Zapisano 171 720 wierszy popytu, 141 480 potencjalnych dostaw, 362 296 zamówień, 361 945 partii, **424 440 wierszy dziennych** i **1 170 wierszy KPI** (90 portfela i 1 080 SKU). Każdy CSV przeszedł kontrolę schematu, kluczy i liczników manifestu. Kalendarz obejmuje historię 2024-09-11–2024-12-03, rozgrzewkę 2024-12-04–2024-12-31 oraz pomiar 2025-01-01–2025-12-31.
- Wszystkie wartości popytu A6 są zgodne z BASE po `seed,day,sku`, a wszystkie losowania ważności odpowiadają zatwierdzonej transformacji. Walidacja objęła 1 080 partii początkowych, 360 865 odbiorów w terminie i 1 431 zamówień w drodze. Odtworzono z CSV FIFO/FEFO, wycofania i wydania dla każdej pozycji dziennej, z usuwaniem nieważnych partii przed sprzedażą. Uzgodniono bilanse i wszystkie pola KPI wyłącznie za dni 0–364, z tolerancją 1e-10 dla liczb zmiennoprzecinkowych.
- Spośród 131 400 decyzji S4 w pomiarze limit ważności obniżył ilość względem rekomendacji bez limitu w 9 876 pozycjach. W 4 071 projekcjach C wycofywała dodatnią ilość do dnia planowanej dostawy. To liczba projekcji, a wpływ samego wycofania na zamówienie zależy też od pozostałego zapasu i limitu. P4 zapisał 4 628 dodatnich migawek ryzyka w układzie seed–dzień–SKU. Migawki mają znaczenie informacyjne, a ilość zamówienia wynika z polityki C. Test z wyłączonym P4 potwierdził te same zamówienia i partie.
- Końcowy pytest zaliczył **22 testy**. Osobne uruchomienia `generate`, `quick`, `full` i `sensitivity` na małej konfiguracji zakończyły się poprawnie. `plots` odtworzył cztery tabele i osiem PNG o identycznych SHA-256 względem śledzonych plików oraz odrzucił A6 podany jako A1–A5. Testy zapisywały do katalogów tymczasowych. Windowsowy interpreter Microsoft Store wymagał w tej sesji uruchomienia poza sandboxem.

### Przekazanie do C

Gotowe wejścia są w `results/runs/full/`, `results/runs/sensitivity/` oraz `results/runs/a6/`. W A6 są `manifest.json`, `config_snapshot/`, `run.log`, `regression.log`, `validation.log`, skrypt `validate_run.py` i `baseline_checksums.json`. Eksport A6 ma te same kolumny CSV v1, z `condition_id=A6` i `mode=sensitivity` odziedziczonym z runnera. Porównania korzystają z tego samego `seed`, KPI mają zakres `portfolio/ALL` albo `sku/P01–P12`. Do analizy dziennej użyj `phase=measurement`. Ilości są w sztukach, koszty w PLN, a FR i WR w procentach. Pola `at_risk_*` występują tylko w S4 i opisują stan prognozowanego ryzyka w chwili migawki. Suma migawek może zliczać tę samą partię wielokrotnie. Dla A6 waliduj `config_sha256` względem `config_snapshot/` i oczekuj osobnej siatki A6/S0,S3,S4. Domyślny walidator analiz BASE/A1–A5 ma zachować swój dotychczasowy zakres. Surowe artefakty A6 są lokalne i ignorowane przez Git.

Można wykonać commit `feat: add isolated shelf-life stress experiment A6` po weryfikacji zakresu indeksu:

```powershell
git add -- config/stress_a6.yaml src/experiments.py src/stress_a6.py tests/test_experiments.py tests/test_model.py tests/test_stress_a6.py specification/status/A.md
git diff --cached --name-only
```

B może kontynuować równolegle. Po zakończeniu i commitach A i B uruchom C z `prompts/11_C_academic_revision.md` w tym samym katalogu roboczym, z dostępem do wszystkich trzech zestawów wyników.

## Końcowa integracja techniczna

**STATUS: COMPLETED.** Bazą prac był `bcdaf2f`. Przed zmianami drzewo było czyste. `git ls-remote origin refs/heads/main` i `git rev-list --left-right --count HEAD...origin/main` potwierdziły ten sam commit lokalnie i na GitHubie, bez rozbieżności.

| Ustalenie | Zmiana i weryfikacja |
| --- | --- |
| README zatrzymał się na bootstrapie | `README.md` opisuje działające CLI, metody, artefakty, ograniczenia i wyniki sprawdzone w czterech tabelach. |
| MEDIUM z `reviews/final_review.md` | `run.py` wywołuje `analysis.visualizations.generate_plots` z domyślnymi katalogami full/sensitivity, opcjonalnymi ścieżkami wejść i nowym katalogiem wyjścia. W teście CLI cztery tabele i osiem PNG miały identyczne SHA-256 względem śledzonych artefaktów. CLI odrzuciło quick jako wejście full. |
| Kompletność i ignorowanie | `git ls-tree` i `git check-ignore` potwierdziły na bazie origin/main cztery tabele, osiem wykresów, 12 edytowalnych źródeł diagramów i 24 eksporty, cztery źródła LaTeX oraz trzy pliki testów. Obecne reguły ignorują odtwarzalne surowe dane, środowisko, pliki budowania i materiały dydaktyczne. Lokalny PDF jest w `report/build/main.pdf`. Po zgodzie użytkownika wersję do udostępnienia można umieścić w `report/FreshStock.pdf`. |

Zmieniono `README.md`, `run.py`, `tests/test_cli.py` i ten status. `.\.venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider` zaliczyło 15 testów. Wywołania CLI `generate`, `quick`, `full` i `sensitivity` sprawdzono na skróconej konfiguracji w odrębnym katalogu tymczasowym. Właściwy `plots` działał na zapisanych pełnych wynikach, z wyjściem do nowego katalogu tymczasowego. Istniejące eksperymenty zachowały rozmiary i czasy modyfikacji. Pełnych eksperymentów nie ponawiano. `git diff --check` nie wykazało błędów.

Pozostają dwa wcześniejsze ustalenia LOW dotyczące daty w manifeście i precyzji testu okna błędów. `report/README.md` wymienia pole prowadzącego, którego nie ma na stronie tytułowej. Wymagania tytułu i zakres UML/BPMN pozostają do potwierdzenia. PDF nie został opublikowany.

Można wykonać commit `fix: integrate FreshStock plots CLI and refresh README`. Następnie przekaż D stabilny commit i polecenie ponownej recenzji z `prompts/08_fixes.md` oraz `prompts/07_D_final_review.md`. D może sprawdzić integrację po commicie, bez czekania na rozstrzygnięcie wymagań tytułu. Nie wykonano commita ani pusha.

## Pełny eksperyment

**STATUS: COMPLETED.** Przebieg z 2026-11-30 wykonano na commicie `c67ade13849b14085d6688da5ec623cee19cfde6`, po GO D i zleceniu użytkownika. Kod, testy i konfiguracja odpowiadały recenzowanemu commitowi `76013ad`. Drzewo było czyste przed uruchomieniem. SHA-256 konfiguracji to `700d7e5f024fb94c2bb466914eae6c7d17b01b668d5e33b8521d311141f4de49`.

- `.\.venv\Scripts\python.exe -B -m pytest -v -p no:cacheprovider` — 11 zaliczonych testów na Pythonie 3.13.14.
- `.\.venv\Scripts\python.exe -B run.py --mode full` — 150 przebiegów BASE (S0–S4, seedy 0–29, 365 dni pomiaru oraz po 28 dni rozgrzewki i 84 dni historii). Czas w manifeście wyniósł 88,42 s. Parametry przyjęto z konfiguracji repozytorium.
- Walidacja przez `.\.venv\Scripts\python.exe -B -` sprawdziła schematy, klucze, wszystkie liczniki i hash w manifeście, CRN popytu i ważności dostaw, terminy dostaw oraz bilanse zapasu, popytu i zamówień w drodze. Potwierdzono 707 400 zapisów dziennych (150 × 12 × 393), 150 agregatów portfela i 1 800 agregatów SKU. Wszystkie pięć pól kosztowych KPI uzgodniono z zapisami z pomiaru przy tolerancji względnej i bezwzględnej 1e-10.
- W `results/runs/full/` są `manifest.json` z `completed=true`, `run.log`, `validation.log` oraz sześć odczytanych CSV. Liczby wierszy to 171 720 w `demand.csv`, 141 480 w `potential_supply.csv`, 566 474 w `purchase_orders.csv`, 566 030 w `inventory_batches.csv`, 707 400 w `daily_inventory.csv` i 1 950 w `simulation_results.csv`. Wyniki i logi są lokalne i ignorowane przez Git.
- Dwa ustalenia LOW z recenzji D dotyczą daty w manifeście i precyzji testu okna błędów. Daty początku i końca są w `run.log`. Tryb `plots` oczekuje na moduł C.

Jedyny plik śledzony zmieniony w tym etapie to ten status. Można go zatwierdzić jako `docs: record FreshStock full experiment validation`. Po zatwierdzeniu przekazania uruchom C według `prompts/06_C_analysis_report.md` w tym samym katalogu roboczym. C czyta syntetyczne wyniki z `results/runs/full/` i materiały B z `report/inputs/business/` oraz `diagrams/`. Analiza wrażliwości korzysta z tego samego runnera i osobnego katalogu `results/runs/sensitivity/`. C może już rozpocząć pracę, a końcowa recenzja D czeka na jego wyniki i raport. W sesji z tym sandboxem interpreter Microsoft Store i odczyt artefaktów full wymagały wykonania poza sandboxem.

## Implementacja i quick

STATUS: COMPLETED. Commit bazowy `5572e64`. Wdrożono model partii, generator CRN, prognozowanie, polityki A/B/C, alert P4, pętlę dzienną, KPI i eksporty kontraktu v1.

- Zmienione pliki A to `run.py`, `src/inventory.py`, `src/data_generator.py`, `src/forecasting.py`, `src/policies.py`, `src/simulation.py`, `src/metrics.py`, `src/experiments.py`, `tests/test_inventory.py`, `tests/test_model.py`, `tests/test_experiments.py` i ten status. Wyniki quick są lokalne, w ignorowanym `results/runs/quick/`.
- `git status --short` przed pracą wskazał czyste drzewo. Pod koniec pojawiły się także równoległe pliki w `diagrams/`, poza zmianami A. `git diff --check` zakończyło się poprawnie.
- `.\.venv\Scripts\python.exe -m pytest -v` zakończyło się wynikiem 11/11. Testy eksperymentów obejmują krótki przebieg A4/A5 i eksport samych wejść na pomniejszonej konfiguracji testowej.
- `.\.venv\Scripts\python.exe run.py --mode quick` zapisało pięć scenariuszy, seedy 0 i 1, 84 dni historii, 28 rozgrzewki i 30 pomiaru. Manifest ma `completed=true` i zgodny skrót konfiguracji. Zapisano 3408 rekordów popytu, 1392 losowania ważności, 5518 zamówień, 5484 partie, 6960 zapisów dziennych i 130 wierszy KPI.
- Funkcja `verify_simulation` z `tests/test_experiments.py` sprawdziła bezpośrednio pliki quick. Potwierdziła schematy, klucze, liczniki manifestu, wspólny popyt i wspólne losowania ważności dla zrealizowanych zamówień, bilanse zapasu i popytu, ciągłość stanów, terminy dostaw i zamówienia w drodze.
- Dla polityki A wyeksportowana prognoza jednodniowa to stała średnia z dostępnej historii. Runner wymaga nowego katalogu docelowego i publikuje kompletny zestaw z manifestem po zakończeniu zapisu. Do powtórzenia quick użyj `--output-dir results/runs/quick/review` lub innego nowego katalogu quick przeznaczonego na odtworzenie.
- Pełne przebiegi pozostają na kolejny etap. `plots` oczekuje na interfejs C. Rozbieżność dotycząca daty w manifeście pozostaje otwarta. Zapis obejmuje pola zamrożonego kontraktu v1.

Można wykonać commit zmian A. Proponowana nazwa to `feat: implement FreshStock inventory simulation`. B może nadal pracować równolegle. Po zakończeniu B i commicie obejmującym oba zakresy uruchom D z `prompts/04_D_technical_review.md` na stabilnym commicie. Z pełnym eksperymentem należy poczekać na recenzję techniczną i rozwiązanie wskazanych blokerów.

## Bootstrap

Bootstrap ukończono 2026-11-30 na bazie commita `c965d52`.

## Zmiany

- `README.md`, `specification/architecture.md` i `prompts/01_A_bootstrap.md` wskazują Python 3.13.14. Instrukcje Windows wykorzystują istniejące `.venv`, a na nowej kopii selektor `py -3.13`.
- `run.py` udostępnia pięć trybów, pomoc i opcję `--output-dir`. Tryby kończą się komunikatem o braku implementacji i kodem 1.
- `README.md` utrwala docelowe podpisy `src.experiments.run_experiments` (A) oraz `analysis.visualizations.generate_plots` (C). Integracja CLI należy do A.
- `specification/status/A.md` dokumentuje bootstrap. Kontrakt danych v1 i podział zakresów przyjęto jako bazę dalszej pracy. Pakiety `src` i `analysis` mają już `__init__.py`. Dane i wyniki pozostają puste.

## Weryfikacja

- `git status --short --untracked-files=all` przed pracą wskazał czyste drzewo. `git grep` i `rg` posłużyły do wyszukania odwołań do poprzedniej wersji.
- `.\.venv\Scripts\python.exe --version` zwróciło 3.13.14 po uruchomieniu poza sandboxem. W sandboxie interpreter Microsoft Store nie mógł się uruchomić. Nie zmieniano środowiska, interpretera ani wersji pakietów.
- `.\.venv\Scripts\python.exe -m pip check` zwróciło `No broken requirements found.` Skrypt kontrolny potwierdził importy i zgodność wersji z `requirements.txt` dla siedmiu bibliotek. Odczytał YAML i CSV oraz sprawdził m.in. scenariusze S0–S4, warianty A1–A5, parametry metodyki, schemat katalogów i powiązania 12 SKU z 3 dostawcami.
- Skrypt kontrolny sprawdził `run.py --help` (0), wszystkie pięć trybów z `--output-dir` (1, bez wyników) i błędne lub brakujące `--mode` (2).
- `.\.venv\Scripts\python.exe -m pytest --collect-only -q` uruchomiło pytest, który nie znalazł testów (kod 5). Testy symulacji należą do następnego etapu.

## Otwarte kwestie i następny krok

- Architektura wymienia datę w manifeście, a lista pól kontraktu v1 jej nie określa. Kontrakt pozostaje zamrożony. Jeśli data ma być obowiązkowa, proponowana różnica do zatwierdzenia to dodanie pola `created_at` z czasem UTC w ISO 8601.
- Notacja UML/BPMN nadal wymaga potwierdzenia przez prowadzącego. B może rozpocząć pracę według zapisanego zakresu.
- Po zatwierdzeniu i commicie użytkownika A może implementować silnik i testy, a B równolegle przygotowywać diagramy. Uruchomienia A w tym środowisku mogą wymagać dostępu do interpretera Microsoft Store poza sandboxem.
