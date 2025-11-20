import pandas as pd
import sqlite3

# File paths
csv_file = "covid_19_clean_complete.csv"
db_file = "simple_etl.db"
table_name = "cleaned_data"

# STEP 1: Extract (read CSV)
df = pd.read_csv(csv_file)
print(f"Rows read: {len(df)}")

# STEP 2: Transform (simple clean) drop rows with missing 'id'
if "id" in df.columns:
    before = len(df)
    df = df.dropna(subset=["id"])
    print(f"Dropped {before - len(df)} rows missing 'id'")

# STEP 3: Load (write to SQLite)
conn = sqlite3.connect(db_file)
df.to_sql(table_name, conn, if_exists="replace", index=False)
print(f"Data loaded to table '{table_name}' in database '{db_file}'")

# Check top 5 rows in DB
print("Sample data from DB:")
for row in conn.execute(f"SELECT * FROM {table_name} LIMIT 5;"):
    print(row)

conn.close()
