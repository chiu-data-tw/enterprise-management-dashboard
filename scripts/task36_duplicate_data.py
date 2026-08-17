import pandas as pd
df = pd.read_csv("data/processed/sales_2026-07-29_clean.csv")
print("\n===== Current Dataset =====") 
print(f"Rows : {df.shape[0]}") 
print(f"Columns : {df.shape[1]}") 
print("\nColumn Names") 
print(df.columns.tolist())

# ==========================================================
# 找出重複 OrderID
# ==========================================================
duplicate_rows = df[
    df.duplicated(subset=["OrderID"])
]

# ==========================================================
# 查看 Duplicate
# ==========================================================
print("\n===== Duplicate Data =====")
print(duplicate_rows)

# ==========================================================
# 統計 Duplicate 數量
# ==========================================================
print("\n===== Duplicate Count =====")
print(len(duplicate_rows))

# ==========================================================
# 依 OrderID 找出所有 Duplicate（包含第一筆）
# ==========================================================
duplicate_all = df[
    df.duplicated(
        subset=["OrderID"],
        keep=False                #duplicated() 預設第一筆不算 Duplicate
    )
].sort_values("OrderID")           #依 OrderID 排序

# ==========================================================
# 查看所有 Duplicate Record
# ==========================================================
print("\n===== All Duplicate Rows =====")
pd.set_option("display.max_rows", None)
print(duplicate_all)   #原始資料與重複資料都會一起列出
pd.reset_option("display.max_rows")  # 看完再還原，避免影響後續輸出

# ==========================================================
# Summary
# ==========================================================
print("\n===== Summary =====")
print(f"Total Rows              : {len(df)}")
print(f"Duplicate Rows (excl.)  : {len(duplicate_rows)}")
print(f"Duplicate Rows (incl.)  : {len(duplicate_all)}")
print(f"Unique Duplicate Groups : {len(duplicate_all) // 2}")