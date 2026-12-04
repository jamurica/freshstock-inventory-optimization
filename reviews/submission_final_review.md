# FreshStock — definitywna kontrola końcowa dokumentacji

**STATUS: COMPLETED. Werdykt GO do oddania i obrony.** Wszystkie sześć wymagań prowadzącej jest spełnionych bezpośrednio w raporcie. Aktualne PDF-y, wyniki i materiał do obrony są spójne. Ustalenie LOW o skrótowej legendzie slajdów nie zmienia przebiegu procesów ani interpretacji wyników.

## Zakres i wersja

Kontrola 4 grudnia 2026 r. na commicie `3333682771655c0df3fd2a25585fd978366571e7`. Punktem odniesienia był ostatni pozytywnie oceniony commit `75287ed2a722d3c35b46c942582661a4c33f9cac` i odpowiadający mu 40-stronicowy PDF zachowany w `report/build/course-editorial/main-before-79c9d855.pdf`. Commity `1d9ebf5` i `3333682` zmieniły skład i tekst raportu, prezentację, ściągawkę, instrukcję i pliki przekazania. Dodano trzy wektorowe wykresy prezentacyjne i skrypt ich odtwarzania z dotychczasowych CSV. Kod symulacji i analizy, testy, konfiguracja, dane, wyniki, diagramy oraz wejścia biznesowe mają ten sam stan w obu commitach.

Sprawdzono `AGENTS.md`, specyfikację i konfigurację, `prompts/08_fixes.md`, najnowszy status C, wcześniejsze recenzje [akademicką](academic_final_review.md) i [redakcyjną](editorial_final_review.md), lokalną recenzję Claude AI, źródła trzech PDF-ów, instrukcje README i `report/defense.md`. Lokalna recenzja Claude AI dotyczy wersji `24cb1cf` sprzed etapu 8. Stan późniejszych ustaleń potwierdzono z recenzji D i z aktualnych dokumentów. W materiałach prowadzącej sprawdzono dokumenty *Wytyczne do projektu*, *Etapy realizacji przedmiotu*, *Kartę warunków realizacji przedmiotu 2025/2026* oraz kontekst wykładów *Modele biznesowe*. Obejrzano też wszystkie 11 stron przykładowego raportu GlowBox. Materiały lokalne i plik z danymi autora pozostają poza Git.

## Sześć wymagań w końcowym raporcie

Numery stron w tej recenzji oznaczają fizyczną pozycję w PDF z uwzględnieniem okładki.

| Wymaganie z wytycznych | Dowód w aktualnym PDF | Wynik |
| --- | --- | --- |
| 1. Opis firmy | §1, s. 3–4, tab. 1–2. Fikcyjna hurtownia, cel, zakres, interesariusze i katalog 12 SKU. | Spełnione |
| 2. Opis procesów w UML | §2, s. 4–16, opisy P1–P4, legenda i rys. 3–6, 9–15. Indeks na s. 29 wiąże komplet UML i BPMN z wersjami AS-IS/TO-BE. | Spełnione |
| 3. Analiza procesów | §3, s. 17, tab. 4–5. Przekazania informacji i materiału, reguły dnia, punkt odniesienia S0 i rozbicie pracy w P1. | Spełnione |
| 4. Analiza błędów i nieprawidłowości | §4, s. 17–18, tab. 6. Cztery potencjalne wąskie gardła z przyczyną, skutkiem i sposobem oceny. | Spełnione |
| 5. Wprowadzone usprawnienia | §5, s. 18–19, tab. 7–8. Pełna macierz U1–U8, sposób oceny oraz ryzyka i właściciele działań. | Spełnione |
| 6. Analiza procesów po wprowadzeniu usprawnień | §7–9, s. 21–28, tab. 10–18 i rys. 16–21. S0–S4, A1–A6, różnice sparowane z CI, wrażliwość kosztowa, analiza wartościowa P1, rekomendacja i ograniczenia. | Spełnione |

§6 zachowuje kolejność porannych i wieczornych operacji, wejścia syntetyczne, 84 dni historii, 28 rozgrzewki, 365 pomiaru, 30 powtórzeń i wspólne losowania w obrębie powtórzenia. Opis reguł A/B/C wyjaśnia okres prognozy, pozycję zapasu, dostawę rano `t+L`, projekcję i limit ważności. Podano definicje FR, WR, kosztów, sposób obsługi zerowego mianownika oraz jednostkę replikacji w sparowanym CI. Założenia wyceny pracy P1 i ustalone stawki są jawne. Na s. 28 są ograniczenia i cztery cytowane źródła, sprawdzone bibliograficznie we wcześniejszej recenzji akademickiej. W obecnym PDF wszystkie cztery odsyłacze cytowań i adresy docelowe odpowiadają pozycjom bibliografii.

