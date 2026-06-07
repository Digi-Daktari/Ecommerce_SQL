import logging
import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine


INDUSTRY = "ecommerce"
LEARNER_SCHEMA = "learner_03"

PROJECT_ROOT = Path(__file__).resolve().parent
DATA_DIR = PROJECT_ROOT / "data"
SQL_DIR = PROJECT_ROOT / "sql"
RAW_DATA_PATH = DATA_DIR / "raw-data.csv"

DATA_DIR.mkdir(exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
)
logger = logging.getLogger("darko")


def get_engine():
    load_dotenv(PROJECT_ROOT / ".env")
    db_url = os.getenv("DB_URL")

    if not db_url:
        raise ValueError("DB_URL is missing. Add your Supabase connection string to .env.")

    return create_engine(db_url, pool_pre_ping=True)
