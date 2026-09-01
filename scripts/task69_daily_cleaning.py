from pathlib import Path
import sys
import pandas as pd

VALID_STORES = [
    "台北店",
    "台中店",
    "台南店",
    "高雄店",
    "新竹店"
]
PRODUCT_MASTER = {
    "精品咖啡豆": "咖啡豆",
    "經典咖啡豆": "咖啡豆",
    "拿鐵": "咖啡",
    "美式咖啡": "咖啡",
    "卡布奇諾": "咖啡",
    "摩卡": "咖啡",
    "冷萃咖啡": "咖啡",
    "阿薩姆紅茶": "茶飲",
    "茉莉綠茶": "茶飲",
    "烏龍茶": "茶飲",
    "奶茶": "茶飲",
    "牛奶": "乳品",
    "優格": "乳品",
    "起司": "乳品",
    "洋芋片": "零食",
    "巧克力": "零食",
    "餅乾": "零食",
    "堅果": "零食",
    "蛋糕": "甜點",
    "起司蛋糕": "甜點",
    "可頌": "甜點",
    "鬆餅": "甜點",
    "咖啡杯": "咖啡器具",
    "保溫杯": "咖啡器具",
    "濾杯": "咖啡器具",
    "手沖壺": "咖啡器具",
    "濾紙": "咖啡器具",
    "咖啡磨豆機": "咖啡器具",
    "氣泡水": "飲料",
    "柳橙汁": "飲料"
}
EXPECTED_COLUMNS = [
    "OrderID",
    "OrderDate",
    "Store",
    "Product",
    "Category",
    "Quantity",
    "UnitPrice",
    "SalesAmount"
]

def fail(message):
    print("\n===== Daily Data Cleaning: FAIL =====")
    print(message)
    sys.exit(1)

# 最終 Business Rule Validation
def validate_final_data(df, sales_date):
    calculated_sales = df["Quantity"] * df["UnitPrice"]
    checks = {
        "Columns Check":
            df.columns.tolist() == EXPECTED_COLUMNS,
        "Rows Check":
            len(df) > 0,
        "OrderDate Check":
            df["OrderDate"].dt.strftime("%Y-%m-%d").eq(sales_date).all(),
        "Missing Value Check":
            df[EXPECTED_COLUMNS].isnull().sum().sum() == 0,
        "Duplicate OrderID":
            df["OrderID"].duplicated().sum() == 0,
        "Quantity > 0":
            (df["Quantity"] > 0).all(),
        "Quantity Integer":
            (df["Quantity"] % 1 == 0).all(),
        "UnitPrice > 0":
            (df["UnitPrice"] > 0).all(),
        "SalesAmount > 0":
            (df["SalesAmount"] > 0).all(),
        "SalesAmount Check":
            df["SalesAmount"].eq(calculated_sales).all(),
        "Store Validation":
            df["Store"].isin(VALID_STORES).all(),
        "Product Validation":
            df["Product"].isin(PRODUCT_MASTER.keys()).all(),
        "Category Validation":
            df["Category"].eq(
                df["Product"].map(PRODUCT_MASTER)
            ).all()
    }
    print("\n===== Final Business Rule Validation =====")
    all_pass = True
    for rule, result in checks.items():
        print(f"{rule:<25}: {result}")
        if not result:
            all_pass = False
    return all_pass

# 取得日期參數
if len(sys.argv) != 2:
    print(
        "Usage: "
        "python scripts/task69_daily_cleaning.py YYYY-MM-DD"
    )
    sys.exit(1)
sales_date = sys.argv[1]

# 檔案路徑
input_file = Path(
    f"data/raw/sales_{sales_date}.csv"
)
output_dir = Path("data/processed")
output_file = output_dir / (
    f"sales_{sales_date}.csv"
)

print(f"Sales Date : {sales_date}")
print(f"Input File : {input_file}")
print(f"Output File: {output_file}")

# ==========================================================
# 確認 Raw CSV
# ==========================================================
if not input_file.exists():
    fail(
        f"Input CSV does not exist:\n{input_file}"
    )

# ==========================================================
# 讀取資料
# ==========================================================
df = pd.read_csv(input_file)
print("\n===== Raw Dataset =====")
print(f"Rows    : {len(df):,}")
print(f"Columns : {len(df.columns)}")

# ==========================================================
# Column Validation
# ==========================================================
if df.columns.tolist() != EXPECTED_COLUMNS:
    print("\n===== Column Validation =====")
    print("Expected:")
    print(EXPECTED_COLUMNS)
    print("\nActual:")
    print(df.columns.tolist())
    fail("Column structure is invalid.")
print("Column Validation : PASS")

# ==========================================================
# Data Type Correction
# ==========================================================
df["OrderDate"] = pd.to_datetime(
    df["OrderDate"],
    errors="coerce"
)
df["Quantity"] = pd.to_numeric(
    df["Quantity"],
    errors="coerce"
)
df["UnitPrice"] = pd.to_numeric(
    df["UnitPrice"],
    errors="coerce"
)
df["SalesAmount"] = pd.to_numeric(
    df["SalesAmount"],
    errors="coerce"
)

# ==========================================================
# Missing Value Handling
# ==========================================================
print("\n===== Missing Value Handling =====")
missing_before = df.isnull().sum()
print("Missing Before:")
print(missing_before)

# Store → Mode
if df["Store"].isna().any():
    store_mode = df["Store"].mode()[0]
    df["Store"] = df["Store"].fillna(store_mode)
    print(
        f"Store missing values → Mode: {store_mode}"
    )

# Product → Mode
if df["Product"].isna().any():
    product_mode = df["Product"].mode()[0]
    df["Product"] = df["Product"].fillna(product_mode)
    print(
        f"Product missing values → Mode: {product_mode}"
    )

