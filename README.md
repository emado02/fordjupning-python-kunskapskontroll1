Valutor API-projekt

Detta projekt är en del av **Kunskapskontroll 1** i kursen *Fördjupad i Python*.  
Syftet är att hämta valutakurser via ett API och spara dem i en SQL Server-databas, med loggning, enhetstester och schemalagd körning.



 Innehåll
- **API**: [Frankfurter](https://www.frankfurter.app/) för valutakurser (SEK → EUR, USD, NOK).
- **main.py**: Innehåller funktionerna `fetch_latest`, `json_to_df`.
- **run.py**: Kör programmet (API → DataFrame → SQL Server + Logging).
- **test_main.py**: Enhetstester med `pytest`.
- **logs/app.log**: Loggfil för körningar och eventuella fel.
- **run_task.bat**: Används för manuell körning eller via Task Scheduler.

---

 Användning
1. Installera beroenden:
   ```bash
   pip install -r requirements.txt

Kör programmet
python run.py


Kör tester
pytest -q

Schemalägg körning: Lägg till run_task.bat i Windows Task Scheduler.

Exempel på logg
2025-09-01 17:52:22 | INFO | ✅ Programmet har körts och sparat data i SQL Server