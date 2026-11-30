# Agent B — etap 8

**STATUS: COMPLETED**

Data: 2026-11-30

Commit bazowy: `0b495fd`

## Zakres i pliki

- `diagrams/source/` — poprawione 8 modeli UML aktywności, mapa i struktura w PlantUML, wspólny styl `activity_style.iuml` oraz 8 modeli BPMN 2.0. W BPMN dwa niezależne wyzwalacze P3 rozdzielono na panele a/b w każdym stanie, stąd 10 plików XML z DI.
- `diagrams/exports/` — 23 zestawy PDF/SVG/PNG gotowe do składu, w tym 11 arkuszy aktywności UML, 10 arkuszy BPMN, mapa i struktura. Trzy dodatkowe pary SVG/PNG utrzymują dotychczasowe podglądy łączone P3 i P4 TO-BE.
- `diagrams/render_uml.ps1`, `render_bpmn.ps1`, `render_pdf.ps1`, `validate_bpmn.ps1` — sprawdzenie i odtwarzanie eksportów lokalnie.
- [`diagrams/README.md`](../../diagrams/README.md) — indeks dla C z sugerowanymi podpisami, źródłami, eksportami i orientacją A4. [`diagrams/validation.md`](../../diagrams/validation.md) — dowody formalne, prześledzone ścieżki i pomiary PDF.
- [`report/inputs/business/business_context.md`](../../report/inputs/business/business_context.md) — interesariusze, przepływy informacji, materiału i decyzji, opis czterech procesów, cztery hipotetyczne ograniczenia AS-IS, macierz U1–U8 i sposób oceny, ryzyka, legenda oraz akapit walidacji do raportu. Osobny rachunek P1 obejmuje minuty na cykl i godziny na rok w dwóch założeniach.

## Pokrycie uwag akademickich

| Uwaga | Zmiana i dowód |
| --- | --- |
| H1 | Pełne pokrycie P1–P4 × AS-IS/TO-BE w UML i BPMN. Zatwierdzony zakres ujęto w opisie biznesowym i indeksie do raportu. |
| H2 | 23 arkusze wektorowe SVG/PDF z towarzyszącymi PNG. Osobne arkusze P3 i P4 TO-BE, poziome etykiety i sugerowana orientacja A4. Wszystkie strony wyrenderowano i przejrzano. Poppler wskazał najmniejsze etykiety ok. 9,0–10,7 pt w skali naturalnej. |
| M8 | Protokół zawiera wyniki PlantUML, XSD, sprawdzenia DI i ścieżek, importu bpmn-js i kontroli wizualnej. Akapit w opisie biznesowym nadaje się do włączenia do raportu. |
| L1 | Ujednolicono tytuły P3 i podpisy a/b. Na ścieżkach odstępstw widnieje „poza zakresem modelu”. |
| L2 | Uzgodniono nazwy czynności P2 w obu notacjach, w tym odczyt danych, obliczenie rekomendacji i rejestrację dostawy na t + L. Odmowę i upływ terminu pokazano w BPMN jako osobne ścieżki prowadzące do wyjaśnienia wyjątku. |
| L3 | P1 AS-IS ma takie same tory ról jak pozostałe UML. Powrót po korekcie biegnie przez węzeł scalenia do ponownej walidacji. |
| O3 | Nowe modele BPMN obejmują P1, oba niezależne wyzwalacze P3 i P4 w obu stanach. |

## Polecenia i wyniki

- `git status --short --untracked-files=all`, `git rev-parse --short HEAD`, `git diff --check -- diagrams report/inputs/business specification/status/B.md`. Drzewo było czyste na wejściu etapu. W trakcie pojawiły się równoległe zmiany A, poza zakresem tego pakietu.
- `java -jar plantuml.jar -charset UTF-8 -checkonly diagrams/source` zakończyło się kodem 0. `diagrams/render_uml.ps1` oraz ponowny eksport P2 TO-BE dały aktualne SVG i PNG.
- `diagrams/validate_bpmn.ps1 -Xsd <katalog>/BPMN20.xsd` przeszło dla 10/10 XML. `diagrams/render_bpmn.ps1` potwierdził 10 importów i zero ostrzeżeń. Pełne wywołania skryptów z parametrami znajdują się w indeksie.
- `diagrams/render_pdf.ps1` wygenerował 23 PDF-y. `pdfinfo` wykazał po jednej stronie i obrót 0°, `pdfimages -list` brak rastrów, `pdftohtml -xml -i -stdout -zoom 3` wielkości etykiet, a `pdftoppm -r 144 -png -singlefile` dał obrazy do przeglądu wszystkich stron. Przejrzano też trzy łączone podglądy PNG.
- Odczytano technicznie 26 SVG i 26 PNG. Potwierdzono 23 zestawy trzech formatów i działanie 124 odnośników względnych w dokumentacji B.
- Prześledzono logikę obu stanów w obu notacjach, wraz z warunkami granicznymi i wyjątkami. Walidacja dotyczyła modeli i eksportów.

