# Walidacja modeli FreshStock

Walidacja etapu 8 z 30 listopada 2026 r. objęła 8 logicznych modeli UML, 8 logicznych modeli BPMN i dwa diagramy kontekstowe. Podział P3 na niezależne panele daje 10 plików BPMN. Podział UML P3 i P4 TO-BE daje 11 arkuszy aktywności.

## Sprawdzenia formalne

| Polecenie lub narzędzie | Wynik |
| --- | --- |
| `java -jar plantuml.jar -charset UTF-8 -checkonly diagrams/source` | Kod 0 dla źródeł UML, mapy i struktury, także po końcowych korektach. |
| `diagrams/render_uml.ps1`, PlantUML 1.2025.4 / Java 21 | Eksport SVG i PNG dla 11 arkuszy aktywności, mapy, struktury oraz trzech podglądów łączonych. |
| `diagrams/validate_bpmn.ps1 -Xsd <katalog>/BPMN20.xsd` | 10/10 plików poprawnych w XSD OMG. Sprawdzono identyfikatory, kompletność DI, granice pul, przynależność węzłów do torów, powiązania danych, warunki i ścieżki od początku do możliwego zakończenia. |
| `diagrams/render_bpmn.ps1`, bpmn-js 18.3.1 | 10/10 udanych importów, zero ostrzeżeń i 10 par SVG/PNG. |
| `diagrams/render_pdf.ps1`, Chrome headless 158.0.8127.37 | 23 pojedyncze arkusze PDF. Skrypt wylicza wymiary grafiki i skaluje ją do dostępnego miejsca na stronie A4. |

### Wynik kontroli BPMN według arkuszy

| Model | Początki | Końce | Komunikaty między pulami | Powiązania z obiektami danych |
| --- | ---: | ---: | ---: | ---: |
| P1 AS-IS i P1 TO-BE, każdy | 1 | 1 | 0 | 2 |
| P2 AS-IS i P2 TO-BE, każdy | 1 | 3 | 2 | 2 |
| P3 AS-IS i P3 TO-BE, panel przyjęcia każdego | 1 | 2 | 1 | 1 |
| P3 AS-IS i P3 TO-BE, panel wydania każdego | 1 | 2 | 1 | 1 |
| P4 AS-IS | 1 | 2 | 0 | 1 |
| P4 TO-BE | 2 | 4 | 0 | 2 |

W P2 w obu stanach sprawdzono także przerywające zdarzenie brzegowe na zadaniu oczekiwania na odpowiedź. Wyjście czasowe łączy się ze ścieżką odmowy przed wyjaśnieniem wyjątku.

## Sprawdzenia logiczne obu notacji

| Proces | Sprawdzone przejścia i warunki |
| --- | --- |
| P1 | Dane spójne przechodzą do publikacji. Niespójność trafia do właściciela danych w AS-IS lub do planisty w TO-BE, a po korekcie wraca przez złączenie do walidacji. Dostęp do opublikowanych alertów w P1 i obliczenie aktualnego ryzyka przez P4 mają odrębną kolejność. |
| P2 | W AS-IS wartość IP = s daje brak zamówienia, a IP < s daje Q. W TO-BE q = 0 i odmowa planisty kończą cykl bez zamówienia. Zaakceptowane dodatnie q pochodzi z projekcji C z limitem ważności. Po wysyłce możliwe są potwierdzenie, odmowa albo upływ terminu odpowiedzi. Tylko potwierdzenie zapisuje dostawę na rano t + L. Alert P4 jest informacją dla planisty. |
| P3 | Przyjęcie i wydanie mają własne początki i końce. Zgodna i terminowa dostawa aktualizuje stan, a rozbieżność lub opóźnienie trafia do obsługi odstępstwa. Dla popytu D = 5 i ważnego zapasu A = 7, 3 albo 0 sprawdzono odpowiednio wydanie 5, 3 albo 0 oraz brak 0, 2 albo 5. Wydanie Y = 0 nie zmienia stanu. Partia z `expiry_day = t` jest poza A. Kolejność wydań to FIFO w AS-IS i FEFO w TO-BE. |
| P4 | Poranny cykl kończy się bez wycofania przy braku nieważnych partii. Każdą partię z `expiry_day <= t` wycofuje się przed przyjęciami i wydaniami, a stratę ujmuje się raz. Osobna wieczorna ścieżka po P1 zapisuje zerowe ryzyko albo udostępnia P2 dzienny alert. Wartość alertu nie zwiększa kosztu straty ani nie koryguje q. |

Sprawdzenia formalne dotyczą składni i struktury grafu. Zgodność warunków, wyjątków i kolejności względem metodyki oceniono osobno przez prześledzenie powyższych ścieżek. Modele BPMN są opisowe (`isExecutable="false"`).

## Kontrola eksportu PDF i grafiki

