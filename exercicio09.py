valor = float(input("Digite o valor do produto: "))

if (valor > 100):
    valor_final = valor * 0.90
else:
    valor_final = valor * 0.95

print("Valor final:", valor_final)