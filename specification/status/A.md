# Agent A

Status na 2026-11-30. Bootstrap ukończony. Oczekuje na zatwierdzenie kolejnego etapu i commit użytkownika. Commit bazowy `c965d52`.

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
