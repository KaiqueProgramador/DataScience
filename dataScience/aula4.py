import pandas as pd

df = pd.DataFrame({
    "nome": ["Ana", "Bruno", "Carlos"],
    "idade": [20, 25, 30]
})
print(df)



df = pd.read_csv("dados.csv")
print(df["idade"])
print(df[df["idade"] > 25])
print(df.describe())
