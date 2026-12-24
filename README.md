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
- Docker
- Docker Compose
- Git & GitHub

## Project Architecture

CSV Dataset → Python & Pandas → Data Transformation → PostgreSQL

## Project Structure

```text
sales-data-pipeline/
│
├── data/
├── sql/
│   └── create_table.sql
├── src/
│   ├── inspect_data.py
│   └── load_data.py
├── .gitignore
├── Dockerfile
├── compose.yaml
├── requirements.txt
└── README.md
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

## Run Locally

1. Clone the repository:

```bash
git clone https://github.com/muhammad-amjad-311/walmart-sales-etl-pipeline.git
```

2. Navigate to the project directory:

```bash
cd walmart-sales-etl-pipeline
```

3. Create and activate a virtual environment:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

4. Install dependencies:

```bash
pip install -r requirements.txt
```

5. Create a PostgreSQL database named `sales_pipeline` and execute `sql/create_table.sql`.

6. Place `Walmart_Sales.csv` inside the `data` directory.

7. Configure database environment variables in PowerShell:

```powershell
$env:DB_HOST="YOUR_POSTGRES_HOST"
$env:DB_PASSWORD="YOUR_POSTGRES_PASSWORD"
```

8. Run the pipeline:

```bash
python src/load_data.py
```

## Run with Docker

Make sure Docker Desktop is installed and running.

### Configure Environment Variables

Set your PostgreSQL connection details in PowerShell:

```powershell
$env:DB_HOST="YOUR_POSTGRES_HOST"
$env:DB_PASSWORD="YOUR_POSTGRES_PASSWORD"
```

### Run the ETL Pipeline

```bash
docker compose run --build --rm walmart-etl
```

Docker Compose builds the image and runs the ETL container.

Expected output:

```text
Total Records: 6435
Data Loaded Successfully!
```

### Docker Files

- `Dockerfile` - Defines the Python environment and ETL application.
- `compose.yaml` - Configures the ETL service.
- `requirements.txt` - Lists Python dependencies.

**Note:** Keep database credentials private. Never upload passwords to GitHub.

## Results

- Successfully processed and loaded 6,435 records.
- Data stored in PostgreSQL.
- Implemented error handling and logging.
- Verified loaded records using SQL queries.
- Successfully containerized the ETL pipeline using Docker.

## Future Improvements

- Apache Airflow for pipeline scheduling and orchestration.

## Author

Muhammad Amjad

GitHub: https://github.com/muhammad-amjad-311