### Modele i objętość

Raport zawiera 8 modeli aktywności UML i 8 modeli BPMN. W podziale na niezależne starty P3 i dwa panele UML P4 TO-BE odpowiada to 11 arkuszom UML i 10 arkuszom BPMN. W opisie procesów są UML wszystkich czterech procesów i oba BPMN P2. Aneks zawiera indeks i pozostałe BPMN. Legendy, podpisy i odsyłacze zgadzają się z faktyczną kolejnością. Sprawdzono logikę korekty i publikacji danych w P1, progu i reakcji dostawcy w P2, niezależnych początków przyjęcia i wydania w P3 oraz rozdzielenia wycofania od alertu w P4. W renderze tory, warunki, zdarzenia i połączenia są rozróżnialne. Właściwa orientacja 11 stron poziomych i wektorowe osadzenie chronią czytelność gęstych arkuszy.

Redakcja skróciła raport z 40 do 37 stron, w tym z 31 do 28 przed aneksem. Aneks ma nadal 9 stron, w tym stronę indeksu. Około 12 stron części głównej (s. 5–16) służy przede wszystkim pokazaniu struktury, mapy i modeli. Pozostałe 16 obejmuje okładkę, spis, opis przedsiębiorstwa, analizę i metodykę, wyniki, rekomendacje oraz źródła. Redakcja ograniczyła powtórzenia założeń i wyceny P1 przez odsyłacze między rozdziałami oraz scaliła rysunki porównawcze na s. 23 i tabelę oraz wykres A1–A5 na s. 24. Takie połączenia przyspieszają odczyt. Komplet modeli pozostaje czytelny, a szczegółowe arkusze BPMN mają własne strony. W wytycznych nie znaleziono limitu stron. Obecny układ uzasadnia 28 stron części głównej.

GlowBox pokazuje na 11 stronach prostą kolejność od opisu procesu i diagramu przez problem do propozycji i jej przewidywanego wpływu. FreshStock zachowuje podobny tok w §2–5 oraz na slajdach. Większą objętość uzasadniają pełne modele przed i po zmianie w dwóch notacjach oraz ilościowa ocena skutków decyzji. Wyniki ekonomiczne odpowiadają na pytania postawione przy modelowaniu procesów, a opis implementacji wystarcza do zrozumienia obliczeń. Brak treści, których kolejne skrócenie dawałoby wyraźną korzyść dla odbioru.

## Prezentacja i przygotowanie do obrony

Prezentacja ma **28 slajdów**, w tym 17 głównych i 11 zapasowych. Zawiera **21 pełnych arkuszy modeli** (11 UML i 10 BPMN), mapę P1–P4 i powiększenie fragmentu BPMN P2 TO-BE. Trzy grafiki wynikowe zajmują slajdy 13–15 i składają się z ośmiu paneli. Liczby obejmują całą prezentację z zapasem. Slajdy główne pokazują osiem pełnych arkuszy, mapę, powiększenie i wszystkie trzy grafiki wynikowe.

1. Slajdy 1–4 wystarczają do poznania celu biznesowego, fikcyjnej hurtowni, pochodzenia danych, zależności między procesami i wyniku AS-IS. FR jest wyjaśniony na początku, U1–U8 przy pierwszym porównaniu, a FIFO i FEFO przy wydawaniu partii.
2. Slajdy 5–10 prowadzą przez P1–P4 i pokazują zmiany ról, decyzji i przepływów na diagramach UML i BPMN. AS-IS i TO-BE są jawnie podpisane. Na slajdzie 7 pełny P2 TO-BE pokazuje współpracę i warianty odpowiedzi dostawcy, a slajd 8 powiększa tor systemu. W renderze 1280 × 720 nominalny rozmiar etykiet w tych dwóch widokach odpowiada ok. 10 i 21 px. Gęsty widok służy do pokazania przebiegu, a szczegóły mechanizmu są czytelne w zbliżeniu. Oceniono render ekranowy. Czytelność z końca sali zależy od projektora, wielkości obrazu i odległości.
3. Slajdy 11–17 tłumaczą A/B/C, porównanie na wspólnych realizacjach, FR i sposób wyceny. Wykresy mają opisane osie, jednostki i konwencję linii 95% FR oraz pasma 95% CI. Po wynikach są konkretne rekomendacje z warunkami wdrożenia i granicami oceny. Część główna pozwala objaśniać modele i dane własnymi słowami. Zapas obejmuje m.in. oba przyjęcia P3 oraz oba przebiegi P4 w BPMN do pytań.

