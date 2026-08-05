# EIA Weekly Petroleum Inventory Analysis

A small SQL project analyzing U.S. weekly petroleum inventory data from the EIA 
(Energy Information Administration) API. Built to complement a separate Python 
project analyzing crack spreads — this project looks at the inventory side of the 
crude-to-refined-products relationship, while the crack spread project looks at 
the price side.

## Data

Pulled from the EIA API (`petroleum/stoc/wstk` and `petroleum/sum/sndw` routes), 
covering weekly data from 2021 to present:

- Crude oil stocks (commercial, excluding SPR)
- Total gasoline stocks
- Distillate (heating oil) stocks
- U.S. refinery utilization rate

All inventory values are in thousand barrels (MBBL), per EIA convention. "Stocks" 
here means inventory levels, not equities.

## Files

- `build_database.py` — pulls data from the EIA API and builds `eia_petroleum.db` 
  (SQLite)
- `queries.sql` — analytical queries against the database
- `eia_petroleum.db` — the resulting SQLite database

## How to run

1. Add your own EIA API key to a `.env` file: `EIA_API_KEY=your_key_here` 
   (free at https://www.eia.gov/opendata/)
2. Run `python build_database.py` to rebuild the database
3. Open `eia_petroleum.db` in DB Browser for SQLite (or any SQLite client) and run 
   the queries in `queries.sql`

## Example query

The main query joins each week to the prior week (self-join) to calculate 
week-over-week inventory changes for crude, gasoline, and distillate, then flags 
weeks where the inventory pattern *and* refinery utilization both suggest unusually 
heavy or weak refinery throughput — using one standard deviation from the average 
utilization (89.9% ± 4.64) as the threshold.
