#Task 25
import pandas as pd    #匯入 Pandas，使用 pd 作為 Pandas 的縮寫
from pathlib import Path    #建立資料夾、處理檔案路徑
#Task 30
import matplotlib.pyplot as plt
#顯示中文字型
import matplotlib
matplotlib.rcParams["font.family"] = "Microsoft JhengHei"
matplotlib.rcParams["axes.unicode_minus"] = False

# =========================
# 檔案路徑
# =========================

DATA_FILE = Path("data/raw/sales_2026-07-28.csv")

print("Read Sales Dataset...")
print(f"Input File : {DATA_FILE}")

# =========================
# 讀取 CSV
# =========================

df = pd.read_csv(DATA_FILE)

print("CSV loaded successfully!")

# =========================
# 查看前 5 筆資料
# =========================

print("\nFirst 5 Rows:")
print(df.head())

# =========================
# 查看資料有幾筆？有幾個欄位？
# =========================

print("\nDataset Shape:")
print(df.shape)

# =========================
# 查看所有欄位名稱
# =========================

print("\nColumns:")
print(df.columns)    #查看 columns

# =========================
# 查看每個欄位的資料型別
# =========================

print("\nData Types:")
print(df.dtypes)

# =========================
# 一次查看完整資料概況
# =========================

print("\nDataset Information:")
df.info()

# =========================
# 查看數值欄位的統計摘要
# =========================

print("\nSummary Statistics:")
print(df.describe())

#Task 26
# =========================
# DataFrame 是什麼？
# =========================

print("\nDataFrame Type:")
print(type(df))

# =========================
# 選取單一欄位
# =========================

print("\nStore Column:")
print(df["Store"])

# =========================
# Series 是什麼？每一欄都是一個 Series
# =========================

print("\nSeries Type:")
print(type(df["Store"]))

# =========================
# 選取多個欄位
# =========================

print("\nStore and SalesAmount:")
print(df[["Store", "SalesAmount"]].head())

# =========================
# 查看第一列
# =========================

print("\nFirst Row:")
print(df.iloc[0])

# =========================
# 查看前五列
# =========================

print("\nFirst Five Rows:")
print(df.iloc[0:5])

# =========================
# 查看資料筆數
# =========================

print("\nTotal Records:")
print(len(df))

# =========================
# 取出營業額欄位
# =========================

print("\nSalesAmount:")
print(df["SalesAmount"].head())

# =========================
# 計算今日總營業額
# =========================

print("\nTotal Sales:")
print(df["SalesAmount"].sum())

# =========================
# 平均客單價
# =========================

print("\nAverage Sales:")
print(df["SalesAmount"].mean())

# =========================
# 最高訂單金額
# =========================

print("\nMax Sales:")
print(df["SalesAmount"].max())

# =========================
# 最低訂單金額
# =========================

print("\nMin Sales:")
print(df["SalesAmount"].min())

# =========================
# 查看 Product 欄前 5 筆
# =========================

print("\nHead Product:")
print(df["Product"].head())

#Task 27
# =========================
# 篩選一個門市，只顯示前五筆
# =========================

taipei = df[df["Store"] == "台北店"]
print("\nTaipei Store:")
print(taipei.head())

# =========================
# 篩選一個商品分類，只顯示前五筆
# =========================

coffee = df[df["Category"] == "咖啡"]
print("\nCoffee Category:")
print(coffee.head())

# =========================
# 篩選金額，只顯示前五筆
# =========================

high_sales = df[df["SalesAmount"] > 1000]
print("\nSales > 1000:")
print(high_sales.head())

# =========================
# 多條件：找出台北店 且 銷售金額大於 1000 元的訂單，只顯示前五筆
# =========================

taipei_high = df[
    (df["Store"] == "台北店") &
    (df["SalesAmount"] > 1000)
]
print("\nTaipei High Sales:")
print(taipei_high.head())

# =========================
# 多條件：台北店 或 高雄店，只顯示前五筆
# =========================

taipei_or_kaohsiung = df[
    (df["Store"] == "台北店") |
    (df["Store"] == "高雄店")
]
print("\nTaipei OR Kaohsiung:")
print(taipei_or_kaohsiung.head())

# =========================
# 多條件：找出台北店 或 高雄店 且 銷售金額大於 1000 元的訂單，只顯示前五筆
# =========================

store_sales = df[
    (
        (df["Store"] == "台北店") |
        (df["Store"] == "高雄店")
    ) &
    (df["SalesAmount"] > 1000)
]
print("\nTaipei OR Kaohsiung AND Sales > 1000:")
print(store_sales.head())

#Task 28
# =========================
# 依 SalesAmount 升冪排序，只顯示前五筆
# =========================

print("\nSalesAmount (Ascending):")
print(df.sort_values(by="SalesAmount", ascending=True).head())

# =========================
# 今天最高營業額，只顯示前五筆
# =========================

print("\nSalesAmount (Descending):")
print(df.sort_values(by="SalesAmount", ascending=False).head())

# =========================
# 多欄位排序：每個門市依銷售金額排序，只顯示前五筆
# =========================

print("\nSort by Store and SalesAmount:")
print(
    df.sort_values(
        by=["Store", "SalesAmount"],    #第一順位：Store，如果 Store 一樣，再比較 SalesAmount
        ascending=[True, False]     #第一欄：Store 為 True，依照文字排序。第二欄：SalesAmount 為 False，大→小排序
    ).head(5)
)

# =========================
# 多欄位排序：台北店最高銷售金額，只顯示前三筆
# =========================

df_sort = df.sort_values(
    by=["Store","SalesAmount"],
    ascending=[True, False]
)
print("\nTaipei High Sales:")
print(df_sort[df_sort["Store"]=="台北店"].head(3))

