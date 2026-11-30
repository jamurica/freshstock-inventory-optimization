# FreshStock i zakres modelu

FreshStock to fikcyjna hurtownia B2B produktów mlecznych. Jeden magazyn chłodniczy obsługuje 25 sklepów i przyjmuje dostawy od trzech dostawców. Katalog zawiera 12 SKU. Przedmiotem analizy jest uzupełnianie i obrót zapasami o ograniczonej ważności przy możliwie małym koszcie i wysokiej dostępności. Symulacja służy porównaniu pięciu heurystycznych wariantów S0–S4. Obejmuje stany partii, przyjęcia, wydania, wycofania i decyzje zakupowe. Produkcja, przewóz, chłodnictwo, wdrożenie ERP/WMS oraz pełna księgowość przedsiębiorstwa pozostają poza zakresem.

## Interesariusze i ich potrzeby

| Interesariusz | Oczekiwanie | Dane przekazywane lub wykorzystywane |
| --- | --- | --- |
| Sklepy B2B | Terminowa i możliwie pełna realizacja zamówienia ważnymi produktami. | Przekazują zamówienia. Otrzymują towar i informację o zrealizowanej ilości. |
| Dostawcy | Jednoznaczna ilość i umówiony termin dostawy. | Otrzymują zamówienie. Przekazują potwierdzenie lub odmowę i dokumenty dostawy. |
| Planowanie i zakupy | Spójne dane do decyzji i kontrola zamówień w drodze. | Odczytuje popyt, zapas i dostawy. Przekazuje zamówienia dostawcy i potwierdzone terminy magazynowi. |
| Sprzedaż i obsługa klienta | Aktualna informacja o dostępności i brakach. | Rejestruje zamówienia, ilość wydaną i niezrealizowaną. |
| Magazyn i logistyka | Wiarygodna kolejność wydań oraz kompletne daty i identyfikatory partii. | Weryfikuje dostawy. Aktualizuje stany po przyjęciu, wydaniu i wycofaniu. |
| Kontrola jakości | Możliwość ustalenia ważności i prześledzenia odstępstw. | Sprawdza daty, rozpatruje niezgodności, nadzoruje wycofanie. W TO-BE przekazuje P2 informację o ryzyku. |
| Finanse | Zgodność ilości i wartości strat z ewidencją magazynową. | Otrzymują wykaz faktycznie wycofanych partii, ilości i wartość po cenach jednostkowych. |
| Zarząd | Kontrola kosztów i dostępności bez pogorszenia bezpieczeństwa wydań. | Otrzymuje zestawienie kosztów, Fill Rate i strat. |

System wspierający jest rolą techniczną TO-BE. Odpowiada za pobieranie i walidację danych, prognozę i projekcje. Planista oraz kontrola jakości zachowują odpowiedzialność za decyzje organizacyjne.

## Przepływy i kolejność

P2 jest głównym procesem decyzyjnym, a P3 realizuje operacje magazynowe. P1 dostarcza dane o popycie i zapasie. P4 zabezpiecza wydania i rejestrację strat, a w TO-BE przekazuje także informację o ryzyku.

| Rodzaj przepływu | Przykład |
| --- | --- |
| Informacja | P3 aktualizuje dane partii dla P1 i P4. P1 udostępnia zestawienie P2. P4 przekazuje finansom zapis straty, a w TO-BE planowaniu migawkę ryzyka. |
| Materiał | Dostawca przekazuje partie do P3. Magazyn wydaje ważne sztuki sklepowi i przekazuje wycofane partie do utylizacji w P4. |
| Decyzja | P2 ustala, czy złożyć zamówienie i w jakiej ilości. Potwierdzenie wskazuje termin, w którym P3 oczekuje dostawy. P4 uruchamia wycofanie na podstawie dat ważności. |

W symulowanym dniu najpierw wycofuje się partie nieważne, następnie przyjmuje dostawy i realizuje popyt. Po aktualizacji P1 oblicza się ryzyko P4 w S4, a planowanie podejmuje decyzję wieczorną. Przyjazd dostawy i zamówienie sklepu są odrębnymi zdarzeniami biznesowymi. Kolejność silnika określa rozliczenie dobowej agregacji tych zdarzeń.

## Procesy AS-IS i TO-BE

**P1. Monitorowanie zapasów i popytu.** W AS-IS planista pobiera raporty, scala je ręcznie w Excelu, sprawdza kompletność i spójność oraz udostępnia P2 zweryfikowane zestawienie. W TO-BE system pobiera i scala źródła automatycznie (U1), sprawdza dane, aktualizuje rejestr partii i udostępnia opublikowane alerty (U2). Korekta danych wraca do ponownej walidacji w obu wariantach. P4 wylicza ryzyko bieżącego dnia po aktualizacji P1. P1 udostępnia dane o ryzyku z ich datą.

