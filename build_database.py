import requests
import pandas as pd
import sqlite3
import os
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("EIA_API_KEY")

def fetch_eia_series(series_id, series_name, start_date="2021-01-01", route="petroleum/stoc/wstk/data/"):
    url = f"https://api.eia.gov/v2/{route}"
    params = {
        "api_key": API_KEY,
        "frequency": "weekly",
        "data[0]": "value",
        "facets[series][]": series_id,
        "start": start_date,
        "sort[0][column]": "period",
        "sort[0][direction]": "desc",
        "length": 5000
    }
    response = requests.get(url, params=params)
    response.raise_for_status()
    data = response.json()["response"]["data"]
    df = pd.DataFrame(data)[["period", "value"]]
    df = df.rename(columns={"period": "week_date", "value": series_name})
    df["week_date"] = pd.to_datetime(df["week_date"])
    df[series_name] = df[series_name].astype(float)
    return df


def build_database(db_path="eia_petroleum.db"):
    series_config = [
        ("WCESTUS1", "crude_oil_stocks", "petroleum/stoc/wstk/data/"),
        ("WGTSTUS1", "gasoline_stocks", "petroleum/stoc/wstk/data/"),
        ("WDISTUS1", "distillate_stocks", "petroleum/stoc/wstk/data/"),
        ("WPULEUS3", "refinery_utilization", "petroleum/sum/sndw/data/"),
    ]

    merged_df = None
    for series_id, series_name, route in series_config:
        df = fetch_eia_series(series_id, series_name, route=route)
        merged_df = df if merged_df is None else merged_df.merge(df, on="week_date", how="outer")

    merged_df = merged_df.sort_values("week_date").reset_index(drop=True)

    conn = sqlite3.connect(db_path)
    merged_df.to_sql("petroleum_stocks", conn, if_exists="replace", index=False)
    conn.close()

    return merged_df


if __name__ == "__main__":
    if not API_KEY:
        raise SystemExit("EIA_API_KEY not found. Check your .env file.")

    result_df = build_database()
    print(f"Wrote {len(result_df)} rows to eia_petroleum.db (table: petroleum_stocks)")
    print(result_df.head())