#Task 29
# ==========================
# 計算各分店總營業額 Group By - Sum
# ==========================

store_sales = df.groupby("Store")["SalesAmount"].sum()    #每一家店的 SalesAmount 全部加總
print("\nTotal Sales by Store:")
print(store_sales)

# ==========================
# 計算各門市平均營業額 Group By - Mean
# ==========================

store_average = df.groupby("Store")["SalesAmount"].mean().round(2)     #每一家店，每筆訂單平均可以賣多少錢，四捨五入取 2 位數
print("\nAverage Sales by Store:")
print(store_average)

# ==========================
# 計算各門市訂單數量 Group By - Count
# ==========================

store_orders = df.groupby("Store")["OrderID"].count()     #每一家店有幾張訂單
print("\nOrder Count by Store:")
print(store_orders)

# ==========================
# 一次計算多個統計值 Group By - Aggregate
# ==========================

#一張表含每家店營收、每家店平均客單價、每家店訂單數
store_summary = df.groupby("Store").agg(
    {
        "SalesAmount": ["sum", "mean"],
        "OrderID": "count"
    }
)
print("\nStore Summary:")
print(store_summary)

#Task 30
# ==========================
# Visualization - Bar Chart 長條圖
# ==========================

store_sales = df.groupby("Store")["SalesAmount"].sum()    #每一家店的 SalesAmount 全部加總

plt.figure(figsize=(8, 5))      #建立一張圖。大小：8 × 5
plt.bar(store_sales.index, store_sales.values)      #畫長條圖
plt.title("Total Sales by Store")     #標題
plt.xlabel("Store")     # X軸
plt.ylabel("Sales Amount")    # Y軸
plt.tight_layout()     #自動排版，避免：標題被切掉、字重疊、X軸太擠

plt.savefig("output/store_sales_bar.png", dpi=300)     #儲存圖片
print("Chart saved successfully!")
#plt.show()      #如果本機環境支援 GUI，可以顯示圖片

# ==========================
# Visualization - Line Chart 折線圖
# ==========================

store_sales = df.groupby("Store")["SalesAmount"].sum()    #每一家店的 SalesAmount 全部加總

plt.figure(figsize=(8, 5))      #建立一張圖。大小：8 × 5
plt.plot(                     #畫折線圖
    store_sales.index,
    store_sales.values,
    marker="o"     #每個資料點畫一個圓點
)
plt.title("Total Sales by Store")     #標題
plt.xlabel("Store")     # X軸
plt.ylabel("Sales Amount")    # Y軸
plt.tight_layout()     #自動排版，避免：標題被切掉、字重疊、X軸太擠

plt.savefig("output/store_sales_line.png", dpi=300)     #儲存圖片
print("Chart saved successfully!")
#plt.show()      #如果本機環境支援 GUI，可以顯示圖片
plt.close()      #把目前 Figure 關掉

# ==========================
# Visualization - Pie Chart 圓餅圖
# ==========================

store_sales = df.groupby("Store")["SalesAmount"].sum()    #每一家店的 SalesAmount 全部加總

plt.figure(figsize=(7, 7))      #建立一張圖。大小：7 × 7
plt.pie(                     #畫圓餅圖
    store_sales.values,      #每一塊 Pie 的大小
    labels=store_sales.index,     #每一塊要顯示
    autopct="%1.1f%%",       #顯示百分比，保留一位小數
    startangle=90     #第一塊會從 12 點鐘方向開始，預設：3 點鐘方向
)
plt.title("Sales Distribution by Store")     #標題

plt.savefig("output/store_sales_pie.png", dpi=300)     #儲存圖片
print("Chart saved successfully!")
#plt.show()      #如果本機環境支援 GUI，可以顯示圖片
plt.close()      #把目前 Figure 關掉

# ==========================
# Visualization - Histogram 直方圖
# ==========================

store_sales = df.groupby("Store")["SalesAmount"].sum()    #每一家店的 SalesAmount 全部加總

plt.figure(figsize=(8, 5))      #建立一張圖。大小：8 × 5
plt.hist(                  #畫直方圖
    df["SalesAmount"],
    bins=20         #把資料切成 20 個區間，每個區間都有一根柱子（bins小，資訊粗略；bins大，太零碎）
)
plt.title("Sales Amount Distribution")     #標題
plt.xlabel("Sales Amount")     # X軸
plt.ylabel("Frequency")    # Y軸（頻率），有幾筆資料落在這個區間，柱子越高，代表資料越集中
plt.tight_layout()     #自動排版，避免：標題被切掉、字重疊、X軸太擠

plt.savefig("output/sales_amount_histogram.png", dpi=300)     #儲存圖片
print("Chart saved successfully!")
#plt.show()      #如果本機環境支援 GUI，可以顯示圖片
plt.close()      #把目前 Figure 關掉

# ==========================
# Visualization - Scatter Chart 散佈圖
# ==========================

store_sales = df.groupby("Store")["SalesAmount"].sum()    #每一家店的 SalesAmount 全部加總

plt.figure(figsize=(8, 5))      #建立一張圖。大小：8 × 5
plt.scatter(             #畫散佈圖
    df["Quantity"],      #每一個點代表一筆訂單
    df["SalesAmount"]
)
plt.title("Quantity vs Sales Amount")     #標題
plt.xlabel("Quantity")     # X軸
plt.ylabel("Sales Amount")    # Y軸
plt.tight_layout()     #自動排版，避免：標題被切掉、字重疊、X軸太擠

plt.savefig("output/quantity_sales_amount_scatter.png", dpi=300)     #儲存圖片
print("Chart saved successfully!")
#plt.show()      #如果本機環境支援 GUI，可以顯示圖片
plt.close()      #把目前 Figure 關掉