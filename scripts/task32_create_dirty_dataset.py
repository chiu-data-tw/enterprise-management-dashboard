import pandas as pd
import numpy as np
from pathlib import Path

np.random.seed(42)    # 固定亂數種子，確保每次產生結果一致

# =====================================
# 設置資料夾
# =====================================
RAW_FOLDER = Path("data/raw")
OUTPUT_FILE = RAW_FOLDER / "sales_2026-07-29.csv"

# =====================================
# 門市
# =====================================
STORES = [
    "台北店",
    "台中店",
    "台南店",
    "高雄店",
    "新竹店"
]
# 門市交易權重（促銷日）
STORE_WEIGHTS = [
    0.30,   # 台北店
    0.25,   # 台中店
    0.15,   # 台南店
    0.20,   # 高雄店
    0.10    # 新竹店
]

# =====================================
# 商品：Product, Category, Original Price, Promotion Weight
# 權重越高代表促銷越熱門
# =====================================
PRODUCTS = [
    {"Product":"精品咖啡豆","Category":"咖啡豆","UnitPrice":450,"Weight":5},
    {"Product":"經典咖啡豆","Category":"咖啡豆","UnitPrice":350,"Weight":6},
    {"Product":"拿鐵","Category":"咖啡","UnitPrice":150,"Weight":12},
    {"Product":"美式咖啡","Category":"咖啡","UnitPrice":120,"Weight":15},
    {"Product":"卡布奇諾","Category":"咖啡","UnitPrice":160,"Weight":10},
    {"Product":"摩卡","Category":"咖啡","UnitPrice":170,"Weight":8},
    {"Product":"冷萃咖啡","Category":"咖啡","UnitPrice":180,"Weight":10},
    {"Product":"阿薩姆紅茶","Category":"茶飲","UnitPrice":120,"Weight":14},
    {"Product":"茉莉綠茶","Category":"茶飲","UnitPrice":100,"Weight":16},
    {"Product":"烏龍茶","Category":"茶飲","UnitPrice":110,"Weight":10},
    {"Product":"奶茶","Category":"茶飲","UnitPrice":130,"Weight":12},
    {"Product":"牛奶","Category":"乳品","UnitPrice":95,"Weight":5},
    {"Product":"優格","Category":"乳品","UnitPrice":110,"Weight":4},
    {"Product":"起司","Category":"乳品","UnitPrice":180,"Weight":2},
    {"Product":"洋芋片","Category":"零食","UnitPrice":55,"Weight":8},
    {"Product":"巧克力","Category":"零食","UnitPrice":80,"Weight":7},
    {"Product":"餅乾","Category":"零食","UnitPrice":65,"Weight":8},
    {"Product":"堅果","Category":"零食","UnitPrice":150,"Weight":5},
    {"Product":"蛋糕","Category":"甜點","UnitPrice":220,"Weight":7},
    {"Product":"起司蛋糕","Category":"甜點","UnitPrice":260,"Weight":5},
    {"Product":"可頌","Category":"甜點","UnitPrice":90,"Weight":9},
    {"Product":"鬆餅","Category":"甜點","UnitPrice":180,"Weight":6},
    {"Product":"咖啡杯","Category":"咖啡器具","UnitPrice":280,"Weight":5},
    {"Product":"保溫杯","Category":"咖啡器具","UnitPrice":550,"Weight":4},
    {"Product":"濾杯","Category":"咖啡器具","UnitPrice":320,"Weight":4},
    {"Product":"手沖壺","Category":"咖啡器具","UnitPrice":980,"Weight":3},
    {"Product":"濾紙","Category":"咖啡器具","UnitPrice":120,"Weight":7},
    {"Product":"咖啡磨豆機","Category":"咖啡器具","UnitPrice":2200,"Weight":1},
    {"Product":"氣泡水","Category":"飲料","UnitPrice":60,"Weight":6},
    {"Product":"柳橙汁","Category":"飲料","UnitPrice":90,"Weight":5}
]

# =====================================
# 基本設定
# =====================================
PROMOTION_DATE = "2026-07-29"
TOTAL_ROWS = 3000
START_ORDER_NO = 3001
COFFEE_EQUIPMENT_DISCOUNT = 0.9   # 咖啡器具 9 折

