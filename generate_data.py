"""Create synthetic cafeteria transactions with deliberate data-quality problems."""
import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
MENU = {"Chicken Biryani": 250, "Samosa": 40, "Chai": 50, "Zinger Burger": 300,
        "Fries": 120, "Cold Drink": 80, "Paratha Roll": 180}
N = 3000

items = rng.choice(list(MENU), N, p=[.18, .18, .25, .10, .10, .12, .07])
times = (pd.Timestamp("2026-09-01")
         + pd.to_timedelta(rng.integers(0, 90, N), unit="D")
         + pd.to_timedelta(rng.integers(8 * 60, 17 * 60, N), unit="min"))
df = pd.DataFrame({
    "transaction_id": [f"T{i:05d}" for i in range(N)],
    "timestamp": times,
    "item": items,
    "quantity": rng.integers(1, 4, N).astype(float),
    "unit_price": [float(MENU[i]) for i in items],
})

# Inconsistent names, missing values, duplicates
messy = rng.choice(N, 300, replace=False)
df.loc[messy[:100], "item"] = df.loc[messy[:100], "item"].str.lower()
df.loc[messy[100:200], "item"] = df.loc[messy[100:200], "item"].str.upper()
df.loc[messy[200:], "item"] = "  " + df.loc[messy[200:], "item"] + " "
df.loc[rng.choice(N, 60, replace=False), "quantity"] = np.nan
df.loc[rng.choice(N, 60, replace=False), "unit_price"] = np.nan
df = pd.concat([df, df.sample(80, random_state=1)]).sample(frac=1, random_state=2)

df.to_csv("raw_sales.csv", index=False)
print(f"raw_sales.csv: {len(df)} rows")
