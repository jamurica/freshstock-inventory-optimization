# FreshStock – modelowanie i optymalizacja zapasów

Projekt zaliczeniowy z modelowania procesów biznesowych. FreshStock to fikcyjna hurtownia nabiału B2B z jednym magazynem, trzema dostawcami, 25 sklepami i 12 SKU. Projekt porównuje procesy AS-IS i TO-BE oraz bada, jak polityki zamawiania i wydawania towaru wpływają na koszty, dostępność i straty z przeterminowania.

## Metody i zakres

- Po osiem modeli UML i BPMN 2.0 opisuje cztery procesy P1–P4 w stanach AS-IS i TO-BE. Dwa niezależne wyzwalacze P3 mają osobne panele.
- Symulator dzienny obsługuje partie z terminami ważności, dostawy z ustalonym czasem realizacji oraz wydania FIFO i FEFO. Porównuje stały próg zamawiania (A), prognozę według dnia tygodnia z dynamicznym zapasem bezpieczeństwa (B) i projekcję FEFO z limitem ważności (C).
- Popyt jest syntetyczny. Model Poissona uwzględnia sezonowość, dzień tygodnia i wspólny dzienny szok gamma. Scenariusze w ramach tego samego seeda korzystają z tych samych wejść losowych (CRN).
- Eksperyment bazowy obejmuje 150 przebiegów, analiza wrażliwości operacyjnej A1–A5 300, a izolowany test A6 90. Pełne przebiegi mają po 365 dni pomiaru, 28 dni rozgrzewki i 84 dni historii. Analiza używa sparowanych różnic po seedach i 95% przedziałów ufności t.

## Wyniki symulacji

| Wynik | Obserwacja |
| --- | --- |
| Dostępność w bazie | Wszystkie scenariusze osiągnęły portfelowy Fill Rate co najmniej 95% w każdym seedzie. |
| Najniższy średni koszt bazowy | S2 (A/FEFO) osiągnął 29 175,88 PLN rocznie. Średnia oszczędność względem S0 wyniosła 13,38 PLN, a 95% przedział ufności od −0,35 do 27,10 PLN objął zero. |
| Kompromis w S4 | S4 (C/FEFO z alertami) miał zerowe wycofania i niższy zapas niż S0. Roczny koszt był średnio wyższy o 20 269,57 PLN, głównie przez koszt zamawiania. |
| Wrażliwość A1–A5 | S0 był tańszy od S4 w każdym badanym warunku. Oba scenariusze utrzymały portfelowy Fill Rate powyżej 95% w każdym seedzie. |
| Test stresowy A6 | W warunku skrajnie skróconej ważności S4 kosztował średnio o 7 987,55 PLN mniej od S3 przy spadku FR o 0,4422 p.p. |
| Wrażliwość kosztowa | Szacowany próg kosztu zamawiania przy pozostałych stawkach bazowych to 0,6664 PLN za pozycję SKU albo 13,03 PLN za dokument dostawcy w danym dniu. |
| Czas pracy P1 | Założenie 65 → 10 min na cykl odpowiada ok. 229–335 h rocznie przy 250–365 cyklach. Wycena tego czasu jest oddzielna od kosztów magazynowych. |

Źródłem liczb są [agregaty bazowe](results/tables/baseline_summary.csv), [porównania akademickie](results/tables/academic_paired.csv), [progi kosztowe](results/tables/academic_cost_thresholds.csv) i [wycena pracy](results/tables/academic_p1_value.csv).

## Instalacja i testy

Skopiuj repozytorium i wykonaj polecenia z jego katalogu głównego. Środowisko referencyjne to Python 3.13.14. Na Windows w PowerShell:

```powershell
py -3.13 --version
py -3.13 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m pip check
.\.venv\Scripts\python.exe -m pytest -q
```

Jeśli masz już `.venv`, użyj jego interpretera po sprawdzeniu wersji. Na Linuxie lub macOS odpowiednikiem jest utworzenie środowiska przez `python3.13 -m venv .venv` i użycie `.venv/bin/python`.

## Odtworzenie eksperymentów i wykresów

Uruchamiaj poszczególne polecenia w zależności od tego, które artefakty chcesz odtworzyć.

