# FreshStock – modelowanie i optymalizacja zapasów

Projekt zaliczeniowy (Informatyka stosowana, Data Science). Fikcyjna hurtownia nabiału B2B. Porównanie procesów AS-IS/TO-BE oraz polityk zarządzania zapasami z ograniczoną trwałością. Wszystkie dane syntetyczne. Repozytorium startowe: konfiguracja i specyfikacja, **bez implementacji i wyników**.

## Start (Windows / PowerShell)
W prywatnym repo GitHub sklonowanym do lokalnego folderu rozpakuj zawartość pakietu (nie dodatkowy poziom katalogu). Otwórz folder w VS Code. Nie nadpisuj istniejących zmian. Materiały uczelniane i dwa wcześniejsze pakiety PDF/PNG skopiuj do `materials_local/` (ignorowany przez Git). Nie są wymagane do samego uruchomienia symulacji.

```powershell
py -3.12 --version
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
git status --short
```
Jeśli `py` brak, użyj `python` po sprawdzeniu wersji. Aktywacja opcjonalna: `.\.venv\Scripts\Activate.ps1`; bez aktywacji używaj pełnej ścieżki python.exe (nie zmieniaj globalnych zasad PowerShell). W VS Code wybierz interpreter `.venv`. Instalację Java/PlantUML, edytora BPMN i LaTeX przeprowadź tylko jeśli potrzebna, wg komunikatów agentów i za zgodą. Nie trzeba instalować ich teraz.

## Kolejność agentów
1. Zrób commit startowy (tylko pliki projektu, sprawdź gitignore). Otwórz osobną sesję A, wklej `prompts/01_A_bootstrap.md`.
2. Po bootstrapie i commicie w sesji A wklej `02_A_implementation.md`; osobno uruchom B z `03_B_processes.md`. Obaj pracują w różnych katalogach. Nie commituj wszystkich plików naraz przy pracy równoległej.
3. Gdy A i B skończą i zmiany są zapisane w commicie, świeża sesja D: `04_D_technical_review.md`. Właściciele poprawiają błędy wg `08_fixes.md`; D re-review. Bez blockerów/high -> pełny eksperyment.
4. A: `05_A_full_run.md`; po pomyślnym wykonaniu i sprawdzeniu manifestu C: `06_C_analysis_report.md`. C wykonuje sensitivity przez istniejący silnik. A może integrować CLI po C.
5. Po integracji i commicie D: `07_D_final_review.md`; naprawa i re-review. Nie oddawaj projektu przy otwartych istotnych błędach.

## Docelowe polecenia (dopiero po implementacji)
`python run.py --mode generate`, `--mode quick`, `--mode full`, `--mode sensitivity`, `--mode plots`, `python -m pytest -v`. Użyj interpretera .venv. Wyniki lokalne w results/runs; zagregowane tabele i wykresy przeznaczone do repo. Szczegóły w specyfikacji.

## Dokumentacja
`AGENTS.md`, `specification/`, `config/`, `prompts/`. Notacja UML/BPMN do potwierdzenia u prowadzącego. Nie publikuj materiałów dydaktycznych lub danych osobowych. Po zaliczeniu planowana wersja angielska.
