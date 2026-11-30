# Recenzja końcowa FreshStock

## Ponowna recenzja integracji CLI i README

**2026-11-30 · STATUS: COMPLETED · GO dla integracji technicznej · GO do oddania w zweryfikowanym zakresie.** Sprawdzono bieżący stabilny commit `773f1625d597ba658dcdef3f1441f44a921eddc8` jako podstawienie `<SHA>`. `git status --short` przed pracą zwrócił czyste drzewo. Przeczytano instrukcje projektu, prompty 07 i 08, poprzednią recenzję, specyfikację, konfigurację i aktualne statusy.

### Zamknięte ustalenia i dowody

- **MEDIUM — zamknięte, A/D.** `run.py` kieruje tryb `plots` do istniejącego `analysis.visualizations.generate_plots`. Testy w `tests/test_cli.py` obejmują przekazanie domyślnych i jawnych ścieżek, istniejące wyjście i brak wejścia. `.`.venv` użyto przez lokalny interpreter poza sandboxem. `python -B -m pytest -q -p no:cacheprovider` zakończył się kodem 0, **15 testów zaliczonych w 2,27 s**.
- `python -B run.py --mode plots --full-dir results/runs/full --sensitivity-dir results/runs/sensitivity --output-dir $out` zakończył się kodem 0. `$out` to `freshstock-integration-D-6db3238f-6e4e-45c7-b863-e3d302e87173/plots` pod TEMP. Powstały cztery CSV i osiem PNG. `Get-FileHash` potwierdził identyczny SHA-256 dla wszystkich 12 plików względem śledzonych agregatów i wykresów.
- Próba `--mode plots --full-dir results/runs/quick --sensitivity-dir results/runs/sensitivity --output-dir $bad` zakończyła się kodem 1 z komunikatem o niezgodnym polu manifestu `mode`. Nie powstał katalog `$bad`. Próba `--mode plots --output-dir $out` na istniejącym wyjściu zakończyła się kodem 1 z komunikatem o istniejącym katalogu. Ponowna kontrola SHA-256 potwierdziła, że wszystkie pliki wyjścia pozostały identyczne. Pełnych eksperymentów nie ponawiano.
- **README — zweryfikowane.** Tryby i ścieżki domyślne odpowiadają `run.py`, opcje niestandardowe działają, oba opisane interfejsy mają podane sygnatury, a wszystkie 18 odnośników lokalnych wskazuje istniejące pliki lub katalogi. `Import-Csv` potwierdził S2 jako najtańszy (29 175,88 PLN), sparowaną oszczędność S0−S2 13,38 PLN z CI [−0,35; 27,10] oraz wzrost kosztu S4 o 20 269,57 PLN, przede wszystkim przez zamawianie. S4 ma zero wycofań i średni zapas 573,55 wobec 1742,59 szt. w S0. Minima FR w bazie i A1–A5 przekraczają 95%. Koszt S0−S4 w każdym warunku wrażliwości jest ujemny nawet dla maksimum po seedach. Zakres 150/300 przebiegów odpowiada konfiguracji i manifestom zaakceptowanym przez walidator.
- `git ls-files` potwierdził cztery CSV, osiem PNG analizy, 12 źródeł diagramów i 24 eksporty, cztery pliki LaTeX i cztery moduły testów. `git check-ignore -v` potwierdził reguły dla `results/runs/`, `data/synthetic/`, `.venv/`, `report/build/` i `materials_local/`. Brak śledzonego PDF i plików z tych lokalizacji. PDF pozostał lokalny.

### Otwarte LOW i decyzje

| Ustalenie | Status i właściciel |
| --- | --- |
| Data przebiegu w manifeście | LOW. Architektura ją wymienia, kontrakt v1 jej nie wymaga. Użytkownik rozstrzyga wymóg, A wdraża po uzgodnieniu. |
| Precyzja testu okna 28 błędów | LOW, A. Wzmocnienie testu dokładnego SD po odrzuceniu najstarszej obserwacji. Wcześniejsza niezależna walidacja potwierdziła obecne działanie. |
| Pole prowadzącego | LOW. `report/README.md` wymienia pole, którego nie zawiera strona tytułowa. Użytkownik potwierdza wymóg z prowadzącym, C aktualizuje opis i w razie potrzeby tytuł. |

`git diff --exit-code f9d75da HEAD -- report` zwrócił 0. Zachowano wcześniejszy GO dla raportu i jego 20-stronicowego PDF. Użytkownik potwierdza u prowadzącego wymogi strony tytułowej, zakres ośmiu UML i dwóch BPMN P2 oraz ewentualną prezentację. Decyzja o udostępnieniu PDF i danych tytułowych należy do użytkownika. Jeżeli wymagania prowadzącego zmienią raport, C realizuje poprawkę według `prompts/08_fixes.md`, a D sprawdza nową wersję według `prompts/07_D_final_review.md`. Opcjonalne LOW dla A mogą być obsługiwane niezależnie.

Można commitować tylko `reviews/final_review.md` i `specification/status/D.md` jako `docs: close FreshStock integration review`. Użyj `git add -- reviews/final_review.md specification/status/D.md` i sprawdź indeks przez `git diff --cached --name-only`.

## Ponowna recenzja po poprawkach C

**2026-11-30 · STATUS: COMPLETED · GO dla raportu.** Commit `f9d75dab4ad1b55d49673c8303fe44238650f47d`, czyste drzewo przed pracą. Poniższa ocena aktualizuje wcześniejszy werdykt. Udokumentowane polecenie `--mode plots` pozostaje otwarte, a ścieżka przez moduł analizy działa.

| Uwaga | Zmiana, dowód i test | Status i właściciel |
| --- | --- | --- |
| HIGH — brak zweryfikowanego PDF | C skompilował lokalny `report/build/main.pdf`. D ponowił kompilację z wersji commitowanej przez lokalny Tectonic 0.17.0 w trybie `--only-cached -o $out --keep-logs main.tex` z katalogu `report/`. Kompilacja zakończyła się kodem 0. Wszystkie 20 stron miały identyczne rastry i tekst względem lokalnego PDF. Obejrzano arkusze wszystkich stron, w tym BPMN, UML P2/P3, wzory, tabele i wykresy. W logu brak ostrzeżeń LaTeX, przepełnień i brakujących znaków. Komunikat Fontconfig na stderr nie wpłynął na wynik. | **Zamknięte**, C/D. PDF zweryfikowany ma SHA-256 `93e634dcaa83a3eeb1cca94d7039c509b08758927160568f44285fbc61480ae8`. |
| MEDIUM — `--mode plots` | `run.py:18–19` pozostaje bez zmian. Ponowna próba skończyła się kodem 1. `python -B -m analysis.visualizations --output-dir $out` działa i reprodukuje wszystkie pliki. | **Otwarte**, A. Nie blokuje oddania zweryfikowanego raportu. |
| LOW — opis replikacji | `report/sections/results.tex:40` oraz strona 18 PDF wskazują agregaty i CI w `results/tables/`, a obserwacje poszczególnych seedów w lokalnych `simulation_results.csv`. | **Zamknięte**, C/D. |
| LOW — opis strony tytułowej | `report/README.md:3` nadal wymienia pole prowadzącego, którego nie ma w `report/main.tex` i PDF. Pozostałe dane tytułowe są wypełnione. | **Otwarte**, użytkownik potwierdza wymóg, C aktualizuje instrukcję i w razie potrzeby stronę tytułową. |

Zmiany od poprzedniego przeglądu obejmują źródła raportu, instrukcję i status C. Kod symulacji, konfiguracja, dane zagregowane, przypisanie P1–P4/U1–U8/S0–S4, zakres KPI, założenia i wnioski pozostają zgodne z wcześniejszą kontrolą sześciu wytycznych. Nie ma podstaw do ponawiania pełnej symulacji. Walidator analizy ponownie zaakceptował manifesty 150 przebiegów full i 300 sensitivity oraz odtworzył cztery CSV i osiem PNG o identycznych SHA-256. Porównanie ekstrakcji PDF na stronach 16, 17 i 19 z CSV potwierdziło 17 wierszy tabel, w tym sparowane CI i A1–A5. To uzupełnia wcześniejsze niezależne przeliczenie 5330 agregatów z surowych CSV.

`python -B -m pytest -q -p no:cacheprovider` zaliczył 11/11 testów w 1,07 s. `python -B run.py --mode quick --output-dir $out` zapisał osobny przebieg pod `freshstock-recheck-D-b95e017c-278c-4fa8-b13f-b6fd1bb34cf2/quick` w TEMP. `verify_simulation` przeszedł, a `load_run` odrzucił ten manifest zarówno jako full, jak i sensitivity. Do ekstrakcji PDF użyto lokalnego PyMuPDF z `report/build/pdf-tool`, ponieważ import ze standardowego środowiska venv był niedostępny.

`git ls-files` nie wykazał śledzonych materiałów uczelnianych, surowych przebiegów ani PDF. Śledzony `report/main.tex` zawiera imię i nazwisko oraz numer albumu wprowadzone na stronę tytułową. Dane te służą wersji do oddania. Przed ewentualnym upublicznieniem repozytorium użytkownik powinien zdecydować o udostępnianiu danych także w historii Git.

Przed oddaniem użytkownik potwierdza wymóg pola prowadzącego, zakres ośmiu UML i dwóch BPMN oraz potrzebę slajdów. Do obrony dostępny jest `report/defense.md`. Jeżeli wymóg tytułu lub zakres notacji się zmieni, C przejmuje poprawki według `prompts/08_fixes.md`, a D sprawdza ponownie zmieniony PDF według `prompts/07_D_final_review.md`. A może niezależnie domknąć `plots` według prompta 08. Można commitować `reviews/final_review.md` i `specification/status/D.md` jako `docs: record FreshStock final re-review`.

## Pierwotna recenzja końcowa

**2026-11-30 · STATUS: NEEDS_FIXES · Werdykt NO-GO do oddania.** Treść i wyniki liczbowe mogą przejść do składu. Odbiór wymaga skompilowanego i sprawdzonego PDF z uzupełnioną stroną tytułową. Odtworzenie obliczeń nie wykazało rozbieżności wymagających ponownego uruchomienia full.

Commit recenzowany `65681d1f3464c4fe1bddb9baf789ea72318037d3`. `git status --short` przed recenzją zwrócił czyste drzewo. Przeczytano `AGENTS.md`, pliki `specification/` i `config/`, źródła raportu, materiały biznesowe B i instrukcje uruchomienia.

## Pokrycie wymagań

| Wytyczna | Dowód |
| --- | --- |
| Opis firmy | `report/main.tex`, „Firma, cel i zakres” oraz struktura organizacyjna. Fikcyjna hurtownia B2B, jeden magazyn, 25 sklepów, trzech dostawców i 12 SKU. Cel łączy koszt i dostępność. |
| Opis procesów w UML | Mapa przepływów i osiem diagramów aktywności P1–P4 × AS-IS/TO-BE. P3 ma odrębne wyzwalacze przyjęcia i wydania. Dwa dodatkowe BPMN P2 obejmują dostawcę i potwierdzenie zamówienia. |
| Analiza procesów | Sekcje P1–P4 wiążą przepływ informacji, role i decyzje ze stanami magazynowymi. Metodyka opisuje wejścia, model, zasady zamawiania, kolejność zdarzeń i KPI. |
| Błędy i nieprawidłowości | P1 wskazuje opóźnienia i niespójności w ręcznym łączeniu danych, P2 ograniczenia stałego progu i pomijania ważności, P3 ryzyko wynikające z FIFO, P4 reaktywną obsługę strat. |
| Usprawnienia | U1/U2 w P1, U3–U5 w P2, U6 w P3, U7/U8 w P4 są zgodne z `report/inputs/business/business_context.md` i diagramami. P4 komunikuje ryzyko, a C stosuje własną projekcję. |
| Analiza po usprawnieniach | Osobny rachunek P1, komplet pięciu scenariuszy bazowych i sześć wymaganych porównań, sparowane CI, A1–A5, ryzyka, ograniczenia i wnioski. |

Etapy celu, interesariuszy, danych i założeń, AS-IS/TO-BE, BPMN, walidacji, ryzyk, symulacji i raportu mają ślad w źródłach. `report/defense.md` jest ściągawką do obrony. Zakres BPMN i potrzeba prezentacji wymagają ustalenia z prowadzącym. P1 ma rachunek ilustracyjny 65 → 10 minut i pozostaje poza KPI symulacji. S0 A/FIFO, S1 B/FIFO, S2 A/FEFO, S3 B/FEFO, S4 C/FEFO z alertami odpowiadają konfiguracji. Opis oddziela utracony popyt od sprzedaży, alert od wycofania i proces biznesowy od uproszczeń symulatora.

## Dowody liczbowe i odtworzenie

- Odczyt manifestów `results/runs/full/manifest.json` i `results/runs/sensitivity/manifest.json` potwierdził `completed=true`, schema v1, 30 seedów, 84 dni historii, 28 rozgrzewki i 365 pomiaru oraz wspólny SHA-256 konfiguracji `700d7e5f024fb94c2bb466914eae6c7d17b01b668d5e33b8521d311141f4de49`. Full ma 150 przebiegów, 707 400 wpisów dziennych i 1950 wierszy KPI. Wrażliwość ma 300 przebiegów, 1 414 800 wpisów dziennych i 3900 wierszy KPI.
- `python -B -m analysis.visualizations --output-dir $out` odtworzył cztery CSV i osiem PNG w katalogu tymczasowym. `Get-FileHash` wykazał identyczny SHA-256 każdej pary plików odtworzonych i śledzonych. Walidator odczytał oba zestawy danych i sprawdził schematy, klucze, kalendarz, bilanse, CRN, dostawy i uzgodnienie kosztów. W próbie negatywnej `load_run` odrzucił manifest quick zarówno jako full, jak i jako sensitivity.
- Niezależny skrypt Python przekazany przez stdin odczytał `simulation_results.csv` obu eksperymentów. Porównał 5330 wierszy agregatów (1430 + 234 + 3432 + 234). Dla każdej grupy po SKU lub dla portfela potwierdził n, średnią, SD próbki, medianę, min/max i oba końce CI t. Różnice liczono wewnątrz seeda, z kierunkiem po − przed dla FR i przed − po dla kosztu oraz WR. Potwierdzono 17 wierszy liczbowych tabel LaTeX z uwzględnieniem zaokrągleń, podpisy wykresów i odwołania do istniejących grafik. W surowym CSV wszystkie 131 400 migawek S4 w pomiarze bazy miało zerowe ryzyko.
- S2 ma średni koszt 29 175,88 PLN. Przewaga nad S0 wynosi 13,38 PLN z CI od −0,35 do 27,10 PLN. S4 kosztuje średnio o 20 269,57 PLN więcej od S0 przy niższym zapasie i zerowych wycofaniach. Koszt zamawiania wyjaśnia większość wzrostu. Każdy bazowy przebieg osiąga portfelowy FR ≥ 95%. W A1–A5 oba scenariusze spełniają próg w każdym seedzie, minimum to 97,71% w S4/A3. Każdy przedział oszczędności S0−S4 jest ujemny. Raport poprawnie ogranicza porównanie wrażliwości do S0/S4 i nie przenosi wyników syntetycznych na realną hurtownię.
- Tabele obejmują wszystkie KPI kontraktu dla SKU i portfela, w tym stockout, rotację, błędy prognozy, składniki kosztów oraz wartości stanów końcowych i dostaw w drodze. Raport wybiera miary do interpretacji, opisuje mianowniki, rozgrzewkę, brak wartości przy zerowym mianowniku i konsekwencje zmienności między seedami. Ryzyka obejmują pomiar niezaspokojonego popytu, jakość ewidencji ważności, uproszczenia dostaw, kosztów i interakcje warunków.
- Lokalny interpreter `.venv` uruchomiono poza sandboxem. `python -B -m pytest -q -p no:cacheprovider` zaliczył 11 z 11 w 1,05 s. `python -B run.py --mode quick --output-dir $out` zapisał osobny katalog `freshstock-final-D-ac65731a-534a-45f1-895e-21b715af8deb/quick` pod TEMP, 6960 wierszy dziennych i 130 KPI, `completed=true`. `verify_simulation` przeszło na tym zestawie. Full i sensitivity odczytano z istniejących artefaktów.
- `git ls-files` i celowane `git grep` nie wykazały śledzonych materiałów uczelnianych, surowych przebiegów, środowiska `.venv`, PDF ani adresów e-mail w przeszukanych źródłach tekstowych. Pola osobowe na stronie tytułowej mają wartości zastępcze. Wyniki tymczasowe pozostały lokalne.

## Ustalenia

| Priorytet | Dowód | Oczekiwany wynik i właściciel |
| --- | --- | --- |
| HIGH | `specification/status/C.md` odnotowuje brak kompilacji, a `report/README.md:17–27` dokumentuje kompilację. Brak gotowego PDF i dostępnego `latexmk`, `pdflatex`, `lualatex` lub `tectonic`. Sprawdzono PATH, typowe lokalizacje TeX Live/MiKTeX oraz WSL, który jest niedostępny. Kontrola źródeł nie rozstrzyga liczby stron, czytelności obróconych BPMN, tabel, wzorów ani korespondencji liczb z ostatecznym PDF. | Użytkownik zapewnia środowisko LaTeX i uzupełnia dane. C kompiluje według `report/README.md` i usuwa ewentualne problemy składu. D porównuje finalny PDF z tabelami CSV i kontroluje wszystkie strony. |
| MEDIUM | `README.md:25–30`, `run.py:18–19`. Główny README wymienia `--mode plots`. Próba na tym commicie kończy się kodem 1 i komunikatem o oczekiwaniu na moduł C, który już jest dostępny. Odtworzenie z `python -B -m analysis.visualizations` działa. | A integruje istniejące `generate_plots` z CLI i sprawdza odtworzenie, albo uzgadnia z użytkownikiem zmianę udokumentowanego interfejsu. |
| LOW | `report/sections/results.tex:40`. „Rozkłady replikacji” w tabelach to statystyki opisowe i CI, a wartości pojedynczych replikacji znajdują się w lokalnym `simulation_results.csv`. | C doprecyzowuje, które pliki zawierają agregaty i gdzie są wartości per seed. |

Brak ustaleń BLOCKER. Rozbieżność wymogu daty manifestu z recenzji technicznej pozostaje otwarta i nie zmienia werdyktu liczbowego. Nie wykonywano renderu ani ekstrakcji PDF. Ocena treści korzystała ze źródeł LaTeX i z odtworzonych artefaktów.

## Przekazanie

1. Użytkownik uzupełnia w `report/main.tex` uczelnię i wydział, autora, numer albumu, prowadzącego oraz miejscowość i rok.
2. Użytkownik potwierdza u prowadzącego osiem modeli UML i dwa BPMN P2 oraz ustala, czy potrzebne są slajdy. `report/defense.md` służy do przygotowania obrony.
3. C według `prompts/08_fixes.md` kompiluje raport zgodnie z `report/README.md`, sprawdza log i strony oraz przekazuje PDF. A może równolegle obsłużyć `plots` według tego samego prompta. Po poprawkach użytkownik przekazuje stabilny commit i PDF do D według `prompts/07_D_final_review.md`. D czeka na oba zakresy, jeśli mają wejść do odbioru.
4. Recenzję można commitować jako `docs: add FreshStock final review`. Polecenie `git add -- reviews/final_review.md specification/status/D.md` ogranicza zakres do plików D. Przed commitem sprawdź `git diff --cached --name-only`.
