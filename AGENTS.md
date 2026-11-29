# FreshStock – instrukcje wspólne

Projekt zaliczeniowy Modelowanie procesów biznesowych (mgr, Data Science). Dokumentacja i raport po polsku, identyfikatory techniczne po angielsku. Nie rozbudowuj zakresu ponad specyfikację. Nie twórz aplikacji ani ERP.

## Źródła i priorytet
Przeczytaj `specification/business_specification.md`, `analytical_methodology.md`, `architecture.md`, `data_contract.md`, `progress.md` oraz `config/`. W kwestiach technicznych jawne doprecyzowania w metodyce mają pierwszeństwo przed wcześniejszymi przykładami ilustracyjnymi PDF. Materiały uczelniane w `materials_local/` tylko do odczytu, nigdy nie commituj. Jeśli wykryjesz sprzeczność merytoryczną, zgłoś ją; nie zmieniaj założeń po cichu. Nie dostrajaj danych do zwycięstwa TO-BE.

## Współpraca
- A: `src/`, `tests/`, `config/` (zmiany parametrów tylko po zgodzie), `run.py`, `data/synthetic/`, `results/runs/`. Podczas fazy bootstrap także uzgodnione pliki wspólne.
- B: `diagrams/`, `report/inputs/business/`. Nie edytuje głównego raportu.
- C: `analysis/`, `report/` poza `report/inputs/business/`, `results/tables/`, `results/figures/`; nie zapisuje surowych wyników A. `run.py` integruje tylko A.
- D: tylko `reviews/`; nie poprawia kodu samodzielnie. Recenzuje stabilny commit, ewentualne uruchomienia do osobnego katalogu tymczasowego.
- Każdy czyta inne katalogi, ale nie edytuje ich bez zgody. Nie zmieniaj `AGENTS.md`, kontraktu i zależności w trakcie pracy równoległej. Nie rób `git add .`, reset, clean, force push ani automatycznego commita/pusha bez polecenia. Nie usuwaj cudzych zmian. Sprawdź `git status` przed i po pracy.
- Raportuj listę plików, polecenia, wyniki testów, ograniczenia i następny krok. Każdy agent zapisuje swój status w `specification/status/<rola>.md` (tylko własny plik); użytkownik aktualizuje `progress.md` po integracji. Nie zaznaczaj zadań nieukończonych jako gotowe.

## Jakość
Rzeczywiste wyniki wyłącznie z uruchomionego kodu; żadnych fikcyjnych KPI. Testy deterministyczne, brak wycieku przyszłości, wspólny CRN, bilans ilości, jawne jednostki i parametry. Zachowuj edytowalne diagramy, eksporty oraz źródła raportu. Nie cytuj niezweryfikowanej literatury. Rozróżnij wymagania prowadzącego, założenia fikcyjne i rezultaty symulacji. Jeżeli narzędzie nie jest dostępne, zgłoś brak i zapisz instrukcję odtworzenia; nie udawaj renderu/testu.

Każdy agent po zakończeniu zadania musi przedstawić:

STATUS: COMPLETED, BLOCKED lub NEEDS_FIXES.

Podsumowanie wykonanych prac.

Listę zmienionych plików.

Wyniki testów i walidacji.

Pozostałe problemy i ograniczenia.

Informację, czy można wykonać commit.

Proponowaną nazwę commita zgodną z Conventional Commits.

Dokładną instrukcję kolejnego kroku dla użytkownika.

Wskazanie kolejnego agenta i pliku prompta.

Informację, czy można uruchomić kolejnego agenta równolegle, czy należy poczekać na zakończenie innych zadań.

Zapisuj informacje o zakończeniu zadania również w odpowiednim pliku w specification/status/.

Nie rozpoczynaj samodzielnie kolejnego etapu bez zgody użytkownika.