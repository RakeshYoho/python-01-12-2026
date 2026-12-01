import pandas as pd

orders = pd.read_csv("cleaned_orders.csv")
customers = pd.read_csv("customers.csv")


inner = pd.merge(orders, customers, on="customer_id", how="inner")
print(f"Inner join rows: {len(inner)} (customer 104 dropped)")
#print(inner)

left = pd.merge(customers, orders, on="customer_id", how="left")
no_orders = left[left['order_id'].isna()]['name']
print("No orders:", ", ".join(no_orders))

outer = pd.merge(orders, customers, on="customer_id",
                 how="outer", indicator=True)
orphan = outer[outer['_merge'] == 'left_only']['customer_id']
print("Order without customer: customer_id", int(orphan.iloc[0]))