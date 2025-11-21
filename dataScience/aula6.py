import matplotlib.pyplot as plt

anos = [2020, 2021, 2022, 2023]
vendas = [100, 120, 90, 150]

plt.plot(anos, vendas)
plt.title("Vendas por ano")
plt.xlabel("Ano")
plt.ylabel("Vendas")
plt.show()

plt.bar(anos, vendas)
plt.show()

import seaborn as sns
sns.lineplot(x=anos, y=vendas)
sns.histplot(vendas, kde=True)
import pandas as pd

df = pd.DataFrame({
    "a": [1, 2, 3, 4],
    "b": [4, 3, 2, 1],
    "c": [5, 6, 7, 8]
})

sns.heatmap(df.corr(), annot=True)