**P2. Planowanie i uzupełnianie zapasów.** W AS-IS wieczorna pozycja zapasu IP obejmuje stan końcowy i wszystkie zamówienia w drodze. Polityka A ustala stałe s i Q z historii. Gdy IP < s planista zamawia Q, a przy IP ≥ s cykl kończy się bez zamówienia. W TO-BE polityka C prognozuje popyt z ośmiu ostatnich obserwacji tego samego dnia tygodnia (U3), oblicza zapas bezpieczeństwa z 28 ostatnich dostępnych błędów prognozy jednodniowej (U4) i projektuje stan do rana t + L przed popytem. Uwzględnia znane dostawy oraz minimalną ważność z katalogu dla dostaw o nieznanej ważności. Rekomendacja q ma limit prognozowanego popytu w oknie minimalnej ważności i podlega weryfikacji planisty (U5). W obu wariantach tylko potwierdzona dostawa jest zapisywana dla P3. Odmowa lub upływ terminu odpowiedzi prowadzą do wyjaśnienia poza zakresem modelu ilościowego.

**P3. Przyjmowanie i wydawanie produktów.** Przyjęcie rozpoczyna informacja o przyjeździe dostawy. Magazyn kontroluje ilość, jakość i termin, zapisuje partię z datą utraty ważności i aktualizuje stan dla P1 i P4. W TO-BE korzysta ze wspólnego rejestru. Częściowa dostawa, inna rozbieżność lub opóźnienie trafiają do obsługi odstępstwa poza zakresem modelu ilościowego. Wydanie zaczyna zamówienie sklepu z popytem D > 0. Dostępny zapas A uwzględnia wyłącznie partie z datą utraty ważności po bieżącym dniu. Przy A > 0 magazyn wydaje Y = min(D, A) i aktualizuje zapas. FIFO w AS-IS priorytetyzuje datę przyjęcia, a FEFO w TO-BE najwcześniejszą datę utraty ważności (U6). Remisy rozstrzygają data przyjęcia, gdy ma zastosowanie, i identyfikator partii. Y = D oznacza wydanie pełne, 0 < Y < D częściowe, a Y = 0 brak wydania. W obu ostatnich przypadkach zapisuje się utracony popyt D − Y.

**P4. Nadwyżki i straty.** W obu wariantach poranna kontrola poprzedza przyjęcia i wydania. Partie z datą utraty ważności równą bieżącemu dniu lub wcześniejszą wycofuje się, odejmuje od stanu, przekazuje do utylizacji i ewidencjonuje jako rzeczywistą stratę. W TO-BE wieczorem po P1 osobna projekcja FEFO ocenia ryzyko dla aktualnych partii na podstawie prognozy i potwierdzonych dostaw (U7). Kontrola jakości udostępnia P2 liczby partii i sztuk oraz ich wartość (U8). Alert jest migawką dzienną i może dotyczyć tej samej partii w kolejnych dniach. Polityka C samodzielnie projektuje zapas i oblicza q.

W symulacji występują pełne dostawy rano w dniu t + L, automatyczna akceptacja dodatniej rekomendacji i pełny zgłoszony popyt. Wyjątki jakości danych i dostaw, ręczne decyzje o odstępstwach oraz odmowa, brak odpowiedzi i opóźnienia dostaw są elementami opisu biznesowego. Poza zakresem są też przeceny, zwroty, anulowanie potwierdzonych zamówień i wymaganie dodatkowego zapasu dni ważności przy wydaniu. Podstawowy zakaz wydawania nieważnych partii obowiązuje we wszystkich scenariuszach.

## Nieprawidłowości AS-IS i sposób oceny

Poniższe cztery ograniczenia wynikają z konstrukcji fikcyjnego procesu. Dotyczą odpowiednio pracy biurowej, decyzji o zamówieniu, kolejności wydania i czasu reakcji na ryzyko. Czasy pracy, częstość błędów i obciążenie działów nie pochodzą z obserwacji w przedsiębiorstwie.

