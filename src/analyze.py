"""Step 5 - ANALYZE: run every .sql file in the sql/ folder, print the answer, save it as CSV."""
import duckdb

from src import config


def run():
    print("[5/5] Analyze")
    config.OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    con = duckdb.connect(str(config.DB_PATH), read_only=True)

    for sql_file in sorted(config.SQL_DIR.glob("*.sql")):
        result = con.execute(sql_file.read_text()).df()
        out = config.OUTPUT_DIR / (sql_file.stem + ".csv")
        result.to_csv(out, index=False)
        print(f"\n--- {sql_file.stem} ---")
        print(result.head(10).to_string(index=False))
    con.close()
    print(f"\nAll answers saved in {config.OUTPUT_DIR.name}/")


if __name__ == "__main__":
    run()
