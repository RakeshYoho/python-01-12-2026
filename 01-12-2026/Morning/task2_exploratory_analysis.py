
import os
import numpy as np
import pandas as pd

NUMERIC_COLS = ["age", "salary", "experience_years", "performance_score", "satisfaction"]
KEY_NUMERIC = ["salary", "age", "experience_years", "performance_score"]

#pd.set_option("display.width", 150)
#pd.set_option("display.max_columns", 30)

if not os.path.exists("clean_data.csv"):
    raise SystemExit("clean_data.csv not found. Run task1_data_cleaning.py first.")

df = pd.read_csv("clean_data.csv", parse_dates=["join_date"])
for c in ["department", "city", "gender", "contract_type"]:
    df[c] = df[c].astype("category")
print("Loaded clean_data.csv:", df.shape)

print("\n" + "=" * 70 + "\nTASK 2 : EXPLORATORY ANALYSIS\n" + "=" * 70)

print("\n2.1 Summary statistics")
stats = df[KEY_NUMERIC].agg(["mean", "median", "min", "max", "std"]).round(2)
print(stats)

print("\n2.2 Group comparisons")
by_dept = df.groupby("department", observed=True).agg(
    headcount=("emp_id", "count"),
    avg_salary=("salary", "mean"),
    median_salary=("salary", "median"),
    avg_perf=("performance_score", "mean"),
    avg_exp=("experience_years", "mean"),
).round(2).sort_values("avg_salary", ascending=False)
print(by_dept)

by_city = df.groupby("city", observed=True).agg(headcount=("emp_id", "count"),
                                                avg_salary=("salary", "mean")).round(2)
print("\n", by_city)

by_gender = df.groupby("gender", observed=True).agg(headcount=("emp_id", "count"),
                                                    avg_salary=("salary", "mean")).round(2)
print("\n", by_gender)

by_contract = df.groupby("contract_type", observed=True).agg(headcount=("emp_id", "count"),
                                                             avg_salary=("salary", "mean")).round(2)
print("\n", by_contract)

print("\n2.3 Correlations")
corr = df[NUMERIC_COLS].corr()
print(corr.round(2))
pairs = (corr.where(np.triu(np.ones(corr.shape), k=1).astype(bool))
             .stack().rename("corr").reset_index())
pairs.columns = ["col_1", "col_2", "corr"]
top3 = pairs.reindex(pairs["corr"].abs().sort_values(ascending=False).index).head(3)
print("\nTop 3 relationships:")
print(top3.round(3).to_string(index=False))

print("\n2.4 Business questions")
q1 = by_dept["avg_salary"].idxmax()
print(f"Q1. Which department pays the most on average?  -> {q1} "
      f"(avg salary {by_dept['avg_salary'].max():,.0f})")

q2 = df.groupby("city", observed=True)["emp_id"].count().idxmax()
print(f"Q2. Which city has the most employees?  -> {q2} ({by_city['headcount'].max()} employees)")

g = by_gender["avg_salary"]
gap = (g.max() - g.min()) / g.max() * 100
print(f"Q3. Is there a gender pay gap?  -> {g.idxmax()} earns {gap:.2f}% more on average "
      f"({g.max():,.0f} vs {g.min():,.0f})")

r = df["experience_years"].corr(df["salary"])
print(f"Q4. How strongly does experience affect salary?  -> correlation = {r:.2f}")

top_perf = df.groupby("department", observed=True)["performance_score"].mean().idxmax()
print(f"Q5. Which department has the best average performance?  -> {top_perf} "
      f"({df.groupby('department', observed=True)['performance_score'].mean().max():.2f})")

print("\n2.5 Merge with department budget")
budget = pd.DataFrame({
    "department": ["Sales", "HR", "IT", "Finance", "Marketing", "Operations"],
    "annual_budget": [250_000_000, 240_000_000, 260_000_000, 230_000_000, 220_000_000, 300_000_000],
})
budget["department"] = budget["department"].str.strip().str.title().astype("category")

payroll = df.groupby("department", observed=True)["salary"].sum().mul(12).rename("annual_payroll").reset_index()
merged = pd.merge(payroll, budget, on="department", how="left")
merged["budget_used_%"] = (merged["annual_payroll"] / merged["annual_budget"] * 100).round(1)
print(merged)