| Tryb | Działanie | Domyślny katalog |
| --- | --- | --- |
| `generate` | Eksport popytu i potencjalnych dostaw bez symulacji magazynu | `data/synthetic/generate/` |
| `quick` | Pięć scenariuszy, dwa seedy i 30 dni pomiaru do kontroli działania | `results/runs/quick/` |
| `full` | Pięć scenariuszy bazowych × 30 seedów | `results/runs/full/` |
| `sensitivity` | S0 i S4 × pięć warunków A1–A5 × 30 seedów | `results/runs/sensitivity/` |
| `plots` | Walidacja gotowych wejść i odtworzenie czterech tabel oraz ośmiu wykresów | `results/runs/plots/` |

```powershell
.\.venv\Scripts\python.exe run.py --mode generate
.\.venv\Scripts\python.exe run.py --mode quick
.\.venv\Scripts\python.exe run.py --mode full
.\.venv\Scripts\python.exe run.py --mode sensitivity
.\.venv\Scripts\python.exe run.py --mode plots
```

Każdy tryb wymaga nowego katalogu docelowego. W kolejnym przebiegu wskaż go przez `--output-dir`. Do wygenerowania wykresów wystarczą istniejące, kompletne wyniki full i sensitivity z konfiguracji projektu. Tryb `plots` nie uruchamia symulacji. Przy niestandardowych ścieżkach podaj je jawnie:

```powershell
.\.venv\Scripts\python.exe run.py --mode plots --full-dir results/runs/full --sensitivity-dir results/runs/sensitivity --output-dir results/runs/plots-repro
```

Tabele i wykresy trafią do `tables/` i `figures/` w wybranym katalogu. Do automatyzacji służą funkcje `src.experiments.run_experiments(config_dir, output_dir, conditions, scenario_ids, seeds, measurement_days)` oraz `analysis.visualizations.generate_plots(full_dir, sensitivity_dir, output_dir)`.

Test A6 (S0/S3/S4 × 30 seedów) stosuje `max(1, floor(0.4 × ważność bazowa))` od początku rozgrzewki. Poniższe polecenie tworzy nowy katalog z manifestem i snapshotem konfiguracji. Następnie moduł analityczny odczytuje gotowe przebiegi i zapisuje osobne artefakty z przedrostkiem `academic_`.

```powershell
.\.venv\Scripts\python.exe -B -m src.stress_a6 --output-dir results/runs/a6
.\.venv\Scripts\python.exe -B -m analysis.academic
```

Opcje analizy to `--full-dir`, `--sensitivity-dir`, `--stress-dir` i `--output-dir`. Moduł odtwarza koszt z dziennika i zamówień, przelicza wycenę, oblicza progi i różnice sparowane oraz waliduje snapshot A6 bez modyfikowania konfiguracji bazowej. Pliki raportu i prezentacji kompiluj zgodnie z [instrukcją raportu](report/README.md).

## Struktura repozytorium

| Lokalizacja | Zawartość |
| --- | --- |
| [src/](src/) i [run.py](run.py) | Symulator, metryki, eksperymenty i CLI |
| [analysis/](analysis/) | Walidacja wyników, statystyki, analiza wrażliwości i wykresy |
| [config/](config/) i [specification/](specification/) | Parametry, metodyka i kontrakt danych |
| [tests/](tests/) | Testy jednostkowe i integracyjne |
| [diagrams/source/](diagrams/source/) i [diagrams/exports/](diagrams/exports/) | Edytowalne UML/BPMN i eksporty PDF, SVG oraz PNG. [Indeks i instrukcja renderowania](diagrams/README.md). |
| [results/tables/](results/tables/) i [results/figures/](results/figures/) | Agregaty, wykresy i tabele LaTeX z analiz ilościowych |
| [report/](report/) | Edytowalny raport, aneks, prezentacja i materiał do obrony. Kompilacja zapisuje PDF-y lokalnie w ignorowanym katalogu `report/build/`. |
| [reviews/](reviews/) | Recenzje techniczne |

Surowe CSV i manifesty przebiegów są odtwarzalne lokalnie. Git ignoruje je razem z `.venv/`, `report/build/` i `materials_local/`.

## Ograniczenia

Wyniki opisują fikcyjny katalog i syntetyczny popyt. Przedziały ufności odzwierciedlają zmienność modelu między seedami. Model przyjmuje stały czas dostaw, utratę niezaspokojonego popytu i brak ograniczeń pojemności oraz minimalnych partii zamówienia. Analizy A1–A6 zmieniają jeden warunek naraz. Wycena kosztowa wykorzystuje istniejące zdarzenia, a szacunek czasu pracy w P1 pozostaje poza kosztami symulacji.
