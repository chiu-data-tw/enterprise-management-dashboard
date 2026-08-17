import pandas as pd
df = pd.read_csv("data/processed/sales_2026-07-29_clean.csv")
print("\n原始資料筆數：", len(df))

# ==========================================================
# 找出 Duplicate 數量
# ==========================================================
duplicates = df.duplicated(subset=["OrderID"])
print("\n===== Duplicate 數量 =====")
print(duplicates.sum())

# ==========================================================
# 顯示 Duplicate
# ==========================================================
print("\n===== Duplicate Records =====")
print(
    df[df.duplicated(subset=["OrderID"], keep=False)]     #同一個 OrderID 有哪些資料重複
    .sort_values("OrderID")
)

# ==========================================================
# 移除前先分類處理
# ==========================================================
# 找出內容完全相同的重複（真重複）
true_duplicates = df[df.duplicated(subset=df.columns.tolist(), keep=False)]

# 找出 OrderID 相同但內容不同的重複（假重複）
id_duplicates = df[df.duplicated(subset=["OrderID"], keep=False)]
inconsistent = id_duplicates[~id_duplicates.duplicated(subset=df.columns.tolist(), keep=False)]

print(f"真重複（內容完全相同） : {len(true_duplicates) // 2} 組")
print(f"假重複（OrderID 同但內容不同） : {len(inconsistent) // 2} 組")

# ==========================================================
# 保留第一筆，移除 Duplicate
# ==========================================================
df_clean = df.drop_duplicates(
    subset=["OrderID"],
    keep="first"
)

# ==========================================================
# 驗證
# ==========================================================
print("\n===== 清理後 =====")
print("筆數：", len(df_clean))
print("Duplicate：")
print(
    df_clean.duplicated(
        subset=["OrderID"]
    ).sum()
)

# ==========================================================
# 再確認資料
# ==========================================================
print("\n===== Data Info =====")
df_clean.info()
print("\n===== Missing =====")
print(df_clean.isnull().sum())

# ==========================================================
# 輸出
# ==========================================================
df_clean.to_csv(
    "data/processed/sales_2026-07-29_clean.csv",
    index=False,
    encoding="utf-8-sig",
    date_format="%Y-%m-%d"
)
print("\n✅ sales_2026-07-29_clean.csv 建立完成！")