| Proces i ograniczenie | Przyczyna | Możliwy skutek | Usprawnienie | Wskaźnik i sposób oceny |
| --- | --- | --- | --- | --- |
| P1. Zwłoka podczas ręcznej konsolidacji i korekty | Dane z kilku źródeł scala się i sprawdza ręcznie. Gdy ewidencja zawiera wyłącznie sprzedaż, przy brakach ginie informacja o niezrealizowanym popycie. | P2 może później otrzymać zestawienie lub błędnie zaniżyć ocenę popytu. | U1, U2 | Czas pracy założony w min/cykl. Kompletność, aktualność i częstość korekt to wskaźniki do obserwacji podczas pilotażu. Wszystkie symulowane warianty mają pełny popyt. |
| P2. Mała zdolność reakcji stałego progu i wielkości zamówienia | Parametry A są stałe, a IP ujmuje sztuki bez rozróżnienia pozostałej ważności. | Nadmiar, niedobór lub większy koszt przy zmianie profilu popytu i krótkiej ważności. | U3–U5 | MAE/WAPE/Bias, Fill Rate, utracony popyt, średni zapas i koszty w porównaniu scenariuszy. |
| P3. Kolejność przyjęcia może różnić się od kolejności utraty ważności | FIFO priorytetyzuje wcześniejsze przyjęcie. | Partia przyjęta później może stracić ważność wcześniej niż partia wydana przed nią. | U6 | Liczba przeterminowanych sztuk, Waste Rate i koszt straty w porównaniach z taką samą polityką zakupową. |
| P4. Reakcja po upływie terminu ważności | Kontrola AS-IS daje podstawę do wycofania po utracie ważności, bez projekcji pozostałych partii. | Planista otrzymuje wiadomość o rzeczywistej stracie po zdarzeniu. | U7, U8 | Liczba dziennych migawek z dodatnim ryzykiem, zagrożone partie/sztuki i ich wartość. Rzeczywiste straty porównuje się osobno. |

## Macierz usprawnień U1–U8

| U | Proces wiodący | Funkcja | Powiązanie i ocena |
| --- | --- | --- | --- |
| U1 | P1 | Automatyczne pobranie i scalenie raportów. | Dane dla P2. Ilustracyjny rachunek czasu P1, potencjalny pomiar czasu w pilotażu. |
| U2 | P1 | Zweryfikowany rejestr partii i dostęp do opublikowanej informacji o alertach. | Dane dla P2–P4. Spójność stanów, dat i rekordów oraz czas weryfikacji i raportowania, rozpatrywane poza kosztami symulatora. |
| U3 | P2 | Krocząca prognoza według dnia tygodnia. | Porównanie prognoz jednodniowych na wspólnych datach za pomocą MAE, WAPE i Bias. |
| U4 | P2 | Dynamiczny zapas bezpieczeństwa z błędów prognoz. | Składowa polityk B/C. Wspólna ocena wpływu polityk na obsługę i koszt. |
| U5 | P2 | Projekcja użytecznego zapasu i limit ilości z minimalnej ważności. | Polityka C. Porównanie S3–S4 uzupełnione oceną strat i ryzyka krótkiej ważności. |
| U6 | P3 | Wydawanie ważnych partii według FEFO. | Porównanie S0–S2 albo S1–S3 utrzymuje tę samą politykę zamawiania. |
| U7 | P4 | Projekcja zagrożonych partii. | Dzienna migawka ryzyka w S4, interpretowana oddzielnie od rzeczywistych strat. |
| U8 | P4 | Przekazanie informacji zwrotnej planowaniu. | W pilotażu terminowość i kompletność informacji dla P2. W symulacji raportowane alerty bez osobnego wpływu na q. |

AS-IS oznacza S0 (A/FIFO), a TO-BE S4 (C/FEFO z alertami). Scenariusze pośrednie S1 (B/FIFO), S2 (A/FEFO) i S3 (B/FEFO) wspierają porównanie zmiany polityki i reguły wydań. S3–S4 obejmuje wspólnie zmianę reguły zamawiania, projekcję partii, limit ważności i raportowanie ryzyka. Ocena scenariuszy dotyczy zdefiniowanych pakietów zmian. Poziom docelowy Fill Rate wynosi co najmniej 95%, a koszty zapasu, zamówień, braków i strat ocenia się w zestawieniu z dostępnością.

### Założone obciążenie pracą w P1

| Składnik | AS-IS (min/cykl) | TO-BE (min/cykl) |
| --- | ---: | ---: |
| Pobranie | 15 | 2 |
| Konsolidacja | 25 | 0 |
| Weryfikacja | 15 | 5 |
| Raportowanie | 10 | 3 |
| Razem | 65 | 10 |

Różnica 55 min/cykl oznacza w rachunku ilustracyjnym około 229,2 h przy 250 cyklach lub 334,6 h przy 365 cyklach rocznie. Odpowiada to porównaniu odpowiednio 270,8 → 41,7 h oraz 395,4 → 60,8 h pracy na rok. Są to założenia, a zmiany są liczone przed zaokrągleniem. Wartość uwolnionej pracy zależy od stawki i sposobu jej wykorzystania. P1 jest oceniany poza kosztami magazynowymi.

## Ryzyka i bariery

Prawdopodobieństwo i wpływ są jakościowymi szacunkami dla fikcyjnego wdrożenia.

