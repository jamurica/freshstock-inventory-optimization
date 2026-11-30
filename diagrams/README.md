# Modele biznesowe FreshStock

| Model | Źródło edytowalne | SVG | PNG |
| --- | --- | --- | --- |
| UML P1 AS-IS | [PlantUML](source/p1_as_is.puml) | [SVG](exports/p1_as_is.svg) | [PNG](exports/p1_as_is.png) |
| UML P1 TO-BE | [PlantUML](source/p1_to_be.puml) | [SVG](exports/p1_to_be.svg) | [PNG](exports/p1_to_be.png) |
| UML P2 AS-IS | [PlantUML](source/p2_as_is.puml) | [SVG](exports/p2_as_is.svg) | [PNG](exports/p2_as_is.png) |
| UML P2 TO-BE | [PlantUML](source/p2_to_be.puml) | [SVG](exports/p2_to_be.svg) | [PNG](exports/p2_to_be.png) |
| UML P3 AS-IS | [PlantUML](source/p3_as_is.puml) | [SVG](exports/p3_as_is.svg) | [PNG](exports/p3_as_is.png) |
| UML P3 TO-BE | [PlantUML](source/p3_to_be.puml) | [SVG](exports/p3_to_be.svg) | [PNG](exports/p3_to_be.png) |
| UML P4 AS-IS | [PlantUML](source/p4_as_is.puml) | [SVG](exports/p4_as_is.svg) | [PNG](exports/p4_as_is.png) |
| UML P4 TO-BE | [PlantUML](source/p4_to_be.puml) | [SVG](exports/p4_to_be.svg) | [PNG](exports/p4_to_be.png) |
| BPMN P2 AS-IS | [BPMN 2.0 XML](source/p2_as_is.bpmn) | [SVG](exports/p2_as_is_bpmn.svg) | [PNG](exports/p2_as_is_bpmn.png) |
| BPMN P2 TO-BE | [BPMN 2.0 XML](source/p2_to_be.bpmn) | [SVG](exports/p2_to_be_bpmn.svg) | [PNG](exports/p2_to_be_bpmn.png) |
| Mapa procesów | [PlantUML](source/process_map.puml) | [SVG](exports/process_map.svg) | [PNG](exports/process_map.png) |
| Struktura organizacyjna | [PlantUML](source/organization.puml) | [SVG](exports/organization.svg) | [PNG](exports/organization.png) |

Każdy wariant P3 ma dwa panele, każdy z własnym początkiem i końcem. Przyjazd dostawy i zamówienie sklepu uruchamiają odrębną pracę. Ułożenie paneli na arkuszu służy prezentacji. W P4 TO-BE rano wykonuje się obowiązkowe wycofanie, a wieczorem po P1 ocenia się ryzyko aktualnych partii. P2 stosuje politykę A w AS-IS i C w TO-BE. Prognozy i obliczenia szczegółowo opisano w dokumentacji węzłów BPMN oraz w metodyce.

## Odtworzenie

PlantUML 1.2025.4 i Java 21. Uruchomienie z katalogu głównego na Windows sprawdza składnię, renderuje SVG i PNG oraz łączy panele P3 w arkusze. Przy przenośnym JRE podaj pełną ścieżkę przez `-Java`.

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File diagrams/render_uml.ps1 -PlantUmlJar C:/tools/plantuml.jar
```

BPMN można otworzyć lokalnie w edytorze obsługującym BPMN 2.0 DI. Do eksportu użyto lokalnego skryptu przeglądarkowego z dystrybucją `bpmn-js` 18.3.1 (`dist/bpmn-viewer.production.min.js` oraz `dist/assets/diagram-js.css`). Po wczytaniu treści XML metodą `viewer.importXML(xml)` metoda `viewer.saveSVG()` zwraca SVG. PNG powstaje przez wyrenderowanie SVG na białym płótnie HTML w skali 2×. Schemat BPMN można zweryfikować walidatorem XSD z plikiem wejściowym `BPMN20.xsd` i jego lokalnymi zależnościami `BPMNDI.xsd`, `DC.xsd`, `DI.xsd` i `Semantic.xsd` OMG.

Do LaTeX można bezpośrednio użyć PNG. Na szerokich diagramach najlepiej zachować pełną szerokość strony lub zastosować stronę poziomą. Do powiększania linii i etykiet dostępne są SVG.

## Walidacja

- PlantUML `-checkonly` zakończył się kodem 0. Powstały eksporty w obu formatach.
- Oba BPMN przeszły walidację XSD OMG i sprawdzenie odwołań, partycji, granic przepływów oraz kompletności elementów DI. Import do lokalnego `bpmn-js` nie zwrócił ostrzeżeń.
- Przejrzano eksporty wizualnie pod kątem czytelności nazw ról, warunków, stanów końcowych i przepływów. W szczególności sprawdzono rozdzielenie wejść P3 oraz dwie ścieżki P2 i P4.

UML pokazuje przebieg aktywności w partycjach ról. BPMN dla P2 wyróżnia uczestników współpracy i przepływy komunikatów. Zakres ośmiu modeli UML oraz dwóch BPMN dla P2 oczekuje na potwierdzenie prowadzącego.

## Przekazanie

Agent C otrzymuje [opis biznesowy, macierz i ryzyka](../report/inputs/business/business_context.md) oraz powyższy katalog grafik. Analizę wyników rozpoczyna po zweryfikowanym pełnym przebiegu A. Agent D może użyć katalogu do przeglądu technicznego po integracji A i B w stabilnym commicie. Stan i warunki przekazania są zapisane w [statusie B](../specification/status/B.md).