Ściągawka ma **10 stron**. Wszystkie 28 numerów i tytułów odpowiada prezentacji, a każda pozycja zawiera cel, wskazówki do omówienia i pokazania, pojęcia i liczby, wniosek, przejście oraz uwagę o interpretacji. Przykłady 98/100 sztuk dla FR, limit 8 szt./dzień × 2 dni, wydanie 3 z 5 sztuk popytu przy zapasie 3 sztuk i wartość uwolnionej pracy P1 są poprawne. Materiał objaśnia zmienne i jednostki, role w P2, wybór A/B/C, przedziały z par, zero w analizie kosztów i różnicę między migawką a faktycznym wycofaniem. Wskazuje, co pokazać i jak obronić ograniczenia założeń. `report/defense.md` zgadza się z numeracją slajdów, rekomendacją i uzupełnia ściągawkę o pytania m.in. o A5, WAPE i rozłączność kosztów pracy.

## Zgodność liczb i interpretacji

| Co porównano | Wynik |
| --- | --- |
| Katalog i tabele | Zgodne 12/12 SKU w raporcie i 3/3 przykłady na slajdzie 2 z `config/products.csv`. Zgodne 64/64 wiersze z `results/tables/academic_report.tex` po normalizacji składu PDF. |
| Wykresy BASE i A6 | Wszystkie 24 etykiety liczbowe na slajdach 13–14 zgodne z `academic_summary.csv`, w jednostkach i precyzji użytych w prezentacji. S0 w bazie to 29 189,25 PLN, FR 99,822% i średnio 51,0 szt. wycofań. |
| Różnice i niepewność | BASE S4−S0 to +20 269,57 PLN, sparowany 95% CI [19 999,49; 20 539,66] i −0,7875 p.p. FR. A6 S4−S3 to −7 987,55 PLN, sparowany 95% CI [−8 389,76; −7 585,34], −3 450,8 szt. i −0,4422 p.p. FR. Zaokrąglone wyniki na slajdach i dokładniejsze liczby w ściągawce oraz `defense.md` są zgodne z `academic_paired.csv`. |
| Koszt zamawiania | `−a/b` odtworzył progi 0,6664 PLN za pozycję i 13,03 PLN za dokument dostawca–dzień z `academic_cost_thresholds.csv`. Slajd 15 zaokrągla pierwszy do 0,67 PLN. Dokumenty opisują alternatywne jednostki wyceny tych samych zdarzeń i zgodnie interpretują znak S4−S0. |
| Wartość P1 | Z 55 min/cykl wychodzi 229,17 h albo 334,58 h przy 250 albo 365 cyklach. Dla 80 PLN/h po 5 000 PLN wdrożenia i 1 000 PLN utrzymania bilans roku 1 to odpowiednio 12 333,33 i 20 766,67 PLN. Przeliczenie zgadza się z `academic_p1_value.csv` i materiałami obrony. |

Wniosek o odłożeniu pełnego S4 przy bazowym koszcie zachowuje związek z wynikami i kompromisem koszt–wycofania–FR. Zysk kosztowy S2 pozostaje statystycznie niepewny. A6 ma status testu skrajnego. Wspólne FEFO w S3 i S4 pomaga pokazać działanie polityki C, a spadek FR pozostaje widoczny mimo oszczędności i mniejszych wycofań. P1 wyceniono osobno, z warunkiem wykorzystania uwolnionej pracy. Wyniki techniczne wcześniejszego odbioru obejmujące CLI, bilanse, CRN, wrażliwość i odtworzenie agregatów zachowują ważność przy niezmienionych danych i kodzie.

## Wykonane testy i walidacja

