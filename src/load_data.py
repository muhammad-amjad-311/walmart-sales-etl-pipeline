
import pandas as pd
import psycopg
from io import StringIO
import logging
import os

logging.basicConfig(
    filename="pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

try:
    logging.info("ETL Pipeline Started")

    df = pd.read_csv("data/Walmart_Sales.csv")
    logging.info("CSV File Read Successfully")

    df["Date"] = pd.to_datetime(
        df["Date"],
        format="%d-%m-%Y"
    ).dt.date

    logging.info("Data Transformation Completed")

    print("Total Records:", len(df))

    csv_data = StringIO()
    df.to_csv(csv_data, index=False, header=False)
    csv_data.seek(0)

    with psycopg.connect(
        host=os.getenv("DB_HOST", "172.26.182.251"),
        port=5432,
        dbname="sales_pipeline",
        user="postgres",
        password=os.environ["DB_PASSWORD"]
    ) as conn:

        with conn.cursor() as cur:
            cur.execute("TRUNCATE TABLE walmart_sales;")

            with cur.copy("""
                COPY walmart_sales
                (store, date, weekly_sales, holiday_flag,
                 temperature, fuel_price, cpi, unemployment)
                FROM STDIN WITH (FORMAT CSV)
            """) as copy:
                copy.write(csv_data.getvalue())

    logging.info("Data Loaded Successfully")
    print("Data Loaded Successfully!")

except Exception as e:
    logging.error("ETL Pipeline Failed: %s", e)
    print("ETL Pipeline Failed!")
    print("Error:", e)
