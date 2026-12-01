import pandas as pd

with open("orders.csv", "w") as f:
    f.write("""order_id,customer_id,amount
1,101,500
2,102,
3,101,700
3,101,700
4,103,300
5,104,900
""")

df = pd.read_csv("orders.csv")

missing = df['amount'].isna().sum()
dups = df.duplicated().sum()
print(f"Missing: amount {missing} | Duplicates: {dups}")

df = df.drop_duplicates()
median = df['amount'].median()
df['amount'] = df['amount'].fillna(median)
print("Median used:", median)

df['amount'] = pd.to_numeric(df['amount'])
df['order_id'] = df['order_id'].astype(str)

result = df.groupby('customer_id').agg(
    total=('amount', 'sum'),
    orders=('order_id', 'count')
)
result['total'] = result['total'].astype(int)
print(result)

df.to_csv("cleaned_orders.csv", index=False)