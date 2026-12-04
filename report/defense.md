# FreshStock · przygotowanie do obrony

Otwórz [prezentację](build/presentation/presentation.pdf) i [ściągawkę dla prezentującego](build/presentation/presentation_notes.pdf). Ściągawka zawiera wskazówki do każdego slajdu, łącznie z zapasowymi. Slajdy główne kończą się rekomendacjami na 17.

## Plan główny

| Slajdy | Co pokazać |
| --- | --- |
| 1–2 | Cel obsługi 95%, fikcyjna hurtownia nabiału i trzy przykłady parametrów z katalogu. |
| 3–4 | Obieg informacji P1–P4. Stan obecny S0 kosztował średnio 29 189,25 PLN i wycofał 51,0 szt. w rok przy FR 99,822%. Potem wskaż cztery przyczyny problemów. |
| 5 | Na UML porównaj ręczne i automatyczne przygotowanie danych. W obu wariantach pokaż walidację, korektę i publikację do zakupów. |
| 6–8 | Przejdź przez pełny BPMN P2 przed i po zmianie. Następnie na powiększeniu wyróżnij prognozę, użyteczny zapas i limit ważności. |
| 9–10 | Na UML wskaż wybór partii według FIFO lub FEFO. Oddziel poranne wycofania od wieczornego alertu ryzyka. |
| 11–12 | Porównaj reguły A, B i C i objaśnij wskaźnik realizacji popytu (Fill Rate). Pięć wariantów porównano w 30 niezależnych powtórzeniach, na wspólnych realizacjach losowych w obrębie powtórzenia. |
| 13–14 | Odczytaj roczny koszt, Fill Rate i wycofania w bazie oraz w teście A6. Zacznij od wartości bezwzględnych. |
| 15–16 | Odczytaj oba progi opłaty za zamawianie. W wycenie P1 założono 65 min na cykl przed zmianą i 10 min po zmianie. |
| 17 | Odłóż pełne S4 przy bazowych stawkach. Wskaż warunki pilotażu P1, FEFO oraz C z alertami. |

Slajdy 18–28 zawierają dodatkowe modele UML i BPMN. Przy pytaniach o przyjęcie dostawy otwórz 21–23, przy pytaniach o wycofanie oraz odrębną ocenę ryzyka otwórz 26–28.

## Pytania o interpretację

- **Jak porównano warianty?** S0 stosuje A/FIFO, S1 B/FIFO, S2 A/FEFO, S3 B/FEFO, a S4 C/FEFO z migawkami ryzyka. Na przebieg przypadają 84 dni historii, 28 dni rozgrzewki i 365 dni pomiaru. Przedziały t dla różnic liczy się z par w obrębie powtórzeń.
- **Czy pełne S4 opłaca się w bazie?** S4 kosztuje o 20 269,57 PLN więcej od S0 (95% przedział ufności 19 999,49–20 539,66 PLN). Fill Rate spada o 0,7875 p.p., choć każdy przebieg przekracza 95%. S2 osiągnął najniższy średni koszt, ale przedział dla różnicy S2–S0 obejmuje zero.

- **Po co A6?** To test stresowy ze z góry ustaloną ważnością równą maksimum z jednego dnia i części całkowitej 40% pierwotnej ważności, od rozgrzewki. Przy tym samym popycie co w bazie S4 kosztował średnio 64 371 PLN, S3 72 359 PLN, a S0 230 453 PLN. W A6 względem S3 wariant S4 obniżył koszt o 7 987,55 PLN (CI 95% od 7 585,34 do 8 389,76 PLN oszczędności) oraz wycofania o 3 450,8 szt., ale obniżył FR o 0,442 p.p. Względem S0 S4 obniżył koszt o 166 082 PLN i podniósł FR o 0,340 p.p. Dane A6 uzasadniają sprawdzenie polityki w szczególnie trudnych warunkach.
- **Czy alerty mierzą straty?** W A6 w S4 wystąpiło 4 628 dodatnich migawek ryzyka w układzie seed–dzień–SKU. Ta sama partia może występować w więcej niż jednej migawce. Wycofania stanowią osobną miarę. W A6 limit ważności zmniejszył zamówienie w 9 876 decyzjach S4, a projekcja obejmowała dodatnie wycofanie w 4 071 decyzjach. Prognozowanie ryzyka przez P4 i projekcja zamówienia przez C to osobne obliczenia.
- **Co pokazuje A5?** Mimo skrócenia ważności do 80% w S4 zamówienia, sprzedaż, wycofania i migawki ryzyka były zgodne z bazą we wszystkich 131 400 rekordach pomiarowych. Wszystkie 22 KPI były identyczne w 390 wierszach dla portfela i poszczególnych SKU. Odtworzenie decyzji w pomiarze wykazało, że limit nie obniżył zamówienia, a projekcja do terminu dostawy nie usunęła dodatniej ilości zapasu ani w bazie, ani w A5. W A6 silniejsze skrócenie ważności ujawniło działanie obu mechanizmów.
- **Dlaczego lepsza prognoza może dać niższy FR?** W bazie WAPE spadł z 23,507% w S0 do 19,505% w S4, lecz S4 utrzymywał mniejszy średni zapas. FR zależy też od zapasu bezpieczeństwa, ograniczeń polityki i dostępności partii w chwili realizacji.
- **Dlaczego koszty zamawiania są ważne?** S4 miał około 2 172 pozycji zakupowych rocznie więcej niż S0. Gdy opłata dotyczy dokumentu dla jednego dostawcy w danym dniu, różnica spada do około 111 dokumentów rocznie. Przeliczenie dotyczy już zarejestrowanych zdarzeń i zachowuje realizację popytu.
- **Czy P1 pokrywa wzrost kosztu S4?** Przy 250/365 cyklach próg stawki dla P1 w roku 1 wynosi 26,18/17,93 PLN/h. Po doliczeniu wzrostu kosztu magazynowego S4 próg rośnie do 114,63/78,51 PLN/h. Łączny rachunek ma sens, gdy opłata za zamówienie i wycena czasu nie obejmują tej samej pracy.
- **Co ogranicza wniosek?** Dane są syntetyczne, a model przyjmuje zgłoszony popyt, pełne dostawy i stałe czasy realizacji. Ceny i stawki są parametrami modelu. Wycena pracy i test A6 są warunkowymi rachunkami, więc nie opisują wyniku finansowego rzeczywistej firmy.
