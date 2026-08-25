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

# Product 填補後，Category 依照商品主檔對應修正
product_master = {
    "美式咖啡": "咖啡", "拿鐵": "咖啡", "卡布奇諾": "咖啡",
    "摩卡": "咖啡", "冷萃咖啡": "咖啡",
    "阿薩姆紅茶": "茶飲", "茉莉綠茶": "茶飲", "烏龍茶": "茶飲", "奶茶": "茶飲",
    "柳橙汁": "飲料", "氣泡水": "飲料",
    "精品咖啡豆": "咖啡豆", "經典咖啡豆": "咖啡豆",
    "手沖壺": "咖啡器具", "保溫杯": "咖啡器具", "濾杯": "咖啡器具",
    "濾紙": "咖啡器具", "咖啡杯": "咖啡器具", "咖啡磨豆機": "咖啡器具",
    "起司蛋糕": "甜點", "蛋糕": "甜點", "鬆餅": "甜點", "可頌": "甜點",
    "洋芋片": "零食", "巧克力": "零食", "堅果": "零食", "餅乾": "零食",
    "牛奶": "乳品", "優格": "乳品", "起司": "乳品",
}
df["Category"] = df["Product"].map(product_master)

print("\n===== Product =====")
print(f"Fill Method : Mode")
print(f"Fill Value  : {product_mode}")

# ==========================================================
# 處理 Quantity：先轉數值（字串變 NaN），再用中位數填補，並整數化
# ==========================================================
df["Quantity"] = pd.to_numeric(df["Quantity"], errors="coerce")      #修正 Quantity
quantity_median = df["Quantity"].median()
quantity_fill_value = round(quantity_median)        #轉為整數
df["Quantity"] = df["Quantity"].fillna(
    quantity_fill_value
).round().astype(int)
print("\n===== Quantity =====")
print("Fill Method : Median")
print(f"Fill Value   : {quantity_fill_value}")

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