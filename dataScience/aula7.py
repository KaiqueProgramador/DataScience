import numpy as np
dados = np.array([10, 20, 20, 30, 50])
media = dados.mean()
mediana = np.median(dados)
desvio = dados.std()
print(media, mediana, desvio)

import seaborn as sns
sns.histplot(dados, kde=True)

import pandas as pd
df = pd.DataFrame({
    "idade": [20, 30, 40, 50],
    "salario": [1500, 2000, 3500, 5000]
})
df.corr()
