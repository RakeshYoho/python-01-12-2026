
import os
import numpy as np
import pandas as pd

CSV_PATH = "employee_data.csv"
NUMERIC_COLS = ["age", "salary", "experience_years", "performance_score", "satisfaction"]
DATE_COLS = ["join_date"]
CATEGORY_COLS = ["department", "city", "gender", "contract_type"]
TEXT_COLS = ["name", "department", "city", "gender", "contract_type"]
KEY_NUMERIC = ["salary", "age", "experience_years", "performance_score"]

#pd.set_option("display.width", 150)
#pd.set_option("display.max_columns", 30)


def make_sample_data(n=1470, seed=42):
    rng = np.random.default_rng(seed)
    depts = ["Sales", "HR", "IT", "Finance", "Marketing", "Operations"]
    cities = ["Chennai", "Bangalore", "Mumbai", "Delhi", "Hyderabad"]
    exp = rng.integers(0, 25, n)
    df = pd.DataFrame({
        "emp_id": np.arange(1, n + 1),
        "name": [f"employee {i}" for i in range(1, n + 1)],
        "department": rng.choice(depts, n),
        "city": rng.choice(cities, n),
        "gender": rng.choice(["Male", "Female"], n),
        "contract_type": rng.choice(["Full-time", "Part-time", "Contract"], n, p=[.7, .15, .15]),
        "join_date": pd.to_datetime("2024-12-31") - pd.to_timedelta(exp * 365 + rng.integers(0, 300, n), unit="D"),
        "age": 21 + exp + rng.integers(0, 6, n),
        "experience_years": exp,
        "performance_score": np.round(rng.normal(3.4, 0.7, n).clip(1, 5), 1),
        "satisfaction": rng.integers(1, 6, n).astype(float),
    })
    df["salary"] = (25000 + exp * 3500 + rng.normal(0, 6000, n)).round(0)
    df["join_date"] = df["join_date"].dt.strftime("%d-%m-%Y")

    df.loc[rng.choice(n, 8, replace=False), "salary"] = 2_500_000          # outliers
    for c in ["salary", "age", "performance_score", "department", "city", "join_date"]:
        df.loc[rng.choice(n, 30, replace=False), c] = np.nan               # missing
    df["salary"] = df["salary"].map(lambda v: f"₹{v:,.0f}" if pd.notna(v) else v)  # numbers as text
    for c in ["department", "city", "name"]:                               # dirty text
        mask = rng.choice(n, 120, replace=False)
        df.loc[mask, c] = df.loc[mask, c].map(lambda s: f"  {str(s).upper()} " if pd.notna(s) else s)
    df = pd.concat([df, df.sample(10, random_state=1)], ignore_index=True)  # 10 duplicates
    return df.sample(frac=1, random_state=3).reset_index(drop=True)


if os.path.exists(CSV_PATH):
    df = pd.read_csv(CSV_PATH)
    print(f"Loaded {CSV_PATH}")
else:
    df = make_sample_data()
    print("No CSV found -> using generated sample data")

raw_df = df.copy()

print("\n" + "=" * 70 + "\nTASK 1 : DATA CLEANING\n" + "=" * 70)

before = {
    "Rows": len(df),
    "Missing values": int(df.isna().sum().sum()),
    "Duplicates": int(df.duplicated().sum()),
}
print("\nFirst look:")
print(df.head())
print("\nMissing values per column (before):")
print(df.isna().sum()[df.isna().sum() > 0])

for c in TEXT_COLS:
    if c in df.columns:
        df[c] = df[c].astype("string").str.strip().str.title()

for c in NUMERIC_COLS:
    if c in df.columns and not pd.api.types.is_numeric_dtype(df[c]):
        df[c] = pd.to_numeric(df[c].astype(str).str.replace(r"[^\d.\-]", "", regex=True),
                              errors="coerce")
        
for c in DATE_COLS:
    if c in df.columns:
        df[c] = pd.to_datetime(df[c], errors="coerce", dayfirst=True)

