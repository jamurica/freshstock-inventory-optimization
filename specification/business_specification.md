# Specyfikacja biznesowa (etapy 0–3)

**Temat:** Modelowanie i optymalizacja procesów uzupełniania zapasów produktów o ograniczonym terminie przydatności na przykładzie dystrybutora produktów mlecznych. FreshStock to fikcyjna hurtownia B2B: jeden magazyn chłodniczy, 3 dostawców, 25 sklepów, 12 SKU. Cel: ograniczenie kosztów i strat z zachowaniem wysokiej dostępności. Zakres: wyłącznie zapasy, nie produkcja, transport, rzeczywiste ERP/WMS, chłodnictwo, rozliczenia całej firmy. Popyt sklepów agregowany dziennie per SKU. Raport 15–20 stron, po polsku; wersja EN po zaliczeniu. Ocena 5 jest celem, brak oficjalnej rubryki ocen w dostarczonych dokumentach; karta 2025/2026 może nie być aktualna.

## Wymagania uczelniane
Wytyczne: opis firmy, opis procesów (UML), analiza procesów, błędy i nieprawidłowości, usprawnienia, analiza po usprawnieniach. Etapy realizacji: cele, interesariusze, dane/założenia, AS-IS, TO-BE, BPMN, walidacja, ryzyka, symulacja jeśli możliwa, raport, prezentacja i obrona. Przykład 11 stron dotyczy innej fikcyjnej firmy; nie kopiować treści. Wykłady: model biznesowy, wartość klienta, zasoby, działania, partnerstwa, koszty, przepływ informacji. Nie rozbudowywać teorii. Rozbieżność UML/BPMN: 8 UML oraz 2 BPMN P2 jako kompromis do potwierdzenia przez prowadzącego.

## Role
Planowanie i zakupy (P1/P2); magazyn i logistyka (P3); sprzedaż/obsługa klienta (popyt i zamówienia); kontrola jakości (P4); finanse (ewidencja strat); zarząd (nadzór). Zewnętrzni: dostawcy i sklepy. System informatyczny jest rolą wspierającą TO-BE, nie samodzielnym działem.

## P1 – monitorowanie zapasów i popytu
Wejścia: zamówienia klientów (także niezrealizowane), stany partii, potwierdzone zamówienia w drodze. Wyjście: dane dla planisty. AS-IS: pobranie raportów, ręczne łączenie w Excelu, weryfikacja (korekta gdy błąd), zestawienie i przekazanie. Problemy: czas, niespójność, opóźnienie. TO-BE: automatyczne pobranie i integracja (U1), walidacja, obsługa wyjątku przez pracownika, aktualizacja rejestru partii i alertów (U2). P4 odpowiada za biznesową ocenę ryzyka, P1 udostępnia dane. KPI: czas raportu, jakość i aktualność danych. Założone czasy pracy P1 (min): pobranie 15→2; konsolidacja 25→0; weryfikacja 15→5; raport 10→3, łącznie 65→10. Osobna analiza ilustracyjna, nie dodawać do kosztów magazynowych, nie symulować błędów IT.

## P2 – planowanie i uzupełnianie zapasów (główny)
Wejście P1, stan i zamówienia w drodze; TO-BE również informacja P4. AS-IS: codzienny odczyt pozycji zapasu, porównanie ze stałym progiem, zamówienie stałej ilości lub brak zamówienia, potwierdzenie dostawcy. TO-BE: sezonowa prognoza (U3), dynamiczny zapas bezpieczeństwa (U4), projekcja użyteczności partii, rekomendacja ilości z limitem ważności (U5), weryfikacja planisty, zamówienie lub brak. W symulacji planista akceptuje rekomendację automatycznie; dostawy deterministyczne czasowo. KPI: Fill Rate, koszty, zapas, niezaspokojony popyt, WAPE.

## P3 – przyjmowanie i wydawanie produktów
Dwa niezależne wyzwalacze: przyjazd dostawy i zamówienie klienta. Przyjęcie: kontrola ilości/jakości, rejestracja partii i daty utraty ważności, aktualizacja zapasu; niezgodność oznacza obsługę wyjątku poza symulacją. Wydanie: sprawdzenie dostępności, kompletacja, wydanie pełne/częściowe albo brak, aktualizacja zapasu. AS-IS FIFO, TO-BE FEFO (U6) oraz centralny rejestr. W obu wariantach zakaz wydawania nieważnych partii; niezaspokojony popyt utracony, bez backorderów. KPI: straty, dostępność, realizacja popytu.

## P4 – nadwyżki i straty
AS-IS: codzienna kontrola, wycofanie nieważnych partii, przekazanie do utylizacji i ewidencja strat. TO-BE: obowiązkowe wycofanie nadal działa, dodatkowo projekcja zagrożonych partii (U7), alert i informacja zwrotna do P2 (U8). Nie modelujemy przecen, zwrotów, anulowania potwierdzonych zamówień ani dodatkowego wymogu ważności przy wydaniu. KPI: zagrożone partie/sztuki, rzeczywiste straty, ich koszt. Nie sumować powtarzanych alertów jako rzeczywistych strat.

## Powiązanie
P1 dostarcza informację P2; P2 zleca dostawy P3; P3 aktualizuje P1 i P4; P4 przekazuje straty/ryzyko do P2 i finansów. Procesy cykliczne i częściowo równoległe. Diagramy przedstawiają logikę biznesową; symulator abstrahuje od manualnych zadań oraz wyjątków jakościowych. Scenariusze S0–S4 dotyczą wyłącznie usprawnień magazynowo-zakupowych; U1/U2 oceniane osobno.
