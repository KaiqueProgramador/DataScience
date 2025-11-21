dados = [1, 2, 3, 4]
dados.append(5)
print(dados)

usuario = {"nome": "Ana", "idade": 22}
print(usuario["nome"])

valores = [10, 15, 28, 30]
filtrados = [v for v in valores if v > 20]
print(filtrados)

def taxa_crescimento(atual, anterior):
    return (atual - anterior) / anterior

print(taxa_crescimento(120, 100))
