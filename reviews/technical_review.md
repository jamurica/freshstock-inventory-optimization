# Niezależna recenzja techniczna FreshStock

Data 2026-11-30. Commit `76013ad84b32b7a2920a7ea3db79441c3830d567`. Drzewo przed recenzją było czyste.

**Werdykt GO przed full.** Brak ustaleń BLOCKER i HIGH oraz istotnych luk, które uniemożliwiałyby rozpoczęcie pełnego eksperymentu. Kryterium dostępności 95% podlega ocenie na wynikach full.

## Zakres i wyniki

- Przeczytano `AGENTS.md`, wszystkie pliki `specification/` i `config/`. Porównano moduły symulatora, konfigurację, testy i źródła diagramów z metodyką, kontraktem i wymaganiami biznesowymi.
- `git status --short` i `git rev-parse HEAD` ustaliły stan i hash. Systemowe `python` oraz interpreter `.venv` w sandboxie nie mogły uruchomić interpretera Microsoft Store. Poniższe polecenia Python wykonano z autoryzowanym dostępem poza sandboxem.
- `.\.venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider` — 11 zaliczonych w 1,06 s. Testy obejmują m.in. kolejność FIFO/FEFO, wycofanie w dniu utraty ważności, wpływ zmiany przyszłych danych, projekcję, limit C, mianowniki KPI, krótki przebieg A4/A5 i ochronę katalogu wyjściowego.
- `.\.venv\Scripts\python.exe -B run.py --mode quick --output-dir $out`, gdzie `$out = Join-Path ([IO.Path]::GetTempPath()) ('freshstock-review-D-' + [guid]::NewGuid())` — kod 0, manifest `completed=true`, Python 3.13.14, BASE, pięć scenariuszy i seedy 0–1. Katalog sesji ma nazwę `freshstock-review-D-b1eeb38b-52bf-4cf5-abac-ec8f5d59f21f`. Pliki zawierają 3408 wierszy popytu, 1392 losowania ważności, 5518 zamówień, 5484 partie, 6960 wierszy dziennych i 130 wierszy KPI.
- `verify_simulation` z `tests/test_experiments.py` sprawdziło bezpośrednio ten zestaw wyników. Potwierdzono schematy, unikatowość kluczy, zgodność liczników i skrótu konfiguracji, wspólny popyt i ważność zrealizowanych dostaw, ciągłość stanów, ilości i terminy odbiorów L=1/2 oraz salda zamówień w drodze. Liczba zamówień z terminem po ostatnim dniu wyniosła 154 (5518 zamówień minus 5364 partie z dostaw po odjęciu 120 partii startowych). Pole odbioru tych zamówień pozostało puste.
- W osobnym skrypcie przekazanym przez stdin do `python -B -` odtworzono z CSV partie, wydania, straty i decyzje zamówieniowe dla wszystkich 6960 wierszy. Prognozę liczono z dat oddalonych o wielokrotność 7, SD z ostatnich 28 błędów z oddzielnym cutoffem dla każdego dnia. Odtworzono także liczbę i ilość zagrożonych partii S4 oraz wszystkie 130 agregatów KPI i ich składniki kosztowe. Wszystkie porównania przeszły. Dla KPI zmiennoprzecinkowych użyto tolerancji względnej i bezwzględnej 1e-10. Skrypt kontrolny działał w sesji recenzji, bez dodawania plików testowych do repozytorium.

## Rachunki kontrolne

Poniższe wartości są ręcznie policzonymi przykładami metodyki.

- **A.** Dla średniej 10 i SD próbki 2, przy z=1,645 i L=1 próg to ceil(13,29)=14. Stan końcowy 8 i 5 w drodze dają IP=13, więc q=20. Przy IP=14 q=0. Dla L=2 próg to ceil(24,653)=25, więc przy IP=24 nadal q=20.
- **B.** Prognozy na t+1 i t+2 to 4 i 6, SD błędów to 2. Dla L=1 i IP=3 q=ceil(4+3,29−3)=5. Dla L=2 i IP=7 q=ceil(4+6+4,653−7)=8. Zamówienie utworzone wieczorem t wchodzi do `in_transit_units` tego samego wieczoru, a do fizycznego zapasu rano t+L.
- **C.** Wieczorem t=0 jest 5 sztuk z expiry=2 oraz 2 sztuki z expiry=5. Potwierdzone 3 sztuki są zaplanowane na dzień 1, m=2. Przy L=2 przyjęcie w dniu 1 i prognoza 4 pozostawiają 1 sztukę z expiry=2. Rano 2 ta sztuka wypada, więc projekcja daje 5 sztuk przed popytem. Przy prognozach 6 i 3 na dni 2 i 3 oraz SD=2, q_star=ceil(6+4,653−5)=6 i cap=9, zatem q=6. Przy SD=10 cap ogranicza q do 9. Dla L=1, przy pustym stanie i dostawie 3 sztuk rano 1 oraz prognozach 4 i 6, SD=2 daje q=5 i cap=10. Projekcja bierze 3 sztuki przed sprzedażą dnia 1.
- **Historia i leakage.** Dla szeregu 0…83 z dni −112…−29 pierwsze 56 obserwacji zapełnia okna, ostatnie 28 daje błędy 31,5. Dla dnia −28 prognoza z wieczoru −29 wynosi 52,5. Po obserwacji 100 błąd 47,5 zastępuje najstarszy błąd, a SD próbki wynosi 16/√28. Prognoza w `src/forecasting.py:13–24` liczy błąd przed dopisaniem popytu. `src/simulation.py:33–52` czyta realną ważność dopiero przy przyjęciu, a decyzje dostają znane zamówienia i stan prognozy z aktualnego wieczoru.
- **KPI.** Na wejściu dnia 0 jest 5 sztuk, 1 wygasa, popyt 6 daje sprzedaż 4 i utratę 2. Dnia 1 przyjęto 5, popyt i sprzedaż to 2, zostają 3 sztuki, a 4 zamówione pozostają w drodze. Prognozy 5 i 3, cena jednostkowa 2 PLN. FR=75%, stockout=50%, WR=10%, średni zapas=1,5, rotacja=4, MAE=1, WAPE=25%, Bias=0%, koszt=0,03+2+10+1,40=13,43 PLN. Stan końcowy to 3 sztuki / 6 PLN, a w drodze 4 sztuki / 8 PLN. Otwarcie dnia 0 wchodzi do mianownika WR przed wycofaniem. Wiersze warmup wypadają z agregacji kosztów i KPI. Zerowe mianowniki dają NaN, w CSV puste pole.

