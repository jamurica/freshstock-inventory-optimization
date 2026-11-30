# Agent A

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
