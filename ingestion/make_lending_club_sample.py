import pandas as pd
from pathlib import Path

SRC = "data/raw/lending_club/accepted_2007_to_2018Q4.csv.gz"
OUT = Path("data/sample/lending_club_accepted_100k.csv.gz")
OUT.parent.mkdir(parents=True, exist_ok=True)

TARGET, SEED = 100_000, 42
parts, total_raw, total_valid = [], 0, 0

for chunk in pd.read_csv(SRC, dtype=str, keep_default_na=False, chunksize=200_000):
    total_raw += len(chunk)
    chunk = chunk[chunk["id"].str.fullmatch(r"\d+")]   # drops footer/junk rows
    total_valid += len(chunk)
    parts.append(chunk.sample(frac=0.046, random_state=SEED))  # slightly over 100k

df = pd.concat(parts).sample(n=TARGET, random_state=SEED)
df.to_csv(OUT, index=False)

print(f"raw rows read:   {total_raw}")
print(f"valid loan rows: {total_valid}  (junk dropped: {total_raw - total_valid})")
print(f"sample rows:     {len(df)}  | unique ids: {df['id'].nunique()}")
print(df["issue_d"].str[-4:].value_counts().sort_index())