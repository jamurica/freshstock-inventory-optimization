# FreshStock — raport i prezentacja

W katalogu głównym odtwórz wyniki bazowe, wrażliwość i A6 w osobnych katalogach, jeśli jeszcze ich nie ma. Następnie wygeneruj tabele i wykresy etapu akademickiego:

~~~powershell
.\.venv\Scripts\python.exe -B -m analysis.academic
~~~

Moduł czyta katalogi results/runs/full, results/runs/sensitivity i results/runs/a6. Parametry --full-dir, --sensitivity-dir, --stress-dir i --output-dir pozwalają zmienić ścieżki. Raport ładuje tabele LaTeX z results/tables/academic_report.tex i wykresy wektorowe z results/figures/. Diagramy PDF są dostępne w diagrams/exports/. Agregaty i wykresy akademickie mają przedrostek academic_. Wcześniejsze polecenie plots zachowuje własny zestaw wyjść.

## Kompilacja lokalna

W katalogu report utwórz build oraz build/presentation. W ignorowanym przez Git pliku build/title-local.tex zdefiniuj polecenie \FreshstockAuthorRows, którego treść stanowią dwa wiersze tablicy LaTeX z własnym imieniem i nazwiskiem oraz numerem albumu. Jeżeli pracujesz w pierwotnej kopii projektu po etapie 8, gotowy plik znajduje się już w build. Przykład składni poniżej używa wyłącznie opisu pól.

~~~latex
\newcommand{\FreshstockAuthorRows}{%
Autor & \textit{imię i nazwisko}\\
Numer albumu & \textit{numer albumu}\\
}
~~~

W katalogu report uruchom:

~~~powershell
New-Item -ItemType Directory -Force build, build/presentation | Out-Null
tectonic -o build --keep-logs main.tex
tectonic -o build/presentation --keep-logs presentation.tex
tectonic -o build/presentation --keep-logs presentation_notes.tex
~~~

Sprawdzono Tectonic 0.17.0. Jeśli przenośna kopia znajduje się w build/tectonic-tool, użyj .\build\tectonic-tool\tectonic.exe w miejsce tectonic. Narzędzie przy pierwszej kompilacji może pobrać pakiety i fonty. W środowisku TeX Live lub MiKTeX użyj `latexmk -pdf -outdir=build main.tex` i `latexmk -xelatex -outdir=build/presentation presentation.tex presentation_notes.tex` z wymaganymi pakietami i fontami.

Raport ma postać `build/main.pdf`. Źródła prezentacji i ściągawki to `presentation.tex` i `presentation_notes.tex` ze wspólnymi tytułami w `presentation_titles.tex`. Pliki do obrony to `build/presentation/presentation.pdf` i `build/presentation/presentation_notes.pdf`. Skrócony plan i odpowiedzi na pytania są w [defense.md](defense.md). Gotowe dokumenty PDF i dane osobowe znajdują się w ignorowanym katalogu `build/`. Zawartość wejściowa uczelni pozostaje w `materials_local/`.

Do złożenia prezentacji wystarczą istniejące eksporty diagramów i trzy wykresy w `presentation_assets/`. Wykresy można odtworzyć z gotowych tabel CSV bez uruchamiania symulacji. Uruchom w katalogu głównym repozytorium polecenie `.\.venv\Scripts\python.exe -B report/presentation_assets/generate_figures.py`.
