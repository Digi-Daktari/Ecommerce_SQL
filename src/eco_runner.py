from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, text


PROJECT_ROOT = Path(__file__).resolve().parents[1]
SQL_PATH = PROJECT_ROOT / "sql" / "eco-exract.sql"
DATA_DIR = PROJECT_ROOT / "data"
RAW_DATA_PATH = DATA_DIR / "raw-data.csv"


def load_sql(sql_path: Path = SQL_PATH) -> str:
    """Read the ecommerce extract query from disk."""
    if not sql_path.exists():
        raise FileNotFoundError(f"SQL file not found: {sql_path}")

    query = sql_path.read_text(encoding="utf-8").strip()
    if not query:
        raise ValueError(f"SQL file is empty: {sql_path}")

    return query


def get_engine():
    """Create a SQLAlchemy engine from the DB_URL in .env."""
    load_dotenv(PROJECT_ROOT / ".env")

    import os

    db_url = os.getenv("DB_URL")
    if not db_url:
        raise ValueError("DB_URL is missing. Add your Supabase connection string to .env.")

    return create_engine(db_url, pool_pre_ping=True)


def extract_raw_data() -> pd.DataFrame:
    """Run the ecommerce SQL extract and return the result as a DataFrame."""
    query = load_sql()
    engine = get_engine()

    with engine.connect() as connection:
        return pd.read_sql_query(text(query), connection)


def save_raw_data(df: pd.DataFrame, output_path: Path = RAW_DATA_PATH) -> Path:
    """Save the raw ecommerce extract as a CSV file."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_path, index=False)
    return output_path


def main() -> None:
    print("Starting ecommerce raw data extract...")
    raw_data = extract_raw_data()
    output_path = save_raw_data(raw_data)
    print(f"Saved {len(raw_data):,} rows to {output_path}")


if __name__ == "__main__":
    main()
