"""Clean raw_sales.csv and write clean_sales.csv and sales_summary.csv."""
import pandas as pd

df = pd.read_csv("raw_sales.csv", parse_dates=["timestamp"])
start = len(df)

df = df.drop_duplicates()
df["item"] = df["item"].str.strip().str.replace(r"\s+", " ", regex=True).str.title()

# Price: fill from the same item's median. Quantity: assume 1.
df["unit_price"] = df["unit_price"].fillna(df.groupby("item")["unit_price"].transform("median"))
df["quantity"] = df["quantity"].fillna(1).astype(int)
df["revenue"] = df["quantity"] * df["unit_price"]
df["date"] = df["timestamp"].dt.date
df.sort_values("timestamp").to_csv("clean_sales.csv", index=False)

summary = df.groupby("item").agg(quantity_sold=("quantity", "sum"), revenue=("revenue", "sum"))
summary["avg_price"] = (summary["revenue"] / summary["quantity_sold"]).round(2)
summary.sort_values("revenue", ascending=False).to_csv("sales_summary.csv")

print(f"{start} rows -> {len(df)} rows")
print(df[["item", "quantity", "unit_price"]].isna().sum().to_string())
print(summary.sort_values("revenue", ascending=False))