## Diagramy

- Sprawdzono źródła P1–P4 w obu wariantach, mapę procesów i strukturę organizacyjną. P1 rozdziela integrację i obsługę wyjątku. P2 zachowuje próg A oraz projekcję i cap C. P3 ma dwa niezależne wejścia w obu wariantach, obowiązuje ważność oraz FIFO/FEFO zgodnie ze scenariuszem. P4 zachowuje poranne wycofanie i wieczorny alert po P1. Role, powiązania i wyjątki odpowiadają przyjętemu zakresowi biznesowemu.
- Lokalny PlantUML z JRE pozostałym po pracy B przeszedł `java -jar plantuml.jar -charset UTF-8 -checkonly diagrams/source`. Oba BPMN przeszły odczyt z walidacją XSD OMG w `System.Xml.XmlReader` i osobną kontrolę DI, odwołań torów oraz granic przepływów przez PowerShell `Select-Xml`. Zdarzenia, zadania, bramki i warunki odpowiadają ścieżkom biznesowym. Oba message flows łączą różne poole, sequence flows pozostają wewnątrz swoich procesów.
- Sprawdzono obecność 12 SVG i 12 PNG. W tej recenzji nie wykonywano ponownego renderu ani oceny czytelności po osadzeniu w raporcie. Procedura odtworzenia jest w `diagrams/README.md`.

## Ustalenia

| Priorytet | Miejsce i dowód | Oczekiwane zachowanie i właściciel |
| --- | --- | --- |
| LOW | `specification/architecture.md:9`, `specification/data_contract.md:19`, `src/experiments.py:151–158`. Architektura wymienia datę przebiegu, kontrakt v1 jej nie określa, manifest quick jej nie zawiera. | Użytkownik rozstrzyga wymóg. A aktualizuje manifest po uzgodnieniu zgodności z kontraktem, jeśli data będzie obowiązkowa. |
| LOW | `tests/test_model.py:49–57`. Szereg liniowy daje identyczne historyczne błędy, a po obserwacji test sprawdza jedynie SD > 0. Taki test samodzielnie nie rozróżni okna 28 od części innych długości. Niezależne odtworzenie quick z dokładnym oknem 28 potwierdziło zgodność bieżącego kodu. | A może wzmocnić test, sprawdzając SD na niejednorodnych błędach po wypadnięciu najstarszego błędu i użycie ddof=1. |

## Pozytywy i granice werdyktu

CRN opiera się na oddzielnych strumieniach z kluczem seed, dzień i SKU oraz jednokrotnym wygenerowaniu wejść na seed i warunek. Liczba zamówień polityki nie steruje losowaniami. Projekcja używa minimalnej ważności dla potwierdzonych dostaw i operuje na kopii listy niezmiennych partii. Alert P4 nie jest ponownie odejmowany od IP. Walidacja quick objęła oba bazowe lead times z katalogu, a test integracyjny krótki przebieg A4/A5. Pozostałe warianty wrażliwości mają test wejść. Full i pełna wrażliwość pozostają do wykonania. Tryb `plots` oczekuje na interfejs C. Zakres UML/BPMN wymaga potwierdzenia prowadzącego.

## Przekazanie

**STATUS: COMPLETED.** Można commitować `reviews/technical_review.md` i `specification/status/D.md` jako `docs: add FreshStock technical review`. Użytkownik może dodać wyłącznie te dwa pliki przez `git add -- reviews/technical_review.md specification/status/D.md`, sprawdzić `git diff --cached --name-only` i wykonać commit. Następnie uruchamia A z `prompts/05_A_full_run.md` na stabilnym commicie. A może rozpocząć full bez czekania na ustalenia LOW. C czeka na zweryfikowane wyniki full zgodnie z bramą projektu.
