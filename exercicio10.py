numero1 = float(input("Digite o primeiro numero: "))
numero2 = float(input("Digite o segundo numero: "))
operacao = input("Digite a operacao (+, -, *, /): ")

if (operacao == "+"):
    resultado = numero1 + numero2
    print("Resultado:", resultado)
elif (operacao == "-"):
    resultado = numero1 - numero2
    print("Resultado:", resultado)
elif (operacao == "*"):
    resultado = numero1 * numero2
    print("Resultado:", resultado)
elif (operacao == "/"):
    if (numero2 != 0):
        resultado = numero1 / numero2
        print("Resultado:", resultado)
    else:
        print("Divisao por zero nao e permitida")
else:
    print("Operacao invalida")