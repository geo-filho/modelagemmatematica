import math

a = float(input("Digite o valor de a: "))
b = float(input("Digite o valor de b: "))
c = float(input("Digite o valor de c: "))

if (a == 0):
    print("Nao e uma equacao do 2 grau")
else:
    delta = b ** 2 - 4 * a * c
    print("Delta:", delta)

    if (delta > 0):
        print("Tipo de raiz: 2 raizes reais")
        x1 = (-b + math.sqrt(delta)) / (2 * a)
        x2 = (-b - math.sqrt(delta)) / (2 * a)
        print("x1:", x1)
        print("x2:", x2)
    elif (delta == 0):
        print("Tipo de raiz: 1 raiz real")
        x1 = -b / (2 * a)
        print("x1 = x2:", x1)
    else:
        print("Tipo de raiz: nenhuma raiz real")