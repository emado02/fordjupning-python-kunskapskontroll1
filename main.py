import requests
import pandas as pd

# Funktion som hämtar data från API
def fetch_latest():
    url = "https://api.frankfurter.app/latest"
    params = {"base": "SEK", "symbols": "EUR,USD,NOK"}
    response = requests.get(url, params=params)
    response.raise_for_status()
    return response.json()

# Funktion som konverterar JSON till DataFrame
def json_to_df(data: dict) -> pd.DataFrame:
    base = data["base"]
    date = data["date"]
    rates = data["rates"]
    rows = [{"datum": date, "base": base, "valuta": k, "kurs": v} for k, v in rates.items()]
    return pd.DataFrame(rows, columns=["datum", "base", "valuta", "kurs"])
