import sqlite3
import pandas as pd

# =========================
# File Paths
# =========================
CSV_PATH = "data/processed/sales_2026-07-29_clean.csv"
DB_PATH = "database/enterprise.db"

# =========================
# Read Clean Dataset
# =========================
df = pd.read_csv(CSV_PATH)
print(f"Rows: {len(df)}")
print(f"Columns: {list(df.columns)}")

# =========================
# Connect to SQLite
# =========================
conn = sqlite3.connect(DB_PATH)

# =========================
# Check Existing Rows
# =========================
cursor = conn.cursor()
cursor.execute("SELECT COUNT(*) FROM sales;")
before_count = cursor.fetchone()[0]
print(f"Rows before import: {before_count}")

# =========================
# Import Clean Dataset
# =========================
df.to_sql(
    "sales",
    conn,
    if_exists="append",         #將 7/29 Dataset 加到現有 sales Table
    index=False
)

# =========================
# Validation
# =========================
cursor.execute("SELECT COUNT(*) FROM sales;")
after_count = cursor.fetchone()[0]
print(f"Rows after import: {after_count}")

# =========================
# Close Connection
# =========================
conn.close()