import pandas as pd
df = pd.read_csv("data/processed/sales_2026-07-29_clean.csv")
print(f"Rows : {df.shape[0]}") 
print(f"Columns : {df.shape[1]}") 
print("===== 前五筆 =====")
print(df.head())

# ==========================================================
# 查看數值統計
# ==========================================================
print("\n===== 數值統計 =====")
print( df[ [ "Quantity", "UnitPrice", "SalesAmount" ] ].describe() )

# ==========================================================
# 定義需要檢查的數值欄位
# ==========================================================
numeric_columns = [ "Quantity", "UnitPrice", "SalesAmount" ]

# ==========================================================
# 建立 Outlier Detection Function
# ==========================================================
def detect_outliers_iqr(dataframe, column):
    Q1 = dataframe[column].quantile(0.25)
    Q3 = dataframe[column].quantile(0.75)
    IQR = Q3 - Q1                         #計算 IQR
    lower_bound = Q1 - 1.5 * IQR          #下限
    upper_bound = Q3 + 1.5 * IQR          #上限

    outlier_mask = (
        (dataframe[column] < lower_bound) |
        (dataframe[column] > upper_bound)
    )
    return (
        Q1,
        Q3,
        IQR,
        lower_bound,
        upper_bound,
        outlier_mask
    )

# ==========================================================
# 檢查 Quantity
# ==========================================================
(
    quantity_Q1,
    quantity_Q3,
    quantity_IQR,
    quantity_lower,
    quantity_upper,
    quantity_outlier
) = detect_outliers_iqr(
    df,
    "Quantity"
)
print("\n===== Quantity Outliers =====")
print(f"Q1           : {quantity_Q1}")
print(f"Q3           : {quantity_Q3}")
print(f"IQR          : {quantity_IQR}")
print(f"Lower Bound  : {quantity_lower}")
print(f"Upper Bound  : {quantity_upper}")
print(
    f"Outlier Count: "
    f"{quantity_outlier.sum()}"
)

# ==========================================================
# 檢查 UnitPrice
# ==========================================================
(
    unitprice_Q1,
    unitprice_Q3,
    unitprice_IQR,
    unitprice_lower,
    unitprice_upper,
    unitprice_outlier
) = detect_outliers_iqr(
    df,
    "UnitPrice"
)
print("\n===== UnitPrice Outliers =====")
print(f"Q1           : {unitprice_Q1}")
print(f"Q3           : {unitprice_Q3}")
print(f"IQR          : {unitprice_IQR}")
print(f"Lower Bound  : {unitprice_lower}")
print(f"Upper Bound  : {unitprice_upper}")
print(
    f"Outlier Count: "
    f"{unitprice_outlier.sum()}"
)

# ==========================================================
# 檢查 SalesAmount
# ==========================================================
(
    sales_Q1,
    sales_Q3,
    sales_IQR,
    sales_lower,
    sales_upper,
    sales_outlier
) = detect_outliers_iqr(
    df,
    "SalesAmount"
)
print("\n===== SalesAmount Outliers =====")
print(f"Q1           : {sales_Q1}")
print(f"Q3           : {sales_Q3}")
print(f"IQR          : {sales_IQR}")
print(f"Lower Bound  : {sales_lower}")
print(f"Upper Bound  : {sales_upper}")
print(
    f"Outlier Count: "
    f"{sales_outlier.sum()}"
)

# ==========================================================
# 建立 Outlier Summary
# ==========================================================
outlier_summary = pd.DataFrame({
    "Column": [
        "Quantity",
        "UnitPrice",
        "SalesAmount"
    ],
    "Q1": [
        quantity_Q1,
        unitprice_Q1,
        sales_Q1
    ],
    "Q3": [
        quantity_Q3,
        unitprice_Q3,
        sales_Q3
    ],
    "IQR": [
        quantity_IQR,
        unitprice_IQR,
        sales_IQR
    ],
    "Lower_Bound": [
        quantity_lower,
        unitprice_lower,
        sales_lower
    ],
    "Upper_Bound": [
        quantity_upper,
        unitprice_upper,
        sales_upper
    ],
    "Outlier_Count": [
        quantity_outlier.sum(),
        unitprice_outlier.sum(),
        sales_outlier.sum()
    ]
})
print("\n===== Outlier Summary =====")
print(outlier_summary)

# ==========================================================
# 找出 Quantity 異常資料
# ==========================================================
pd.set_option("display.max_rows", None)
quantity_outliers = df[
    quantity_outlier
].sort_values(
    "Quantity",
    ascending=False
)
print("\n===== 找出 Quantity 異常資料 =====")
print(
    quantity_outliers[
        [
            "OrderID",
            "OrderDate",
            "Store",
            "Product",
            "Quantity",
            "UnitPrice",
            "SalesAmount"
        ]
    ]
)

# ==========================================================
# 找出 UnitPrice 異常資料
# ==========================================================
unitprice_outliers = df[
    unitprice_outlier
].sort_values(
    "UnitPrice",
    ascending=False
)
print("\n===== 找出 UnitPrice 異常資料 =====")
print(
    unitprice_outliers[
        [
            "OrderID",
            "OrderDate",
            "Store",
            "Product",
            "Category",
            "Quantity",
            "UnitPrice",
            "SalesAmount"
        ]
    ]
)

# ==========================================================
# 區分真正異常 vs 正常高單價商品
# ==========================================================
normal_high_price_products = ["手沖壺", "保溫杯", "精品咖啡豆", "經典咖啡豆", "咖啡磨豆機", "濾杯", "咖啡杯"]

true_unitprice_outliers = unitprice_outliers[
    ~unitprice_outliers["Product"].isin(normal_high_price_products)
]
print(f"\n⚠️  UnitPrice Outlier 共 {len(unitprice_outliers)} 筆")
print(f"    其中正常高單價商品：{len(unitprice_outliers) - len(true_unitprice_outliers)} 筆")
print(f"    真正異常：{len(true_unitprice_outliers)} 筆")
print("\n===== 真正異常的 UnitPrice =====")
print(true_unitprice_outliers[["OrderID", "Product", "UnitPrice", "SalesAmount"]])

# ==========================================================
# 找出 SalesAmount 異常資料
# ==========================================================
sales_outliers = df[
    sales_outlier
].sort_values(
    "SalesAmount",
    ascending=False
)
print("\n===== 找出 SalesAmount 異常資料 =====")
print(
    sales_outliers[
        [
            "OrderID",
            "OrderDate",
            "Store",
            "Product",
            "Category",
            "Quantity",
            "UnitPrice",
            "SalesAmount"
        ]
    ]
)

# ==========================================================
# 建立 Outlier Flag：先找出異常，不要直接修改原始值
# ==========================================================
df["Quantity_Outlier"] = quantity_outlier
df["UnitPrice_Outlier"] = unitprice_outlier
df["SalesAmount_Outlier"] = sales_outlier

# ==========================================================
# 統計有多少交易受到 Outlier 影響
# ==========================================================
any_outlier = (
    df["Quantity_Outlier"] |
    df["UnitPrice_Outlier"] |
    df["SalesAmount_Outlier"]
)
print("\n===== Overall Outlier Detection =====")
print(
    f"Rows With Any Outlier : "
    f"{any_outlier.sum()}"
)

# ==========================================================
# 輸出
# ==========================================================
pd.reset_option("display.max_rows")
df.to_csv(
    "data/processed/sales_2026-07-29_clean.csv",
    index=False,
    encoding="utf-8-sig",
    date_format="%Y-%m-%d"
)
print("\n✅ sales_2026-07-29_clean.csv 建立完成！")