# =====================================
# 數量
# =====================================
QUANTITY_OPTIONS = [1,2,3,4,5,6,7,8]
QUANTITY_WEIGHTS = [
    0.12,
    0.18,
    0.20,
    0.18,
    0.12,
    0.10,
    0.06,
    0.04
]

# =====================================
# 促銷日資訊
# =====================================
PRODUCT_PROBABILITY = np.array(
    [item["Weight"] for item in PRODUCTS],
    dtype=float
)
PRODUCT_PROBABILITY = (
    PRODUCT_PROBABILITY /
    PRODUCT_PROBABILITY.sum()
)
print("===== 促銷日資訊 =====")
print(f"Stores  : {len(STORES)}")
print(f"Products: {len(PRODUCTS)}")
print(f"Rows    : {TOTAL_ROWS}")

# =====================================
# 建立 3000 筆交易
# =====================================
new_sales = []
for i in range(TOTAL_ROWS):
    order_id = f"ORD{START_ORDER_NO + i:06d}"    # Order ID
    order_date = PROMOTION_DATE
    store = np.random.choice(          # Store
        STORES,
        p=STORE_WEIGHTS
    )
    product_info = np.random.choice(         # Product
        PRODUCTS,
        p=PRODUCT_PROBABILITY
    )
    product = product_info["Product"]
    category = product_info["Category"]
    unit_price = product_info["UnitPrice"]
    if category == "咖啡器具":           # 咖啡器具 9 折
        unit_price = round(
            unit_price * COFFEE_EQUIPMENT_DISCOUNT
        )
    quantity = np.random.choice(       # Quantity
        QUANTITY_OPTIONS,
        p=QUANTITY_WEIGHTS
    )
    sales_amount = quantity * unit_price     # Sales Amount
    new_sales.append({           # Save Record
        "OrderID": order_id,
        "OrderDate": order_date,
        "Store": store,
        "Product": product,
        "Category": category,
        "Quantity": quantity,
        "UnitPrice": unit_price,
        "SalesAmount": sales_amount
    })

# ==========================================================
# 資料結構
# ==========================================================
promotion_df = pd.DataFrame(new_sales)
print("\n===== Promotion Dataset =====")
print(f"Rows    : {promotion_df.shape[0]}")
print(f"Columns : {promotion_df.shape[1]}")

print("\nColumn Names")
print(promotion_df.columns.tolist())

print("\nData Types")
print(promotion_df.dtypes)

print("\nFirst 5 Rows")
print(promotion_df.head())

# =====================================
# 輸出 3000 筆乾淨交易
# =====================================
RAW_FOLDER.mkdir(parents=True, exist_ok=True)
promotion_df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)
# ==========================================================
# 總結
# ==========================================================
print("\n===== 總結 =====")
print(f"Output File : {OUTPUT_FILE}")
print(f"Rows        : {promotion_df.shape[0]}")
print(f"Columns     : {promotion_df.shape[1]}")

print(f"\nOrderID Range")
print(f"First : {promotion_df['OrderID'].iloc[0]}")
print(f"Last  : {promotion_df['OrderID'].iloc[-1]}")

print(f"\nPromotion Date")
print(promotion_df["OrderDate"].unique())

print(f"\nStore Distribution")
print(promotion_df["Store"].value_counts())

print(f"\nCategory Distribution")
print(promotion_df["Category"].value_counts())

print(f"\nTop 5 Products")
print(promotion_df["Product"].value_counts().head())

print(f"\nAverage Quantity")
print(round(promotion_df["Quantity"].mean(), 2))

print(f"\nAverage Unit Price")
print(round(promotion_df["UnitPrice"].mean(), 2))

print(f"\nTotal Sales")
print(f"{promotion_df['SalesAmount'].sum():,}")

print("\nFirst 5 Records")
print(promotion_df.head())

print("\nLast 5 Records")
print(promotion_df.tail())

print("✅ sales_2026-07-29.csv 建立完成！")

