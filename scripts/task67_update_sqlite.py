from pathlib import Path
import sqlite3
import pandas as pd
import sys

# =========================
# 命令列參數
# =========================
if len(sys.argv) != 2:
    print(
        "Usage:"
        "python scripts/task67_update_sqlite.py "
        "YYYY-MM-DD"
    )
    print(
        "Example:"
        "python scripts/task67_update_sqlite.py "
        "2026-08-01"
    )
    sys.exit(1)
SALES_DATE = sys.argv[1]

# =========================
# 基本設定
# =========================
CSV_DIR = Path("data/processed")
CSV_FILE = (
    CSV_DIR /
    f"sales_{SALES_DATE}.csv"
)
DB_FILE = Path(
    "database/enterprise_9.db"
)
EXPECTED_DAILY_ROWS = 3000

# =========================
# 確認 CSV
# =========================
if not CSV_FILE.exists():
    print(
        f"[ERROR] CSV file not found: {CSV_FILE}"
    )
    sys.exit(1)

# =========================
# 讀取 CSV
# =========================
df = pd.read_csv(CSV_FILE)
print("\n===== Automated SQLite Update =====")
print(f"Sales Date : {SALES_DATE}")
print(f"CSV File   : {CSV_FILE}")
print(f"CSV Rows   : {len(df):,}")

# =========================
# CSV Validation
# =========================
required_columns = [
    "OrderID",
    "OrderDate",
    "Store",
    "Product",
    "Category",
    "Quantity",
    "UnitPrice",
    "SalesAmount"
]
columns_check = (
    list(df.columns) == required_columns
)
rows_check = (
    len(df) == EXPECTED_DAILY_ROWS
)
date_check = (
    df["OrderDate"]
    .astype(str)
    .eq(SALES_DATE)
    .all()
)
duplicate_check = (
    df["OrderID"]
    .duplicated()
    .sum()
    == 0
)
sales_amount_check = (
    df["SalesAmount"]
    ==
    df["Quantity"] * df["UnitPrice"]
).all()
print("\n===== CSV Validation =====")
print(
    f"Columns Check       : "
    f"{columns_check}"
)
print(
    f"Rows Check          : "
    f"{rows_check}"
)
print(
    f"OrderDate Check     : "
    f"{date_check}"
)
print(
    f"Duplicate OrderID   : "
    f"{duplicate_check}"
)
print(
    f"SalesAmount Check   : "
    f"{sales_amount_check}"
)

# =========================
# Validation Gate
# =========================
csv_validation_pass = (
    columns_check
    and rows_check
    and date_check
    and duplicate_check
    and sales_amount_check
)
if not csv_validation_pass:
    print("CSV Validation: FAIL")
    print("SQLite Update Cancelled.")
    sys.exit(1)
print("CSV Validation: PASS")

# =========================
# SQLite Connection
# =========================
if not DB_FILE.exists():
    print(
        f"[ERROR] Database not found: {DB_FILE}"
    )
    sys.exit(1)
conn = sqlite3.connect(DB_FILE)

# =========================
# 確認是否已匯入，避免資料重複
# =========================
existing_count = pd.read_sql_query(
    """
    SELECT COUNT(*)
    FROM sales
    WHERE OrderDate = ?
    """,
    conn,
    params=(SALES_DATE,)
).iloc[0, 0]
if existing_count > 0:
    print(
        f"[SKIP] {SALES_DATE} already exists "
        f"in SQLite: {existing_count:,} rows"
    )
    conn.close()
    sys.exit(0)

# =========================
# Append to SQLite
# =========================
df.to_sql(
    "sales",
    conn,
    if_exists="append",         #append 的意思是既有資料+新資料
    index=False
)
print(
    f"[INSERT] {len(df):,} rows added to SQLite"
)

# =========================
# Database Validation
# =========================
database_count = pd.read_sql_query(
    """
    SELECT COUNT(*)
    FROM sales
    """,
    conn
).iloc[0, 0]

daily_database_count = pd.read_sql_query(
    """
    SELECT COUNT(*)
    FROM sales
    WHERE OrderDate = ?
    """,
    conn,
    params=(SALES_DATE,)
).iloc[0, 0]

duplicate_order_ids = pd.read_sql_query(
    """
    SELECT
        COUNT(*) - COUNT(DISTINCT OrderID)
    FROM sales
    """,
    conn
).iloc[0, 0]
conn.close()      # 關閉連線

# =========================
# Final Result
# =========================
print("\n===== Database Validation =====")
print(
    f"Daily Rows in SQLite : "
    f"{daily_database_count:,}"
)
print(
    f"Total Rows in SQLite : "
    f"{database_count:,}"
)
print(
    f"Duplicate OrderID    : "
    f"{duplicate_order_ids}"
)
database_validation_pass = (
    daily_database_count == EXPECTED_DAILY_ROWS
    and duplicate_order_ids == 0
)

if database_validation_pass:
    print("Database Validation: PASS")
    print("SQLite Update: SUCCESS")
else:
    print("Database Validation: FAIL")
    sys.exit(1)