| Polecenie lub kontrola | Faktyczny wynik |
| --- | --- |
| `git status --short --untracked-files=all`, `git rev-parse HEAD`, `git diff --name-status 75287ed..HEAD` | Czyste `main` na wejściu. Przy końcowej kontroli tylko nowa recenzja i zmiana statusu D, z tym samym HEAD. |
| `git diff --exit-code 75287ed..HEAD -- src analysis config tests run.py requirements.txt results diagrams data report/inputs` i `git diff --check 75287ed..HEAD` | Oba kod 0. Zmiany w raportowaniu można sprawdzić na dotychczasowych wynikach. Pełnych symulacji nie powtarzano. |
| `git ls-files` i `git check-ignore -v` dla wyjść i materiałów lokalnych | Źródła i trzy wykresy prezentacji są śledzone. `report/build/`, `results/runs/`, `.venv/` i `materials_local/` są ignorowane. |
| `.\.venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider --basetemp <TEMP>` | **26 passed in 5.56s**. |
| `java -jar <plantuml.jar> -charset UTF-8 -checkonly diagrams/source` | Kod 0. |
| `powershell -NoProfile -ExecutionPolicy Bypass -File diagrams/validate_bpmn.ps1 -Xsd <BPMN20.xsd>` | **10/10** arkuszy BPMN przeszło XSD, DI, kontrolę pul, torów, rozgałęzień i ścieżek. Import w bpmn-js był częścią wcześniejszej walidacji tych samych plików. |
| Tectonic 0.17.0, `--only-cached -o <TEMP> --keep-logs` kolejno dla `main.tex`, `presentation.tex` i `presentation_notes.tex` w `report/` | Trzy kompilacje z kodem 0. W logach brak niezdefiniowanych odsyłaczy i przepełnień składu. Użyto obecnego, uzupełnionego pliku tytułowego. Instrukcja `report/README.md` opisuje działającą ścieżkę Tectonic, lokalne wejścia i miejsca wyjść. Wariantów `latexmk` nie uruchamiano. |
| `.\.venv\Scripts\python.exe -B <TEMP>/report/presentation_assets/generate_figures.py` na kopii skryptu i trzech tabel | **3/3** odtworzone wykresy o identycznym SHA-256 jak w repozytorium. |
| Python i PyMuPDF, porównanie istniejących i świeżo skompilowanych PDF, ogląd renderów i kontrola tekstu | Zgodny tekst i raster **37/37 stron raportu, 28/28 slajdów i 10/10 stron ściągawki**. Obejrzano każdą stronę i każdy slajd. Sprawdzono położenie tekstu, orientację, czytelność, podpisy, 31 odsyłaczy spisu, 23 indeksu i 10 do rysunków w rozdz. 2. Numeracja 29 rysunków i 18 tabel jest ciągła. Brak widocznych ucięć, nachodzących etykiet, pustych pól na okładce, placeholderów i uwag roboczych. |

| Dokument | Strony | SHA-256 lokalnej wersji objętej odbiorem |
| --- | ---: | --- |
| `report/build/main.pdf` | 37 | `e3402925c812838c27d551ba944d715c818f7da1e6d94f98b57931e3abb677c8` |
| `report/build/presentation/presentation.pdf` | 28 | `43f8d75da7db381a2925579c6b428bfd173c44d9e94857244573989bdc21af79` |
| `report/build/presentation/presentation_notes.pdf` | 10 | `124b7ff069950d45b1c631e7f3aaca168f18fb0a5521248084cfc0b8ad7d6036` |

## Ustalenia i przekazanie

| Ustalenie | Dowód i znaczenie | Status i właściciel |
| --- | --- | --- |
| Wcześniejsze ustalenia techniczne i akademickie | Wcześniejsze zamknięcia w `reviews/academic_final_review.md`, zgodność chronionych ścieżek w Git, kompilacja, walidacja modeli i testy. Poprawiona prezentacja zawiera modele w obu notacjach i osobny materiał do omówienia. | Zamknięte. |
| LOW — uproszczenie legendy na slajdach 5–6 | `report/presentation.tex:157,164` przedstawia romby jako decyzje, a `report/presentation_notes.tex:98` opisuje wybór ścieżki. W P2 bramka `ExceptionMerge` łączy alternatywy odmowy i upływu terminu (`diagrams/source/p2_as_is.bpmn:113`). Prawidłowe rozróżnienie jest w legendzie raportu (tab. 3). Modele i kolejność omawiania odpowiadają ich źródłom. | Otwarte, redakcyjne, nieblokujące. C jest właścicielem tekstu slajdów i ściągawki. Podczas obrony można precyzyjnie rozróżnić rozgałęzienie i złączenie alternatyw. |
| LOW — wewnętrzny stan etapów | `specification/progress.md:9–16` nadal zawiera historyczną informację o braku wyników. Gotowość wynika z recenzji, statusów i sprawdzonych dokumentów. | Porządkowe, poza materiałami do oddania. `progress.md` aktualizuje użytkownik zgodnie z `AGENTS.md`. |

Decyzja końcowa to **GO**. Materiał uzasadnia ubieganie się o najwyższą ocenę dzięki kompletnym modelom i obliczeniom, które sprawdzają, które usprawnienia mają wartość biznesową. W dokumentach prowadzącej brak szczegółowej rubryki oszacowania oceny. Rzeczywista obrona pozostaje działaniem autora.

Zmiany D to `reviews/submission_final_review.md` i `specification/status/D.md`. Można zrobić commit `docs: record FreshStock final submission review`. Dodaj jawnie oba pliki poleceniem `git add -- reviews/submission_final_review.md specification/status/D.md`, sprawdź indeks przez `git diff --cached --name-only` i wykonaj commit. Do oddania użyj `report/build/main.pdf`, a do obrony otwórz `report/build/presentation/presentation.pdf`. Przygotuj wystąpienie na slajdach 1–17 z lokalną ściągawką `report/build/presentation/presentation_notes.pdf` i `report/defense.md`. Nie ma kolejnego agenta ani etapu poprawek. PDF-y pozostają lokalne w katalogu `report/build/`.
