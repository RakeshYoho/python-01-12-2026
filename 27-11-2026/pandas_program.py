import pandas as pd


df = pd.read_csv("employees.csv")

#print(df.head())
#df.info()
#print(df.describe())

# print("""
# head()     -> shows the first 5 rows: columns and sample data.
# info()     -> shows 8 rows, 5 columns, data types, and no null values.
# describe() -> shows count, mean, std, min, quartiles, max of numeric columns.
# """)

# print(df["name"])
# print(df[["name", "salary"]])

chennai = df.loc[df["city"] == "Chennai", "name"]
print("Chennai:", ", ".join(chennai))
#print(df.iloc[0:3, 1:3])

high = df[df["salary"] > 50000]
it = df[df["department"] == "IT"]
print("Salary above 50000:", len(high), "employees")
print("IT department:", ", ".join(it["name"]))

df.to_csv("employees_copy.csv", index=False)
