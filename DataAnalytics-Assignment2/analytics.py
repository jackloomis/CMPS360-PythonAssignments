import pandas as pd
from pathlib import Path

df = pd.read_csv(Path(__file__).with_name("players.csv"))
df["YardsPerGame"] = df["PassYards"] / df["Games"]
print(df.to_string(index=False))
print("Total passing yards:", df["PassYards"].sum())
print("Total touchdowns:", df["TD"].sum())
print("Passing leader:", df.loc[df["PassYards"].idxmax(), "Player"])
print("Team totals:")
print(df.groupby("Team")["PassYards"].sum())