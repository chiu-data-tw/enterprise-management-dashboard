import pandas as pd
df = pd.read_csv("data/processed/sales_2026-07-29_clean.csv")
df["OrderDate"] = pd.to_datetime(df["OrderDate"], errors="coerce")   #修改datetime型別
print(f"\nRows    : {df.shape[0]}")
print(f"Columns : {df.shape[1]}")
print("\n===== Missing Values Before Handling =====")
print(df.isnull().sum())

# ==========================================================
# 處理 Store：門市屬於類別資料，因此使用眾數處理
# ==========================================================
store_mode = df["Store"].mode()[0]
df["Store"] = df["Store"].fillna(store_mode)
print("\n===== Store =====")
print(f"Fill Method : Mode")
print(f"Fill Value  : {store_mode}")

# ==========================================================
# 處理 Product：商品屬於類別資料，因此使用眾數處理
# ==========================================================
product_mode = df["Product"].mode()[0]
df["Product"] = df["Product"].fillna(product_mode)
print("\n===== Product =====")
print(f"Fill Method : Mode")
print(f"Fill Value  : {product_mode}")

# ==========================================================
# 處理 Quantity：先轉數值（字串變 NaN），再用中位數填補
# ==========================================================
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")      #修正 Quantity
quantity_median = df["Quantity"].median()
df["Quantity"] = df["Quantity"].fillna(quantity_median)
print("\n===== Quantity =====")
print(f"Fill Method : Median")
print(f"Fill Value  : {quantity_median}")

# ==========================================================
# 處理 UnitPrice：先轉數值（字串變 NaN），再用中位數填補
# ==========================================================
df["UnitPrice"] = pd.to_numeric(df["UnitPrice"], errors="coerce")      #修正 UnitPrice
unitprice_median = df["UnitPrice"].median()
df["UnitPrice"] = df["UnitPrice"].fillna(unitprice_median)
print("\n===== UnitPrice =====")
print(f"Fill Method : Median")
print(f"Fill Value  : {unitprice_median}")

# ==========================================================
# 只填補原本是 NaN 的 SalesAmount
# ==========================================================
df["SalesAmount"] = pd.to_numeric(df["SalesAmount"], errors="coerce")      #修正 SalesAmount
mask = df["SalesAmount"].isna()
df.loc[mask, "SalesAmount"] = (
    df.loc[mask, "Quantity"] * df.loc[mask, "UnitPrice"]
)
print(f"SalesAmount recalculated for {mask.sum()} rows.")

# ==========================================================
# Missing Values After Handling
# ==========================================================
print("\n===== Missing Values After Handling =====")
missing_after = df.isnull().sum()
print(missing_after)
print(
    f"\nTotal Missing Cells : "
    f"{missing_after.sum()}"
)

# ==========================================================
# 確認資料型別
# ==========================================================
print("\n===== Data Types After Missing Value Handling =====")
print(df.dtypes)

# ==========================================================
# Handling Summary
# ==========================================================
handling_summary = pd.DataFrame({
    "Column": [
        "Store",
        "Product",
        "Quantity",
        "UnitPrice"
    ],
    "Method": [
        "Mode",
        "Mode",
        "Median",
        "Median"
    ],
    "Fill_Value": [
        store_mode,
        product_mode,
        quantity_median,
        unitprice_median
    ]
})
print(f"Rows    : {df.shape[0]}")
print(f"Columns : {df.shape[1]}")

print("\n===== Missing Value Handling Summary =====")
print(handling_summary)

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