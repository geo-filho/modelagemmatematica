salario = float(input("Digite o salario: "))

if (salario <= 2000):
    novo_salario = salario * 1.10
else:
    novo_salario = salario * 1.05

print("Novo salario:", novo_salario)