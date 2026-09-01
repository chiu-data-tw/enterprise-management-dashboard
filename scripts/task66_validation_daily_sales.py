import sys
import pandas as pd 
SALES_DATE = sys.argv[1]  # 由命令列指定每日資料日期 
df = pd.read_csv(f'data/raw/sales_{SALES_DATE}.csv')
print('Rows:', len(df))
print('Columns:', list(df.columns))
print('OrderID First:', df['OrderID'].iloc[0])
print('OrderID Last:', df['OrderID'].iloc[-1])
print('OrderDate:', df['OrderDate'].unique())
print('Duplicate OrderID:', df['OrderID'].duplicated().sum())
print('SalesAmount Check:', (df['SalesAmount'] == df['Quantity'] * df['UnitPrice']).all())