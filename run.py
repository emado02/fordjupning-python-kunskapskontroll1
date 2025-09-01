import pyodbc
import logging, os
from main import fetch_latest, json_to_df

# 1) Hämta data och konvertera till DataFrame
data = fetch_latest()
df = json_to_df(data)
print(df)

# 2) Anslutning till SQL Server
server   = r"localhost"
database = "Valutor"
driver   = "ODBC Driver 17 for SQL Server"

conn_str = (
    f"DRIVER={{{driver}}};"
    f"SERVER={server};DATABASE={database};"
    "Trusted_Connection=Yes;"
)

cn = pyodbc.connect(conn_str)
cur = cn.cursor()

merge_sql = """
MERGE dbo.exchange_rates AS target
USING (SELECT ? AS datum, ? AS base, ? AS valuta, ? AS kurs) AS source
ON (target.datum = source.datum AND target.base = source.base AND target.valuta = source.valuta)
WHEN MATCHED THEN
    UPDATE SET target.kurs = source.kurs
WHEN NOT MATCHED THEN
    INSERT (datum, base, valuta, kurs)
    VALUES (source.datum, source.base, source.valuta, source.kurs);
"""

for row in df.itertuples(index=False):
    cur.execute(merge_sql, row.datum, row.base, row.valuta, row.kurs)

cn.commit()
cur.close()
cn.close()

print("✅ Data har sparats i tabellen exchange_rates")

# 3) Loggning
os.makedirs("logs", exist_ok=True)
logging.basicConfig(
    filename="logs/app.log",
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s",
    encoding="utf-8"
)
logging.info("✅ Programmet är klart och skrev data till SQL Server")
