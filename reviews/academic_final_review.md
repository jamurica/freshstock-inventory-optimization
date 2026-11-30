# FreshStock — końcowa recenzja akademicka i techniczna

30 listopada 2026 r. · commit `91e171cb0455e923ce116f4784c305c0ce5c236d`. Drzewo robocze przed recenzją było czyste. Numeracja **PDF** poniżej obejmuje stronę tytułową. Numer w stopce jest o jeden mniejszy.

## Zakres i źródła

Podstawę oceny stanowiły oryginalne Wytyczne do projektu (6 punktów), Etapy realizacji przedmiotu (etapy 1–7), Karta warunków realizacji 2025/2026, 65 slajdów wykładu o modelach biznesowych oraz 11-stronicowy raport przykładowy. Karta pozwala potwierdzić prowadzącą, ale nie zawiera aktualnych dat ani rubryki oceny. Przykład ilustruje sposób prezentacji, a wykład uzasadnia m.in. uwzględnienie interesariuszy i wartości. Lokalna recenzja Claude'a jest listą kontrolną i opinią. Odbiór odnosi się do zatwierdzonej `specification/academic_revision.md`.

Sprawdzono instrukcje projektu, statusy A/B/C, wcześniejsze recenzje D, bieżący README, konfigurację, kod i testy etapu 8, wyniki BASE, A1–A5 i A6, agregaty i wykresy, pliki źródłowe i eksporty diagramów, źródła LaTeX, finalne lokalne PDF raportu i prezentacji oraz `report/defense.md`. Kontrole w tym dokumencie wykonano niezależnie od realizacji poprawek. PDF i materiały uczelniane pozostały lokalne.

## Macierz wymagań R1–R27

