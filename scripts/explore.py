import pandas as pd

df = pd.read_csv("results/gene_stats.csv")
print(df.head())
print(df.shape)
print(df["gc"].mean())
print(df.sort_values("length", ascending=False).head(5))
print(df[df["gene"] == "ACT1"])

print(df["gc"].mean())
print(df[df["gc"]>45].sort_values("length",ascending=False).head(5))
unknown= df[df["gene"] == "unknown"]
print(len(unknown))