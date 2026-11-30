# Modele biznesowe FreshStock

P1–P4 są opisane w dwóch stanach i dwóch notacjach, co daje **8 logicznych modeli aktywności UML i 8 logicznych modeli BPMN 2.0**. Tytuły i kolejność w indeksie odpowiadają [opisowi procesów i legendzie](../report/inputs/business/business_context.md). Każdy stan P3 ma panel a dla przyjęcia i panel b dla wydania. Każdy panel ma odrębną ścieżkę i wyzwalacz. W UML P4 TO-BE panel a pokazuje poranne wycofanie, a panel b wieczorną ocenę. BPMN P4 TO-BE zawiera obie ścieżki w jednym arkuszu.

## Indeks do raportu

### Aktywności UML

| Podpis i powiązanie z opisem | Źródło | Eksport | Układ A4 |
| --- | --- | --- | --- |
| P1 AS-IS. Ręczne zestawienie danych i pętla korekty. | [p1_as_is.puml](source/p1_as_is.puml) | [PDF](exports/p1_as_is.pdf) · [SVG](exports/p1_as_is.svg) · [PNG](exports/p1_as_is.png) | pion |
| P1 TO-BE. Automatyzacja pobrania, weryfikacji i udostępniania danych. | [p1_to_be.puml](source/p1_to_be.puml) | [PDF](exports/p1_to_be.pdf) · [SVG](exports/p1_to_be.svg) · [PNG](exports/p1_to_be.png) | pion |
| P2 AS-IS. Decyzja według polityki A oraz obsługa odpowiedzi dostawcy. | [p2_as_is.puml](source/p2_as_is.puml) | [PDF](exports/p2_as_is.pdf) · [SVG](exports/p2_as_is.svg) · [PNG](exports/p2_as_is.png) | pion |
| P2 TO-BE. Prognoza, projekcja i decyzja według polityki C. | [p2_to_be.puml](source/p2_to_be.puml) | [PDF](exports/p2_to_be.pdf) · [SVG](exports/p2_to_be.svg) · [PNG](exports/p2_to_be.png) | poziom |
| P3 AS-IS (a). Przyjęcie dostawy i obsługa odstępstwa. | [p3_as_is.puml](source/p3_as_is.puml) | [PDF](exports/p3_as_is_receipt.pdf) · [SVG](exports/p3_as_is_receipt.svg) · [PNG](exports/p3_as_is_receipt.png) | pion, panel a |
| P3 AS-IS (b). Wydanie według FIFO i zapis utraconego popytu. | [p3_as_is.puml](source/p3_as_is.puml) | [PDF](exports/p3_as_is_issue.pdf) · [SVG](exports/p3_as_is_issue.svg) · [PNG](exports/p3_as_is_issue.png) | pion, panel b |
| P3 TO-BE (a). Przyjęcie w centralnym rejestrze partii. | [p3_to_be.puml](source/p3_to_be.puml) | [PDF](exports/p3_to_be_receipt.pdf) · [SVG](exports/p3_to_be_receipt.svg) · [PNG](exports/p3_to_be_receipt.png) | pion, panel a |
| P3 TO-BE (b). Wydanie według FEFO i zapis utraconego popytu. | [p3_to_be.puml](source/p3_to_be.puml) | [PDF](exports/p3_to_be_issue.pdf) · [SVG](exports/p3_to_be_issue.svg) · [PNG](exports/p3_to_be_issue.png) | pion, panel b |
| P4 AS-IS. Poranne obowiązkowe wycofanie i ewidencja straty. | [p4_as_is.puml](source/p4_as_is.puml) | [PDF](exports/p4_as_is.pdf) · [SVG](exports/p4_as_is.svg) · [PNG](exports/p4_as_is.png) | poziom |
| P4 TO-BE (a). Poranna kontrola i obowiązkowe wycofanie. | [p4_to_be.puml](source/p4_to_be.puml) | [PDF](exports/p4_to_be_withdrawal.pdf) · [SVG](exports/p4_to_be_withdrawal.svg) · [PNG](exports/p4_to_be_withdrawal.png) | poziom, panel a |
| P4 TO-BE (b). Wieczorna projekcja ryzyka i informacja dla P2. | [p4_to_be.puml](source/p4_to_be.puml) | [PDF](exports/p4_to_be_risk.pdf) · [SVG](exports/p4_to_be_risk.svg) · [PNG](exports/p4_to_be_risk.png) | pion, panel b |