# Category → Product Master
df["Category"] = df["Product"].map(
    PRODUCT_MASTER
)

# Quantity → Median
if df["Quantity"].isna().any():
    quantity_median = df["Quantity"].median()
    quantity_fill_value = round(
        quantity_median
    )
    df["Quantity"] = (
        df["Quantity"]
        .fillna(quantity_fill_value)
        .round()
        .astype(int)
    )
    print(
        "Quantity missing values "
        f"→ Median: {quantity_fill_value}"
    )

# UnitPrice → Median
if df["UnitPrice"].isna().any():
    unitprice_median = df["UnitPrice"].median()
    df["UnitPrice"] = (
        df["UnitPrice"]
        .fillna(unitprice_median)
    )
    print(
        "UnitPrice missing values "
        f"→ Median: {unitprice_median}"
    )

# SalesAmount → Quantity × UnitPrice
sales_missing_mask = df["SalesAmount"].isna()
if sales_missing_mask.any():
    df.loc[
        sales_missing_mask,
        "SalesAmount"
    ] = (
        df.loc[
            sales_missing_mask,
            "Quantity"
        ]
        *
        df.loc[
            sales_missing_mask,
            "UnitPrice"
        ]
    )
    print(
        "SalesAmount recalculated for "
        f"{sales_missing_mask.sum()} rows"
    )
print("\nMissing After:")
print(df.isnull().sum())

# ==========================================================
# Duplicate Handling
# ==========================================================
print("\n===== Duplicate Handling =====")
duplicate_count = df["OrderID"].duplicated().sum()
print(
    f"Duplicate OrderID Before: "
    f"{duplicate_count}"
)
if duplicate_count > 0:
    df = df.drop_duplicates(
        subset=["OrderID"],
        keep="first"
    )
    print(
        f"Removed Duplicate Rows: "
        f"{duplicate_count}"
    )
else:
    print("No Duplicate OrderID")
print(
    "Duplicate OrderID After : "
    f"{df['OrderID'].duplicated().sum()}"
)

# ==========================================================
# Outlier Handling
# ==========================================================
print("\n===== Outlier Handling =====")
def detect_outliers_iqr(dataframe, column):
    q1 = dataframe[column].quantile(0.25)
    q3 = dataframe[column].quantile(0.75)
    iqr = q3 - q1
    lower = q1 - 1.5 * iqr
    upper = q3 + 1.5 * iqr
    mask = (
        (dataframe[column] < lower)
        |
        (dataframe[column] > upper)
    )
    return lower, upper, mask

# Quantity Outlier
(
    quantity_lower,
    quantity_upper,
    quantity_outlier
) = detect_outliers_iqr(
    df,
    "Quantity"
)
print(
    "Quantity Outliers : "
    f"{quantity_outlier.sum()}"
)
df["Quantity"] = df["Quantity"].clip(
    lower=max(quantity_lower, 1),
    upper=quantity_upper
)
df["Quantity"] = (
    df["Quantity"]
    .round()
    .astype(int)
)

# UnitPrice Outlier
(
    unitprice_lower,
    unitprice_upper,
    unitprice_outlier
) = detect_outliers_iqr(
    df,
    "UnitPrice"
)
print(
    "UnitPrice Outliers: "
    f"{unitprice_outlier.sum()}"
)

# Product → UnitPrice reference
product_price_map = (
    df.groupby("Product")["UnitPrice"]
    .agg(lambda x: x.mode()[0])
)
unitprice_fix_mask = (
    unitprice_outlier
    &
    df["Product"].isin(
        product_price_map.index
    )
)
df.loc[
    unitprice_fix_mask,
    "UnitPrice"
] = (
    df.loc[
        unitprice_fix_mask,
        "Product"
    ].map(product_price_map)
)

# UnitPrice <= 0
zero_price_mask = df["UnitPrice"] <= 0
df.loc[
    zero_price_mask,
    "UnitPrice"
] = (
    df.loc[
        zero_price_mask,
        "Product"
    ].map(product_price_map)
)

# SalesAmount 重新計算
df["SalesAmount"] = (
    df["Quantity"]
    *
    df["UnitPrice"]
)
print(
    "SalesAmount recalculated"
)

# ==========================================================
# Business Rule Validation
# ==========================================================
if not validate_final_data(
    df,
    sales_date
):
    fail(
        "Business Rule Validation failed."
        "\nClean Dataset will NOT be exported."
    )

# ==========================================================
# Final Data Type
# ==========================================================
df["Quantity"] = (
    df["Quantity"]
    .astype(int)
)
df["UnitPrice"] = (
    df["UnitPrice"]
    .astype(float)
)
df["SalesAmount"] = (
    df["SalesAmount"]
    .astype(float)
)
df["OrderDate"] = (
    df["OrderDate"]
    .dt.strftime("%Y-%m-%d")
)

# ==========================================================
# Export Clean Dataset
# ==========================================================
output_dir.mkdir(
    parents=True,
    exist_ok=True
)
df.to_csv(
    output_file,
    index=False,
    encoding="utf-8-sig"
)

# ==========================================================
# Final Summary
# ==========================================================
print("\n===== Daily Cleaning Completed =====")
print(f"Sales Date       : {sales_date}")
print(f"Input Rows       : {len(pd.read_csv(input_file)):,}")
print(f"Clean Rows       : {len(df):,}")
print(f"Output File      : {output_file}")
print()
print("Data Type        : PASS")
print("Missing Values   : PASS")
print("Duplicate Check  : PASS")
print("Outlier Handling : PASS")
print("Business Rules   : PASS")