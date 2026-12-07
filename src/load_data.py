import pandas as pd
import mysql.connector
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

Project_path = Path(__file__).resolve().parent.parent
Data_path = Project_path / "data"

connection = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT", 3306)),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD", ""),
    database=os.getenv("DB_NAME")
)

tables = [
    "customers",
    "products",
    "stores",
    "marketing_campaigns",
    "orders",
    "order_items"
]

try:
    cursor = connection.cursor()

    for table in tables:
        file_path = Data_path / f"{table}.csv"

        # Read the CSV file
        df = pd.read_csv(file_path)

        # Build the INSERT statement using the CSV columns
        columns = list(df.columns)
        column_names = ", ".join(f"`{column}`" for column in columns)
        placeholders = ", ".join(["%s"] * len(columns))

        sql = (
            f"INSERT INTO `{table}` ({column_names}) "
            f"VALUES ({placeholders})"
        )
         # Convert values into types accepted by MySQL Connector
        rows = []
        for record in df.itertuples(index=False, name=None):
            cleaned_record = tuple(
                None if pd.isna(value)
                else value.item() if hasattr(value, "item")
                else value
                for value in record
            )
            rows.append(cleaned_record)

        # Insert all records from this CSV
        cursor.executemany(sql, rows)
        connection.commit()

        print(f"Loaded {cursor.rowcount:,} rows into {table}")

    print("\nSUCCESS: All six datasets loaded into MariaDB!")

except Exception as error:
    connection.rollback()
    print("\nAn error occurred:", error)
    print("Check the error before trying again.")

finally:
    cursor.close()
    connection.close()


