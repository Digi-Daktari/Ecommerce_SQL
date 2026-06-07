import re

import pandas as pd
import pytest

import run
from src import eco_runner


def test_load_sql_returns_trimmed_query(tmp_path):
    sql_file = tmp_path / "extract.sql"
    sql_file.write_text("\nselect * from ecommerce.orders;\n", encoding="utf-8")

    query = eco_runner.load_sql(sql_file)

    assert query == "select * from ecommerce.orders;"


def test_load_sql_raises_for_missing_file(tmp_path):
    missing_file = tmp_path / "missing.sql"

    with pytest.raises(FileNotFoundError):
        eco_runner.load_sql(missing_file)


def test_load_sql_raises_for_empty_file(tmp_path):
    sql_file = tmp_path / "empty.sql"
    sql_file.write_text("   \n", encoding="utf-8")

    with pytest.raises(ValueError, match="SQL file is empty"):
        eco_runner.load_sql(sql_file)


def test_save_raw_data_writes_csv(tmp_path):
    df = pd.DataFrame(
        [
            {
                "order_id": 1,
                "customer_id": 10,
                "total_amount": 99.95,
                "seller_store_name": "Demo Store",
            }
        ]
    )
    output_path = tmp_path / "data" / "raw-data.csv"

    saved_path = eco_runner.save_raw_data(df, output_path)
    saved_df = pd.read_csv(saved_path)

    assert saved_path == output_path
    assert saved_path.exists()
    assert saved_df.to_dict("records") == df.to_dict("records")


def test_raw_data_path_matches_readme_deliverable():
    assert eco_runner.RAW_DATA_PATH == eco_runner.PROJECT_ROOT / "data" / "raw-data.csv"


def test_extract_sql_references_all_required_tables():
    query = eco_runner.load_sql().lower()

    for table_name in ("orders", "customers", "products", "sellers", "reviews"):
        assert f"ecommerce.{table_name}" in query


def test_extract_sql_contains_readme_required_analysis():
    query = eco_runner.load_sql().lower()

    assert "with latest_reviews as" in query
    assert "row_number() over" in query
    assert "dense_rank() over" in query
    assert "seller_total_revenue" in query
    assert "category_return_rate" in query
    assert "seller_avg_review_score" in query


def test_extract_sql_selects_one_row_per_order_pattern():
    query = re.sub(r"\s+", " ", eco_runner.load_sql().lower())

    assert "from ecommerce.orders as o" in query
    assert "left join latest_reviews as lr on lr.order_id = o.order_id and lr.review_rank = 1" in query


def test_get_engine_requires_db_url(monkeypatch):
    monkeypatch.delenv("DB_URL", raising=False)
    monkeypatch.setattr(eco_runner, "load_dotenv", lambda *_args, **_kwargs: None)

    with pytest.raises(ValueError, match="DB_URL is missing"):
        eco_runner.get_engine()


def test_main_extracts_and_saves_data(monkeypatch, tmp_path, capsys):
    sample_df = pd.DataFrame(
        [
            {"order_id": 1, "total_amount": 25.00},
            {"order_id": 2, "total_amount": 40.50},
        ]
    )
    output_path = tmp_path / "raw-data.csv"
    original_save_raw_data = eco_runner.save_raw_data

    monkeypatch.setattr(eco_runner, "extract_raw_data", lambda: sample_df)
    monkeypatch.setattr(
        eco_runner,
        "save_raw_data",
        lambda df: original_save_raw_data(df, output_path),
    )

    eco_runner.main()

    captured = capsys.readouterr()
    assert "Starting ecommerce raw data extract" in captured.out
    assert "Saved 2 rows" in captured.out
    assert output_path.exists()


def test_run_py_calls_eco_runner_main():
    assert run.main is eco_runner.main
