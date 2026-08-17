import pandas as pd
df = pd.read_csv(
    "data/processed/sales_2026-07-29_clean.csv"
)

# ==========================================================
# 先將數值欄位強制轉型（字串錯誤值變 NaN）
# ==========================================================
df["Quantity"]    = pd.to_numeric(df["Quantity"],    errors="coerce")
df["UnitPrice"]   = pd.to_numeric(df["UnitPrice"],   errors="coerce")
df["SalesAmount"] = pd.to_numeric(df["SalesAmount"], errors="coerce")

# ==========================================================
# 重新計算 IQR 和 Outlier Mask
# ==========================================================
def detect_outliers_iqr(dataframe, column):
    Q1 = dataframe[column].quantile(0.25)
    Q3 = dataframe[column].quantile(0.75)
    IQR = Q3 - Q1
    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q3 + 1.5 * IQR
    outlier_mask = (
        (dataframe[column] < lower_bound) |
        (dataframe[column] > upper_bound)
    )
    return Q1, Q3, IQR, lower_bound, upper_bound, outlier_mask

(quantity_Q1, quantity_Q3, quantity_IQR,
 quantity_lower, quantity_upper, quantity_outlier) = detect_outliers_iqr(df, "Quantity")
(unitprice_Q1, unitprice_Q3, unitprice_IQR,
 unitprice_lower, unitprice_upper, unitprice_outlier) = detect_outliers_iqr(df, "UnitPrice")
(sales_Q1, sales_Q3, sales_IQR,
 sales_lower, sales_upper, sales_outlier) = detect_outliers_iqr(df, "SalesAmount")
any_outlier = quantity_outlier | unitprice_outlier | sales_outlier

print("\n===== Current Dataset =====") 
print(f"Rows : {df.shape[0]}") 
print(f"Columns : {df.shape[1]}") 
print(df.head())
print(df.describe())

# ==========================================================
# 確認 Task 38 找到的異常值
# ==========================================================
print("\n===== Outlier Before Handling =====")
print(
    f"Quantity Outliers   : "
    f"{quantity_outlier.sum()}"
)
print(
    f"UnitPrice Outliers  : "
    f"{unitprice_outlier.sum()}"
)
print(
    f"SalesAmount Outliers: "
    f"{sales_outlier.sum()}"
)
print(
    f"Rows With Any Outlier: "
    f"{any_outlier.sum()}"
)

# ==========================================================
# 處理 Quantity Outlier
# ==========================================================
df["Quantity"] = df["Quantity"].clip(
    lower=max(quantity_lower, 0),
    upper=quantity_upper
)

# ==========================================================
# 處理 UnitPrice Outlier
# ==========================================================
df["UnitPrice"] = df["UnitPrice"].clip(
    lower=max(unitprice_lower, 1),
    upper=unitprice_upper
)

# ==========================================================
# 重新計算 SalesAmount
# ==========================================================
mask = quantity_outlier | unitprice_outlier | sales_outlier
df.loc[mask, "SalesAmount"] = (
    df.loc[mask, "Quantity"] * df.loc[mask, "UnitPrice"]
)
print(f"SalesAmount recalculated for {mask.sum()} rows.")


# ==========================================================
# 驗證 Quantity
# ==========================================================
quantity_remaining = df[
    (df["Quantity"] < quantity_lower) |
    (df["Quantity"] > quantity_upper)
]
print("\n===== Quantity Verification =====")
print(
    f"Remaining Quantity Outliers : "
    f"{len(quantity_remaining)}"
)

# ==========================================================
# 驗證 UnitPrice
# ==========================================================
unitprice_remaining = df[
    (df["UnitPrice"] < unitprice_lower) |
    (df["UnitPrice"] > unitprice_upper)
]
print("\n===== UnitPrice Verification =====")

print(
    f"Remaining UnitPrice Outliers : "
    f"{len(unitprice_remaining)}"
)

# ==========================================================
# 驗證 SalesAmount 商業規則
# ==========================================================
calculated_sales = (
    df["Quantity"] *
    df["UnitPrice"]
)
sales_errors = (
    df["SalesAmount"] != calculated_sales
).sum()
print("\n===== SalesAmount Validation =====")
print(
    f"SalesAmount Errors : "
    f"{sales_errors}"
)

# ==========================================================
# 重新檢查 SalesAmount Outlier
# ==========================================================
salesamount_Q1_after = df["SalesAmount"].quantile(0.25)
salesamount_Q3_after = df["SalesAmount"].quantile(0.75)

salesamount_IQR_after = (
    salesamount_Q3_after -
    salesamount_Q1_after
)

salesamount_lower_after = (
    salesamount_Q1_after -
    1.5 * salesamount_IQR_after
)

salesamount_upper_after = (
    salesamount_Q3_after +
    1.5 * salesamount_IQR_after
)

salesamount_remaining = df[
    (df["SalesAmount"] < salesamount_lower_after) |
    (df["SalesAmount"] > salesamount_upper_after)
]

print("\n===== SalesAmount Outlier Verification =====")

print(
    f"Q1           : "
    f"{salesamount_Q1_after}"
)

print(
    f"Q3           : "
    f"{salesamount_Q3_after}"
)

print(
    f"IQR          : "
    f"{salesamount_IQR_after}"
)

print(
    f"Lower Bound  : "
    f"{salesamount_lower_after}"
)

print(
    f"Upper Bound  : "
    f"{salesamount_upper_after}"
)

print(
    f"Remaining SalesAmount Outliers : "
    f"{len(salesamount_remaining)}"
)

# ==========================================================
# 更新 Outlier Flag
# ==========================================================
df["Quantity_Outlier"] = (
    (df["Quantity"] < quantity_lower) | (df["Quantity"] > quantity_upper)
)
df["UnitPrice_Outlier"] = (
    (df["UnitPrice"] < unitprice_lower) | (df["UnitPrice"] > unitprice_upper)
)
df["SalesAmount_Outlier"] = (
    (df["SalesAmount"] < salesamount_lower_after) | (df["SalesAmount"] > salesamount_upper_after)
)
print("\n===== Updated Outlier Flags =====")
print(f"Quantity_Outlier    : {df['Quantity_Outlier'].sum()}")
print(f"UnitPrice_Outlier   : {df['UnitPrice_Outlier'].sum()}")
print(f"SalesAmount_Outlier : {df['SalesAmount_Outlier'].sum()}")

# ==========================================================
# 查看處理後資料
# ==========================================================
print("\n===== 查看處理後資料 =====")
print(
    f"Current Rows : "
    f"{len(df)}"
)
print(df.head())
print("\n===== Quantity Statistics =====")
print(df["Quantity"].describe())
print("\n===== UnitPrice Statistics =====")
print(df["UnitPrice"].describe())
print("\n===== SalesAmount Statistics =====")
print(df["SalesAmount"].describe())

print(
    f"Quantity Remaining Outliers   : "
    f"{len(quantity_remaining)}"
)
print(
    f"UnitPrice Remaining Outliers  : "
    f"{len(unitprice_remaining)}"
)
print(
    f"SalesAmount Calculation Errors: "
    f"{sales_errors}"
)
print(
    f"Rows                         : "
    f"{len(df)}"
)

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