# FreshStock i zakres modelu

FreshStock to fikcyjna hurtownia B2B produktów mlecznych. Jeden magazyn chłodniczy obsługuje 25 sklepów i przyjmuje dostawy od trzech dostawców. Katalog obejmuje 12 SKU. Sklepy oczekują dostępności towaru, a hurtownia równoważy koszty utrzymania zapasu, zamawiania, braków i przeterminowania. Model obejmuje zapasy od planowania do wydania lub wycofania. Popyt sklepów jest agregowany dziennie dla każdego SKU. Produkcja, transport, chłodnictwo, pełne rozliczenia przedsiębiorstwa i wdrożenie ERP/WMS pozostają poza zakresem.

| Rola | Odpowiedzialność |
| --- | --- |
| Zarząd | Nadzór nad wykonaniem celów kosztowych i dostępnością produktów. |
| Planowanie i zakupy | Zestawienie danych P1, decyzja o uzupełnieniu i kontakt z dostawcą w P2. |
| Magazyn i logistyka | Przyjęcie, rejestracja i wydanie partii w P3, obsługa wycofania w P4. |
| Sprzedaż i obsługa klienta | Rejestracja pełnego popytu sklepów, także ilości niezrealizowanych. |
| Kontrola jakości | Niezgodności przy przyjęciu, nadzór nad wycofaniem oraz ocena ryzyka w P4. |
| Finanse | Ewidencja rzeczywiście wycofanych ilości i wartości strat. |
| Dostawcy i sklepy | Dostawy oraz popyt i odbiór zamówień jako role zewnętrzne. |
| System wspierający | Integracja danych i obliczenia w TO-BE jako rola techniczna w procesach. |

## Nieprawidłowości i mechanizmy usprawnień

| Proces | AS-IS i problem | TO-BE i oczekiwany mechanizm |
| --- | --- | --- |
| P1 Monitorowanie zapasów i popytu | Ręczne scalenie raportów w Excelu wymaga czasu i sprzyja opóźnieniom oraz niespójności. Korekty wymagają ponownej weryfikacji. | Integracja źródeł i kontrola spójności. Pracownik obsługuje wyjątki, a system udostępnia rejestr partii oraz informacje o alertach P4. |
| P2 Planowanie i uzupełnianie zapasów | Polityka A składa zamówienie o stałej wielkości przy pozycji zapasu poniżej stałego progu. Pozycja uwzględnia wszystkie zamówienia w drodze i pomija różnice w pozostałej ważności partii. Stałe parametry ograniczają reakcję na zmianę popytu. | Polityka C używa prognozy zależnej od dnia tygodnia, zapasu bezpieczeństwa z błędów prognoz, projekcji FEFO i limitu z minimalnej ważności. Planista weryfikuje rekomendację. |
| P3 Przyjmowanie i wydawanie | Niezależne wyzwalacze to przyjazd dostawy i zamówienie sklepu. FIFO może pozostawić partię o wcześniejszym terminie utraty ważności, gdy przyjęto ją później. | Centralny rejestr i FEFO, z kolejnością rozstrzyganą przez datę przyjęcia i ID partii. W obu wariantach ważność jest warunkiem wydania, a realizacja może być pełna, częściowa albo zerowa. Niezrealizowana ilość przepada. Niezgodności ilościowe i jakościowe obsługuje się poza symulacją. |
| P4 Nadwyżki i straty | Codzienna kontrola wykrywa nieważne partie przed sprzedażą. Następują wycofanie, aktualizacja stanu, utylizacja i ewidencja straty. | Poranne wycofanie obowiązuje nadal. Wieczorna projekcja FEFO szacuje ryzyko dla aktualnych partii i przekazuje alert planowaniu. Alert jest migawką ryzyka dla dnia. Faktyczną stratę ujmuje się przy wycofaniu, a rekomendację oblicza się według polityki C bez dodatkowego odjęcia alertu od zapasu. |

## Macierz procesów i usprawnień

● oznacza proces realizujący usprawnienie, ○ oznacza bezpośrednie wykorzystanie jego danych albo wyniku.

| Proces | U1 | U2 | U3 | U4 | U5 | U6 | U7 | U8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P1 | ● | ● | | | | | | ○ |
| P2 | ○ | ○ | ● | ● | ● | | | ○ |
| P3 | | ○ | | | | ● | | |
| P4 | | ○ | ○ | | | ○ | ● | ● |

