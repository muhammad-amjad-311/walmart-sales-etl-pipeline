# Walmart Sales ETL Pipeline

## Project Overview
This project implements an end-to-end ETL (Extract, Transform, Load) pipeline using Python, Pandas, and PostgreSQL.

The pipeline extracts Walmart sales data from a CSV file, performs data transformation, and loads the processed records into a PostgreSQL database.

## Technologies Used
- Python
- Pandas
- PostgreSQL
- Psycopg 3
- SQL
- Git & GitHub

## Project Architecture

CSV Dataset → Python & Pandas → Data Transformation → PostgreSQL

## Project Structure

```text
sales-data-pipeline/
│
├── data/
│   └── Walmart_Sales.csv
│
├── sql/
│   └── create_table.sql
│
├── src/
│   ├── inspect_data.py
│   └── load_data.py
│
├── .gitignore
├── README.md
└── pipeline.log
```

## ETL Process

### 1. Extract
- Read sales data from a CSV file using Pandas.
- Inspect the dataset and its structure.

### 2. Transform
- Convert date values into the appropriate date format.
- Inspect missing values and duplicate records.
- Perform data validation and transformation.

### 3. Load
- Connect Python to PostgreSQL using Psycopg.
- Use PostgreSQL COPY command for bulk data loading.
- Load processed records into the `walmart_sales` table.

### 4. Error Handling & Logging
- Implement exception handling using try-except.
- Record pipeline activities using Python logging.
- Maintain execution logs in `pipeline.log`.

### 5. Data Validation
- Validate loaded records using SQL queries.
- Verify record counts and check data quality.

## Database Configuration

Database: `sales_pipeline`

Table: `walmart_sales`

The database table is created using the SQL script available in the `sql` directory.

## How to Run the Project

1. Clone the repository:

```bash
git clone https://github.com/muhammad-amjad-311/walmart-sales-etl-pipeline.git
```

2. Navigate to the project directory:

```bash
cd walmart-sales-etl-pipeline
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate the environment (Windows):

```powershell
.\venv\Scripts\Activate.ps1
```

5. Install required libraries:

```bash
pip install pandas "psycopg[binary]"
```

6. Create a PostgreSQL database named `sales_pipeline` and execute `sql/create_table.sql`.

7. Place `Walmart_Sales.csv` inside the `data` directory.

8. Configure your PostgreSQL connection credentials in `src/load_data.py`.

9. Run the ETL pipeline:

```bash
python src/load_data.py
```

## Results

- Successfully processed and loaded 6,435 records.
- Data stored in PostgreSQL.
- Implemented error handling and logging.
- Verified loaded records using SQL queries.

## Future Improvements

- Docker integration
- Apache Airflow scheduling
- API-based data extraction
- Incremental data loading

## Author

Muhammad Amjad

GitHub: https://github.com/muhammad-amjad-311