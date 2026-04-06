a = float(input("Digite o valor de a: "))
b = float(input("Digite o valor de b: "))
c = float(input("Digite o valor de c: "))

if (a == 0):
    print("Nao e uma equacao do 2 grau")
else:
    delta = b ** 2 - 4 * a * c

    if (delta > 0):
        print("A equacao tem 2 raizes reais")
    elif (delta == 0):
        print("A equacao tem 1 raiz real")
    else:
        print("A equacao nao possui raiz real")