## Przekazanie i commit

Pakiet B jest gotowy do commita `feat: complete UML and BPMN models and improve diagram readability`. Z katalogu głównego uruchom:

```powershell
git add -- diagrams/ report/inputs/business/business_context.md specification/status/B.md
git diff --cached --name-only
```

Po sprawdzeniu listy plików utwórz commit B. Zadanie A jest ukończone i zapisane w commicie `d9f7a79`, więc po commicie B można uruchomić **C** z `prompts/11_C_academic_revision.md`. Przekaż mu indeks, opis i protokół. C zastępuje historyczny opis zakresu notacji w raporcie informacją o komplecie 8 UML i 8 BPMN, składa aneks w tym samym PDF i kontroluje położenie oraz rozmiar grafik po osadzeniu. Pomiar 9,0–10,7 pt dotyczy naturalnej skali dostarczonych arkuszy.

Commit i push nie zostały wykonane.

## Końcowa korekta redakcyjna diagramów

**STATUS: COMPLETED.** Baza `74719ad`, 2026-11-30.

| Rysunki | Zmienione źródła w `diagrams/source/` | Eksporty PDF/SVG/PNG w `diagrams/exports/` | Poprawka |
| --- | --- | --- | --- |
| 5 i 6, UML P2 | `p2_as_is.puml`, `p2_to_be.puml` | `p2_as_is`, `p2_to_be` | Większy tekst, mocniejsze linie i wyróżnienie torów. Dodatnia ścieżka zamówienia jest bliżej toru dostawcy. |
| 22 i 23, BPMN P1 | `p1_as_is.bpmn`, `p1_to_be.bpmn` | `p1_as_is_bpmn`, `p1_to_be_bpmn` | Zwężono pule, wyrównano połączenia obiektów danych i zwiększono odstępy na głównej ścieżce i w pętli korekty. |
| 7 i 8, BPMN P2 | `p2_as_is.bpmn`, `p2_to_be.bpmn` | `p2_as_is_bpmn`, `p2_to_be_bpmn` | Rozsunięto etykiety warunku, potwierdzenia i upływu terminu od elementów oraz strzałek w ich sąsiedztwie. |

Uaktualniono wymiary i pomiary w [protokole walidacji](../../diagrams/validation.md). Status znajduje się w tym pliku. Zestaw nadal obejmuje 8 UML i 8 logicznych modeli BPMN we wszystkich stanach P1–P4.

PlantUML `-checkonly` zwrócił kod 0. `validate_bpmn.ps1` zaliczył 10/10 plików XSD/DI, a `render_bpmn.ps1` zaimportował je bez ostrzeżeń. Porównanie z bazą wykazało zgodność czynności, ról i przejść UML oraz identyczną treść modeli BPMN poza DI. `render_pdf.ps1` odtworzył sześć wektorowych arkuszy. Tectonic `--only-cached --keep-logs --outdir <TEMP> main.tex` skompilował 43 strony. Obejrzano strony 9–12 oraz 36–37 po renderze Popplerem. Ich podpisy zachowały numery. Tekst pozostałych 37 stron jest identyczny. Osadzone etykiety Rys. 6 wzrosły z około 8,33 do 10 pt, a Rys. 22 i 23 z 9,67 do 10,67 pt. W BPMN P2 poprawiono odstępy przy zachowanej skali. `git diff --check` przeszedł.

Dostępny lokalnie plik recenzji Claude odnosi się do wersji sprzed etapu 8. Zakres korekty oparto na liście użytkownika, aktualnym raporcie i końcowej recenzji D. Próbna kompilacja pozostała w katalogu tymczasowym.

Pakiet jest gotowy do commita `fix: improve readability of P1 and P2 diagrams`. Dodaj wyłącznie `diagrams/` i `specification/status/B.md` oraz sprawdź `git diff --cached --name-only`. C może przejść do końcowej redakcji raportu i prezentacji, korzystając z tych samych nazw plików PDF. Do tej rundy użyj `prompts/08_fixes.md` jako szablonu z zakresem ograniczonym do redakcji. C nie musi czekać na prace A. Commit i push pozostają po stronie użytkownika.