# ==========================================================
# 加入 Duplicate Data（約 60 筆）
# ==========================================================
print("\n===== 加入 Duplicate Data（約 60 筆） =====")
np.random.seed(42)       # 固定亂數，方便重現結果
DUPLICATE_COUNT = 60     # Duplicate 筆數
# 隨機抽取要重複的資料
duplicate_rows = promotion_df.sample(
    n=DUPLICATE_COUNT,
    random_state=42
)
# 加到資料尾端
promotion_df = pd.concat(
    [promotion_df, duplicate_rows],
    ignore_index=True
)
print(f"Duplicate Rows Added : {DUPLICATE_COUNT}")
print("\n===== Dataset Summary =====")
print(f"Rows : {promotion_df.shape[0]}")
print(f"Columns : {promotion_df.shape[1]}")

# 檢查重複筆數
duplicate_count = promotion_df.duplicated().sum()
print(f"\nDuplicate Records : {duplicate_count}")

# ==========================================================
# 加入 Missing Values（約 90 筆）
# ==========================================================
print("\n===== 加入 Missing Values（約 90 筆） =====")
np.random.seed(42)       # 固定亂數，方便重現結果
missing_columns = [      # 需要加入 Missing 的欄位
    "Store",
    "Product",
    "Quantity",
    "UnitPrice"
]
MISSING_COUNT = 90       # 每個欄位加入約 90 筆 Missing
for column in missing_columns:
    missing_index = np.random.choice(
        promotion_df.index,
        size=MISSING_COUNT,
        replace=False
    )
    promotion_df.loc[missing_index, column] = np.nan
    print(f"{column:<12} Missing : {len(missing_index)}")
print("\n===== Missing Summary =====")
print(promotion_df.isnull().sum())

# ==========================================================
# 加入 Wrong Data Type（約 60 筆）
# ==========================================================
print("\n===== 加入 Wrong Data Type（約 60 筆） =====")
np.random.seed(42)       # 固定亂數，方便重現結果
# 先轉成 object，才能混入字串
promotion_df["Quantity"] = promotion_df["Quantity"].astype(object)
promotion_df["UnitPrice"] = promotion_df["UnitPrice"].astype(object)
promotion_df["SalesAmount"] = promotion_df["SalesAmount"].astype(object)
WRONG_TYPE_COUNT = 20

# ----------------------
# Quantity
# ----------------------
quantity_index = np.random.choice(
    promotion_df.index,
    size=WRONG_TYPE_COUNT,
    replace=False
)
promotion_df.loc[
    quantity_index,
    "Quantity"
] = "Three"
print(f"Quantity    : {WRONG_TYPE_COUNT}")

# ----------------------
# UnitPrice
# ----------------------
unitprice_index = np.random.choice(
    promotion_df.index,
    size=WRONG_TYPE_COUNT,
    replace=False
)
promotion_df.loc[
    unitprice_index,
    "UnitPrice"
] = "ABC"
print(f"UnitPrice   : {WRONG_TYPE_COUNT}")

# ----------------------
# SalesAmount
# ----------------------
sales_index = np.random.choice(
    promotion_df.index,
    size=WRONG_TYPE_COUNT,
    replace=False
)
promotion_df.loc[
    sales_index,
    "SalesAmount"
] = "Error"
print(f"SalesAmount : {WRONG_TYPE_COUNT}")

print("\n===== Wrong Data Type Summary =====")
print("Quantity = 'Three' :", (promotion_df["Quantity"] == "Three").sum())
print("UnitPrice = 'ABC'  :", (promotion_df["UnitPrice"] == "ABC").sum())
print("SalesAmount = 'Error' :", (promotion_df["SalesAmount"] == "Error").sum())

# ==========================================================
# 加入 Outliers（約 60 筆）
# ==========================================================
print("\n===== 加入 Outliers（約 60 筆） =====")
np.random.seed(42)       # 固定亂數，方便重現結果
OUTLIER_COUNT = 20

# ----------------------
# Quantity Outliers
# ----------------------
quantity_index = np.random.choice(
    promotion_df.index,
    size=OUTLIER_COUNT,
    replace=False
)
promotion_df.loc[
    quantity_index,
    "Quantity"
] = np.random.randint(
    80,
    151,
    size=OUTLIER_COUNT
)
print(f"Quantity Outliers    : {OUTLIER_COUNT}")

