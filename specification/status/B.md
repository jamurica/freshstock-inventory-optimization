# Agent B

**STATUS: COMPLETED**

Data: 2026-11-30

Commit bazowy: `5572e64`

## Zakres wykonany

- `diagrams/source/` zawiera osiem modeli UML P1–P4 × AS-IS/TO-BE, dwa dokumenty BPMN 2.0 XML z DI dla P2, mapę procesów i strukturę organizacyjną. P3 ma w każdym wariancie osobne panele dla przyjęcia i wydania, z niezależnymi początkami i końcami.
- `diagrams/exports/` zawiera 12 par SVG i PNG. Pełna lista źródeł i grafik oraz sposób odtworzenia znajdują się w `diagrams/README.md`. `diagrams/render_uml.ps1` odtwarza eksporty PlantUML.
- `report/inputs/business/business_context.md` zawiera opis firmy i ról, problemy, porównanie AS-IS/TO-BE, macierz P1–P4/U1–U8, ryzyka oraz rachunek P1 jako założenie. P2 odwzorowuje polityki A/C, P3 uwzględnia utracony popyt i wyjątki poza symulacją, a P4 oddziela codzienne wycofanie od wieczornego alertu.

## Sprawdzenia

- `git status --short --untracked-files=all` przed pracą pokazał czyste drzewo. Pod koniec pracy były widoczne równoległe zmiany A.
- `java -jar plantuml.jar -charset UTF-8 -checkonly diagrams/source` zakończyło się kodem 0. Opcje `-tsvg` i `-tpng` w `diagrams/render_uml.ps1` wygenerowały grafiki.
- Walidacja `System.Xml.XmlReader` według XSD OMG przeszła dla obu dokumentów. Sprawdzono unikalność identyfikatorów, odwołania węzłów, przynależność do torów, granice przepływów, kompletność DI i warunki wyjścia z bramki.
- Oba modele BPMN zaimportowały się bez ostrzeżeń do lokalnego `bpmn-js` 18.3.1. `viewer.saveSVG()` i rasteryzacja w Chrome headless wygenerowały pary SVG i PNG. Narzędzia pobrano do katalogu tymczasowego. Render korzystał z plików lokalnych.
- Sprawdzono wizualnie 12 grafik PNG, poprawność odczytu wszystkich 12 SVG i obecność obu paneli w każdym SVG P3. Reguły A/C porównano z metodyką i roboczym `src/policies.py`, a kolejność P4/P2 z roboczym `src/simulation.py`. Testów symulatora na etapie B nie uruchamiano.

## Przekazanie

Pakiet B można commitować jako `docs: add FreshStock business process models`. Z katalogu głównego dołącz wyłącznie pliki B za pomocą `git add -- diagrams/ report/inputs/business/ specification/status/B.md`. Sprawdź `git diff --cached --name-only`, a gdy indeks zawiera wyłącznie zamierzony zakres, wykonaj commit. Po integracji z ukończonym A uruchom D na stabilnym commicie według `prompts/04_D_technical_review.md`. D czeka na zakończenie i integrację A. Do prac raportowych C przekaż `report/inputs/business/business_context.md` i `diagrams/README.md`. C rozpoczyna etap `prompts/06_C_analysis_report.md` po zweryfikowanym pełnym eksperymencie A.

Otwarte ustalenie z prowadzącym dotyczy zakresu UML/BPMN. Eksporty dostarczono jako SVG i PNG, a PNG można włączyć do LaTeX. Kolejne etapy oczekują na decyzję użytkownika.
