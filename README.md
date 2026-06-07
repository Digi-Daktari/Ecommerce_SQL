# Ecommerce SQL Data Extract Project

## Project Overview

This project demonstrates how to use SQL and Python to extract, join, and prepare ecommerce data for downstream analytics and ETL workflows.

The goal of the project is to produce a clean raw data extract from a relational ecommerce database hosted in Supabase. The final output combines order, customer, product, seller, and review information into one flat CSV file that can be used for revenue forecasting, customer segmentation, and business performance analysis.

## Business Scenario

ShopStream Global, an ecommerce company, needs a consolidated raw data extract for its analytics team. As the data analyst, my task was to query multiple tables from the `ecommerce` schema, combine them into a single dataset, and export the results for future ETL and reporting work.

## Objectives

- Connect to a Supabase PostgreSQL database using Python
- Query ecommerce tables from the `ecommerce` schema
- Build a five-table SQL join across orders, customers, products, sellers, and reviews
- Use SQL aggregations to calculate business metrics
- Apply advanced SQL techniques including CTEs and window functions
- Export the final dataset to `data/raw-data.csv`

## Tools & Technologies

- Python
- PostgreSQL / Supabase
- SQLAlchemy
- Pandas
- python-dotenv
- Pytest
- Git / GitHub

## Database Tables Used

The extract uses the following tables from the `ecommerce` schema:

- `orders`
- `customers`
- `products`
- `sellers`
- `reviews`

## Key SQL Features

This project includes:

- Multi-table joins
- Common Table Expressions
- Window functions
- Revenue aggregation by seller
- Product category return rate analysis
- Average review score by seller
- Customer spend ranking

## Project Structure

```text
Ecommerce_SQL/
|-- data/
|   `-- raw-data.csv
|-- sql/
|   `-- eco-exract.sql
|-- src/
|   `-- eco_runner.py
|-- tests/
|   `-- eco_test.py
|-- run.py
|-- requirements.txt
|-- .env.example
`-- README.md
```

## How It Works

The project runs through `run.py`, which calls the main extraction logic in `src/eco_runner.py`.

The workflow is:

1. Load the database connection string from `.env`
2. Read the SQL query from `sql/eco-extract.sql`
3. Connect to the Supabase PostgreSQL database
4. Execute the ecommerce extract query
5. Load the result into a Pandas DataFrame
6. Save the final output as `data/raw-data.csv`

## How to Run the Project

### 1. Clone the repository

```bash
git clone https://github.com/Digi-Daktari/Ecommerce_SQL.git
cd Ecommerce_SQL
```

### 2. Create and activate a virtual environment

```bash
python -m venv eco-extract-env
```

On Windows PowerShell:

```bash
eco-extract-env\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create a `.env` file

Create a `.env` file in the project root and add your Supabase connection string:

```env
DB_URL=your_database_connection_string_here
```

### 5. Run the extract

```bash
python run.py
```

Expected output:

```text
Starting ecommerce raw data extract...
Saved 50,000 rows to C:\Ecommerce_SQL\data\raw-data.csv
```

## Final Output

The project generates:

```text
data/raw-data.csv
```

The final CSV contains one row per order, enriched with customer details, product information, seller attributes, review data, and calculated business metrics.

## Testing

This project includes tests for:

- SQL file loading
- Missing or empty SQL file handling
- CSV export logic
- Required ecommerce table references
- Required SQL analysis patterns
- Main runner behavior

Run tests with:

```bash
pytest tests
```

## Skills Demonstrated

- Writing production-style SQL queries
- Joining normalized relational tables into an analytics-ready dataset
- Using CTEs and window functions for business analysis
- Building a repeatable Python data extraction workflow
- Managing environment variables securely
- Organizing a data project for readability and reuse
- Writing tests for data pipeline components

## Project Status

Completed core extract workflow. The project successfully generates a 50,000-row ecommerce raw data file for future ETL, analytics, and reporting tasks.

## Author

**Alphonce Daktari**  
Data Analytics / SQL / Python
