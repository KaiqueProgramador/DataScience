import pandas as pd

df = pd.read_csv("idades.csv")
print(df)
df.fillna({"media": df["media"].mean()}, inplace=True)
print(df)
df.drop_duplicates(inplace=True)
print(df)
df["media_2x"] = df["media"] * 2
print(df)

df2 = pd.read_csv("cargos.csv")
print(df2.groupby("cargo")["salario"].mean())

df3 = pd.read_csv("join.csv")
df4 = pd.read_csv("join2.csv")
df_final = df3.merge(df4, on="id", how="left")
print(df_final)
