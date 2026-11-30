# Raport FreshStock

`main.tex` to główny dokument po polsku. Strona tytułowa zawiera pola autora, uczelni, prowadzącego, numeru albumu i miejscowości z rokiem. Materiały B są w `inputs/business/`, a diagramy pochodzą z `../diagrams/exports/`. Dane liczbowe pochodzą z pełnych przebiegów i analizy wrażliwości.

## Odtworzenie tabel i wykresów

Z katalogu głównego repozytorium, po przygotowaniu zweryfikowanych wyników A:

~~~powershell
.\.venv\Scripts\python.exe -B -m analysis.visualizations
~~~

Polecenie czyta `results/runs/full` i `results/runs/sensitivity`. Można podać inne lokalizacje przez `--full-dir`, `--sensitivity-dir` i `--output-dir`. Aby odtworzyć brakujący eksperyment wrażliwości, użyj `.\.venv\Scripts\python.exe -B run.py --mode sensitivity` z nowym katalogiem docelowym. Tabele w raporcie są migawką wyników tego etapu. Po uruchomieniu z inną konfiguracją trzeba uzgodnić i zaktualizować liczby w raporcie.

Funkcja dla integracji przez A to `analysis.visualizations.generate_plots(full_dir, sensitivity_dir, output_dir)`. Zapisuje pod `output_dir` katalogi `tables/` i `figures/`. Oczekuje pełnych manifestów full i sensitivity, zgłasza błąd dla niekompletnych wejść i nie uruchamia symulacji.

## Kompilacja PDF

W środowisku z TeX Live albo MiKTeX i pakietami `babel-polish`, `geometry`, `amsmath`, `graphics`, `booktabs`, `tools`, `hyperref` oraz fontami T1:

~~~powershell
Set-Location report
New-Item -ItemType Directory -Force build | Out-Null
latexmk -pdf -halt-on-error -interaction=nonstopmode -outdir=build main.tex
~~~

Jeśli działa samo `pdflatex`, uruchom dwa razy `pdflatex -halt-on-error -interaction=nonstopmode -output-directory=build main.tex` z katalogu `report/`. Przenośny Tectonic z dostępem do pakietów LaTeX pozwala skompilować raport poleceniem `tectonic -o build --keep-logs main.tex` z tego samego katalogu. Pierwsze uruchomienie Tectonic może pobrać pakiety i fonty.

Wynik to `report/build/main.pdf`. Sprawdź log kompilacji, liczbę stron, spis treści, wzory, czytelność diagramów UML i obróconych BPMN oraz podpisy wykresów. Założone czasy U1/U2 są prowadzone oddzielnie od kosztów symulacji.
