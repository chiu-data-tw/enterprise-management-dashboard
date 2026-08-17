import pandas as pd
df = pd.read_csv("data/processed/sales_2026-07-29_Dirty.csv")

# ==========================================================
# 查看資料結構
# ==========================================================
print("\n===== Dataset Information =====")
print(f"Rows    : {df.shape[0]}")
print(f"Columns : {df.shape[1]}")
print("\nColumn Names")
print(df.columns.tolist())
print("\nData Types")
print(df.dtypes)

# ==========================================================
# Data Quality Summary
# ==========================================================
missing_summary = pd.DataFrame({
    "Missing_Count": df.isnull().sum(),      #計算每個欄位有幾個 Missing
    "Missing_Percentage": (                  #計算 Missing 的比例
        df.isnull().sum() / len(df) * 100
    ).round(2)
})
print("\n===== Data Quality Summary =====")
print(missing_summary)

# ==========================================================
# 只看有 Missing 的欄位
# ==========================================================
missing_columns = missing_summary[
    missing_summary["Missing_Count"] > 0
]
print("\n===== Columns with Missing Values =====")
print(missing_columns)

# ==========================================================
# 找出實際有 Missing 的資料列
# ==========================================================
rows_with_missing = df[
    df.isnull().any(axis=1)   #每一列只要有一個欄位是 Missing，就標記為 True
]
print("\n===== Rows Containing Missing Values =====")
print(f"Rows with Missing Values : {len(rows_with_missing)}")
print("\nFirst 5 Rows")
print(rows_with_missing.head())

# ==========================================================
# 偵測非數值的異常字串
# ==========================================================
print("\n===== Wrong Data Type Detection =====")
for col in ['Quantity', 'UnitPrice', 'SalesAmount']:
    invalid_mask = pd.to_numeric(df[col], errors='coerce').isna() & df[col].notna()
    print(f"{col} 非數值筆數 : {invalid_mask.sum()}")

# ==========================================================
# 最後檢查
# ==========================================================
print("\n===== Summary =====")
print(f"Total Rows                 : {len(df)}")
print(f"Total Columns              : {len(df.columns)}")
print(f"Columns with Missing       : {len(missing_columns)}")
print(f"Rows containing Missing    : {len(rows_with_missing)}")
print(
    f"Total Missing Cells        : "
    f"{missing_summary['Missing_Count'].sum()}"
)