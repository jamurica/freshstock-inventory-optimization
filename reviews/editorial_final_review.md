# FreshStock — końcowa recenzja redakcyjna i kontrola regresji

**STATUS: COMPLETED. Werdykt GO.** Raport, prezentacja i materiał do obrony są gotowe. Końcowa redakcja poprawiła czytelność diagramów, skróciła raport z 43 do 40 stron i przeniosła ciężar prezentacji na modele procesów. Kontrola nie wykazała regresji wymagającej poprawy.

## Zakres

Recenzja 1 grudnia 2026 r. na commicie `75287ed2a722d3c35b46c942582661a4c33f9cac`. `git status --short --untracked-files=all` przed pracą zwrócił czyste drzewo. Punktem odniesienia był commit projektu `91e171c`, oceniony w recenzji `74719ad`, oraz jego zachowany 43-stronicowy PDF `report/build/main_new.pdf`. SHA-256 tego pliku jest identyczny z odnotowanym w poprzedniej recenzji. Zmiany po `74719ad` to korekta diagramów `b17e43f` i redakcja raportu oraz slajdów `75287ed`.

Sprawdzono instrukcje projektu, specyfikację etapu 8, poprzednią recenzję akademicką, aktualne statusy B i C, oryginalne Wytyczne do projektu, Etapy realizacji przedmiotu i Kartę 2025/2026. Jedyna odnaleziona lokalna recenzja Claude'a w `materials_local/academic_review/claude_review.md` dotyczy `24cb1cf`, czyli stanu sprzed etapu 8. Wykorzystano ją jako historyczne odniesienie. Nowszej wersji nie znaleziono w lokalnych materiałach. Oceniono bieżące źródła i końcowe pliki `report/build/main.pdf`, `report/build/presentation/presentation.pdf` oraz `report/defense.md`. Poniższe numery stron są fizycznymi numerami PDF.

## Raport i wymagania prowadzącej

| Wymaganie z Wytycznych | Dowód w aktualnym PDF | Wynik |
|---|---|---|
| 1. Opis firmy | §1, s. 3–4, tab. 1–2. Charakterystyka hurtowni, cel, zakres, interesariusze i 12 SKU. | Spełnione |
| 2. Opis procesów w UML | §2, s. 4–5 i rys. 3–15 na s. 8–17. Opisy obu stanów P1–P4, role i decyzje. BPMN P2 i pełny zestaw w indeksie s. 32. | Spełnione |
| 3. Analiza procesów | §3, s. 18, tab. 4–5. Przepływy informacji, materiałów i decyzji, reguły dnia, efektywność AS-IS i nakład pracy P1. | Spełnione |
| 4. Analiza błędów i nieprawidłowości | §4, s. 18–19, tab. 6. Cztery potencjalne wąskie gardła z przyczyną, skutkiem i sposobem pomiaru. | Spełnione |
| 5. Wprowadzone usprawnienia | §5, s. 19–20, tab. 7–8. Wszystkie U1–U8 z mechanizmami i sposobem oceny, a także ryzyka, działania i odpowiedzialność. | Spełnione |
| 6. Analiza procesów po usprawnieniach | §7–9, s. 22–31, tab. 10–18 i rys. 16–21. Wyniki bazowe i sparowane, A1–A6, wycena, analiza wartościowa P1, rekomendacja oraz ograniczenia. | Spełnione |

Wszystkie sześć punktów jest widocznych w spisie i zrealizowanych w treści. Zachowano metodykę na s. 20–22, w tym reguły A/B/C, rozkład popytu, CRN, okresy historii, rozgrzewki i pomiaru, wskaźniki i przedziały t. Weryfikacja statystyczna zachowuje rozróżnienie między średnią scenariusza a sparowaną różnicą. Analiza P1 pozostaje jawnie założeniowa i odrębna od kosztów magazynowych.

Skrócenie **43 → 40 stron**, w tym **34 → 31 przed aneksem**, wynika z usunięcia powtórzonego opisu walidacji, zastąpienia powtórzenia czasów składowych P1 odsyłaczem do tab. 5, krótszej prozy oraz ograniczenia wymuszonych podziałów stron. Zachowano 29 rysunków, 18 tabel, 12 stron przede wszystkim diagramowych przed aneksem i 9 stron aneksu, w tym indeks. Tabela i wykres wyceny są teraz razem na s. 29. S. 26 zawiera wykres wrażliwości z przedziałami, a uzasadnione pełnostronicowe modele zachowują czytelność. Oryginalne wymagania nie narzucają limitu stron. Dalsze skracanie nie jest potrzebne.

