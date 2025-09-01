import main
import pandas as pd

# Testar att API-funktionen returnerar en dict med förväntade nycklar
def test_fetch_api_returns_dict():
    data = main.fetch_latest()
    assert isinstance(data, dict)
    assert "base" in data
    assert "date" in data
    assert "rates" in data

# Testar att json_to_df returnerar en DataFrame med rätt struktur
def test_json_to_df_structure():
    sample = {"base": "SEK", "date": "2025-09-01", "rates": {"EUR": 0.09, "USD": 0.1}}
    df = main.json_to_df(sample)
    assert isinstance(df, pd.DataFrame)
    assert set(df.columns) == {"datum", "base", "valuta", "kurs"}
    assert len(df) == 2
