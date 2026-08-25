import pandas as pd
from pathlib import Path
df = pd.read_csv("data/processed/sales_2026-07-29_clean.csv")
df["Quantity"]    = pd.to_numeric(df["Quantity"],    errors="coerce")
df["UnitPrice"]   = pd.to_numeric(df["UnitPrice"],   errors="coerce")
df["SalesAmount"] = pd.to_numeric(df["SalesAmount"], errors="coerce")
print(f"\nRows    : {df.shape[0]}")
print(f"Columns : {df.shape[1]}")

# ==========================================================
# Business Rule Validation（修正前）
# ==========================================================
def validate(df):
    calculated = df["Quantity"] * df["UnitPrice"]
    valid_stores = ["台北店", "台中店", "台南店", "高雄店", "新竹店"]
    return pd.DataFrame({
        "Rule": [
            "SalesAmount = Quantity × UnitPrice",
            "Quantity > 0",
            "Quantity 必須為整數",
            "UnitPrice > 0",
            "SalesAmount > 0",
            "OrderID 不重複",
            "Store 為合法門市",
            "OrderDate 為促銷日"
        ],
        "Errors": [
            (df["SalesAmount"] != calculated).sum(),
            (df["Quantity"] <= 0).sum(),
            (df["Quantity"].notna() & (df["Quantity"] % 1 != 0)).sum(),
            (df["UnitPrice"] <= 0).sum(),
            (df["SalesAmount"] <= 0).sum(),
            df.duplicated(subset=["OrderID"]).sum(),
            (~df["Store"].isin(valid_stores)).sum(),
            (df["OrderDate"] != "2026-07-29").sum()
        ]
    })
summary_before = validate(df)
summary_before["Pass"] = summary_before["Errors"] == 0
print("\n===== Business Rule Validation（修正前）=====")
print(summary_before)

# ==========================================================
# 移除 Quantity <= 0 的筆數
# ==========================================================
removed = df[df["Quantity"] <= 0]
print(f"\n===== 移除 Quantity <= 0 =====")
print(f"移除筆數 : {len(removed)}")
df = df[df["Quantity"] > 0].reset_index(drop=True)

# ==========================================================
# 移除 UnitPrice <= 0 的筆數
# ==========================================================
removed_price = df[df["UnitPrice"] <= 0]
print(f"\n===== 移除 UnitPrice <= 0 =====")
print(f"移除筆數 : {len(removed_price)}")
df = df[df["UnitPrice"] > 0].reset_index(drop=True)

# ==========================================================
# Quantity 必須為整數
# ==========================================================
non_integer_quantity = df[
    df["Quantity"].notna() &
    (df["Quantity"] % 1 != 0)
]
print("\n===== Quantity Integer Validation =====")
print(f"非整數 Quantity 筆數 : "f"{len(non_integer_quantity)}")
if len(non_integer_quantity) > 0:
    print("\n===== 非整數 Quantity =====")
    print(
        non_integer_quantity[
            [
                "OrderID",
                "Product",
                "Quantity",
                "UnitPrice",
                "SalesAmount"
            ]
        ].head()
    )
    # Quantity 屬於交易數量，因此轉換為最接近的整數
    df["Quantity"] = (
        df["Quantity"]
        .round()
        .astype(int)
    )

    # ==========================================================
# 重算全部 SalesAmount
# ==========================================================
df["SalesAmount"] = df["Quantity"] * df["UnitPrice"]
print(f"\n===== 重算 SalesAmount =====")
print(f"重算筆數 : {len(df)}")

# ==========================================================
# Business Rule Validation（修正後）
# ==========================================================
summary_after = validate(df)
summary_after["Pass"] = summary_after["Errors"] == 0
print("\n===== Business Rule Validation（修正後）=====")
print(summary_after)
print(f"\nTotal Rules  : {len(summary_after)}")
print(f"Rules Passed : {summary_after['Pass'].sum()}")
print(f"Rules Failed : {(~summary_after['Pass']).sum()}")

# ==========================================================
# 移除 Outlier Flag 欄位
# ==========================================================
df_export = df.drop(columns=[
        "Quantity_Outlier",
        "UnitPrice_Outlier",
        "SalesAmount_Outlier"
    ],errors="ignore")
print(f"\n===== Export Dataset =====")
print(f"Rows    : {df_export.shape[0]}")
print(f"Columns : {df_export.shape[1]}")
print(f"Columns : {df_export.columns.tolist()}")

# ==========================================================
# 輸出
# ==========================================================
OUTPUT_FOLDER = Path("data/processed")
OUTPUT_FOLDER.mkdir(parents=True, exist_ok=True)

df_export.to_csv(
    OUTPUT_FOLDER / "sales_2026-07-29_clean.csv",
    index=False,
    encoding="utf-8-sig"
)
print("\n✅ sales_2026-07-29_clean.csv 建立完成！")