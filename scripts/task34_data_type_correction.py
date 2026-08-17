import pandas as pd
df = pd.read_csv("data/processed/sales_2026-07-29_Dirty.csv")
print(f"\nRows    : {df.shape[0]}")
print(f"Columns : {df.shape[1]}")
print("\n===== Data Types Before Correction =====")
print(df.dtypes)

# ==========================================================
# 修正 OrderDate
# ==========================================================
df["OrderDate"] = pd.to_datetime(
    df["OrderDate"],
    errors="coerce"         #如果日期格式無法解析，就轉成 NaT
)

# ==========================================================
# 修正 Quantity
# ==========================================================
df["Quantity"] = pd.to_numeric(
    df["Quantity"],
    errors="coerce"    #轉換成 NaN
)

# ==========================================================
# 修正 UnitPrice
# ==========================================================
df["UnitPrice"] = pd.to_numeric(
    df["UnitPrice"],
    errors="coerce"    #轉換成 NaN
)

# ==========================================================
# 修正 SalesAmount
# ==========================================================
df["SalesAmount"] = pd.to_numeric(
    df["SalesAmount"],
    errors="coerce"    #轉換成 NaN
)

# ==========================================================
# 確認 Data Type
# ==========================================================
print("\n===== Data Types After Correction =====")
print(df.dtypes)

# ==========================================================
# 確認 Data Type Correction 產生了多少新的 Missing
# ==========================================================
print("\n===== Missing Values After Type Correction =====")
missing_after_type_correction = df.isnull().sum()
print(missing_after_type_correction)

# ==========================================================
# 檢查轉換失敗的資料
# ==========================================================
affected_rows = df[
    df[
        ["Quantity", "UnitPrice", "SalesAmount"]
    ].isnull().any(axis=1)
]
print("\n===== Rows Affected by Type Correction =====")
print(f"Affected Rows : {len(affected_rows)}")
print("\nFirst 5 Rows")
print(
    affected_rows[
        [
            "OrderID",
            "Product",
            "Quantity",
            "UnitPrice",
            "SalesAmount"
        ]
    ].head()
)

# ==========================================================
# 最終檢查
# ==========================================================
print("\n===== Summary =====")
print(f"Rows              : {df.shape[0]}")
print(f"Columns           : {df.shape[1]}")

print("\nFinal Data Types")
print(df.dtypes)

print("\nMissing Values")
print(df.isnull().sum())

# ==========================================================
# 輸出
# ==========================================================
df.to_csv(
    "data/processed/sales_2026-07-29_clean.csv",
    index=False,
    encoding="utf-8-sig",
    date_format="%Y-%m-%d"
)
print("\n✅ sales_2026-07-29_clean.csv 建立完成！")