from pathlib import Path
import subprocess
import sys

def main():
    # 取得日期參數
    if len(sys.argv) != 2:
        print("Usage: python scripts/task69_daily_pipeline.py YYYY-MM-DD")
        sys.exit(1)
    sales_date = sys.argv[1]

    # 確認每日 CSV 是否存在
    csv_file = Path(f"data/raw/sales_{sales_date}.csv")
    print("\n===== End-to-End Automation Pipeline =====")
    print(f"Sales Date : {sales_date}")
    print(f"CSV File   : {csv_file}") 
    if not csv_file.exists():
        print("\n[ERROR] CSV file does not exist.")
        print(f"Expected : {csv_file}")
        sys.exit(1)
    print("CSV File Check: PASS")
    
    # 執行 Task 67
    result = subprocess.run(
        [
            sys.executable,
            "scripts/task67_update_sqlite.py",
            sales_date
        ]
    )

    # 判斷 Task 67 是否成功
    if result.returncode != 0:
        print("\n[ERROR] SQLite Update Pipeline FAILED.")
        sys.exit(result.returncode)
    print("\n===== Automation Pipeline Completed =====")
    print("CSV Validation       : PASS")
    print("SQLite Update        : PASS")
    print("Database Validation  : PASS")

if __name__ == "__main__":
    main()