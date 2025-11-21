import pandas as pd
df = pd.read_csv("vendas.csv")

df.drop_duplicates(inplace=True)
df.fillna(0, inplace=True)
df["data"] = pd.to_datetime(df["data"])

df["total"] = df["qtd"] * df["preco"]

vendas_por_mes = df.groupby(df["data"].dt.month)["total"].sum()
print(vendas_por_mes)

print(df)

import matplotlib.pyplot as plt
vendas_por_mes.plot(kind="bar")
plt.show()