| ID | Wymaganie i źródło pierwotne | Dowód bezpośredni i ocena | Status |
|---|---|---|---|
| R1 | Opis firmy — Wytyczne 1 | PDF 3–4 i 6–7. Zakres hurtowni, model obsługi sklepów, zasoby, interesariusze i struktura. | SPEŁNIONE |
| R2 | Opis procesów w UML — Wytyczne 2 | PDF 4–5, 8–10, 13–17, rys. 3–6 i 9–15. Narracja procesu i komplet P1–P4 w obu stanach, ze zdarzeniami i torami. | SPEŁNIONE |
| R3 | Analiza procesów — Wytyczne 3 | PDF 18, tab. 4–5. Przekazania informacji, materiałów i decyzji, reguły dnia, punkt odniesienia S0 i nakład pracy P1. | SPEŁNIONE |
| R4 | Analiza błędów i nieprawidłowości — Wytyczne 4 | PDF 18–19, §4, tab. 6. Cztery ograniczenia, przyczyny, wpływ, usprawnienia i miary. Tytuł sekcji jest w spisie. | SPEŁNIONE |
| R5 | Wprowadzone usprawnienia — Wytyczne 5 | PDF 19–20, §5, tab. 7–8. U1–U8 realizują zmianę w modelu TO-BE, z przypisaniem do procesów i sposobem oceny. | SPEŁNIONE |
| R6 | Analiza po usprawnieniach — Wytyczne 6 | PDF 24–34, §7–9. Porównanie wyników, zakres niepewności, wrażliwość i ekonomika, wraz z fakultatywną analizą wartościową P1. | SPEŁNIONE |
| R7 | Cel projektu — Etap 1.2 | PDF 3 i 21. Jawny cel porównania pięciu ustalonych heurystyk przy FR ≥95%, granice modelu. | SPEŁNIONE |
| R8 | Interesariusze — Etap 1.3 | PDF 3, tab. 1. Role, oczekiwania i informacje używane przez osiem grup. | SPEŁNIONE |
| R9 | Dane wejściowe — Etap 1.4 | PDF 3–4 i 21–22, tab. 2. Wszystkie 12 wierszy sprawdzone z katalogiem SKU, rozkłady i jednostki opisane. | SPEŁNIONE |
| R10 | Procesy główne/pomocnicze, przepływy — Etap 2.1 | PDF 4, 7 i 18. Rys. 2, tab. 4 i opis rozróżniają role P1–P4 oraz obieg informacji, materiału i decyzji. | SPEŁNIONE |
| R11 | Wąskie gardła — Etap 2.1 | PDF 18–19. Cztery ograniczenia, z jawnym rozróżnieniem hipotetycznych przyczyn, założonych czasów i mierzalnych w symulacji efektów. | SPEŁNIONE |
| R12 | Modelowanie stanu AS-IS — Etap 2.2 | PDF 8–16 i 36–42. Wszystkie cztery procesy AS-IS w UML i BPMN, dwa niezależne panele P3. | SPEŁNIONE |
| R13 | Efektywność AS-IS — Etap 2.3 | PDF 18 i 24–25. Założone czasy pracy P1, koszt, poziom obsługi, zapas i wycofania S0. Zakres pomiarów jawny. | SPEŁNIONE |
| R14 | Propozycja usprawnień i TO-BE — Etap 3.1–3.2 | PDF 4, 8–17, 19–20 i aneks. Osiem zmian ma przypisanie do P1–P4 i ścieżkę w odpowiednim modelu. | SPEŁNIONE |
| R15 | Porównanie AS-IS/TO-BE — Etap 3.3 | PDF 24–33. Zmiany sparowane S0–S4, warianty pośrednie i ekonomiczne konsekwencje wyceny. | SPEŁNIONE |
| R16 | Ryzyka i bariery — Etap 3.4 | PDF 20, tab. 8. Prawdopodobieństwo i wpływ jakościowe, skutki, działania i właściciele. Ograniczenia wnioskowania na PDF 33–34. | SPEŁNIONE |
| R17 | Walidacja logiczna i formalna — Etap 4.1 | PDF 5 i 23. Oddzielono kontrolę składni i odczytywalności od przeglądu decyzji, pętli, warunków i wyjątków. Kontrole powtórzono w tej recenzji. | SPEŁNIONE |
| R18 | Symulacja czasów, kosztów i obciążenia — Etap 4.2 | PDF 18 i 21–33. Czas na cykl i godziny P1 to jawne szacunki, a koszty, obsługa i straty są wynikami symulacji. Zakres nie obejmuje pełnej analizy kolejek lub wykorzystania wszystkich zasobów. | SPEŁNIONE W ZATWIERDZONYM ZAKRESIE |
| R19 | Analiza wyników — Etap 4.3 | PDF 24–34. Koszt, FR, straty, prognozy, stany, różnice sparowane, A1–A6 i pilotaż. | SPEŁNIONE |
| R20 | Raport z modelami, opisem i wnioskami — Etap 5.1 | PDF 2, 4–5, 8–17, 33–43. Spis, legenda tab. 3, modele z podpisami, rekomendacja i indeks aneksu. | SPEŁNIONE |
| R21 | Krótka prezentacja — Etap 5.2 | Lokalny PDF obejmuje osiem obejrzanych slajdów od celu i mapy po ekonomię i rekomendację. Źródło Beamer istnieje i kompiluje się. | SPEŁNIONE |
| R22 | Obrona — Etap 5.3 | Slajdy i `report/defense.md` przygotowują do obrony, w tym do pytań o A5, A6, FR i ekonomię. | PRZYGOTOWANIE SPEŁNIONE, ODBYCIE ZEWNĘTRZNE |
| R23 | Zakres UML — Wytyczne 2 | PDF 8–10 oraz 13–17, 11 arkuszy dla ośmiu modeli aktywności. Indeks PDF 35. | SPEŁNIONE |
| R24 | Zakres BPMN — Etapy 4.1 i 5.1 | PDF 11–12, 36–43, 10 arkuszy dla ośmiu modeli. Zatwierdzone pełne pokrycie. | SPEŁNIONE |
| R25 | Konkretne narzędzie — Etap 2.2 i 6 | Pierwotne narzędzia są przykładami. PlantUML, XSD i bpmn-js udokumentowano w PDF 5/23 i sprawdzono w repo. | NIE DOTYCZY jako wymóg konkretnej marki |
| R26 | Rubryka na 5,0 — brak w Wytycznych, Etapach i Karcie | Uczelniane materiały nie podają skali kryteriów projektu na 5,0. Ocena niżej jest opinią recenzenta. | NIE DOTYCZY |
| R27 | Terminy — Karta 2025/2026 | Karta wspomina trzy terminy i dodatkową aktywność. Nie wywiedziono z niej aktualnych dat ani realizacji zewnętrznych obowiązków. | SPRAWA ZEWNĘTRZNA |

Wszystkie sześć punktów Wytycznych ma odpowiedniki w spisie treści PDF 2. Powyżej oceniono treść samych rozdziałów, tabel i arkuszy raportu.

## Macierz 22 uwag Claude'a i 2 technicznych