§2.1 prowadzi bezpośrednio do rys. 3–4, 5–8, 9–12 i 13–15. §8.2 jasno nazywa S0 skrajnym punktem odniesienia, ponieważ polityka A nie uwzględnia skrócenia ważności przy zamawianiu. Porównanie S4 względem S3 pokazuje efekt przy wspólnej regule FEFO: średnio o 7987,55 PLN niższy koszt, o 3450,8 szt. mniej wycofań i FR niższy o 0,4422 p.p. Zostały sparowane przedziały, ostrożna interpretacja migawki ryzyka i rekomendacja pilotażu w warunkach wysokiego ryzyka ważności. Zachowano cztery cytowane źródła i ich odsyłacze bibliograficzne. Tekst i ogląd finalnego składu nie wykazały placeholderów, roboczych adnotacji ani spraw pozostawionych do konsultacji.

## Diagramy

W raporcie pozostaje pełne **8 modeli UML i 8 modeli BPMN**. Po uwzględnieniu paneli P3 i P4 zestaw UML ma 11 arkuszy. Zestaw BPMN ma 10 arkuszy ze względu na podział P3. Rysunki 1–2 to struktura organizacyjna i mapa. Obejrzano faktyczne wektory w PDF, w tym powiększone niezależne rendery aktualnych s. 11–12 i 33–34 w Popplerze.

| Sprawdzony model | Dowód w aktualnym PDF i wynik |
|---|---|
| UML P2 AS-IS i TO-BE | Rys. 5–6, s. 9–10. Większy tekst, mocniejsze linie i wyróżnienie torów poprawiają śledzenie decyzji. Najmniejsza odczytana etykieta Arial wzrosła z ok. 10,91 do 11,43 pt w AS-IS i z 8,29 do 10,11 pt w TO-BE. Przełożenie gałęzi zachowuje warunki `IP < s` oraz `q > 0 i zgoda` i prowadzi je do zamówienia. Warunki pozostałe kończą cykl. |
| BPMN P1 AS-IS i TO-BE | Rys. 22–23, s. 33–34. Zwężone pule i większe odstępy poprawiają odczyt torów, obiektów danych i pętli korekty. Etykiety wzrosły z ok. 9,51 do 10,71 pt w obu modelach. Dane spójne prowadzą do publikacji, niespójne wracają po korekcie do walidacji. |
| BPMN P2 AS-IS i TO-BE | Rys. 7–8, s. 11–12. Opisy warunków, potwierdzenia, odmowy i upływu terminu są rozdzielone od siebie oraz od sąsiednich symboli i strzałek. Najmniejsze etykiety zachowały ok. 8,93 i 8,34 pt. Potwierdzenie w obu stanach zapisuje dostawę, a odmowa lub timer kierują do obsługi wyjątku. |
| Pozostałe UML i BPMN | Rys. 3–4, 9–15 i 24–29. Zachowano zgodność z opisami P1–P4, niezależne przyjęcie i wydanie, FIFO/FEFO oraz oddzielenie wycofań od wieczornego ryzyka. Wszystkie arkusze są dostępne przez indeks w tym samym PDF. |

PlantUML `-charset UTF-8 -checkonly diagrams/source` zwrócił kod 0. Lokalny `diagrams/validate_bpmn.ps1 -Xsd <BPMN20.xsd>` zaliczył 10/10 sprawdzeń XSD, DI, torów, pul, warunków i ścieżek. Porównanie z wcześniejszym commitem potwierdziło identyczne XML poza częścią DI wszystkich dziesięciu modeli. Zmiany UML P2 ograniczają się do stylu i kolejności narysowanych gałęzi przy tych samych warunkach i działaniach.

## Prezentacja i obrona

Nowy PDF ma **8 slajdów, 7 diagramów z mapą procesów oraz 1 dwupanelowy wykres**. Cztery środkowe slajdy prowadzą przez procesy. Trzy diagramy są osadzonymi wektorami z raportu, a cztery to schematy sporządzone na potrzeby prezentacji.

| Slajd | Element i ocena |
|---|---|
| 1 | Cel porównania pięciu heurystyk i próg FR ≥95%. |
| 2 | Jedna mapa P1–P4 pokazuje przekazania, dane zwrotne z P3 i alert TO-BE. |
| 3 | Dwa diagramy UML P1 obok siebie. Ręczne scalanie, pętla korekty, automatyzacja U1 i rejestr U2 dają konkretne miejsca do omówienia. 65 → 10 min opisano jako założenie. |
| 4 | Dwa czytelne schematy P2 pokazują test `IP < s` i stałe Q oraz kolejność prognozy, projekcji, limitu i akceptacji. Zestawienie uwidacznia U3–U5. |
| 5 | Jeden schemat P3 zestawia FIFO i FEFO, a diagram P4 pokazuje nową ścieżkę U7/U8. Przyjęcie P3 i poranną obsługę strat P4 można objaśnić z materiału do obrony. |
| 6 | Metodyka pokazuje warianty, wspólne seedy, horyzont i wzór FR. Wynik bazowy S4–S0 oraz stresowy S4–S3 mają jawne koszty, kierunki FR i skalę wycofań. |
| 7 | Dwa panele z rys. 21 są w pełni widoczne po wykadrowaniu. Pokazują osobno 0,67 PLN/pozycję SKU i 13,03 PLN/dokument dostawca–dzień z podpisanymi osiami i sparowanym CI. |
| 8 | Jednoznaczna rekomendacja odłożenia pełnego S4, z odrębnymi działaniami dla P1, FEFO i pilotażu C/alertów. |