- U1 automatyzuje pobieranie i konsolidację danych.
- U2 udostępnia zweryfikowany rejestr partii i informacje o alertach przypisanych do P4.
- U3 prognozuje popyt z ośmiu ostatnich obserwacji tego samego dnia tygodnia.
- U4 wyznacza dynamiczny zapas bezpieczeństwa z 28 ostatnich dostępnych błędów prognozy jednodniowej.
- U5 oblicza rekomendację na podstawie projekcji użytecznego zapasu i ogranicza ją prognozowanym popytem w oknie minimalnej ważności.
- U6 wydaje ważne partie metodą FEFO na podstawie centralnego rejestru.
- U7 prognozuje ryzyko utraty ważności aktualnych partii, uwzględniając potwierdzone dostawy i prognozowany popyt.
- U8 przekazuje planowaniu dzienną informację o zagrożonych partiach, sztukach i ich wartości.

## Założenia i wskaźniki

P1 oceniono osobno przez porównanie założonych czasów pracy. Pobranie danych zajmuje 15 → 2 min, konsolidacja 25 → 0 min, weryfikacja 15 → 5 min, a raportowanie 10 → 3 min. Suma 65 → 10 min daje ilustracyjne 55 min oszczędności na cykl. Są to założenia projektowe, bez pomiaru rzeczywistych czasów. Oszczędność P1 pozostaje poza kosztami modelu, który pomija także błędy IT.

Modele biznesowe AS-IS i TO-BE odpowiadają S0 (A/FIFO) i S4 (C/FEFO z alertami). Scenariusze pośrednie S1 (B/FIFO), S2 (A/FEFO) i S3 (B/FEFO) pomagają porównać wpływ zmian polityki i reguły wydawania. S3 → S4 porównuje pakiet zawierający projekcję partii, limit ważności i raportowane alerty. Sam alert pozostaje informacją i nie zmienia wielkości zamówienia w symulacji. Symulator automatycznie akceptuje rekomendację planisty i przyjmuje pełną dostawę rano w dniu t + L. W decyzji wieczornej wykorzystuje wyłącznie dane dostępne do tego momentu.

Ocena uzupełniania zapasu łączy koszty i dostępność (cel Fill Rate ≥ 95%), zapas, niezaspokojony popyt, straty oraz błędy prognozy, w tym WAPE. Wielkość i kierunek efektów ustala się na podstawie wyników pełnych przebiegów. Ryzyko z P4 raportuje się jako stan dzienny, ponieważ ta sama partia może wystąpić w kolejnych migawkach.

## Ryzyka i ograniczenia

| Ryzyko | Znaczenie dla oceny |
| --- | --- |
| Niepełne zamówienia klientów w danych wejściowych | Sama sprzedaż zaniża popyt przy brakach. P1 korzysta z całego zgłoszonego popytu. |
| Braki lub błędy w datach ważności | Błędne dane osłabiają działanie FEFO i projekcji. Model biznesowy przewiduje weryfikację, a symulacja używa syntetycznych danych. |
| Niedopasowanie prognozy do zmian popytu | Odchylenie historycznych błędów i zapas bezpieczeństwa nie gwarantują docelowego poziomu obsługi. |
| Zmienność dostaw i ważności | Symulacja przyjmuje znane czasy pełnych dostaw. W projekcji przyszłym dostawom o nieznanej ważności przypisuje się minimum z katalogu. |
| Wielokrotne zgłoszenie tej samej partii | Dzienne alerty pozwalają śledzić ryzyko. Stratę ewidencjonuje się przy obowiązkowym wycofaniu. |
| Syntetyczne wejścia i uproszczenia organizacyjne | Wyniki opisują scenariusze przy przyjętych założeniach. Model pomija m.in. przeceny, zwroty, anulowanie potwierdzonych zamówień i dodatkowy wymóg ważności przy wydaniu. |

## Notacja i wykorzystanie w raporcie

UML activity przedstawia akcje, decyzje z warunkami i odpowiedzialność w partycjach ról. BPMN 2.0 pokazuje P2 jako współpracę dwóch uczestników. Kolejność pracy w obrębie uczestnika opisuje przepływ sekwencji, a zamówienie i potwierdzenie między uczestnikami są przepływami komunikatów. Diagramy ilustrują ten sam proces na dwóch poziomach opisu. Zestaw ośmiu modeli UML i dwóch BPMN dla P2 wynika z rozbieżności pomiędzy wytycznymi opisu UML a wykazem etapów obejmującym BPMN. Prowadzący jeszcze nie potwierdził tego zakresu.

Źródła założeń projektowych znajdują się w `specification/business_specification.md`, `specification/analytical_methodology.md` i `config/`. Katalog modeli, eksportów i walidacji znajduje się w `diagrams/README.md`.