| ID | Problem pierwotny | Wprowadzona poprawka | Dowód wykonania | Wynik niezależnej weryfikacji | Status |
|---|---|---|---|---|---|
| B1 | Brak osobnej analizy błędów i listy U1–U8 | Sekcja §4 i tabela usprawnień §5 | PDF 18–20, tab. 6–8 | Cztery ograniczenia z przyczyną i skutkiem, osiem zmian z miarami i metodą oceny | ZAMKNIĘTE |
| H1 | Niejasny zakres BPMN | Pełny zakres obu notacji | PDF 8–17, 35–43 | Wszystkie procesy i stany mają modele. Nie ma informacji o konsultacji w PDF | ZAMKNIĘTE |
| H2 | Drobne rastry i obrócone etykiety | Wektory, panele i rzeczywiste strony poziome | PDF 6–17, 36–43 i indeks | Każdy arkusz obejrzany, tekst poziomo, minimum ok. 8,33 pt, więcej niż ustalone 8 pt | ZAMKNIĘTE |
| H3 | Brak wyceny P1 i wdrożenia | Wartość czasu, dwa horyzonty cykli, trzy stawki i progi | PDF 33, tab. 18 i slajd 7 | Godziny, wartość netto, wynik roku 1 i zwrot zgodne z wzorami. Zastrzeżona rozłączność kosztów | ZAMKNIĘTE |
| H4 | Zależność od jednej stawki per SKU | Siatki jednoczynnikowe, alternatywny dokument dostawca–dzień i progi | PDF 31–32, tab. 17 i rys. 21, slajd 7 | Bazowe uzgodnienie, pary seedów i niezależnie przeliczone progi. Zmieniana jest wycena istniejących zdarzeń | ZAMKNIĘTE |
| H5 | Brak uzasadnionej decyzji po negatywnym wyniku S4 | Rekomendacja częściowa, sprawdzenie A5 i stres A6 | PDF 24–34, slajdy 6–8, obrona | Rozpoznano brak wiązania limitu w bazie/A5, odrębną funkcję alertu oraz koszt i FR w A6 | ZAMKNIĘTE |
| M1 | Roboczy język i pola tytułowe | Kompletna lokalna strona tytułowa, oczyszczony skład | PDF 1–43, slajdy 1–8 | Rok kalendarzowy 2026, prowadząca z Karty, komplet danych bez nawiasów i brak roboczych fraz | ZAMKNIĘTE |
| M2 | Brak literatury | Cztery realne publikacje/specyfikacje, cytowania w treści | PDF 5, 21–22, 34 | Metadane, odwołania i zgodność twierdzeń sprawdzone u źródeł | ZAMKNIĘTE |
| M3 | Nieczytelne wykresy i mało użyteczna heatmapa | Panele koszt/FR, poprawione legendy i wykresy, heatmapa poza raportem | PDF 24–28 i 32, rys. 16–21 | Przedziały widoczne, osie i jednostki czytelne, małe składowe podane w tabeli | ZAMKNIĘTE |
| M4 | Tytuł sugeruje optymalizację globalną | Podtytuł i jawny cel oceny pięciu heurystyk | PDF 1, 3 i 21, slajd 1 | Zatwierdzony tytuł zachowano, zakres metody jasno ograniczono | ZAMKNIĘTE |
| M5 | Brak katalogu SKU w raporcie | Tabela danych wszystkich produktów | PDF 4, tab. 2 | 12/12 wierszy zgodnych z `config/products.csv` | ZAMKNIĘTE |
| M6 | Bariery wdrożenia niedostatecznie pokryte | Tabela ryzyk i właścicieli | PDF 20, tab. 8 | Przyczyny, skutki, jakościowa ocena oraz działania odpowiadają procesom | ZAMKNIĘTE |
| M7 | Brak prezentacji | Osiem slajdów i uzupełniona obrona | `report/presentation.tex`, lokalny PDF, `report/defense.md` | Obejrzano osiem slajdów, obejmują wszystkie zatwierdzone tematy i nie wymagają czytania konspektu | ZAMKNIĘTE |
| M8 | Brak opisu walidacji modeli | Opis narzędzi i kontroli formalnej/logicznej w raportach | PDF 5 i 23 | PlantUML i 10 BPMN zwalidowano niezależnie, osobno prześledzono ścieżki | ZAMKNIĘTE |
| L1 | Niespójne tytuły P3 i „poza symulacją” | Jednolite panele a/b i opis wyjątku poza zakresem modelu | PDF 13–15 i 38–41 | Osobne wyzwalacze i spójne podpisy, wyjątek jawnie oznaczony | ZAMKNIĘTE |
| L2 | Różne nazwy tego samego kroku | Ujednolicenie rejestracji potwierdzonej dostawy | PDF 9–12 | Zgodny krok rejestracji dostawy na t+L dla P3 po potwierdzeniu | ZAMKNIĘTE |
| L3 | Ramka `partition` zamiast toru P1 AS-IS | Tory planowania i właścicieli danych | PDF 8 i `diagrams/source/p1_as_is.puml` | Widać odpowiedzialność za korektę i powrót do walidacji | ZAMKNIĘTE |
| L4 | Niejednoznaczny „Popyt wspólny” | Jawna legenda i podpis o identycznym popycie | PDF 26, rys. 18 | Jeden przebieg popytu dla S0 i S4 zestawiony z dwiema prognozami | ZAMKNIĘTE |
| L5 | Niejednolita konwencja oszczędności | W raporcie po minus przed, starsze CSV zachowane | PDF 23–32, tab. 11, 13, 15, 17 | Znaki wartości i granic CI spójne. Obrona jawnie nazywa dodatnie oszczędności w odwróconej konwencji | ZAMKNIĘTE |
| O1 | Pomysł MOQ lub dodatkowego cyklu zamówień | Świadomie wyłączony z etapu 8 | Specyfikacja §2 i PDF 33–34 | Pozostał poza modelem i zakresem rekomendacji | NIE DOTYCZY, ODRZUCONE |
| O2 | Brak warunku, w którym ważność wiąże | Izolowany A6 z mnożnikiem 0,4 | Snapshot, PDF 29–30, slajd 6 | A6 zachowuje wejścia popytu BASE, wykazuje aktywację limitu i kompromis S4/S3 | ZAMKNIĘTE |
| O3 | Brak BPMN P1, P3 i P4 | Dodano modele w obu stanach | PDF 36–43 i indeks PDF 35 | Wszystkie dodatkowe arkusze w tym samym raporcie, sprawdzone XSD/DI i wizualnie | ZAMKNIĘTE |
| T-LOW-1 | Brak daty w manifeście | Opcjonalne `started_at_utc` z zachowaniem v1 | `src/experiments.py`, nowe manifesty | Nowy czas UTC poprawny, archiwalne manifesty przechodzą bez zmian | ZAMKNIĘTE |
| T-LOW-2 | Test okna błędów sprawdzał jedynie SD > 0 | Porównanie dokładnych 28 błędów i SD próbki | `tests/test_model.py` | Test obejmuje dopisanie błędu i wypadnięcie najstarszego | ZAMKNIĘTE |