### BPMN 2.0

| Podpis i powiązanie z opisem | Źródło | Eksport | Układ A4 |
| --- | --- | --- | --- |
| P1 AS-IS. Przepływ raportów, powrót po korekcie i zestawienie P2. | [p1_as_is.bpmn](source/p1_as_is.bpmn) | [PDF](exports/p1_as_is_bpmn.pdf) · [SVG](exports/p1_as_is_bpmn.svg) · [PNG](exports/p1_as_is_bpmn.png) | pion |
| P1 TO-BE. Walidacja w torze systemu, wyjątek w torze planisty. | [p1_to_be.bpmn](source/p1_to_be.bpmn) | [PDF](exports/p1_to_be_bpmn.pdf) · [SVG](exports/p1_to_be_bpmn.svg) · [PNG](exports/p1_to_be_bpmn.png) | pion |
| P2 AS-IS. Zamówienie Q, potwierdzenie, odmowa lub upływ terminu. | [p2_as_is.bpmn](source/p2_as_is.bpmn) | [PDF](exports/p2_as_is_bpmn.pdf) · [SVG](exports/p2_as_is_bpmn.svg) · [PNG](exports/p2_as_is_bpmn.png) | poziom |
| P2 TO-BE. Rekomendacja C i wymiana komunikatów z dostawcą. | [p2_to_be.bpmn](source/p2_to_be.bpmn) | [PDF](exports/p2_to_be_bpmn.pdf) · [SVG](exports/p2_to_be_bpmn.svg) · [PNG](exports/p2_to_be_bpmn.png) | poziom |
| P3 AS-IS (a). Awizo przyjazdu i kontrola zgodności dostawy. | [p3_as_is_receipt.bpmn](source/p3_as_is_receipt.bpmn) | [PDF](exports/p3_as_is_receipt_bpmn.pdf) · [SVG](exports/p3_as_is_receipt_bpmn.svg) · [PNG](exports/p3_as_is_receipt_bpmn.png) | poziom, panel a |
| P3 AS-IS (b). Zamówienie sklepu i dostępne wydanie FIFO. | [p3_as_is_issue.bpmn](source/p3_as_is_issue.bpmn) | [PDF](exports/p3_as_is_issue_bpmn.pdf) · [SVG](exports/p3_as_is_issue_bpmn.svg) · [PNG](exports/p3_as_is_issue_bpmn.png) | poziom, panel b |
| P3 TO-BE (a). Awizo przyjazdu i zapis w centralnym rejestrze. | [p3_to_be_receipt.bpmn](source/p3_to_be_receipt.bpmn) | [PDF](exports/p3_to_be_receipt_bpmn.pdf) · [SVG](exports/p3_to_be_receipt_bpmn.svg) · [PNG](exports/p3_to_be_receipt_bpmn.png) | poziom, panel a |
| P3 TO-BE (b). Zamówienie sklepu i dostępne wydanie FEFO. | [p3_to_be_issue.bpmn](source/p3_to_be_issue.bpmn) | [PDF](exports/p3_to_be_issue_bpmn.pdf) · [SVG](exports/p3_to_be_issue_bpmn.svg) · [PNG](exports/p3_to_be_issue_bpmn.png) | poziom, panel b |
| P4 AS-IS. Poranne wycofanie i zapis rzeczywistej straty. | [p4_as_is.bpmn](source/p4_as_is.bpmn) | [PDF](exports/p4_as_is_bpmn.pdf) · [SVG](exports/p4_as_is_bpmn.svg) · [PNG](exports/p4_as_is_bpmn.png) | poziom |
| P4 TO-BE. Poranne wycofanie i odrębna wieczorna ocena ryzyka. | [p4_to_be.bpmn](source/p4_to_be.bpmn) | [PDF](exports/p4_to_be_bpmn.pdf) · [SVG](exports/p4_to_be_bpmn.svg) · [PNG](exports/p4_to_be_bpmn.png) | poziom |