W porównaniu z wcześniejszymi slajdami, na których dominowały tabele i opis, aktualny układ daje prowadzącemu punkt zaczepienia dla każdego procesu i pokazuje usprawnienia w przepływach. Najdrobniejsze są etykiety pełnych diagramów P1 na slajdzie 3. W renderze pełnego slajdu są czytelne, a równoległy układ ułatwia porównanie. Kluczowe kroki P2 i P3 mają uproszczone schematy o większym tekście. Brak obciętych elementów i przeładowanych pól tekstowych. `report/defense.md` odpowiada wszystkim ośmiu slajdom w tej samej kolejności oraz podaje ustne rozwinięcie metodyki, P1, A5 i A6. Liczby ze slajdów 3, 6 i 7 porównano z raportem i śledzonymi CSV. Stwierdzenie o FR ≥95% w BASE i A6 potwierdzają minima wszystkich ośmiu grup scenariuszy.

## Walidacja techniczna

- `git diff --exit-code 91e171c..HEAD -- src analysis config tests run.py requirements.txt results` zwrócił 0. Kod symulacji i analizy, konfiguracja, testy i śledzone wyniki są identyczne z wersją po odbiorze akademickim. Nie powtarzano pełnych eksperymentów ani rozbudowanych analiz.
- `python -B -m pytest -q -p no:cacheprovider --basetemp $temp` w `.venv` (Python 3.13.14) zaliczył **26/26 testów w 4,98 s**. Zapis testowy był w nowym katalogu tymczasowym.
- Tectonic 0.17.0 uruchomiono z `report/` jako `tectonic --only-cached -o $out --keep-logs main.tex` i analogicznie dla `presentation.tex`. Obie kompilacje zakończyły się kodem 0. `$out` to `freshstock-editorial-D-89210b84-2102-448b-91a5-32f7ba886c9d` pod TEMP. PyMuPDF potwierdził identyczny tekst i raster wszystkich 40 stron i 8 slajdów między świeżym buildem a PDF do oddania. Sprawdzono wszystkie obrazy stron i slajdów. Logi nie zawierają nierozwiązanych odwołań, brakujących glifów ani przepełnień. Komunikaty Fontconfig i o pominięciu tagów osadzanych PDF są takie jak przy wcześniejszym buildzie.
- Sprawdzono 31 numerów i celów linków spisu, 39 numerowanych stopek, ciągłość numeracji 29 rysunków i 18 tabel, 23 cele indeksu z mapą i strukturą oraz osiem celów odsyłaczy procesowych §2.1. Porównanie potwierdziło 64 wiersze z dziewięciu tabel analitycznych względem śledzonego `academic_report.tex`. Katalog SKU pozostaje w tab. 2 na s. 4. PDF zawiera 11 stron poziomych z czytelnymi poziomymi etykietami.
- README główny i `report/README.md` są zgodne z udokumentowanymi poleceniami. Wszystkie 18 linków lokalnych README prowadzi do istniejących ścieżek. Pomoc `run.py --help`, `-m src.stress_a6 --help` i `-m analysis.academic --help` potwierdza opis trybów i opcji. Przechwytywany strumień CP1252 wymagał `-X utf8` dla polskich znaków. Odczyt wszystkich trzech ekranów pomocy w UTF-8 zakończył się kodem 0. CLI i README pozostają identyczne z wersją po odbiorze akademickim.
- `git ls-files` i `git check-ignore -v` potwierdziły ignorowanie materiałów uczelnianych, surowych przebiegów, środowiska `.venv` i `report/build/`. Pliki do oddania pozostały lokalne. SHA-256 raportu `79c9d8553a1c6933ee50aa50b2b20f5493a94e17902ee9db70c5cc276b15d1c9`. SHA-256 prezentacji `d0b1ab2f9796f1a8ea33acdc2f8052ca09a6f2cea881cd25183a739a7bba0770`.

## Przekazanie

Decyzja **GO** zamyka fazę realizacji. Zmienione pliki to `reviews/editorial_final_review.md` i `specification/status/D.md`. Można zatwierdzić je jako `docs: record FreshStock editorial regression review`.

1. Dodaj tylko pliki recenzji poleceniem `git add -- reviews/editorial_final_review.md specification/status/D.md`. Sprawdź listę w indeksie przez `git diff --cached --name-only` i zatwierdź własnym commitem.
2. Do oddania użyj `report/build/main.pdf` i `report/build/presentation/presentation.pdf`. Do przygotowania obrony użyj `report/defense.md`. Kolejna sesja agenta i prompt poprawek 08 nie są potrzebne.