## Sprawdzenia formalne, logiczne i wizualne

| Modele | Arkusze w PDF i prześledzona logika |
|---|---|
| P1 AS-IS i TO-BE | PDF 8, 36–37. W AS-IS planowanie pobiera i scala raporty, przy niespójności wraca przez scalenie po korekcie u właściciela danych. W TO-BE system automatyzuje pobranie i kontrolę, planista obsługuje wyjątek. Publikacja następuje po pozytywnej walidacji. |
| P2 AS-IS i TO-BE | PDF 9–12. W A warunek IP < s prowadzi do Q, IP = s kończy cykl. W C projekcja i limit poprzedzają decyzję, q = 0 lub odrzucenie kończy cykl. Pula dostawcy służy wymianie komunikatów. Odmowa i upływ terminu, w BPMN modelowany przerywającym timerem brzegowym, prowadzą do wyjątku. Tylko potwierdzenie zapisuje t+L. |
| P3 AS-IS i TO-BE | PDF 13–15, 38–41. Każde przyjęcie i wydanie ma niezależny start. Przyjęcie rozróżnia zgodność/termin oraz odstępstwo. Wydanie rejestruje popyt D i sprawdza ważny zapas A. Gdy D = 5, dla A = 7/3/0 wydaje odpowiednio 5/3/0 i zapisuje brak 0/2/5. FIFO i FEFO występują we właściwych stanach. |
| P4 AS-IS i TO-BE | PDF 16–17, 42–43. Poranne wycofanie poprzedza ruch magazynowy i kończy się ewidencją realnej straty. Brak nieważnych partii zamyka ścieżkę bez wycofania. Wieczorna ścieżka TO-BE po P1 zapisuje zero lub przekazuje alert. Alert jest informacyjny i nie jest kosztem straty. |