### Mapa i struktura

| Podpis i powiązanie z opisem | Źródło | Eksport | Układ A4 |
| --- | --- | --- | --- |
| Mapa procesów FreshStock i przepływy między P1–P4. | [process_map.puml](source/process_map.puml) | [PDF](exports/process_map.pdf) · [SVG](exports/process_map.svg) · [PNG](exports/process_map.png) | pion |
| Struktura organizacyjna FreshStock i odpowiedzialność działów. | [organization.puml](source/organization.puml) | [PDF](exports/organization.pdf) · [SVG](exports/organization.svg) · [PNG](exports/organization.png) | poziom |

## Skład

W treści raportu pokaż oba stany wszystkich procesów, wykorzystując czytelne UML i kluczowy BPMN P2. Pełny komplet modeli UML i BPMN umieść w aneksie w tym samym PDF i odwołaj się do niego z opisu P1–P4. Panele P3 oraz UML P4 TO-BE mają osobne pliki, podpisy a/b i miejsce na oddzielnych stronach. Każdy wiersz indeksu odpowiada jednemu arkuszowi graficznemu.

PDF-y są przycięte do grafiki z marginesem technicznym. Układ w tabeli określa orientację otaczającej strony A4. Zalecane pola składu to około 170 × 243 mm w pionie i 255 × 169 mm w poziomie. Użyj PDF w naturalnej skali, z `pdflscape` dla stron poziomych. Sprawdź w finalnym składzie skalę po dodaniu podpisu, zwłaszcza dla P2 w TO-BE. W [protokole walidacji](validation.md) znajdują się fizyczne rozmiary i kontrola wielkości etykiet. PNG służy do podglądu.

Porównawcze podglądy UML zbierające panele pozostały pod nazwami `p3_as_is.svg/png`, `p3_to_be.svg/png` i `p4_to_be.svg/png`. W raporcie używaj plików paneli wskazanych w indeksie.

## Odtwarzanie i walidacja

Poniższe polecenia uruchamia się z katalogu głównego na Windows. Wykorzystano Java 21, PlantUML 1.2025.4, pakiet bpmn-js 18.3.1, Google Chrome i schematy XSD OMG. Z dystrybucji bpmn-js potrzebne są pliki `dist/bpmn-viewer.production.min.js` i `dist/assets/diagram-js.css`. Zestaw XSD w jednym katalogu zawiera `BPMN20.xsd`, `BPMNDI.xsd`, `DC.xsd`, `DI.xsd` oraz `Semantic.xsd`. [Oficjalne schematy BPMN](https://www.omg.org/spec/BPMN/2.0.2/)

```powershell
$diagramTools = 'C:/tools/freshstock'
powershell -NoProfile -ExecutionPolicy Bypass -File diagrams/render_uml.ps1 -PlantUmlJar "$diagramTools/plantuml.jar"
powershell -NoProfile -ExecutionPolicy Bypass -File diagrams/validate_bpmn.ps1 -Xsd "$diagramTools/BPMN20.xsd"
powershell -NoProfile -ExecutionPolicy Bypass -File diagrams/render_bpmn.ps1 -ViewerJs "$diagramTools/bpmn-viewer.production.min.js" -ViewerCss "$diagramTools/diagram-js.css"
powershell -NoProfile -ExecutionPolicy Bypass -File diagrams/render_pdf.ps1
```

Przy przenośnym JRE przekaż ścieżkę do `java.exe` jako `-Java`. Skrypty przeglądarkowe mają parametr `-Chrome` dla niestandardowej lokalizacji. Skrypt BPMN otwiera XML lokalnie, zgłasza ostrzeżenia importu jako błąd i eksportuje SVG oraz PNG. Druk wektorowy przelicza SVG na fizyczny rozmiar mieszczący się na stronie A4. Do kontroli użyto lokalnego Popplera. [Protokół walidacji](validation.md)