# ----------------------
# UnitPrice Outliers
# ----------------------
unitprice_index = np.random.choice(
    promotion_df.index,
    size=OUTLIER_COUNT,
    replace=False
)
promotion_df.loc[
    unitprice_index,
    "UnitPrice"
] = np.random.randint(
    5000,
    10001,
    size=OUTLIER_COUNT
)
print(f"UnitPrice Outliers   : {OUTLIER_COUNT}")

# ----------------------
# SalesAmount Outliers
# ----------------------
sales_index = np.random.choice(
    promotion_df.index,
    size=OUTLIER_COUNT,
    replace=False
)
promotion_df.loc[
    sales_index,
    "SalesAmount"
] = np.random.randint(
    50000,
    500001,
    size=OUTLIER_COUNT
)
print(f"SalesAmount Outliers : {OUTLIER_COUNT}")

print("\n===== Outlier Summary =====")
print("Max Quantity")
print(pd.to_numeric(promotion_df["Quantity"], errors="coerce").max())

print("\nMax UnitPrice")
print(pd.to_numeric(promotion_df["UnitPrice"], errors="coerce").max())

print("\nMax SalesAmount")
print(pd.to_numeric(promotion_df["SalesAmount"], errors="coerce").max())

# ==========================================================
# 加入 Business Rule Error（約 30 筆）
# ==========================================================
print("\n===== 加入 Business Rule Error（約 30 筆） =====")
np.random.seed(42)       # 固定亂數，方便重現結果
BUSINESS_ERROR_COUNT = 30

# ------------------------------------
# 找出目前沒有 Missing 的資料列
# ------------------------------------
available_index = promotion_df.dropna().index
business_index = np.random.choice(
    available_index,
    size=BUSINESS_ERROR_COUNT,
    replace=False
)
# ------------------------------------
# 平均分成三種 Business Rule Error
# ------------------------------------
rule1_index = business_index[:10]
rule2_index = business_index[10:20]
rule3_index = business_index[20:30]

# ------------------------------------
# Rule 1：SalesAmount ≠ Quantity × UnitPrice
# ------------------------------------
promotion_df.loc[
    rule1_index,
    "SalesAmount"
] = promotion_df.loc[
    rule1_index,
    "SalesAmount"
] + 500
print("SalesAmount Rule Error : 10")

# ------------------------------------
# Rule 2：Quantity 為負值
# ------------------------------------
promotion_df.loc[
    rule2_index,
    "Quantity"
] = -3
print("Negative Quantity : 10")

# ------------------------------------
# Rule 3：UnitPrice = 0
# ------------------------------------
promotion_df.loc[
    rule3_index,
    "UnitPrice"
] = 0
print("Zero UnitPrice : 10")
print("\n===== Business Rule Summary =====")
print("Negative Quantity :",
      (promotion_df["Quantity"] < 0).sum())
print("Zero UnitPrice :",
      (promotion_df["UnitPrice"] == 0).sum())
print("SalesAmount Rule Error : 10")

# ==========================================================
# 輸出
# ==========================================================
PROCESSED_FOLDER = Path("data/processed")
PROCESSED_FOLDER.mkdir(
    parents=True,
    exist_ok=True
)
OUTPUT_FILE = (
    PROCESSED_FOLDER /
    "sales_2026-07-29_Dirty.csv"
)
promotion_df.to_csv(
    OUTPUT_FILE,
    index=False,
    encoding="utf-8-sig"
)

print("\n===== Final Summary =====")
print(f"Output File : {OUTPUT_FILE}")
print(f"Rows        : {promotion_df.shape[0]}")
print(f"Columns     : {promotion_df.shape[1]}")

print("\nMissing Values")
print(promotion_df.isnull().sum())

print("\nDuplicate Records")
print(promotion_df.duplicated().sum())

print("\nData Types")
print(promotion_df.dtypes)

print("\nMaximum Values")
print(pd.Series({
    "Quantity"   : pd.to_numeric(promotion_df["Quantity"],    errors="coerce").max(),
    "UnitPrice"  : pd.to_numeric(promotion_df["UnitPrice"],   errors="coerce").max(),
    "SalesAmount": pd.to_numeric(promotion_df["SalesAmount"], errors="coerce").max(),
}))

print("\nFirst 5 Rows")
print(promotion_df.head())

print("\nLast 5 Rows")
print(promotion_df.tail())

print("✅ sales_2026-07-29_Dirty.csv 建立完成！")