- Lokalny `java -jar plantuml.jar -charset UTF-8 -checkonly diagrams/source` zakończył się kodem 0. `diagrams/validate_bpmn.ps1 -Xsd <lokalne BPMN20.xsd>` dał 10/10 plików zgodnych z XSD i DI. Sprawdzono przynależność do torów, granice pul i ścieżki. Przepływy wiadomości łączą uczestników, przepływy sekwencji biegną w obrębie procesu. Nazwy i role, w tym odrębne przyjęcie i wydanie, są spójne między obu notacjami.
- `render_uml.ps1` i `render_bpmn.ps1` uruchomiono na kopii źródeł w TEMP. bpmn-js zaimportował 10/10 bez ostrzeżeń. Wszystkie 26 PNG i 16 UML SVG odtworzyły się z identycznym SHA-256. Dziesięć BPMN SVG było zgodnych po normalizacji losowych identyfikatorów znaczników `marker-*`.
- Rasteryzacja `pdftoppm -r 120` i kontrola tekstu `pdftohtml -xml -i -zoom 3` objęły ostateczny PDF. Efektywny rozmiar najmniejszych etykiet to ok. 8,33 pt w P2 TO-BE UML/BPMN i 8,67 pt w P3 BPMN wydań, pozostałe arkusze mają co najmniej 9 pt. W żadnym oglądanym modelu nie stwierdzono obcięcia, nałożenia ani bocznego tekstu. `pdfimages -list` nie wykazał bitmap. Strony poziome A4 wyświetlają się poziomo mimo poprawnego wpisu `Rotate=90`. Rys. 1–2 sprawdzono jako strukturę i mapę, a nie jako dodatkowe modele aktywności lub BPMN.
- Niezależnie skompilowano oba dokumenty przez Tectonic `--only-cached -o $out --keep-logs` w katalogu `report/`, do odrębnego TEMP. PyMuPDF porównał stronami tekst i raster z przekazanymi PDF. Zgodność 43/43 i 8/8. Logi nie wykazały brakujących glifów, przepełnień ani nierozwiązanych odwołań. Komunikaty o Fontconfig i nieuwzględnianiu tagów osadzanych PDF nie przerwały kompilacji, a porównanie obrazu i tekstu przeszło. PDF raportu ma SHA-256 `377d4b661135b9490987b3d986073d6d76590d218a424d6ef38f4d882b017c0e`, prezentacja `45eb3e236b204afc3a1b82c67bba3e764fc1d84cbe862e30f31506ebee29d20b`.
- Obejrzano **każdą z 43 stron i każdy z 8 slajdów**. Materiał ma kompletne podpisy, poziomą orientację diagramów, czytelne wzory i tabele, podpisane osie, poprawną numerację oraz aktywny spis i indeks modeli. Nie znaleziono strony pustej, roboczych adnotacji ani placeholderów. Porównanie tekstu PDF potwierdziło 64 wiersze z dziewięciu tabel generowanych w `academic_report.tex` i 12 pozycji katalogu. Ściągawka i slajdy ujmują osobno bazowy wzrost kosztu, zmianę FR, ekonomię P1 oraz zastosowanie A6. Slajdy mieszczą się w formacie 16:9.

## Bibliografia

PDF 34 zawiera cztery źródła z aktywnymi odsyłaczami, a materiały projektowe są opisane osobno. Cytowania [1–2] w PDF 5 wspierają opis notacji, [3] w PDF 21 dotyczy klasyfikacji zapasów nietrwałych, a [4] w PDF 22 oceny prognoz poza próbką. Sprawdzono zgodność z oryginalnymi metadanymi.

