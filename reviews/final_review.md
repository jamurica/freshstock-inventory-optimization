# Recenzja końcowa FreshStock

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