Wszystkie arkusze PDF wyrenderowano poleceniem `pdftoppm -r 144 -png -singlefile` i obejrzano w obrazie. Sprawdzono ciągłość obrysu pul, kierunki strzałek, rozmieszczenie warunków i poziomy tekst. Korekty objęły margines obrysu SVG w BPMN, drukowane etykiety decyzji UML, napisy przy zdarzeniach P4 i granice pul w P2. `pdfinfo` wykazał jedną stronę i obrót 0° dla każdego pliku. `pdfimages -list` nie wykazał osadzonych rastrów. Tabela podaje fizyczny rozmiar i najmniejszą czcionkę w skali naturalnej. Pomiar z `pdftohtml -xml -i -stdout -zoom 3` jest zaokrąglony do około 0,33 pt. Narzędzia Poppler 25.07.0.

| Arkusz | Wymiary PDF (mm) | Najmniejsza etykieta (pt) |
| --- | ---: | ---: |
| [organization](exports/organization.pdf) | 216,2 × 50,8 | 10,33 |
| [p1_as_is](exports/p1_as_is.pdf) | 115 × 122,1 | 10,33 |
| [p1_as_is_bpmn](exports/p1_as_is_bpmn.pdf) | 162,6 × 196,8 | 10,33 |
| [p1_to_be](exports/p1_to_be.pdf) | 115 × 126,7 | 10,33 |
| [p1_to_be_bpmn](exports/p1_to_be_bpmn.pdf) | 162,6 × 196,8 | 10,33 |
| [p2_as_is](exports/p2_as_is.pdf) | 152,4 × 128,4 | 10,33 |
| [p2_as_is_bpmn](exports/p2_as_is_bpmn.pdf) | 255,1 × 108 | 9 |
| [p2_to_be](exports/p2_to_be.pdf) | 210,2 × 160,2 | 10,33 |
| [p2_to_be_bpmn](exports/p2_to_be_bpmn.pdf) | 255,1 × 166,5 | 9 |
| [p3_as_is_issue](exports/p3_as_is_issue.pdf) | 168,7 × 142,5 | 10,67 |
| [p3_as_is_issue_bpmn](exports/p3_as_is_issue_bpmn.pdf) | 224 × 169 | 9,67 |
| [p3_as_is_receipt](exports/p3_as_is_receipt.pdf) | 157,6 × 109,7 | 10,33 |
| [p3_as_is_receipt_bpmn](exports/p3_as_is_receipt_bpmn.pdf) | 205,7 × 169 | 10,33 |
| [p3_to_be_issue](exports/p3_to_be_issue.pdf) | 165,4 × 142,5 | 10,33 |
| [p3_to_be_issue_bpmn](exports/p3_to_be_issue_bpmn.pdf) | 224 × 169 | 9,67 |
| [p3_to_be_receipt](exports/p3_to_be_receipt.pdf) | 157,6 × 110,1 | 10,67 |
| [p3_to_be_receipt_bpmn](exports/p3_to_be_receipt_bpmn.pdf) | 205,7 × 169 | 10,33 |
| [p4_as_is](exports/p4_as_is.pdf) | 173,6 × 122,1 | 10,33 |
| [p4_as_is_bpmn](exports/p4_as_is_bpmn.pdf) | 213,8 × 167,6 | 10,33 |
| [p4_to_be_bpmn](exports/p4_to_be_bpmn.pdf) | 255,1 × 150,3 | 9,33 |
| [p4_to_be_risk](exports/p4_to_be_risk.pdf) | 134,8 × 92,5 | 10,33 |
| [p4_to_be_withdrawal](exports/p4_to_be_withdrawal.pdf) | 173,6 × 122,1 | 10,33 |
| [process_map](exports/process_map.pdf) | 170 × 181,7 | 9,33 |

Układ A4 oraz podpisy znajdują się w [indeksie](README.md#indeks-do-raportu). Pomiary dotyczą arkuszy źródłowych w skali naturalnej. Po osadzeniu rysunków trzeba zweryfikować orientację i skalę na stronach końcowego raportu.

## Końcowa korekta redakcyjna

Względem `74719ad` zmieniono układ sześciu rysunków P1 i P2. Aktualne wymiary arkuszy są uwzględnione w tabeli powyżej. Kontrola PlantUML, XSD/DI i import bpmn-js przeszły. Porównanie XML poza BPMN DI oraz porównanie ról, czynności i przypisania ścieżek do warunków UML potwierdziły zgodność modeli z wersją bazową.

Próbny raport skompilowano Tectonicem do katalogu tymczasowego. Po rasteryzacji obejrzano sześć zmienionych stron. Numeracja rysunków i 43 strony zostały zachowane. Tekst pozostałych 37 stron jest identyczny. Rozmiary poniżej dotyczą grafiki po osadzeniu w raporcie i pomiaru `pdftohtml -xml -i -zoom 3`.

| Rysunek | Strona pliku PDF | Najmniejsza etykieta przed → po (pt) |
| --- | ---: | ---: |
| 5 – P2 AS-IS, UML | 9 | 11 → 11,33 |
| 6 – P2 TO-BE, UML | 10 | 8,33 → 10 |
| 7 – P2 AS-IS, BPMN | 11 | 9 → 9 |
| 8 – P2 TO-BE, BPMN | 12 | 8,33 → 8,33 |
| 22 – P1 AS-IS, BPMN | 36 | 9,67 → 10,67 |
| 23 – P1 TO-BE, BPMN | 37 | 9,67 → 10,67 |
