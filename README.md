# NYC Taxi ETL Pipeline (Python, SQL, DuckDB)

A batch ETL pipeline that takes one month of real NYC yellow taxi trips (about 3 million rows), cleans it with Python, loads it into a small DuckDB warehouse and answers 5 business questions with SQL.

**Why I built it:** to practise the core data engineering loop of extract, clean, check, load and analyse on a real, messy public dataset before moving the same ideas to Azure.

## Architecture

```mermaid
flowchart LR
    A[NYC TLC website<br/>Parquet + CSV] -->|extract.py| B[data/raw]
    B -->|transform.py<br/>pandas| C[data/processed<br/>clean Parquet]
    C -->|quality_checks.py| C
    C -->|load.py| D[(DuckDB warehouse<br/>fact_trips + dim_zone)]
    D -->|analyze.py + sql/| E[outputs/*.csv]
```

## Data

- Source: [NYC TLC Trip Record Data](https://www.nyc.gov/site/tlc/about/tlc-trip-record-data.page), Yellow Taxi, January 2024
- Raw size: FILL_IN rows
- Plus the taxi zone lookup table (265 zones), used to turn zone IDs into names

## What the pipeline does

| Step | File | What happens |
|---|---|---|
| Extract | `src/extract.py` | Downloads the raw files, skips anything already downloaded |
| Transform | `src/transform.py` | Removes bad rows (negative fares, zero-distance trips, trips outside the month, impossible durations) and adds columns: duration, hour, weekday, speed, tip % |
| Quality checks | `src/quality_checks.py` | Stops the pipeline if the clean data breaks a rule |
| Load | `src/load.py` | Builds a star schema in DuckDB: `fact_trips` and `dim_zone` |
| Analyze | `src/analyze.py` | Runs each file in `sql/` and saves the answer to `outputs/` |

## Data cleaning results

<!-- Paste the numbers your pipeline printed in step 2 -->
| Rule | Rows removed |
|---|---|
| Pickup outside the month | FILL_IN |
| Distance not between 0 and 100 miles | FILL_IN |
| Fare zero or negative | FILL_IN |
| Total amount zero or negative | FILL_IN |
| Trip shorter than 1 min or longer than 3 hours | FILL_IN |
| **Rows kept** | **FILL_IN (FILL_IN %)** |

## Key findings

<!-- Write one plain sentence per question, using numbers from outputs/. Keep each under 25 words. -->
1. **Busiest hours:** FILL_IN
2. **Top revenue zones:** FILL_IN
3. **Airport vs other trips:** FILL_IN
4. **Payment mix:** FILL_IN
5. **Daily trend:** FILL_IN

## How to run it

Needs Python 3.11 or newer.

```bash
git clone git@github.com:Ravikanth483/nyc-taxi-etl-pipeline.git
cd nyc-taxi-etl-pipeline
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python3 pipeline.py
```

To process another month, change `MONTH` in `src/config.py`.

## Project structure

```
nyc-taxi-etl-pipeline/
├── pipeline.py            runs all 5 steps in order
├── src/
│   ├── config.py          month, URLs, file paths
│   ├── extract.py
│   ├── transform.py
│   ├── quality_checks.py
│   ├── load.py
│   └── analyze.py
├── sql/                   one file per business question
├── outputs/               answers as CSV (committed)
├── data/                  raw and clean files (not committed, rebuilt by the pipeline)
└── warehouse/             DuckDB file (not committed)
```

## What I learned

<!-- 3 honest bullets. Recruiters read this. Example: "Real data is messy: X% of rows had ..." -->
- FILL_IN
- FILL_IN
- FILL_IN

## Next steps

- Move the raw and clean layers to Azure Data Lake Storage (Project 2)
- Schedule the pipeline with Azure Data Factory
Tested from Mac
