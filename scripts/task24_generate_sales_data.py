from pathlib import Path    #建立資料夾、處理檔案路徑
import csv     #使用內建 CSV 模組
import random     #產生隨機資料
from datetime import datetime    #處理日期

# =========================
# 基本設定
# =========================

#加入常數設定
NUM_RECORDS = 3000     #要產生幾筆資料
OUTPUT_DIR = Path("data/raw")    #CSV 要放的位置
OUTPUT_FILE = OUTPUT_DIR / "sales_2026-07-28.csv"    #產生的資料，命名規則：sales_YYYY-MM-DD.csv
SALES_DATE = "2026-07-28"    #今天所有交易

# =========================
# 門市資料
# =========================

STORES = [
    "台北店",
    "台中店",
    "台南店",
    "高雄店",
    "新竹店"
]

# =========================
# 商品資料：商品名稱, 商品分類, 單價
# =========================

PRODUCTS = [
    ("精品咖啡豆", "咖啡豆", 450),
    ("經典咖啡豆", "咖啡豆", 350),
    ("拿鐵", "咖啡", 150),
    ("美式咖啡", "咖啡", 120),
    ("卡布奇諾", "咖啡", 160),
    ("摩卡", "咖啡", 170),
    ("阿薩姆紅茶", "茶飲", 120),
    ("茉莉綠茶", "茶飲", 100),
    ("烏龍茶", "茶飲", 110),
    ("奶茶", "茶飲", 130),
    ("牛奶", "乳品", 95),
    ("優格", "乳品", 110),
    ("起司", "乳品", 180),
    ("洋芋片", "零食", 55),
    ("巧克力", "零食", 80),
    ("餅乾", "零食", 65),
    ("堅果", "零食", 150),
    ("蛋糕", "甜點", 220),
    ("起司蛋糕", "甜點", 260),
    ("可頌", "甜點", 90),
    ("鬆餅", "甜點", 180),
    ("咖啡杯", "咖啡器具", 280),
    ("保溫杯", "咖啡器具", 550),
    ("濾杯", "咖啡器具", 320),
    ("手沖壺", "咖啡器具", 980),
    ("濾紙", "咖啡器具", 120),
    ("咖啡磨豆機", "咖啡器具", 2200),
    ("冷萃咖啡", "咖啡", 180),
    ("氣泡水", "飲料", 60),
    ("柳橙汁", "飲料", 90)
]

# =========================
#欄位定義
# =========================

HEADERS = [
    "OrderID",
    "OrderDate",
    "Store",
    "Product",
    "Category",
    "Quantity",
    "UnitPrice",
    "SalesAmount"
]

# =========================
#產生交易資料
# =========================

sales_data = []
for i in range(1, NUM_RECORDS + 1):       #建立 3000 筆迴圈
    store = random.choice(STORES)        #隨機選門市
    product = random.choice(PRODUCTS)      #隨機選商品
    
    #拆開商品資料
    product_name = product[0]     #商品名稱
    category = product[1]         #商品分類
    unit_price = product[2]       #單價
    
    quantity = random.randint(1, 10)    #數量
    sales_amount = quantity * unit_price      #金額
    order_id = f"ORD{i:06d}"              #建立訂單唯一編號
    
    #加入交易資料
    sales_data.append([
    order_id,
    SALES_DATE,
    store,
    product_name,
    category,
    quantity,
    unit_price,
    sales_amount
])

# =========================
# 寫入 CSV
# =========================

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8-sig") as file:    
#開啟 CSV：
# "w"：建立新檔案（如果存在就覆蓋）
# newline=""：避免 Windows 每列出現空白行
# encoding="utf-8-sig"：讓 Excel 開啟中文不會亂碼

    writer = csv.writer(file)    #建立 CSV 格式寫入資料
    writer.writerow(HEADERS)    #寫入欄位名稱
    writer.writerows(sales_data)    # 寫入所有交易資料

# =========================
#建立資料夾
# =========================

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
#如果沒有 data/raw/ 資料夾，就自動建立

# =========================
#確認設定
# =========================

print("Generate Sales Dataset...")
print(f"Output File : {OUTPUT_FILE}")     #f"文字 {變數}"
print(f"Records     : {NUM_RECORDS}")
print(f"Stores      : {len(STORES)}")
print(f"Products    : {len(PRODUCTS)}")
print(f"Generated Rows : {len(sales_data)}")
print("CSV file generated successfully!")