import csv

with open("dados.csv", "w", newline="") as arquivo:
    escritor = csv.writer(arquivo)
    escritor.writerow(["nome", "idade"])  # cabeçalho

    escritor.writerow(["Lucas", 26])
    escritor.writerow(["Marina", 27])
    escritor.writerow(["Diego", 22])
    escritor.writerow(["Fernanda", 21])
