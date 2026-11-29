# Kontrakt danych v1

CSV UTF-8, separator przecinek, kropka dziesiętna, ISO YYYY-MM-DD, nazwy techniczne EN. Ilości int (z wyjątkiem prognoz i projekcji), koszty float PLN bez przedwczesnego zaokrąglania, NaN jako puste pole. `condition_id` = BASE/A1..A5, `scenario_id` = S0..S4, `seed` int, `day` int (-28..364, historia od -112), `sku` P01..P12; phase=history/warmup/measurement. Klucze unikatowe. Pliki dla full i sensitivity osobno; mode i config hash w manifest.json. Quick nigdy nie zasila raportu końcowego.

| Plik | Klucz | Kolumny obowiązkowe |
|---|---|---|
| config/products.csv | sku | sku,name,base_demand,shelf_life_min,shelf_life_max,lead_time_days,unit_cost,supplier_id,season_amplitude,season_peak_day |
| config/suppliers.csv | supplier_id | supplier_id,name |
| demand.csv | condition_id,seed,day,sku | condition_id,seed,day,date,phase,sku,demand |
| potential_supply.csv (lokalne wejście silnika) | condition_id,seed,order_day,sku | condition_id,seed,order_day,sku,shelf_life_days |
| purchase_orders.csv | condition_id,scenario_id,seed,order_id | condition_id,scenario_id,seed,order_id,sku,order_day,due_day,ordered_units,received_day (puste gdy w drodze) |
| inventory_batches.csv | condition_id,scenario_id,seed,batch_id | condition_id,scenario_id,seed,batch_id,sku,arrival_day,expiry_day,initial_units,order_id (puste dla startowej) |
| daily_inventory.csv | condition_id,scenario_id,seed,day,sku | condition_id,scenario_id,seed,day,date,phase,sku,unit_cost,opening_inventory,demand,forecast_1d,sales,lost_sales,expired_units,received_units,ordered_units,closing_inventory,in_transit_units,at_risk_batches,at_risk_units,at_risk_value,holding_cost,waste_cost,ordering_cost,shortage_cost,total_cost |
| simulation_results.csv | condition_id,scenario_id,seed,scope,sku | condition_id,scenario_id,seed,scope,sku,fill_rate_pct,stockout_rate_pct,waste_rate_pct,lost_sales,expired_units,average_inventory,inventory_turnover,order_count,opening_inventory,received_units,ending_inventory,ending_inventory_value,ending_in_transit_units,ending_in_transit_value,mae,wape_pct,bias_pct,holding_cost,waste_cost,ordering_cost,shortage_cost,total_cost |

`scope=portfolio` -> sku=ALL; `scope=sku` -> sku konkretne. Daily: forecast_1d to prognoza dla dnia z wieczoru poprzedniego, at_risk_* tylko S4 (w pozostałych puste), in_transit po nowym zamówieniu. Opening przed wycofaniem. Initial batch arrival_day=-28, oznacz order_id pusty; nie licz jako received w bilansie. Alert może mieć ułamkową prognozowaną liczbę zagrożonych sztuk. `simulation_results` dotyczy tylko pomiaru; agregacja wg metodyki. Procenty w skali 0–100; różnice w p.p.; Bias może być ujemny. A generuje ww. pliki w folderze trybu (generate w data/synthetic/ lub osobnym katalogu generate); C tylko odczytuje i zapisuje zagregowane tabele, wykresy. D może odtworzyć do innej ścieżki. 

## Manifest i interfejs między modułami
`manifest.json`: schema_version, mode, condition_ids, scenario_ids, seeds, history_days,warmup_days,measurement_days,config_sha256 (hash plików config), runtime_seconds, python_version, package_versions, row_counts, completed (true tylko po poprawnym zapisie). Zapis wyników bez mieszania trybów. A udostępnia funkcję uruchamiania wybranych warunków/scenariuszy i seedów (np. `src.experiments.run_experiments(config_dir, output_dir, conditions, scenario_ids, seeds, measurement_days)`) i dokumentuje rzeczywisty podpis w README; C nie zmienia kontraktu bez zgody. W analysis C udostępnia `generate_plots(full_dir, sensitivity_dir, output_dir)` lub uzgodniony równoważny interfejs. Przed integracją potwierdzić kontrakt na małym zbiorze quick. Różnice względem kontraktu wymagają jawnej decyzji i aktualizacji dokumentacji.