- OMG UML 2.5.1, 2017, formal/17-12-05 i OMG BPMN 2.0.2, 2014, formal/13-12-09. [UML](https://www.omg.org/spec/UML/2.5.1/) · [BPMN](https://www.omg.org/spec/BPMN/2.0.2/)
- Nahmias, *Perishable Inventory Theory: A Review*, 1982, 30(4), 680–708. [INFORMS](https://pubsonline.informs.org/doi/10.1287/opre.30.4.680)
- Hyndman i Athanasopoulos, *Forecasting: Principles and Practice*, wyd. 3, 2021. [Zalecane cytowanie OTexts](https://otexts.com/fpp3/preface.html) · [Ocena trafności prognoz](https://otexts.com/fpp3/toolbox.html#evaluating-point-forecast-accuracy)

## Niezależne przeliczenie nowych analiz

### Regresja, izolacja i odtworzenie

Do uruchomień użyto lokalnego Pythona 3.13 w `.venv` i nowych katalogów TEMP. `python -B -m pytest -q -p no:cacheprovider` dało **26/26 zaliczonych (6,78 s)**. Test okna 28 obejmuje 29 aktualizacji, odtwarza błędy z osobno liczonych prognoz i sprawdza dokładne SD próbki po odrzuceniu najstarszego błędu. Pole `started_at_utc` sprawdzono w nowych manifestach, starsze pliki przechodzą walidację v1 bez tego pola.

| Polecenie lub kontrola | Wynik |
|---|---|
| `python -B run.py --mode quick --output-dir $temp/quick` | 6960 wpisów dziennych i 130 KPI, kompletny manifest. `load_run(quick, "full")` odrzucił `mode`. |
| Krótkie A6 z tym samym runnerem, seed 0 i 3 dni pomiaru, wyjście `$temp/small_a6` | 1116 wpisów dziennych i 39 KPI. Popyt, ważność i dziennik odpowiadają prefiksowi pełnego A6. `load_run(a6, "sensitivity")` odrzucił listę warunków. |
| `python -B run.py --mode plots --output-dir $temp/plots` | 4 historyczne CSV + 8 PNG zgodnych SHA-256. Poprzednie ustalenie MEDIUM pozostaje zamknięte. |
| `python -B -m analysis.academic --output-dir $temp/academic` | Kod 0. Zgodne SHA-256 wszystkich 21 nowych plików (8 CSV, 1 TeX, 6 PNG i 6 PDF). Przeszła walidacja trzech zestawów wejść z odpowiednio 707 400, 1 414 800 i 424 440 wierszami dziennymi. |
| Hash konfiguracji i pliki archiwalne | `700d7e5f024fb94c2bb466914eae6c7d17b01b668d5e33b8521d311141f4de49` dla BASE i A1–A5. 16 archiwalnych plików zgodnych z sumami kontrolnymi. Snapshot A6 ma własny zgodny hash. Zmiana katalogu głównego config dodaje jedynie osobny `stress_a6.yaml`. |
| Porównania historyczne | 468 wierszy sparowanych zgodnych po odwróceniu kierunku kosztu i WR oraz odpowiedniej zamianie końców CI i min/max. FR, n i SD zachowane. |

`$temp` w tabeli to `freshstock-academic-D-ba149349-1a9b-45d2-8c4f-5d90c4b7cd6c` pod systemowym TEMP. Pełne wyniki zostały odczytane z istniejących CSV, a opisane przeliczenia stosowały niezależne formuły. BASE, A1–A5 i pełnego A6 nie uruchamiano ponownie.

### A6, CRN i decyzje C

- Manifest A6 potwierdza S0/S3/S4 × seedy 0–29, 90 przebiegów, 424 440 wierszy dziennych i 1170 KPI. Snapshot i dane potwierdziły skrócenie ważności od rozgrzewki zgodnie z `max(1, floor(0.4 × ważność))`. Wejściowy popyt jest identyczny z BASE. Odtworzono FIFO/FEFO wszystkich 424 440 wpisów, 360 865 odbiorów i 1431 zamówień pozostających w drodze. Bilans, dzień przyjęcia, wykorzystanie rzeczywistej ważności, data i faza są zgodne. Wszystkie wydania dotyczą ważnych partii, a wyliczone KPI obejmują pomiar.
- Przeliczono 16 miar KPI w obu zakresach i sparowane przedziały t. A6 S4−S0 daje −166 082,08 PLN [−171 618,51; −160 545,65], FR +0,3398 p.p. [+0,2480; +0,4315], WR −12,2271 p.p. i −57 078,1 szt. A6 S4−S3 daje −7987,55 PLN [−8389,76; −7585,34], FR −0,4422 p.p. [−0,4733; −0,4110], WR −0,8284 p.p. i −3450,8 szt. Minima FR to 97,4900%, 98,1957% i 97,8473%, odpowiednio dla S0, S3 i S4. Tab. 14–15 oraz slajd 6 przedstawiają te same wyniki przy swoich zaokrągleniach.
- Niezależne odtworzenie decyzji C obejmuje BASE, A5 i A6 po 131 400 decyzji S4 oraz 1080 agregatów seed–SKU. W BASE i A5 limit, dodatnie wycofania w projekcji i dodatnie migawki mają po zero. A5 S4 jest równy BASE S4 w 390 wierszach 22 KPI i w 131 400 porównanych rekordach dziennych popytu, sprzedaży, wycofań, zamówień i alertów. A6 ma 9876 związań limitu, 4071 projekcji z wycofaniem i 4628 dodatnich migawek. Suma migawek to 4717 partii-migawek, 124 417,375 szt.-migawek i 363 500,3125 PLN-migawek. Raport odróżnia migawki od unikatowych partii i faktycznych strat.

### H4, koszt magazynowy i jednostka zamawiania

Z dziennych stanów w dniach 0–364, wartości wycofań, wartości braków i dodatnich zamówień odtworzono składniki kosztu we wszystkich 150 bazowych przebiegach portfela. Zamówienia przypisano dostawcom według katalogu SKU i grupowano względem dnia złożenia. Średnie liczby pozycji SKU S0/S4 są równe 2206,7/4378,3667, a średnie liczby dokumentów dostawca–dzień 983,8333/1094,9333. Alternatywny koszt dokumentu zastępuje koszt pozycji. Ilości i FR pozostają tymi samymi obserwacjami.

Niezależna replikacja obejmowała 25 punktów siatek i 75 rekordów (dwa koszty oraz różnica), z parowaniem po seedzie. Progi średnich wynoszą 0,66635157 PLN/pozycję, 13,02514401 PLN/dokument i 0,05750329 PLN/sztukodzień. Algebraiczny próg współczynnika kosztu braków wynosi −2,03866 i nie ma interpretacji w badanej siatce. Przy 10 PLN za dokument zmiana S4−S0 to −336,09 PLN [−536,14; −136,05], a przy bazowych 10 PLN za pozycję +20 269,57 PLN [19 999,49; 20 539,66]. Zgadza się tab. 17, rys. 21, slajd 7 i wyjaśnienie w obronie. Progi dotyczą przecięcia średnich, a raport oddzielnie pokazuje niepewność różnicy dla stawek.

### H3, wycena czasu i siła rekomendacji

Każdą z sześciu kombinacji P1 sprawdzono rachunkiem: 55/60 h na cykl daje 229,1667 lub 334,5833 h rocznie. Brutto to godziny razy stawka, netto odejmuje 1000 PLN rocznego utrzymania, rok 1 odejmuje łącznie 6000 PLN. Zwrot to 5000 PLN podzielone przez dodatnią roczną wartość netto. Dla 80 PLN/h bilans roku 1 wynosi 12 333,33 i 20 766,67 PLN. Progi P1 to 26,18 i 17,93 PLN/h. Progi uwzględniające dodatkowo koszt S4 to 114,63 i 78,51 PLN/h, gdy koszty się nie nakładają. Tab. 18 oraz slajd 7 odpowiadają wyliczeniom. Dokumenty rozróżniają wartość uwolnionej pracy od przepływu pieniężnego.

Rekomendacja biznesowa odpowiada wynikom i ich niepewności. Bazowy FR ≥95% był niewiążący, a S4 jest droższy, zmniejsza zapas i straty, ale obniża FR. CI różnicy kosztu S2−S0 [−27,10; 0,35] obejmuje zero, więc zalecenie FEFO opiera się na praktyce zarządzania ważnością i kontroli po wdrożeniu. Wyniki A6 wspierają pilotaż C i alertów tam, gdzie uzasadnia to ryzyko, z jawnym kosztem w FR względem B/FEFO. U1/U2 mają osobny rachunek. U7 i U8 zapewniają informację i sprzężenie organizacyjne, a ilość C wynika z własnej projekcji. Raport nie przypisuje zmiany pojedynczemu U5, U7 ani U8. Przedziały t dotyczą losowości modelu i porównań seedów. Ograniczenia stawek, syntetycznych danych i rozłączności kosztów są jawne.

### Odtwarzalność i prywatność

README podaje tryby CLI, wejścia i ścieżki A6, analizy oraz kompilacji. Sprawdzono 18 lokalnych odnośników, polecenia analityczne i obie kompilacje; długie przebiegi korzystają ze zweryfikowanych archiwów. `git ls-files` i `git check-ignore -v` potwierdziły, że surowe wyniki, środowisko, materiały uczelniane, oba końcowe PDF i lokalny plik danych autora pozostają poza śledzonymi plikami. Źródła, agregaty i publiczne eksporty diagramów są śledzone. Kontrola dotyczy aktualnego drzewa, wcześniejsze wersje mogą zawierać dane wpisane dawniej do źródła tytułu.

## Objętość i przystępność

| Typ stron | Liczba | Fizyczne strony PDF i ocena |
|---|---:|---|
| Tytuł i spis | 2 | PDF 1–2, orientacja w dokumencie |
| Zasadnicza treść lub układ mieszany | 17 | PDF 3–5, 18–25, 27, 29–31 i 33–34. Analiza biznesowa, metodyka, wyniki, ekonomika, rekomendacja oraz literatura |
| Pełne strony diagramowe przed aneksem | 12 | PDF 6–17. Struktura, mapa, komplet UML i BPMN P2. Układ chroni czytelność etykiet |
| Strony głównie wykresowe | 3 | PDF 26, 28, 32. Przebiegi prognozy i zapasu, operacyjne CI i siatka wyceny |
| Aneks | 9 | PDF 35 indeks, 36–43 pozostałe arkusze BPMN |

43 strony, w tym 34 przed aneksem, są uzasadnione pełnym zakresem obu notacji i czytelnością składu. Liczba 20–24 w specyfikacji była orientacyjna, a oryginalne wymagania nie wyznaczają limitu. Skrócenie ma sens jako redakcja kilku powtórzeń: protokół walidacji z PDF 5 i 23 można podać raz z odsyłaczem, a wyliczenia godzin P1 z PDF 18 i 33 skonsolidować, pozostawiając tabelę czasów i konkretny rachunek kosztów. Przy potrzebie szybszego czytania można przenieść do aneksu pełny wykres siatki kosztów z PDF 32, pozostawiając tabelę punktów i progi w głównej analizie. Wykresy koszt/FR i wyniki A6 warto czytać obok ich interpretacji. Przenoszenie kluczowego BPMN P2 osłabiłoby bezpośrednie porównanie z UML. Nie ma podstaw do zmniejszania diagramów, usuwania merytorycznych analiz ani wymuszania skrócenia przed odbiorem.

## Ocena akademicka

Zachowano dziesięć kategorii i skalę 1–10 z lokalnej recenzji dla porównywalności opisu. Wartości są opinią recenzenta, bez wag i bez przelicznika uczelnianego.

| Kategoria | Ocena 1–10 | Uzasadnienie |
|---|---:|---|
| Zgodność z wymaganiami | 9,5 | Sześć wytycznych spełnionych bezpośrednio w raporcie, a zakres etapów ma dowody w tekście, modelach i prezentacji. |
| Poprawność modelowania procesów | 9 | Sytuacje zwykłe, pętle i wyjątki dają poprawne przejścia. Uproszczenia czasowe i organizacyjne są jawne. |
| Poprawność notacji UML/BPMN | 9 | Pełne pokrycie, źródła edytowalne, zgodność XSD i DI oraz spójne role. Modele mają charakter opisowy. |
| Jakość graficzna diagramów | 8,5 | Wektory, czytelne panele i właściwa orientacja. Etykiety najmniejszych P2 są bliżej minimum niż celu 9–11 pt. |
| Analiza nieprawidłowości | 9 | Wyraźne przyczyny, skutki, cztery ograniczenia i miary oceny. Charakter hipotetyczny jest jawny. |
| Jakość usprawnień | 9 | U1–U8 mają mechanizm, proces i kryterium. Wdrażanie rozważono oddzielnie dla P1, FEFO oraz C/alertów. |
| Analiza ilościowa i ekonomiczna | 9,5 | Różnice sparowane, A1–A6, alternatywne koszty, progi i wycena czasu tworzą spójny rachunek. |
| Poprawność matematyczna | 9,5 | Niezależnie odtworzone wyniki, formuły, agregacja i CI. Ograniczenia parametrów są jawne. |
| Jakość raportu | 9 | Samodzielny dokument z bibliografią, legendą i indeksem. Kilka fragmentów można skrócić odsyłaczami. |
| Kompletność projektu | 9,5 | Końcowe PDF, edytowalne źródła, wyniki, testy, odtworzenie i materiał do obrony są dostępne. |

**Nieoficjalny szacunek 4,5–5,0.** Mocne przesłanki to pełna realizacja sześciu wytycznych, oba zestawy modeli i sprawdzona analiza ilościowo-ekonomiczna. Drobne rezerwy dotyczą gęstości najmniejszych diagramów i redakcyjnej organizacji tekstu. Ocena prowadzącej pozostaje niezależna.

## Decyzja i przekazanie

**STATUS: COMPLETED. Decyzja końcowa GO.** Nie stwierdzono istotnych otwartych braków. Z 22 uwag Claude'a 21 zamknięto, O1 jest świadomie poza zakresem. Dwa wcześniejsze techniczne LOW oraz MEDIUM CLI zamknięto. Fragment pod rys. 19 opisuje regułę ograniczania zamówienia językiem zbliżonym do opisu wyniku, ale sekcja 8.3 wprost pokazuje zero związań limitu w BASE/A5. Doprecyzowanie tego zdania oraz skróty redakcyjne powyżej są opcjonalne i nie zmieniają ustaleń ani rekomendacji. Zewnętrzny przebieg obrony, terminy i aktywność pozostają poza odbiorem dokumentów.

Zmiany D ograniczają się do `reviews/academic_final_review.md` i `specification/status/D.md`. Można zatwierdzić je poleceniem `git add -- reviews/academic_final_review.md specification/status/D.md`, sprawdzić `git diff --cached --name-only` i wykonać commit `docs: verify final academic revision of FreshStock`. Kolejny agent i etap poprawek 08 nie są potrzebne. Użytkownik korzysta do oddania z lokalnego `report/build/main.pdf` i `report/build/presentation/presentation.pdf`, a do przygotowania z `report/defense.md`. Materiały uczelniane i lokalne PDF pozostają poza commitem i publikacją.
