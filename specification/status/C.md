# Agent C

**STATUS: COMPLETED** (2026-11-30, commit bazowy 02fbede).

## Zakres i wyniki

- Pełne wejście A obejmowało 150 przebiegów. Runner A wykonał 300 dodatkowych przebiegów w osobnym lokalnym katalogu wyników wrażliwości zgodnie z przekazaniem A. Manifest sensitivity ma completed=true, 1 414 800 zapisów dziennych, 3 900 KPI i czas 266,51 s. Konfiguracja miała ten sam hash co full.
- W bazie wszystkie scenariusze uzyskały FR ≥ 95% we wszystkich seedach. S2 miał najniższy średni koszt (29 175,88 PLN), a CI oszczędności względem S0 obejmował zero. S4 ograniczył wycofania do zera i podniósł średni koszt o 20 269,57 PLN (sparowany 95% CI wzrostu 19 999,49–20 539,66 PLN), głównie przez zamawianie. S0 był tańszy od S4 w każdym warunku wrażliwości, a oba osiągnęły wymagany portfelowy FR w każdym seedzie.

## Pliki

- analysis/statistics.py, analysis/sensitivity.py i analysis/visualizations.py.
- report/main.tex, report/sections/results.tex, report/sections/sensitivity_results.tex, report/sections/conclusions.tex, report/README.md i report/defense.md.
- results/tables/{baseline_summary,baseline_paired,sensitivity_summary,sensitivity_paired}.csv.
- results/figures/{cost_fill_rate,cost_components,cost_boxplot,demand_forecast,inventory,waste,sku_fill_rate,sensitivity}.png.
- specification/status/C.md.

## Walidacja

- .\.venv\Scripts\python.exe -B run.py --mode sensitivity zakończyło się kodem 0.
- .\.venv\Scripts\python.exe -B -m analysis.visualizations zakończyło się kodem 0. Sprawdzono oba manifesty, hash, kompletność, schematy, klucze, kalendarz, CRN, terminy dostaw, ciągłość i bilanse oraz kosztowe uzgodnienie SKU i portfela. Tabele mają po 30 obserwacji na grupę i odpowiednio 1430, 234, 3432 i 234 wiersze.
- .\.venv\Scripts\python.exe -B -m pytest -q -p no:cacheprovider zaliczyło 11 z 11 testów. Dodatkowa kontrola z wejścia standardowego sprawdziła ręczny przykład 95% CI t oraz brak CI dla jednej obserwacji, cztery tabele, osiem PNG i odwołania LaTeX do sekcji oraz grafik. Obejrzano osiem wykresów.
- Brak lokalnych poleceń latexmk, pdflatex, lualatex i tectonic. Źródła i instrukcję kompilacji dostarczono. PDF, rzeczywista paginacja, skład wzorów i czytelność diagramów na stronach wymagają kontroli po kompilacji. Zakres UML/BPMN nadal wymaga potwierdzenia u prowadzącego. Dane tytułowe są do uzupełnienia.

## Przekazanie

Można commitować wskazane źródła i agregaty jako feat: analyze FreshStock scenarios and document results. W katalogu głównym wykonaj git add -- analysis/ report/main.tex report/sections/ report/README.md report/defense.md results/tables/ results/figures/ specification/status/C.md, sprawdź git diff --cached --name-only, następnie zatwierdź tylko zamierzony zakres. Surowe wyniki pozostają lokalnie. Skompiluj raport zgodnie z report/README.md w środowisku z LaTeX-em i sprawdź wszystkie strony.

Agent A może zintegrować tryb plots przez analysis.visualizations.generate_plots(full_dir, sensitivity_dir, output_dir). Funkcja zapisuje tables/ i figures/ pod output_dir. Może pracować niezależnie od kompilacji. Agent D z prompts/07_D_final_review.md czeka na stabilny commit zakresu C oraz zakończenie integracji A, jeżeli ma ją objąć recenzją. Kontrola PDF przez D zależy od dostępności kompilacji.
