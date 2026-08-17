import sqlite3      #載入 SQLite 模組
DB_PATH = "database/enterprise.db"      #設定資料庫路徑
def main():
    conn = sqlite3.connect(DB_PATH)     #建立 Connection
    print("SQLite connection successful.")

    cursor = conn.cursor()      #建立 Cursor，用來執行 SQL 指令與取得 SQL 結果的操作介面

    #執行 SQL，確認 Database 裡有哪些 Table
    cursor.execute("""
        SELECT name
        FROM sqlite_master
        WHERE type = 'table'
        ORDER BY name;
    """)
    tables = cursor.fetchall()   #fetchall() 會取得 SQL 查詢回傳的所有資料
    print("Tables:")

    for table in tables:
        print(table[0])
    conn.commit()         #commit() 的作用是：將目前 Transaction 的變更正式寫入 Database
    
    conn.close()          #關閉 Database Connection
    print("SQLite connection closed.")

if __name__ == "__main__":
    main()