for c in CATEGORY_COLS:
    if c in df.columns:
        df[c] = df[c].astype("category")

df = df.drop_duplicates().reset_index(drop=True)

decisions = []

for c in ["emp_id"]:
    if c in df.columns and df[c].isna().any():
        df = df.dropna(subset=[c])
        decisions.append((c, "DROP rows", "Identifier is required; cannot be guessed"))

for c in NUMERIC_COLS:
    if c in df.columns and df[c].isna().any():
        med = df[c].median()
        df[c] = df[c].fillna(med)
        reason = "Skewed by outliers, median is robust" if c == "salary" else "Numeric; median is robust"
        decisions.append((c, f"FILL median ({med:.2f})", reason))

for c in CATEGORY_COLS:
    if c in df.columns and df[c].isna().any():
        mode = df[c].mode()[0]
        df[c] = df[c].fillna(mode)
        decisions.append((c, f"FILL mode ({mode})", "Categorical; most common value is least distorting"))

for c in DATE_COLS:
    if c in df.columns and df[c].isna().any():
        df[f"{c}_missing"] = df[c].isna()
        decisions.append((c, "LEAVE + FLAG", f"Cannot be estimated; flag column '{c}_missing' added"))

if "name" in df.columns and df["name"].isna().any():
    df["name"] = df["name"].fillna("Unknown")
    decisions.append(("name", "FILL 'Unknown'", "Free text; no statistical fill possible"))

def iqr_bounds(s, k=1.5):
    q1, q3 = s.quantile(0.25), s.quantile(0.75)
    iqr = q3 - q1
    return q1 - k * iqr, q3 + k * iqr

print("\nOutlier check (IQR rule):")
outlier_rows = []
for c in KEY_NUMERIC:
    if c in df.columns:
        lo, hi = iqr_bounds(df[c])
        n_out = int(((df[c] < lo) | (df[c] > hi)).sum())
        print(f"  {c:20s} bounds=({lo:,.1f}, {hi:,.1f})  outliers={n_out}")
        outlier_rows.append((c, lo, hi, n_out))

if "salary" in df.columns:
    lo, hi = iqr_bounds(df["salary"])
    df["salary"] = df["salary"].clip(lower=max(lo, 0), upper=hi)
    decisions.append(("salary", "CAP at IQR bounds", "Extreme values look like entry errors; keep row, limit impact"))

try:
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    fig, axes = plt.subplots(1, len(KEY_NUMERIC), figsize=(14, 4))
    for ax, c in zip(axes, KEY_NUMERIC):
        ax.boxplot(raw_df[c].pipe(lambda s: pd.to_numeric(s.astype(str).str.replace(r"[^\d.\-]", "", regex=True), errors="coerce")).dropna())
        ax.set_title(c)
    plt.tight_layout()
    plt.savefig("boxplots_before.png")
    print("Saved boxplots_before.png")
except Exception as e:
    print("Box plot skipped:", e)

check_cols = [c for c in df.columns if not c.endswith("_missing") and c not in DATE_COLS]
after = {
    "Rows": len(df),
    "Missing values": int(df[check_cols].isna().sum().sum()),   # dates intentionally flagged
    "Duplicates": int(df.duplicated().sum()),
}
summary = pd.DataFrame({"Before": before, "After": after})
summary["Change"] = summary["After"] - summary["Before"]

print("\nBEFORE / AFTER SUMMARY")
print(summary)
print(f"\nRows {before['Rows']} -> {after['Rows']} | Missing values {before['Missing values']} -> "
      f"{after['Missing values']} | Duplicates {before['Duplicates']} -> {after['Duplicates']}")

print("\nCLEANING DECISIONS")
print(pd.DataFrame(decisions, columns=["Column", "Action", "Reason"]).to_string(index=False))

df.to_csv("clean_data.csv", index=False)
summary.to_csv("cleaning_summary.csv")
print("\nSaved clean_data.csv and cleaning_summary.csv")
print(df.dtypes)

