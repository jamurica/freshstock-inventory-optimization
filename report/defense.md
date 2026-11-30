# Ściągawka do obrony

- **Cel projektu.** Na przykładzie fikcyjnej hurtowni testujemy koszt uzupełniania i wydawania zapasu produktów o ograniczonej ważności przy celu FR ≥ 95%.
- **Procesy.** P1 zbiera i sprawdza dane, P2 ustala zamówienia, P3 przyjmuje i wydaje partie, P4 ewidencjonuje wycofania i w TO-BE raportuje ryzyko. UML obejmuje P1–P4. BPMN pokazuje współpracę z dostawcą w P2.
- **Eksperyment.** Pięć scenariuszy bazowych, po 30 seedów, 365 dni pomiaru po 28 dniach rozgrzewki. Polityki w parze dostają wspólny popyt i potencjalną ważność dostaw. Różnicę liczymy w obrębie seeda, a przedział t z 30 różnic.
- **Wynik bazowy.** Wszystkie warianty przekroczyły 95% FR we wszystkich seedach. S2 miał najniższy średni koszt, a oszczędność względem S0 była mała i jej przedział obejmował zero. S4 zmniejszył zapas i wycofania, ale kosztował średnio 20 269,57 PLN więcej, głównie przez większą częstość zamówień.
- **Prognoza i dostępność.** WAPE w S4 spadł z 23,507% do 19,505%, a średni FR z 99,82% do 99,04% względem S0. Wynik zależy także od stanu, zapasu bezpieczeństwa i reguły zamawiania.
- **Wrażliwość.** We wszystkich pięciu warunkach S4 kosztował więcej od S0. Oba warianty przekroczyły 95% FR w każdym seedzie. Największa dopłata wystąpiła przy większej zmienności popytu (A3), a najwięcej wycofań S0 przy skróconej ważności (A5).
- **Automatyzacja P1.** 65 → 10 minut to założenie ilustracyjne. 55 minut na cykl nie wchodzi do kosztów symulacji.
- **Zakres wniosku.** Syntetyczne wejścia i deterministyczne dostawy pozwalają porównać scenariusze przy przyjętych warunkach. P4 raportuje migawkę ryzyka, a faktyczna strata powstaje po wycofaniu.

