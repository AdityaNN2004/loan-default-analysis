import pandas as pd
from sqlalchemy import create_engine

# Your connection: user=aditya, db=da, on localhost:5432
# Add :password after aditya if your container requires one
engine = create_engine("postgresql://aditya:manager@localhost:5432/da")

df = pd.read_csv("../data/Loan_Default.csv")

# Normalize column names → lowercase_snake_case
# (handles "Credit_Score" → credit_score and "co-applicant_credit_type" → co_applicant_credit_type)
df.columns = [c.strip().lower().replace(" ", "_").replace("-", "_") for c in df.columns]

# Target variable must be int
df["status"] = df["status"].astype(int)

# This drops + recreates the table with correct schema
df.to_sql("loans", engine, if_exists="replace", index=False)

print(f"✅ Loaded {len(df)} rows × {len(df.columns)} columns")
print("\nColumns:", list(df.columns))
print("\nDtypes:\n", df.dtypes)