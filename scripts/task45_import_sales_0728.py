import sqlite3
import pandas as pd

# =========================
# File Paths
# =========================
CSV_PATH = "data/raw/sales_2026-07-28.csv"
DB_PATH = "database/enterprise.db"

# =========================
# Read CSV
# =========================
df = pd.read_csv(CSV_PATH)
print(f"Rows: {len(df)}")
print(f"Columns: {list(df.columns)}")

# =========================
# Connect to SQLite
# =========================
conn = sqlite3.connect(DB_PATH)

# =========================
# Import Data
# =========================
df.to_sql(
    "sales",
    conn,
    if_exists="append",         #把這批資料加入現有的 sales Table
    index=False
)

# =========================
# Validation
# =========================
cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) FROM sales;")
row_count = cursor.fetchone()[0]
print(f"Rows in sales table: {row_count}")

# =========================
# Close Connection
# =========================
conn.close()