"""Run the SQL analysis on CMS hospital data for Minnesota, Wisconsin and Illinois."""
from pathlib import Path
import re

import duckdb
import pandas as pd

ROOT = Path(__file__).parent
RAW = ROOT / "data" / "raw"
SQL = ROOT / "sql"
OUT = ROOT / "outputs"


def snake(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")


def connect() -> duckdb.DuckDBPyConnection:
    con = duckdb.connect()
    gen = pd.read_csv(RAW / "hospital_general_info.csv", dtype=str)
    hrrp = pd.read_csv(RAW / "hrrp_fy2026.csv", dtype=str)
    gen.columns = [snake(c) for c in gen.columns]
    hrrp.columns = [snake(c) for c in hrrp.columns]
    con.register("gen_df", gen)
    con.register("hrrp_df", hrrp)
    con.execute("CREATE TABLE gen_raw AS SELECT * FROM gen_df")
    con.execute("CREATE TABLE hrrp_raw AS SELECT * FROM hrrp_df")
    return con


def run_file(con, path: Path) -> pd.DataFrame | None:
    statements = [s.strip() for s in path.read_text().split(";") if s.strip()]
    result = None
    for stmt in statements:
        body = "\n".join(l for l in stmt.splitlines() if not l.strip().startswith("--")).strip()
        if not body:
            continue
        cur = con.execute(stmt)
        if body.upper().startswith(("SELECT", "WITH")):
            result = cur.df()
    return result


def main() -> None:
    OUT.mkdir(exist_ok=True)
    con = connect()
    for path in sorted(SQL.glob("*.sql")):
        df = run_file(con, path)
        if df is not None:
            df.to_csv(OUT / f"{path.stem}.csv", index=False)
            print(f"\n== {path.stem} ==")
            print(df.head(15).to_string(index=False))
    con.execute("SELECT * FROM targets ORDER BY excess_rank").df().to_csv(OUT / "all_hospital_targets.csv", index=False)


if __name__ == "__main__":
    main()