| Ryzyko lub bariera | Przyczyna | Skutek | Prawdopodobieństwo / wpływ | Działanie | Właściciel |
| --- | --- | --- | --- | --- | --- |
| Dziennik zawiera tylko wydania | Brak rejestracji części niezrealizowanej. | Zaniżony popyt przy brakach i błędna prognoza. | Średnie / wysokie | Rejestrować popyt i wydanie osobno oraz uzgadniać różnicę. | Sprzedaż |
| Błędna data lub identyfikator partii | Rozproszone rejestry i ręczny wpis. | Niepoprawny priorytet FEFO i ocena ryzyka. | Średnie / wysokie | Walidować dane przy przyjęciu oraz kontrolować korekty. | Magazyn, kontrola jakości |
| Brak gotowości danych P1 | Niedostępne źródło, błąd integracji lub niejasna odpowiedzialność. | Opóźnienie zestawienia i decyzji P2. | Średnie / średnie | Wyznaczyć właściciela źródła, procedurę korekty i zastępcze udostępnienie danych. | Planowanie i zakupy |
| Prognoza reaguje z opóźnieniem | Skok popytu lub zmiana rytmu tygodnia. | Braki mimo zapasu bezpieczeństwa. | Średnie / wysokie | Monitorować błąd, Fill Rate i utracony popyt przy odchyleniach. | Planowanie i zakupy |
| Dostawa odbiega od uzgodnienia | Opóźnienie, odmowa lub rozbieżność ilościowa/jakościowa. | Brak towaru, konieczność uzgodnień i ponownej decyzji. | Średnie / wysokie | Określić terminy potwierdzeń, kontrolę P3 i sposób obsługi wyjątku. | Zakupy, magazyn, kontrola jakości |
| Alert zinterpretowany jako strata | Ta sama partia występuje w kilku migawkach ryzyka. | Zawyżona wartość strat lub podwójna korekta zapasu. | Średnie / wysokie | Rozdzielić ewidencję wycofań i migawki. Weryfikować wynik polityki C niezależnie od alertu. | Kontrola jakości, finanse |
| Nakład wdrożenia centralnego rejestru | Migracja, weryfikacja dat i szkolenia. | Koszt i utrudnienia w okresie przejściowym. | Średnie / średnie | Przeprowadzić próbę na wybranych SKU i uzgodnić kryteria jakości danych. | Zarząd, magazyn |

## Legenda notacji

| Symbol | Znaczenie |
| --- | --- |
| UML, pełne koło / koło z obwódką | Węzeł początkowy / końcowy aktywności. |
| UML, zaokrąglony prostokąt / pełna strzałka | Akcja / przepływ sterowania. |
| UML, romb / warunek w nawiasie kwadratowym | Decyzja lub złączenie alternatyw / warunek przejścia. |
| UML, wcięty pięciokąt | Odbiór zdarzenia, np. zamówienia sklepu w P3. |
| UML, pionowa partycja | Rola wykonująca akcje w danym torze. |
| BPMN, pula / tor | Uczestnik współpracy / odpowiedzialność wewnętrzna uczestnika. |
| BPMN, koło z cienkim / podwójnym / grubym obrysem | Zdarzenie początkowe / pośrednie, także na granicy zadania / końcowe. Zegar oznacza czas, a koperta komunikat. |
| BPMN, zaokrąglony prostokąt / romb z X | Zadanie / bramka wyłączna rozdzielająca alternatywy lub łącząca ścieżki. |
| BPMN, pełna / kreskowana strzałka | Sekwencja wewnątrz puli / komunikat między odrębnymi pulami. |
| BPMN, arkusz z zagiętym rogiem i kropkowane powiązanie | Obiekt danych powiązany z wejściem lub wyjściem zadania. |

UML przedstawia odpowiedzialność za akcje i warunki decyzji. BPMN opisuje te same procesy przez zdarzenia, tory i komunikaty między uczestnikami, z obiektami danych tam, gdzie ułatwiają śledzenie informacji. Obie notacje obejmują P1–P4 w stanach AS-IS i TO-BE. Źródła notacji: [OMG UML 2.5.1](https://www.omg.org/spec/UML/2.5.1/) i [OMG BPMN 2.0.2](https://www.omg.org/spec/BPMN/2.0.2/).

## Walidacja modeli

Składnię źródeł UML sprawdzono poleceniem PlantUML `-checkonly`. Modele BPMN przeszły walidację względem XSD OMG oraz kontrolę odwołań, ról, kompletności BPMN DI i osiągalności zakończeń. Import do bpmn-js zwrócił zero ostrzeżeń. W przeglądzie logiki porównano oba stany i notacje, sprawdzając ścieżki korekty danych P1, zamówienia i wyjątki P2, niezależne wyzwalacze oraz trzy wyniki wydania P3, obowiązkowe wycofanie i odrębny alert P4. Przejrzano również wszystkie arkusze po renderze PDF pod kątem czytelności warunków, przepływów, zdarzeń oraz nazw ról. [Indeks modeli i podpisy](../../../diagrams/README.md) · [Protokół walidacji](../../../diagrams/validation.md)
